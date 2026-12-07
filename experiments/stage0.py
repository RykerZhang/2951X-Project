"""Stage 0 of the proposal: learn and check every skill model, outside full chains.

    python -m experiments.stage0 --layout generated
    python -m experiments.stage0 --layout generated --collect-fail 0.2 --durability 8
    python -m experiments.stage0 --layout generated --seeds 2 --ns 5 20 --heldout 50   # quick
    python -m experiments.stage0 --layout generated --resummarize    # only rewrite the md

For every seed and every amount of training data n, one TreeModel is trained (exactly the trees
experiments.run would train for that seed) and checked on held-out real runs from all three
start-state distributions of learning/data.py ("play", "chain", "random"). The held-out worlds
of a seed are drawn once and shared by all n, and are never used for training.

The three checks of the proposal (see learning/report.py for the exact definitions):
    I' vs the true I         I.agree_true_I
    skill from valid states  skill.success_in_I    (does not depend on the model or on n)
    T' stops at the right    T.acc, T.false_done, T.missed_done
    time
plus I.acc / I.false_accept / I.false_reject against the real outcome of each run.

Output, in --out (default results/stage0/):
    <world>.json   every number for every seed, n, source, skill and check
    <world>.md     summary tables, mean +- standard deviation over the seeds
"""
import argparse
import json
import statistics
import time
import warnings
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from env.cli import add_world_args, apply_world_args, world_tag
from learning.data import collect, SOURCES
from learning.models import TreeModel
from learning.report import evaluate
from experiments.run import SEEDS
from skills.library import CHAINS

# Skills in the order they first appear in a chain (ties by name, so the order is the same in
# every run; a set's order is not)
IN_CHAINS = sorted({name for chain in CHAINS.values() for name in chain},
                   key=lambda name: (min(chain.index(name) for chain in CHAINS.values()
                                         if name in chain), name))


def one_seed(job) -> dict:
    """Train and check the models of one seed for every n. Runs in a worker process."""
    a, seed = job
    world = apply_world_args(a)                     # the worker must switch to the map itself
    warnings.simplefilter("ignore")                 # short-data warnings are visible in the n's
    heldout = {src: collect(src, a.heldout, seed, split="heldout", **world) for src in SOURCES}
    out = {}
    for n in a.ns:
        model = TreeModel(seed=seed, n=n, source=a.source, p_start=a.p_start,
                          p_done=a.p_done, **world)
        out[n] = {src: evaluate(model, heldout[src]) for src in SOURCES}
        # what the I' tree of this n was trained on: real runs that succeeded / failed
        out[n]["train"] = {name: {"ok": sum(y for _, y in d["I"]),
                                  "fail": sum(1 - y for _, y in d["I"])}
                           for name, d in model.data.items() if d["I"]}
    return out


def mean_sd(values) -> str:
    values = [v for v in values if v == v]          # drop NaN (no held-out start inside I)
    if not values:
        return "-"
    sd = statistics.stdev(values) if len(values) > 1 else 0.0
    return f"{statistics.mean(values):.2f} ± {sd:.2f}"


def table(results, title, src, kind, key, ns) -> list[str]:
    """One markdown table: rows = skills, columns = n."""
    lines = [f"### {title}", "", "| skill | " + " | ".join(f"n={n}" for n in ns) + " |",
             "|---|" + "---|" * len(ns)]
    for name in IN_CHAINS:
        cells = [mean_sd([r[n][src].get(name, {}).get(kind, {}).get(key, float("nan"))
                          for r in results]) for n in ns]
        lines.append(f"| {name} | " + " | ".join(cells) + " |")
    return lines + [""]


