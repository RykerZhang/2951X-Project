"""Experiment 1 of the proposal: the skill composition matrix.

    python -m experiments.matrix --layout generated
    python -m experiments.matrix --layout generated --collect-fail 0.2 --durability 8
    python -m experiments.matrix --layout generated --seeds 2 --ns 5 --starts 20   # quick

Each cell is the probability that skill B succeeds right after skill A, outside full chains.
Two versions are built, with the same models:

  full matrix (the proposal's): every ordered pair A -> B (A != B) of the skills used in the
      chains (skills in no chain, e.g. walk_to_forest and walk_to_furnace, have no learned
      model and are left out). A starts from "random states inside its initiation set":
      states drawn the "play" way (learning/data.py) toward ANY place where A is used in a
      chain, kept only if inside A's TRUE initiation set I_A. The same starts serve every B.
  chain version: only the pairs that are next to each other in a chain, and A starts from
      play states toward a place where A is followed by B, i.e. from states like the ones a
      chain meets. Experiment 2 compares the predictions of both versions with real chains:
      the proposal names "the start states differ inside a chain" as one reason a prediction
      can miss, and the two versions separate it from longer dependencies.

A is always started, even if a learned I'_A would refuse: whether A may start is A's own
business (Stage 0), the matrix is about what happens AFTER A. A run of A that does not end well
is counted once, under "A ok"; B is tried only after A ended well. If B's subgoal already holds
when A ends (e.g. walk_to_mine -> make_wood_pickaxe: the pickaxe is in the bag), B has nothing
to do; a chain never calls a skill in that state, so such runs are counted apart ("B done")
and left out of the cell. Runs use the execution loop
and the labels of the full chains (experiments.run, diagnostics.label.label).

Each start state is run once per model on an identical copy of the world (same randomness):
    "true"    the true I and T
    "n=<n>"   TreeModel trained exactly as experiments.run trains it for that seed

The main cell is P(B ok | A ok, B not done) = the reliability of the handoff A -> B plus B's
own run, written P(B ok | A ok) below.
Multiplying P(first skill ok) by these cells along a chain gives the prediction of Experiment 2.

Output, in --out (default results/matrix/):
    <world>.json   every count for every seed, model, version and pair
    <world>.md     tables, mean +- standard deviation over the seeds
"""
import argparse
import copy
import json
import random
import statistics
import time
import warnings
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from env.cli import add_world_args, apply_world_args, world_tag
from env.world import Env, features
from experiments.run import extend_chain, SEEDS
from experiments.stage0 import IN_CHAINS
from diagnostics.label import label
from learning.data import play_state, uses, TRIES
from learning.models import TrueModel, TreeModel
from skills.library import SKILLS, CHAINS

# Chain version: adjacent pairs, in the order they first appear in the chains
PAIRS = []
for _chain in CHAINS.values():
    for _a, _b in zip(_chain, _chain[1:]):
        if (_a, _b) not in PAIRS:
            PAIRS.append((_a, _b))

# Full matrix: every ordered pair of the skills used in the chains
FULL_SKILLS = IN_CHAINS
FULL_PAIRS = [(a, b) for a in FULL_SKILLS for b in FULL_SKILLS if a != b]

# Worlds of this experiment: seed * 100_000 + offset + k, so they never meet the training /
# held-out worlds (>= 10**9), the full chains of experiments.run (seed * 100_000 + run), nor
# each other (k < TRIES * --starts <= 10_000 with the default --starts).
WORLD_OFFSET = {"chain": 50_000, "full": 60_000}


class StartA:
    """Wraps a model so that skill `a` is always started; everything else is the model's."""

    def __init__(self, model, a):
        self.model, self.a = model, a

    def can_start(self, skill, s):
        return skill.name == self.a or self.model.can_start(skill, s)

    def is_done(self, skill, s):
        return self.model.is_done(skill, s)


def _starts(a, places, rng, offset, seed, k, world) -> list:
    out = []
    for tries in range(TRIES * k):
        if len(out) >= k:
            break
        chain, i = rng.choice(places)
        env = Env(seed=seed * 100_000 + offset + tries, **world)
        s = play_state(env, chain, i, rng)
        if SKILLS[a].initiation(features(s)):
            out.append((env, s))
    return out


def start_states(a, b, seed, k, world) -> list:
    """Chain version: up to k (env, state) pairs inside the true I of skill a, played toward a
    place where a is followed by b. Same seed -> same list."""
    places = [(chain, i) for chain, i in uses(a) if chain[i + 1:i + 2] == [b]]
    return _starts(a, places, random.Random(f"matrix/{seed}/{a}->{b}"), WORLD_OFFSET["chain"],
                   seed, k, world)


