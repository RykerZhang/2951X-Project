"""Experiment 4 of the proposal: what affects the links?

    python -m experiments.knobs --base-fail 0.2                    # the full sweep
    python -m experiments.knobs --base-fail 0.2 --seeds 2 --starts 5 --runs 5   # quick

"We change one factor at a time: the amount of training data, whether the learned initiation
sets are optimistic or pessimistic, and the amount of randomness in the world. We measure how
each factor changes the matrix and the chain success rate." (proposal)

Every setting differs from the base in one factor. The base is world B of the main results:
generated layouts (every world has its own; positions are random), collect failures at
--base-fail (picked in the pilot), pickaxe durability 10, TreeModel defaults. The factors and
their levels were fixed before the sweep; the no_wear control was added after the first sweep
(see below). None was tuned to make a break type more or less common:

    training data    n = 5, 20, 50, 200 (the learned models of every setting; read off the base)
    optimism of I'   start iff the I' estimate >= p_start, p_start = 0.2 (optimistic), 0.5,
                     0.8 (pessimistic). The main trees are grown fully, so in a world without
                     randomness their leaves are pure and p_start would change nothing; this
                     factor grows the I' tree with min_samples_leaf = 5, so that leaves average
                     several states and the threshold matters. Its three settings all use it.
                     The T' tree is left as in the main results: this factor is about I' only.
    randomness       layout: fixed (one map, no position randomness) vs the base;
                     collect_fail = 0, 0.05, 0.1, 0.2, 0.3 (durability 10);
                     durability = 10, 9, 8, 7, 6 (collect_fail of the base). 8 is exactly what
                     one pickaxe needs in the most demanding chains (6 stone + 2 coal).
                     Control "no_wear": durability NO_WEAR (never runs out), collect failures of
                     the base kept. It isolates wear from collect failures (added 2026-12-06;
                     experiments/l2_model.py predicts no L2 and no worn-out L4 there).

For every setting: Experiment 1 (experiments.matrix.one_seed: the full and the chain-version
matrix, true and learned models) and the full chains as in Experiments 2-3
(experiments.predict.one_seed), with fewer seeds, start states and runs than the main results
(there are many settings): --seeds 10 as in the proposal, --starts 50, --runs 50.

Output, in --out (default results/knobs/):
    knobs.json   every count: setting -> {"matrix": [per seed], "chains": [per seed]}
    knobs.md     per factor and setting: chain success, % of runs per label, matrix summary
    knobs.png    chain success and mean matrix cell against each factor, per model
"""
import argparse
import json
import statistics
import time
import warnings
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from types import SimpleNamespace

from experiments.failures import counts, per_seed, mean, mean_sd
from experiments.matrix import one_seed as matrix_seed, PAIRS, chain_key
from experiments.predict import one_seed as chains_seed
from skills.library import CHAINS, MAIN_CHAINS

NS = [5, 20, 50, 200]
NO_WEAR = 1000            # pickaxe durability of the "no_wear" control: no chain gets near it
LABELS = ("L1", "L2", "L2_detected", "L3_early", "L3_late", "L4_detected", "L4_undetected", "L4_worn_out",
          "other")


def settings(base_fail) -> dict:
    """{name: {"factor", "level", world and learner knobs}}; the base once."""
    base = dict(layout="generated", collect_fail=base_fail, durability=10, p_start=0.5,
                min_leaf=1, min_leaf_I=None)
    out = {"base": dict(base, factor="base", level="-")}
    for p in (0.2, 0.5, 0.8):
        out[f"p_start={p}"] = dict(base, p_start=p, min_leaf_I=5, factor="optimism", level=p)
    out["layout=fixed"] = dict(base, layout="fixed", factor="layout", level="fixed")
    for f in (0.0, 0.05, 0.1, 0.2, 0.3):
        if f != base_fail:
            out[f"collect_fail={f}"] = dict(base, collect_fail=f, factor="collect_fail",
                                            level=f)
    out["no_wear"] = dict(base, durability=NO_WEAR, factor="durability", level=NO_WEAR)
    for d in (9, 8, 7, 6):
        out[f"durability={d}"] = dict(base, durability=d, factor="durability", level=d)
    return out


