"""Handbook, part 1: can the agent tell at runtime which break it hit?

    python -m experiments.runtime --layout generated
    python -m experiments.runtime --layout generated --collect-fail 0.2

Runs every chain exactly as Experiment 2 does (same worlds seed * 100_000 + run, same models,
same seeds), but lets the agent go on where only the ground truth would stop it
(experiments.run, until="runtime": a T' that fires before the subgoal holds does not end the
chain). Every run gets two labels:

    label()          the true label (simulator's view); the same as Experiment 2's, which is
                     checked run for run against results/predict/<world>.json
    label_runtime()  the symptom the agent sees, from the observable fields only
                     (diagnostics/label.py: RUNTIME_FIELDS, CANDIDATES)

The table of true label x symptom answers the professor's question: a symptom that keeps one
label identifies it at runtime; one that keeps several leaves an ambiguity the agent cannot
resolve from what it sees.

Output, in --out (default results/runtime/):
    <world>.json   counts per seed, model and chain   (not in git; rebuilt exactly)
    <world>.md     tables
"""
import argparse
import json
import time
import warnings
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from env.cli import add_world_args, apply_world_args, world_tag
from env.world import Env
from experiments.predict import tree_args
from experiments.run import run_chain, SEEDS
from diagnostics.label import label, label_runtime, CANDIDATES
from learning.models import TrueModel, TreeModel
from skills.library import CHAINS, SKILLS, MAIN_CHAINS, CollectNearest

USES_PICKAXE = frozenset(name for name, sk in SKILLS.items() if getattr(sk, "tool", None))
SYMPTOMS = tuple(CANDIDATES)
TRUE = ("ok", "L1", "L2", "L2_detected", "L3_early", "L3_late", "L4", "L4_detected", "other")


def goal(chain) -> dict:
    """{item: count} the chain is for: what its last skill makes or collects."""
    sk = SKILLS[chain[-1]]
    return {sk.item: sk.count if isinstance(sk, CollectNearest) else 1}


def true_key(lab, info) -> str:
    return lab + ("_detected" if info.get("detected") else "")


def one_seed(job) -> dict:
    a_args, seed, models = job
    world = apply_world_args(a_args)
    warnings.simplefilter("ignore")
    out = {}
    for name in models:
        model = TrueModel() if name == "true" else \
            TreeModel(seed=seed, n=int(name.removeprefix("n=")), **tree_args(a_args), **world)
        for chain_name, chain in CHAINS.items():
            labels, conf, same = Counter(), Counter(), Counter()
            for run in range(a_args.runs):
                env = Env(seed=seed * 100_000 + run, **world)
                records = run_chain(env, chain, env.reset(), model, until="runtime")
                lab, info = label(records)
                sym, sinfo = label_runtime(records, goal(chain), USES_PICKAXE)
                labels["ok" if lab == "ok" else f"{true_key(lab, info)}@{info.get('pos')}"] += 1
                key = f"{true_key(lab, info)}|{sym}"
                conf[key] += 1
                same[key] += info.get("pos") == sinfo.get("pos")
            out.setdefault(name, {})[chain_name] = {"runs": a_args.runs, "labels": dict(labels),
                                                    "confusion": dict(conf),
                                                    "same_skill": dict(same)}
    return out


def check(results, models, predict_path, runs) -> str:
    """Compare the true labels with Experiment 2's stored ones, chain by chain."""
    if not predict_path.exists():
        return f"Not checked: {predict_path} does not exist."
    data = json.loads(predict_path.read_text())
    if data["args"]["runs"] != runs or len(data["real"]) != len(results):
        return (f"Not checked: {predict_path} has {data['args']['runs']} runs and "
                f"{len(data['real'])} seeds, this has {runs} and {len(results)}.")
    bad = [(s, m, ch) for s, (r, p) in enumerate(zip(results, data["real"]))
           for m in models if m in p for ch in CHAINS
           if r[m][ch]["labels"] != p[m][ch]["labels"]]
    if bad:
        return f"MISMATCH with {predict_path} in {len(bad)} (seed, model, chain): {bad[:5]}"
    return (f"We checked that every seed, model and chain has the same true labels as in "
            f"{predict_path}, so these really are the same runs.")


def pooled(results, m) -> tuple:
    """Confusion counts of model m over seeds and main chains: ({(true, sym): n}, same-skill)."""
    conf, same = Counter(), Counter()
    for r in results:
        for ch in MAIN_CHAINS:
            for k, n in r[m][ch]["confusion"].items():
                conf[tuple(k.split("|"))] += n
            for k, n in r[m][ch]["same_skill"].items():
                same[tuple(k.split("|"))] += n
    return conf, same