def full_start_states(a, seed, k, world) -> list:
    """Full matrix: up to k (env, state) pairs inside the true I of skill a, played toward any
    place where a is used. Same seed -> same list."""
    return _starts(a, uses(a), random.Random(f"matrix-full/{seed}/{a}"), WORLD_OFFSET["full"],
                   seed, k, world)


def failure(records) -> str:
    lab, info = label(records)
    if info.get("detected"):
        lab += "_detected"
    return lab + "@" + "AB"[info.get("pos", 0)]


def pair_runs(env, s, a, bs, model):
    """Run a from s (always started), then, if it ended well, each b in bs on its own copy of
    the world. Returns (a_ok, {b: label, "ok" or "done"}), "done" = B's subgoal already held
    when A ended (B is not run); or (False, label of A's failure)."""
    records, s_end, s_true = extend_chain(env, [a], s, StartA(model, a), [], None)
    if records[0]["outcome"] != "ok":
        return False, failure(records)
    out = {}
    for b in bs:
        if SKILLS[b].subgoal(s_end):
            out[b] = "done"
            continue
        recs, _, _ = extend_chain(copy.deepcopy(env), [b], copy.deepcopy(s_end), model,
                                  [dict(records[0])], s_true)
        out[b] = "ok" if recs[-1]["outcome"] == "ok" and len(recs) == 2 else failure(recs)
    return True, out


def empty():
    return {"starts": 0, "a_ok": 0, "b_done": 0, "b_ok": 0, "link_labels": Counter(),
            "a_labels": Counter()}


def add(cell, a_ok, result):
    cell["starts"] += 1
    if not a_ok:
        cell["a_labels"][result] += 1
        return
    cell["a_ok"] += 1
    if result == "done":
        cell["b_done"] += 1
    elif result == "ok":
        cell["b_ok"] += 1
    else:
        cell["link_labels"][result] += 1


def one_seed(job) -> dict:
    """All pairs and models of one seed, both versions. Runs in a worker process."""
    a_args, seed = job
    world = apply_world_args(a_args)
    warnings.simplefilter("ignore")
    models = {"true": TrueModel()}
    for n in a_args.ns:
        models[f"n={n}"] = TreeModel(seed=seed, n=n, **world)
    out = {"chain": {m: {} for m in models}, "full": {m: {} for m in models}}

    for a, b in PAIRS:
        starts = start_states(a, b, seed, a_args.starts, world)
        for name, model in models.items():
            cell = out["chain"][name][f"{a}->{b}"] = empty()
            for env, s in starts:
                a_ok, res = pair_runs(copy.deepcopy(env), copy.deepcopy(s), a, [b], model)
                add(cell, a_ok, res[b] if a_ok else res)

    for a in FULL_SKILLS:
        starts = full_start_states(a, seed, a_args.starts, world)
        bs = [b for b in FULL_SKILLS if b != a]
        for name, model in models.items():
            cells = {b: empty() for b in bs}
            for env, s in starts:
                a_ok, res = pair_runs(copy.deepcopy(env), copy.deepcopy(s), a, bs, model)
                for b in bs:
                    add(cells[b], a_ok, res[b] if a_ok else res)
            for b in bs:
                out["full"][name][f"{a}->{b}"] = cells[b]

    for version in out.values():                    # Counters -> plain dicts for json
        for cells in version.values():
            for cell in cells.values():
                cell["link_labels"] = dict(cell["link_labels"])
                cell["a_labels"] = dict(cell["a_labels"])
    return out


def mean_sd(values) -> str:
    values = [v for v in values if v == v]
    if not values:
        return "-"
    sd = statistics.stdev(values) if len(values) > 1 else 0.0
    return f"{statistics.mean(values):.2f} ± {sd:.2f}"


def ratio(x, y):
    return x / y if y else float("nan")


def tried(cell) -> int:
    """Runs in which B was tried: A ended well and B still had something to do."""
    return cell["a_ok"] - cell["b_done"]


def p_b(results, version, m, key):
    return mean_sd([ratio(r[version][m][key]["b_ok"], tried(r[version][m][key]))
                    for r in results])


def labels_cell(results, version, m, key) -> str:
    ok_a = sum(tried(r[version][m][key]) for r in results)
    labs = Counter()
    for r in results:
        labs.update(r[version][m][key]["link_labels"])
    return ", ".join(f"{k} {v / ok_a:.1%}" for k, v in labs.most_common()) \
        if ok_a and labs else "-"