def one_job(job):
    """One setting and seed: the matrix and the full chains. Runs in a worker process."""
    name, s, seed, a = job
    warnings.simplefilter("ignore")
    ns = SimpleNamespace(map=a.map, layout=s["layout"], collect_fail=s["collect_fail"],
                         durability=s["durability"], p_start=s["p_start"],
                         min_leaf=s["min_leaf"], min_leaf_I=s.get("min_leaf_I"), ns=a.ns,
                         starts=a.starts, runs=a.runs)
    return {"matrix": matrix_seed((ns, seed)),
            "chains": chains_seed((ns, seed, ["true"] + [f"n={n}" for n in a.ns]))}


def cell(c) -> float:
    tried = c["a_ok"] - c["b_done"]
    return c["b_ok"] / tried if tried else float("nan")


def main_pairs() -> list:
    """(family, A, B) of the pairs next to each other in the main chains (not in a chain that
    fails the validation condition only)."""
    used = {(name.split("/")[0], a, b) for name in MAIN_CHAINS
            for a, b in zip(CHAINS[name], CHAINS[name][1:])}
    return [p for p in PAIRS if p in used]


def matrix_means(res, m) -> tuple:
    """Per seed: mean P(B ok | A ok) over the pairs of the main chains, chain version and full
    matrix (same pairs)."""
    pairs = main_pairs()
    chain = [mean([cell(r["matrix"]["chain"][m][chain_key(*p)]) for p in pairs]) for r in res]
    full = [mean([cell(r["matrix"]["full"][m][f"{p[1]}->{p[2]}"]) for p in pairs]) for r in res]
    return chain, full


def weakest(res, m, k=3) -> str:
    """The k chain pairs with the lowest full-matrix cell (mean over the seeds)."""
    pairs = sorted({(a, b) for _, a, b in main_pairs()})
    vals = [(mean([cell(r["matrix"]["full"][m][f"{a}->{b}"]) for r in res]), a, b)
            for a, b in pairs]
    vals = sorted(v for v in vals if v[0] == v[0])       # no NaN (cells never tried)
    return ", ".join(f"{a}->{b} {v:.2f}" for v, a, b in vals[:k])


def chain_stats(res, m) -> dict:
    """Per seed, mean over the main chains: success and % of runs per label."""
    cs = {ch: [counts(r["chains"][m][ch]) for r in res] for ch in MAIN_CHAINS}
    out = {"ok": per_seed(cs, MAIN_CHAINS, lambda x: 1 - x["fail"] / x["runs"])}
    for k in LABELS:
        out[k] = per_seed(cs, MAIN_CHAINS, lambda x, k=k: x[k] / x["runs"])
    return out


INTRO = {
    "optimism": "How readily I' starts a skill. The agent starts when the I' estimate is at "
                "least p_start: 0.2 is optimistic, 0.8 pessimistic. The main trees are grown "
                "fully, so their leaves are pure and the threshold would change nothing. For "
                "this factor the I' tree is grown with min_samples_leaf = 5, so leaves average "
                "several states and the threshold matters. All three settings use that tree; "
                "T' stays as in the main results.",
    "layout": "One fixed map for every world (no randomness in positions) against the base, "
              "where every world has its own layout.",
    "collect_fail": "The probability that a collect action fails, with durability 10.",
    "durability": "The pickaxe durability, with the base's collect failures. 8 is exactly what "
                  "one pickaxe needs in the most demanding chains (6 stone + 2 coal). The "
                  "no_wear control gives the pickaxe a durability it never runs out of, which "
                  "separates wear from collect failures.",
}