def summary(a, results, tag) -> str:
    ns = a.ns
    lines = [f"# Stage 0: {tag}", "",
             f"Each skill model is learned and checked on its own here, outside full chains. "
             f"Model: TreeModel(source={a.source}, p_start={a.p_start}, p_done={a.p_done}). "
             f"We used {len(results)} seeds, and {a.heldout} held-out runs per skill for each "
             f"of the three start-state distributions. Every cell is the mean ± standard "
             f"deviation over the seeds.", "",
             "The settings below were fixed for all experiments before the v2 runs, and we did "
             "not change them after seeing results. The decision trees are grown fully "
             "(min_samples_leaf = 1). The agent starts a skill when the I' estimate is at least "
             "0.5 and stops it when the T' estimate is at least 0.5. Training starts are drawn "
             "the \"play\" way. In the T' data, each distinct state counts once per run.", "",
             "## Check 2: the skill reaches its subgoal from states inside its true I", "",
             "Share of held-out starts inside the true I that reached the subgoal. A value of "
             "1.00 means the true I is exact. Anything lower can only come from things f(s) "
             "does not show, such as randomness or an occupied cell when placing something. "
             "This check does not depend on n.", "",
             "| skill | " + " | ".join(SOURCES) + " |", "|---|" + "---|" * len(SOURCES)]
    for name in IN_CHAINS:
        cells = [mean_sd([r[ns[0]][src].get(name, {}).get("skill", {}).get("success_in_I",
                                                                            float("nan"))
                          for r in results]) for src in SOURCES]
        lines.append(f"| {name} | " + " | ".join(cells) + " |")
    lines += ["", "## Training data of I': successful / failed runs", "",
              "n is the number of real training runs per skill. How many of them succeeded "
              "depends on the skill. Training starts come from every chain that uses the skill, "
              "so a crafting skill is often started away from its station and fails. A tree "
              "that never saw a successful run can only answer \"never start\", which shows up "
              "as L1. A tree that never saw a failed run can only answer \"always start\".", "",
              "Each cell gives the mean number of successful / failed runs over the seeds, then "
              "the number of seeds with no success and with no failure.", "",
              "| skill | " + " | ".join(f"n={n}" for n in ns) + " |", "|---|" + "---|" * len(ns)]
    for name in IN_CHAINS:
        cells = []
        for n in ns:
            tr = [r[n]["train"].get(name, {"ok": 0, "fail": 0}) for r in results]
            cells.append(f"{statistics.mean(t['ok'] for t in tr):.1f} / "
                         f"{statistics.mean(t['fail'] for t in tr):.1f} "
                         f"(no ok: {sum(t['ok'] == 0 for t in tr)}/{len(tr)}, "
                         f"no fail: {sum(t['fail'] == 0 for t in tr)}/{len(tr)})")
        lines.append(f"| {name} | " + " | ".join(cells) + " |")
    lines += ["", "## Check 1: the learned I' agrees with the true I", ""]
    for src in SOURCES:
        lines += table(results, f"held-out starts: {src}", src, "I", "agree_true_I", ns)
    lines += ["## I' against the real outcome of the run (accuracy)", ""]
    for src in SOURCES:
        lines += table(results, f"held-out starts: {src}", src, "I", "acc", ns)
    lines += ["## Check 3: the learned T' says done exactly when the subgoal holds (accuracy)",
              ""]
    for src in SOURCES:
        lines += table(results, f"held-out states: {src}", src, "T", "acc", ns)
    return "\n".join(lines)


def main():
    p = argparse.ArgumentParser()
    add_world_args(p)
    p.add_argument("--seeds", type=int, default=SEEDS)
    p.add_argument("--ns", type=int, nargs="+", default=[5, 20, 50, 200])
    p.add_argument("--heldout", type=int, default=300, help="held-out runs per skill and source")
    p.add_argument("--source", choices=SOURCES, default="play")
    p.add_argument("--p-start", type=float, default=0.5)
    p.add_argument("--p-done", type=float, default=0.5)
    p.add_argument("--workers", type=int, default=8)
    p.add_argument("--out", default="results/stage0")
    p.add_argument("--resummarize", action="store_true",
                   help="rewrite the md from the stored json, without training anything")
    a = p.parse_args()
    tag = world_tag(a)
    if a.source != "play" or a.p_start != 0.5 or a.p_done != 0.5:
        tag += f"+{a.source}-ps{a.p_start}-pd{a.p_done}"
    if a.resummarize:
        out = Path(a.out)
        data = json.loads((out / f"{tag}.json").read_text())
        results = [{int(n): r for n, r in res.items()} for res in data["results"]]
        (out / f"{tag}.md").write_text(
            summary(argparse.Namespace(**data["args"]), results, tag) + "\n")
        print(f"stage 0, {tag}: rewrote {out / tag}.md")
        return

    start = time.time()
    with ProcessPoolExecutor(max_workers=a.workers) as pool:
        results = list(pool.map(one_seed, [(a, seed) for seed in range(a.seeds)]))
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{tag}.json").write_text(json.dumps(
        {"args": vars(a), "results": [{str(n): r for n, r in res.items()} for res in results]},
        indent=1))
    (out / f"{tag}.md").write_text(summary(a, results, tag) + "\n")
    print(f"stage 0, {tag}: {a.seeds} seeds, n = {a.ns}, {time.time() - start:.0f}s "
          f"-> {out / tag}.json / .md")


if __name__ == "__main__":
    main()
