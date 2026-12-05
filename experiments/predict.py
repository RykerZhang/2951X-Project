"""Experiment 2 of the proposal: can the composition matrix predict full chains?

    python -m experiments.matrix  --layout generated        # first: the matrix (Experiment 1)
    python -m experiments.predict --layout generated
    python -m experiments.predict --layout generated --collect-fail 0.2 --durability 8

For every seed, model and chain, full chains are run from the start of the game, exactly as
experiments.run runs them (worlds seed * 100_000 + run, the model trained for that seed), and
compared step by step with the product of the matrix cells:

    real[k]   fraction of the runs whose first k + 1 skills all ended well
    pred[k]   real[0] * cell(chain[0] -> chain[1]) * ... * cell(chain[k-1] -> chain[k])

with cell = P(B ok | A ok) of the same seed and model in results/matrix/<world>.json, once for
each version of the matrix ("full": A from any use; "chain": A from places like in the chain).
The first skill starts from the start of the game, a state no matrix cell is about, so the
prediction starts from its real success rate; from there on only the matrix is used.

Reading it (proposal): pred close to real -> chain failures are explained by pairwise links.
real clearly below pred -> longer dependencies, or the start states of skills inside a chain
differ from the matrix's; the two versions of the matrix separate the second reason. The
chain version's start states come from playing the chain itself, so dependencies on earlier
skills are partly built into them.

The label of every chain run (diagnostics.label.label) is stored too, for Experiment 3.

Output, in --out (default results/predict/):
    <world>.json   every count for every seed, model and chain   (not in git; rebuilt exactly)
    <world>.md     tables, mean +- standard deviation over the seeds
    <world>.png    predicted vs real whole-chain success, one dot per chain
"""
import argparse
import json
import statistics
import time
import warnings
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from env.cli import add_world_args, apply_world_args, world_tag
from env.world import Env
from experiments.run import run_chain
from diagnostics.label import label
from learning.models import TrueModel, TreeModel
from skills.library import CHAINS

VERSIONS = ("chain", "full")


def cell(matrix_seed, version, model, a, b) -> float:
    c = matrix_seed[version][model][f"{a}->{b}"]
    tried = c["a_ok"] - c.get("b_done", 0)
    return c["b_ok"] / tried if tried else float("nan")


def predict(real0, chain, matrix_seed, version, model) -> list:
    out = [real0]
    for a, b in zip(chain, chain[1:]):
        out.append(out[-1] * cell(matrix_seed, version, model, a, b))
    return out


def one_seed(job) -> dict:
    """Run every chain for every model of one seed; returns counts and labels."""
    a_args, seed, models = job
    world = apply_world_args(a_args)
    warnings.simplefilter("ignore")
    out = {}
    for name in models:
        model = TrueModel() if name == "true" else \
            TreeModel(seed=seed, n=int(name.removeprefix("n=")), **world)
        for chain_name, chain in CHAINS.items():
            reached, labels = [0] * len(chain), Counter()
            for run in range(a_args.runs):
                env = Env(seed=seed * 100_000 + run, **world)
                records = run_chain(env, chain, env.reset(), model)
                for k, r in enumerate(records):
                    if r["outcome"] != "ok":
                        break
                    reached[k] += 1
                lab, info = label(records)
                if lab != "ok":
                    lab += ("_detected" if info.get("detected") else "") + f"@{info.get('pos')}"
                labels[lab] += 1
            out.setdefault(name, {})[chain_name] = {"runs": a_args.runs, "ok_through": reached,
                                                    "labels": dict(labels)}
    return out


def mean_sd(values) -> str:
    values = [v for v in values if v == v]
    if not values:
        return "-"
    sd = statistics.stdev(values) if len(values) > 1 else 0.0
    return f"{statistics.mean(values):.2f} ± {sd:.2f}"


def curves(real, matrix, models) -> dict:
    """{model: {chain: {"real" | version: [per-seed list of per-step values]}}}"""
    out = {}
    for m in models:
        for chain_name, chain in CHAINS.items():
            c = out.setdefault(m, {}).setdefault(chain_name, {"real": []})
            for r, mx in zip(real, matrix):
                rc = r[m][chain_name]
                values = [x / rc["runs"] for x in rc["ok_through"]]
                c["real"].append(values)
                for v in VERSIONS:
                    c.setdefault(v, []).append(predict(values[0], chain, mx, v, m))
    return out


def goal_of(chain_name: str) -> str:
    """The group of a chain: "<planner model>/<goal>" for planned chains, "v1" for the five
    hand-written ones."""
    return chain_name.split("#")[0] if "#" in chain_name else "v1"


def whole(cv, m, chain_name, key) -> list:
    """Per-seed whole-chain value (last step) of `key` ("real" or a matrix version)."""
    return [s[-1] for s in cv[m][chain_name][key]]


def mean(values):
    values = [v for v in values if v == v]
    return statistics.mean(values) if values else float("nan")