def summary(results, sets, a) -> str:
    models = ["true"] + [f"n={n}" for n in a.ns]
    lines = ["# Experiment 4: what affects the links?", "",
             f"Each setting changes one factor of the base and leaves the rest alone. The base "
             f"is world B: generated layouts, collect_fail {a.base_fail}, durability 10, and the "
             f"default trees. Per setting and seed there are {a.starts} start states per matrix "
             f"cell and {a.runs} runs of every chain per model, over {a.seeds} seeds on the "
             f"{a.map} map.", "",
             f"Chain numbers are averaged over the {len(MAIN_CHAINS)} main chains first, then "
             f"given as mean ± sd over the seeds, in %. The two matrix columns give the mean "
             f"P(B ok | A ok) over the pairs that sit next to each other in the main chains, "
             f"once for the chain version and once for the full matrix.", "",
             "The labels: L1 means I' refused a start that would have worked. L2 means the "
             "start was fine but the run itself failed. L2_detected means I' refused a start that "
             "would have failed; the skill never ran, so it is counted apart from L2. L3_early "
             "and L3_late mean T' stopped too "
             "early or too late. L4 means the previous skill ended well, but its end state is "
             "outside the next skill's true I. It is split into detected (I' refused to start) "
             "and undetected (I' let it start, which is the proposal's optimistic L1). L4_worn_out "
             "counts the L4 runs in which only a worn-out pickaxe kept the next skill from "
             "starting; these runs are also part of the other two L4 columns.", ""]
    order = ["base", "optimism", "layout", "collect_fail", "durability"]
    for factor in order:
        names = [n for n, s in sets.items() if s["factor"] == factor]
        if factor in ("collect_fail", "durability", "layout"):
            names = ["base"] + names
        if factor == "base":
            lines += ["## Training data", "",
                      "Every setting runs the true rules and the learned models n = "
                      + ", ".join(map(str, a.ns)) + ", so this factor is read off the base "
                      "setting.", ""]
        else:
            lines += [f"## Factor: {factor}", "", INTRO[factor], ""]
        lines += ["| setting | model | chains ok | " + " | ".join(LABELS) +
                  " | matrix (chain) | matrix (full) | weakest full cells |",
                  "|---|---|---|" + "---|" * (len(LABELS) + 3)]
        for n in names:
            res = results[n]
            for m in models:
                st = chain_stats(res, m)
                mc, mf = matrix_means(res, m)
                lines.append(f"| {n} | {m} | {mean_sd(st['ok'])} | " +
                             " | ".join(mean_sd(st[k]) for k in LABELS) +
                             f" | {mean_sd(mc, pct=False, digits=3)} | "
                             f"{mean_sd(mf, pct=False, digits=3)} | "
                             f"{weakest(res, m)} |")
        lines.append("")
    return "\n".join(lines)