def summary(results, models, tag, a_args, checked) -> str:
    n_runs = len(results) * len(MAIN_CHAINS) * a_args.runs
    lines = [f"# Handbook, part 1: can the agent tell its break at runtime? ({tag})", "",
             f"These are Experiment 2's runs, {len(results)} seeds x {a_args.runs} runs x "
             f"{len(MAIN_CHAINS)} main chains = {n_runs} runs per model. The one difference is "
             f"that the agent keeps going in places where only the ground truth would have "
             f"stopped it. {checked}", "",
             "For every skill, the agent sees its start and end features f(s) (inventory, "
             "durability, region, nearby stations), whether its own I' let it start, whether its "
             "own T' fired, and whether some action had no effect. It also knows its goal and "
             "which skills mine with a pickaxe. It never sees the true I, T, D or the labels.", "",
             "From this it reports one symptom per run, the first one along the chain "
             "(diagnostics/label.py, label_runtime):", "",
             "| symptom | what the agent sees | labels it can come from (by the rules) |",
             "|---|---|---|"]
    what = {"ok": "every T' fired, goal in the inventory",
            "refused_first": "I' refused the first skill",
            "refused_pickaxe_broken": "I' refused a mining skill, durability 0",
            "refused": "I' refused any other start",
            "stalled_pickaxe_broken": "T' never fired in a mining skill, durability 0 at the end",
            "stalled": "T' never fired (out of steps)",
            "goal_missing": "every T' fired, goal not in the inventory"}
    for s in SYMPTOMS:
        lines.append(f"| {s} | {what[s]} | {', '.join(CANDIDATES[s])} |")
    lines += ["", "The true labels: L1 means I' refused a start that would have worked. L2 means "
              "the start was fine but the run failed; L2_detected means I' refused a start "
              "inside I that would have failed. L3_early and L3_late mean T' fired too early or "
              "too late. L4 means the previous skill ended well, but its end state is outside "
              "the next skill's I; L4_detected means I' refused, plain L4 means I' let it "
              "start.", ""]

    for m in models:
        conf, same = pooled(results, m)
        total = sum(conf.values())
        cols = [t for t in TRUE if any(conf[(t, s)] for s in SYMPTOMS)]
        lines += [f"## {m}", "",
                  "Each row is a symptom, with its share of all runs. The cells give how that "
                  "symptom's runs split over the true labels, in %. \"one label\" is the largest "
                  "cell; 100 means the symptom alone tells the label. \"same skill\" is the % of "
                  "the symptom's failed runs in which the label is charged to the skill where the "
                  "symptom showed up.", "",
                  "| symptom | % of runs | " + " | ".join(cols) + " | one label | same skill |",
                  "|---|---|" + "---|" * (len(cols) + 2)]
        for s in SYMPTOMS:
            row = sum(conf[(t, s)] for t in TRUE)
            if not row:
                continue
            failed = sum(conf[(t, s)] for t in TRUE if t != "ok")
            sk = sum(same[(t, s)] for t in TRUE if t != "ok")
            lines.append(f"| {s} | {100 * row / total:.2f} | " + " | ".join(
                f"{100 * conf[(t, s)] / row:.1f}" if conf[(t, s)] else "·" for t in cols) +
                f" | {100 * max(conf[(t, s)] for t in TRUE) / row:.1f} | " +
                (f"{100 * sk / failed:.1f}" if failed else "-") + " |")
        lines += ["", "The same runs the other way round: for each true label, the % of its "
                  "runs that showed each symptom.", "",
                  "| true label | % of runs | " + " | ".join(SYMPTOMS) + " |",
                  "|---|---|" + "---|" * len(SYMPTOMS)]
        for t in cols:
            row = sum(conf[(t, s)] for s in SYMPTOMS)
            lines.append(f"| {t} | {100 * row / total:.2f} | " + " | ".join(
                f"{100 * conf[(t, s)] / row:.1f}" if conf[(t, s)] else "·" for s in SYMPTOMS)
                + " |")
        lines.append("")
    return "\n".join(lines)


def main():
    p = argparse.ArgumentParser()
    add_world_args(p)
    p.add_argument("--seeds", type=int, default=SEEDS)
    p.add_argument("--runs", type=int, default=200, help="as Experiment 2, so it can be checked")
    p.add_argument("--ns", type=int, nargs="+", default=[5, 20, 200])
    p.add_argument("--predict", default="results/predict")
    p.add_argument("--workers", type=int, default=1)
    p.add_argument("--out", default="results/runtime")
    p.add_argument("--resummarize", action="store_true", help="rewrite the md from the json")
    a = p.parse_args()
    tag = world_tag(a)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    if a.resummarize:
        data = json.loads((out / f"{tag}.json").read_text())
        a.runs = data["args"]["runs"]
        checked = check(data["results"], data["models"], Path(a.predict) / f"{tag}.json",
                        a.runs)                     # the check runs again, on the stored runs
        (out / f"{tag}.md").write_text(summary(data["results"], data["models"], tag, a,
                                               checked) + "\n")
        print(f"runtime, {tag}: summary rewritten from {out / tag}.json")
        return
    models = ["true"] + [f"n={n}" for n in a.ns]
    t0 = time.time()
    jobs = [(a, seed, models) for seed in range(a.seeds)]
    if a.workers > 1:
        with ProcessPoolExecutor(a.workers) as ex:
            results = list(ex.map(one_seed, jobs))
    else:
        results = [one_seed(j) for j in jobs]
    checked = check(results, models, Path(a.predict) / f"{tag}.json", a.runs)
    (out / f"{tag}.json").write_text(json.dumps({"args": vars(a), "models": models,
                                                 "checked": checked, "results": results}))
    (out / f"{tag}.md").write_text(summary(results, models, tag, a, checked) + "\n")
    print(f"runtime, {tag}: {a.seeds} seeds x {a.runs} runs, {time.time() - t0:.0f}s; "
          f"{checked} -> {out / tag}.json / .md")


if __name__ == "__main__":
    main()