def summary(a_args, results, tag) -> str:
    models = list(results[0]["chain"])
    head = "| A -> B | " + " | ".join(models) + " |"
    rule = "|---|" + "---|" * len(models)
    lines = [f"# Experiment 1, composition matrix: {tag}", "",
             f"{len(results)} seeds; up to {a_args.starts} start states inside the true I of A "
             f"per seed (per A in the full matrix, per pair in the chain version), the same "
             f"states for every model. Cells: mean ± standard deviation over the seeds. "
             f"P(B ok | A ok) leaves out the runs in which B's subgoal already held when A "
             f"ended (B had nothing to do; '-' = always so). Labels "
             f"@B are charged to B (e.g. L4: A's end state is outside B's true I), @A to A "
             f"although it reported success (L3_late: A stopped too late).", ""]

    lines += ["## Full matrix: P(B ok | A ok)", "",
              "Rows A, columns B. A starts from play states toward any place where it is used.",
              ""]
    for m in models:
        lines += [f"### {m}", "", "| A \\ B | " + " | ".join(FULL_SKILLS) + " |",
                  "|---|" + "---|" * len(FULL_SKILLS)]
        for a in FULL_SKILLS:
            lines.append(f"| {a} | " + " | ".join(
                "·" if a == b else p_b(results, "full", m, f"{a}->{b}")
                for b in FULL_SKILLS) + " |")
        lines.append("")

    lines += ["## Full matrix: P(A ok), A started inside its true I", "",
              "| A | " + " | ".join(models) + " |", rule]
    for a in FULL_SKILLS:
        key = f"{a}->{next(b for b in FULL_SKILLS if b != a)}"   # the same for every B
        lines.append(f"| {a} | " + " | ".join(
            mean_sd([ratio(r["full"][m][key]["a_ok"], r["full"][m][key]["starts"])
                     for r in results]) for m in models) + " |")

    lines += ["", "## Chain pairs: chain version vs full matrix, P(B ok | A ok)", "",
              "Same pair, two start distributions for A: like inside a chain / any use of A.",
              "", "| A -> B | " + " | ".join(f"{m} chain | {m} full" for m in models) + " |",
              "|---|" + "---|" * (2 * len(models))]
    for a, b in PAIRS:
        key = f"{a}->{b}"
        lines.append(f"| {key} | " + " | ".join(
            f"{p_b(results, 'chain', m, key)} | {p_b(results, 'full', m, key)}"
            for m in models) + " |")

    lines += ["", "## Chain version: P(A ok), A started inside its true I", "", head, rule]
    for a, b in PAIRS:
        key = f"{a}->{b}"
        lines.append(f"| {key} | " + " | ".join(
            mean_sd([ratio(r["chain"][m][key]["a_ok"], r["chain"][m][key]["starts"])
                     for r in results]) for m in models) + " |")

    for version, pairs, title in (("chain", PAIRS, "Chain version"),
                                  ("full", FULL_PAIRS, "Full matrix")):
        lines += ["", f"## {title}: why the pair failed although A ended well", "",
                  "Share of the runs in which B was tried, summed over the seeds"
                  + (" (pairs that never failed are left out)." if version == "full" else "."),
                  "", head, rule]
        for a, b in pairs:
            key = f"{a}->{b}"
            cells = [labels_cell(results, version, m, key) for m in models]
            if version == "full" and all(c == "-" for c in cells):
                continue
            lines.append(f"| {key} | " + " | ".join(cells) + " |")
    return "\n".join(lines)


def main():
    p = argparse.ArgumentParser()
    add_world_args(p)
    p.add_argument("--seeds", type=int, default=SEEDS)
    p.add_argument("--ns", type=int, nargs="*", default=[5, 20, 200],
                   help="training data of the learned models; none = true rules only")
    p.add_argument("--starts", type=int, default=200, help="start states per A (or pair) and seed")
    p.add_argument("--workers", type=int, default=8)
    p.add_argument("--out", default="results/matrix")
    a = p.parse_args()
    tag = world_tag(a)

    start = time.time()
    with ProcessPoolExecutor(max_workers=a.workers) as pool:
        results = list(pool.map(one_seed, [(a, seed) for seed in range(a.seeds)]))
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{tag}.json").write_text(json.dumps(
        {"args": vars(a), "pairs": PAIRS, "full_skills": FULL_SKILLS, "results": results},
        indent=1))
    (out / f"{tag}.md").write_text(summary(a, results, tag) + "\n")
    print(f"experiment 1, {tag}: {a.seeds} seeds, models true + n = {a.ns}, "
          f"{time.time() - start:.0f}s -> {out / tag}.json / .md")


if __name__ == "__main__":
    main()
