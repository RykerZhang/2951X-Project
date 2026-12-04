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
    <world>.png    real vs predicted success along every chain, one panel per model and chain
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


def summary(a_args, cv, models, tag) -> str:
    n_seeds = len(next(iter(next(iter(cv.values())).values()))["real"])
    lines = [f"# Experiment 2, matrix vs full chains: {tag}", "",
             f"{n_seeds} seeds, {a_args.runs} runs of every chain per seed and model. real = "
             f"fraction of runs whose skills up to this one all ended well; chain / full = "
             f"real success of the first skill times the cells of that matrix version. Cells: "
             f"mean ± standard deviation over the seeds.", "",
             "## Whole chain: real vs predicted", "",
             "| chain | " + " | ".join(f"{m} real | {m} chain | {m} full" for m in models) + " |",
             "|---|" + "---|" * (3 * len(models))]
    for chain_name in CHAINS:
        lines.append(f"| {chain_name} | " + " | ".join(
            " | ".join(mean_sd([s[-1] for s in cv[m][chain_name][k]])
                       for k in ("real",) + VERSIONS) for m in models) + " |")
    for m in models:
        lines += ["", f"## Step by step: {m}", ""]
        for chain_name, chain in CHAINS.items():
            c = cv[m][chain_name]
            lines += [f"### {chain_name}", "", "| step | skill | real | chain | full |",
                      "|---|---|---|---|---|"]
            for k, skill in enumerate(chain):
                lines.append(f"| {k + 1} | {skill} | " + " | ".join(
                    mean_sd([s[k] for s in c[key]]) for key in ("real",) + VERSIONS) + " |")
            lines.append("")
    return "\n".join(lines)


def plot(cv, models, tag, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    style = {"real": dict(color="#222222", lw=2.2, label="real"),
             "chain": dict(color="#1f77b4", lw=1.6, ls="--", label="matrix, chain version"),
             "full": dict(color="#d62728", lw=1.6, ls=":", label="matrix, full")}
    fig, axes = plt.subplots(len(models), len(CHAINS), figsize=(3.2 * len(CHAINS),
                                                                 2.5 * len(models)),
                             sharey=True, squeeze=False)
    for i, m in enumerate(models):
        for j, (chain_name, chain) in enumerate(CHAINS.items()):
            ax = axes[i][j]
            steps = list(range(1, len(chain) + 1))
            for key in ("real",) + VERSIONS:
                per_seed = cv[m][chain_name][key]
                mean = [statistics.mean(s[k] for s in per_seed) for k in range(len(chain))]
                ax.plot(steps, mean, **style[key])
                if len(per_seed) > 1:
                    sd = [statistics.stdev(s[k] for s in per_seed) for k in range(len(chain))]
                    ax.fill_between(steps, [x - d for x, d in zip(mean, sd)],
                                    [x + d for x, d in zip(mean, sd)],
                                    color=style[key]["color"], alpha=0.12, lw=0)
            ax.set_ylim(0, 1.05)
            ax.set_xticks(steps)
            ax.tick_params(labelsize=7)
            ax.grid(alpha=0.3)
            if i == 0:
                ax.set_title(f"{chain_name} ({len(chain)} skills)", fontsize=9)
            if j == 0:
                ax.set_ylabel(f"{m}\nP(ok through step)", fontsize=8)
            if i == len(models) - 1:
                ax.set_xlabel("step in chain", fontsize=8)
    axes[0][0].legend(fontsize=7, loc="lower left")
    fig.suptitle(f"Experiment 2: real vs matrix-predicted chain success ({tag})", fontsize=11)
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