def plot(results, sets, path, ns):
    """Columns = factors; top row chain success, bottom row mean matrix cell (full); one line
    per model."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    models = ["true"] + [f"n={n}" for n in ns]
    colors = ["#222222", "#257de0", "#00b894", "#f2a600", "#ee7fac"]
    factors = ["optimism", "collect_fail", "durability"]
    fig, axes = plt.subplots(2, len(factors), figsize=(4.2 * len(factors), 6.2), squeeze=False)
    for c, factor in enumerate(factors):
        names = [n for n, s in sets.items() if s["factor"] == factor]
        if factor != "optimism":
            names = ["base"] + names
        xs = [sets[n]["level"] if sets[n]["factor"] == factor else
              {"collect_fail": sets["base"]["collect_fail"], "durability": 10}[factor]
              for n in names]
        if factor == "durability":                    # no wear: drawn just left of 10
            xs = [11 if x == NO_WEAR else x for x in xs]
        order = sorted(range(len(xs)), key=lambda i: xs[i])
        xs, names = [xs[i] for i in order], [names[i] for i in order]
        for m, color in zip(models, colors):
            ok = [100 * mean(chain_stats(results[n], m)["ok"]) for n in names]
            full = [mean(matrix_means(results[n], m)[1]) for n in names]
            axes[0][c].plot(xs, ok, "-o", markersize=3, color=color, label=m)
            axes[1][c].plot(xs, full, "-o", markersize=3, color=color, label=m)
        for r in range(2):
            ax = axes[r][c]
            ax.set_xlabel(factor if factor != "optimism" else
                          "p_start of I' (higher = more pessimistic; min_leaf_I 5)", fontsize=8)
            ax.grid(alpha=0.3)
            for side in ("top", "right"):
                ax.spines[side].set_visible(False)
            if factor == "durability":
                ax.invert_xaxis()                     # more random to the right
                ax.set_xticks(xs, ["no wear" if x == 11 else str(x) for x in xs])
        axes[0][c].set_title({"optimism": "optimism of I'", "collect_fail": "collect failures",
                              "durability": "pickaxe durability (lower = more random)"}[factor],
                             fontsize=9)
    axes[0][0].set_ylabel("main chains ok (%)", fontsize=9)
    axes[1][0].set_ylabel("mean full-matrix cell", fontsize=9)
    handles, labels = axes[0][0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper right", fontsize=8, frameon=False, ncol=len(models))
    b = sets["base"]
    fig.suptitle(f"Experiment 4: one factor at a time (mean over the main chains and the seeds)\n"
                 f"base = world B: generated layouts, collect_fail {b['collect_fail']}, durability "
                 f"{b['durability']}, p_start {b['p_start']}; each column changes one of them",
                 fontsize=10, x=0.02, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.91))
    fig.savefig(path, dpi=130)
    plt.close(fig)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--base-fail", type=float, required=True,
                   help="collect_fail of world B (the base of every factor), from the pilot")
    p.add_argument("--map", default="20x20")
    p.add_argument("--seeds", type=int, default=10, help="as in the proposal")
    p.add_argument("--starts", type=int, default=50, help="start states per matrix cell and seed")
    p.add_argument("--runs", type=int, default=50, help="runs of every chain per seed and model")
    p.add_argument("--ns", type=int, nargs="+", default=NS, help="training data (the factor)")
    p.add_argument("--workers", type=int, default=8)
    p.add_argument("--out", default="results/knobs")
    p.add_argument("--only", nargs="+", help="run only these settings (names as in knobs.md) "
                   "and keep the stored results of the others")
    p.add_argument("--resummarize", action="store_true",
                   help="no new runs: rewrite knobs.md / knobs.png from knobs.json in --out")
    a = p.parse_args()

    out = Path(a.out)
    if a.resummarize:
        data = json.loads((out / "knobs.json").read_text())
        run = SimpleNamespace(**data["args"])
        sets, results = data["settings"], data["results"]
        (out / "knobs.md").write_text(summary(results, sets, run) + "\n")
        plot(results, sets, out / "knobs.png", run.ns)
        print(f"experiment 4: summary rewritten from {out / 'knobs.json'}")
        return
    sets = settings(a.base_fail)
    todo = a.only or list(sets)
    if any(n not in sets for n in todo):
        raise SystemExit(f"--only: unknown setting; use some of {list(sets)}")
    results = {}
    if a.only:                                     # rerun some settings, keep the others
        old = json.loads((out / "knobs.json").read_text())
        for k in ("seeds", "starts", "runs", "ns", "map", "base_fail"):
            if old["args"][k] != getattr(a, k):
                raise SystemExit(f"--only: knobs.json was run with {k}={old['args'][k]}")
        results = {n: r for n, r in old["results"].items() if n not in todo}
    start = time.time()
    jobs = [(n, sets[n], seed, a) for n in todo for seed in range(a.seeds)]
    with ProcessPoolExecutor(max_workers=a.workers) as pool:
        flat = list(pool.map(one_job, jobs))
    for (n, _, _, _), r in zip(jobs, flat):
        results.setdefault(n, []).append(r)
    results = {n: results[n] for n in sets}
    out.mkdir(parents=True, exist_ok=True)
    (out / "knobs.json").write_text(json.dumps(
        {"args": vars(a), "settings": sets, "results": results}, indent=1, default=str))
    (out / "knobs.md").write_text(summary(results, sets, a) + "\n")
    plot(results, sets, out / "knobs.png", a.ns)
    print(f"experiment 4: {len(todo)} settings x {a.seeds} seeds, {time.time() - start:.0f}s "
          f"-> {out}/knobs.json / .md / .png")


if __name__ == "__main__":
    main()