def summary(a_args, cv, models, tag) -> str:
    n_seeds = len(next(iter(next(iter(cv.values())).values()))["real"])
    goals = {}
    for name in CHAINS:
        goals.setdefault(goal_of(name), []).append(name)
    goals = dict(sorted(goals.items(), key=lambda kv: kv[0] == "v1"))
    lines = [f"# Experiment 2, matrix vs full chains: {tag}", "",
             f"{n_seeds} seeds, {a_args.runs} runs of every chain per seed and model, "
             f"{len(CHAINS)} chains. real = fraction of runs whose skills up to this one all "
             f"ended well; chain / full = real success of the first skill times the cells of "
             f"that matrix version. Cells: mean ± standard deviation over the seeds.", "",
             "## How well does the matrix predict whole chains?", "",
             "Error = predicted - real success of the whole chain, per chain (mean over the "
             "seeds), then summarised over all chains.", "",
             "| model | version | mean abs. error | mean error | chains within ±0.10 |",
             "|---|---|---|---|---|"]
    for m in models:
        for v in VERSIONS:
            err = [mean(whole(cv, m, ch, v)) - mean(whole(cv, m, ch, "real")) for ch in CHAINS]
            err = [e for e in err if e == e]
            lines.append(f"| {m} | {v} | {mean([abs(e) for e in err]):.3f} | {mean(err):+.3f} | "
                         f"{sum(abs(e) <= 0.10 for e in err)} / {len(err)} |")
    lines += ["", "## Whole chain by goal: real vs predicted (mean over the goal's chains)", "",
              "| goal (chains) | " + " | ".join(f"{m} real | {m} chain | {m} full"
                                                for m in models) + " |",
              "|---|" + "---|" * (3 * len(models))]
    for g, chains in goals.items():
        cells = []
        for m in models:
            for key in ("real",) + VERSIONS:
                per_seed = [mean([whole(cv, m, ch, key)[s] for ch in chains])
                            for s in range(n_seeds)]
                cells.append(mean_sd(per_seed))
        lines.append(f"| {g} ({len(chains)}) | " + " | ".join(cells) + " |")
    for m in models:
        lines += ["", f"## Whole chain, every chain: {m}", "",
                  "| chain | length | real | chain | full |", "|---|---|---|---|---|"]
        for name, chain in CHAINS.items():
            lines.append(f"| {name} | {len(chain)} | " + " | ".join(
                mean_sd(whole(cv, m, name, key)) for key in ("real",) + VERSIONS) + " |")
    for m in models:
        lines += ["", f"## Step by step, the v1 chains: {m}", ""]
        for chain_name, chain in CHAINS.items():
            if not chain_name.startswith("v1/"):
                continue
            c = cv[m][chain_name]
            lines += [f"### {chain_name}", "", "| step | skill | real | chain | full |",
                      "|---|---|---|---|---|"]
            for k, skill in enumerate(chain):
                lines.append(f"| {k + 1} | {skill} | " + " | ".join(
                    mean_sd([s[k] for s in c[key]]) for key in ("real",) + VERSIONS) + " |")
            lines.append("")
    return "\n".join(lines)


def plot(cv, models, tag, path):
    """Predicted vs real whole-chain success, one point per chain (mean over the seeds)."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    colors = {"generated": "#257de0", "v1": "#f47230"}     # dataviz categorical slots 1, 2
    fig, axes = plt.subplots(len(models), len(VERSIONS),
                             figsize=(3.4 * len(VERSIONS), 3.2 * len(models)), squeeze=False)
    for i, m in enumerate(models):
        for j, v in enumerate(VERSIONS):
            ax = axes[i][j]
            ax.plot([0, 1], [0, 1], color="#999999", lw=1, ls="--", zorder=0)
            for kind in ("generated", "v1"):
                names = [n for n in CHAINS if (goal_of(n) == "v1") == (kind == "v1")]
                ax.scatter([mean(whole(cv, m, n, v)) for n in names],
                           [mean(whole(cv, m, n, "real")) for n in names], s=22,
                           color=colors[kind], edgecolor="white", linewidth=0.8,
                           label="planner chains" if kind == "generated" else "v1 chains")
            ax.set_xlim(-0.03, 1.03)
            ax.set_ylim(-0.03, 1.03)
            ax.set_aspect("equal")
            ax.grid(alpha=0.3)
            ax.tick_params(labelsize=7)
            for side in ("top", "right"):
                ax.spines[side].set_visible(False)
            if i == 0:
                ax.set_title(f"matrix, {'chain version' if v == 'chain' else 'full'}",
                             fontsize=9)
            if j == 0:
                ax.set_ylabel(f"{m}\nreal whole-chain success", fontsize=8)
            if i == len(models) - 1:
                ax.set_xlabel("predicted (product of cells)", fontsize=8)
    axes[0][0].legend(fontsize=7, loc="upper left", frameon=False)
    fig.suptitle(f"Experiment 2: predicted vs real chain success ({tag}); one dot per chain",
                 fontsize=10)
    fig.tight_layout()
    fig.savefig(path, dpi=130)
    plt.close(fig)


def main():
    p = argparse.ArgumentParser()
    add_world_args(p)
    p.add_argument("--runs", type=int, default=200, help="runs of every chain per seed and model")
    p.add_argument("--matrix", default="results/matrix", help="where experiments.matrix wrote")
    p.add_argument("--workers", type=int, default=8)
    p.add_argument("--out", default="results/predict")
    a = p.parse_args()
    tag = world_tag(a)

    mx = json.loads((Path(a.matrix) / f"{tag}.json").read_text())
    for k in ("layout", "collect_fail", "durability", "map"):
        if mx["args"][k] != getattr(a, k):
            raise SystemExit(f"the matrix in {a.matrix} was built with {k}={mx['args'][k]}")
    matrix = mx["results"]
    models = list(matrix[0]["chain"])

    start = time.time()
    with ProcessPoolExecutor(max_workers=a.workers) as pool:
        real = list(pool.map(one_seed, [(a, seed, models) for seed in range(len(matrix))]))
    cv = curves(real, matrix, models)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{tag}.json").write_text(json.dumps(
        {"args": vars(a), "models": models, "real": real, "curves": cv}, indent=1))
    (out / f"{tag}.md").write_text(summary(a, cv, models, tag) + "\n")
    plot(cv, models, tag, out / f"{tag}.png")
    print(f"experiment 2, {tag}: {len(matrix)} seeds x {a.runs} runs, models {models}, "
          f"{time.time() - start:.0f}s -> {out / tag}.json / .md / .png")


if __name__ == "__main__":
    main()
