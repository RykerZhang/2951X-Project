"""Experiment 3 of the proposal: where and how do full chains break?

    python -m experiments.matrix  --layout generated      # Experiment 1
    python -m experiments.predict --layout generated      # Experiment 2: runs the chains
    python -m experiments.failures --layout generated     # this: the failure distribution

No new runs: experiments.predict already ran every chain from the start of the game (10 seeds x
200 runs per chain and model) and stored the label of every run (diagnostics.label.label, first
failure wins). This script counts those labels:

    L1        I' refused a start that would have worked
    L2        the start was fine, the run itself failed (random collect failure, broken pickaxe)
    L3_early  T' said "done" before the subgoal held
    L3_late   T' did not say "done" when the subgoal held
    L4        the previous skill ended well, but its end state is outside the next skill's I
    detected  (L4, L2) I' refused to start, so the agent knew it could not go on

Hypotheses (proposal): H1 most failures are L4; H2 with the true rules L1 and L3 vanish but L4
stays.

Output, in --out (default results/failures/):
    <world>.md    tables, mean +- standard deviation over the seeds
    <world>.png   how often each label breaks each chain, per model
"""
import argparse
import json
import statistics
from collections import defaultdict
from pathlib import Path

from env.cli import add_world_args, world_tag
from skills.library import CHAINS

KINDS = ("L1", "L2", "L3_early", "L3_late", "L4", "other")
WHERE_MIN = 0.005           # "where" table: (step, label) pairs breaking >= 0.5% of runs


def parse(key: str) -> tuple:
    """"L4_detected@13" -> ("L4", True, 13); "ok" -> ("ok", False, None)."""
    if key == "ok":
        return "ok", False, None
    kind, pos = key.split("@")
    detected = kind.endswith("_detected")
    return kind.removesuffix("_detected"), detected, int(pos)


def counts(entry) -> dict:
    """One seed, model and chain -> {"runs", "fail", "detected", kind: n, (pos, kind): n}."""
    out = defaultdict(int, runs=entry["runs"])
    for key, n in entry["labels"].items():
        kind, detected, pos = parse(key)
        if kind == "ok":
            continue
        out["fail"] += n
        out[kind] += n
        out["detected"] += n * detected
        out[(pos, kind)] += n
    return out


def mean_sd(values, pct=True) -> str:
    values = [v for v in values if v == v]
    if not values:
        return "-"
    f = 100 if pct else 1
    sd = statistics.stdev(values) if len(values) > 1 else 0.0
    return f"{f * statistics.mean(values):.1f} ± {f * sd:.1f}"


def share(c, key):
    return c[key] / c["fail"] if c["fail"] else float("nan")


def summary(real, models, tag) -> str:
    n_seeds, runs = len(real), real[0][models[0]][next(iter(CHAINS))]["runs"]
    cs = {m: {ch: [counts(r[m][ch]) for r in real] for ch in CHAINS} for m in models}
    used = [k for k in KINDS if any(c[k] for m in models for ch in CHAINS for c in cs[m][ch])]
    lines = [f"# Experiment 3, failure distribution: {tag}", "",
             f"{n_seeds} seeds, {runs} runs of every chain per seed and model (the runs of "
             f"experiments.predict). Every failed run has one label, the first failure along the "
             f"chain. Cells: mean ± standard deviation over the seeds, in %.", "",
             "L1 = I' refused a start that would have worked; L2 = good start, the run itself "
             "failed; L3_early / L3_late = T' stopped too early / too late; L4 = the previous "
             "skill ended well but its end state is outside the next skill's I; detected = I' "
             "refused to start, so the agent knew it could not go on.", ""]

    # H1: of the runs that failed, which label? Per chain, not pooled: the shorter chains are
    # prefixes of the longer ones and run in the same worlds, so pooling would count the same
    # failure once per chain that contains it
    lines += ["## Share of failed runs per label (H1)", "",
              "The chains are prefixes of each other and run run-for-run in the same worlds, so "
              "a failure in an early skill shows up in every chain that contains it; chains are "
              "therefore not pooled. Chains with no failure for any model are left out.", "",
              "| chain | model | failed runs | " + " | ".join(used) + " | detected |",
              "|---|---|---|" + "---|" * (len(used) + 1)]
    for ch in CHAINS:
        if not any(c["fail"] for m in models for c in cs[m][ch]):
            continue
        for m in models:
            c = cs[m][ch]
            lines.append(f"| {ch} | {m} | {mean_sd([x['fail'] / x['runs'] for x in c])} | " +
                         " | ".join(mean_sd([share(x, k) for x in c]) for k in used) +
                         f" | {mean_sd([share(x, 'detected') for x in c])} |")
    lines += ["", "failed runs = % of all runs; the label columns and detected = % of the "
              "failed runs (seeds with no failed run left out).", ""]

    # Per chain: % of all runs broken by each label
    lines += ["## % of runs broken by each label, per chain (H2: compare true with the n's)", ""]
    for ch, chain in CHAINS.items():
        lines += [f"### {ch} ({len(chain)} skills)", "",
                  "| model | ok | " + " | ".join(used) + " | of which detected |",
                  "|---|---|" + "---|" * (len(used) + 1)]
        for m in models:
            c = cs[m][ch]
            lines.append(f"| {m} | {mean_sd([1 - x['fail'] / x['runs'] for x in c])} | " +
                         " | ".join(mean_sd([x[k] / x["runs"] for x in c]) for k in used) +
                         f" | {mean_sd([x['detected'] / x['runs'] for x in c])} |")
        lines.append("")

    # Where: which skill of the chain gets which label
    lines += ["## Where the chains break", "",
              f"Every (step, label) that breaks at least {100 * WHERE_MIN:.1f}% of the runs of a "
              f"chain for some model; % of the runs of that chain.", "",
              "| chain | step | skill | label | " + " | ".join(models) + " |",
              "|---|---|---|---|" + "---|" * len(models)]
    for ch, chain in CHAINS.items():
        keys = sorted({k for m in models for c in cs[m][ch] for k in c if isinstance(k, tuple)})
        for pos, kind in keys:
            rates = {m: [c[(pos, kind)] / c["runs"] for c in cs[m][ch]] for m in models}
            if max(statistics.mean(v) for v in rates.values()) < WHERE_MIN:
                continue
            lines.append(f"| {ch} | {pos + 1} | {chain[pos]} | {kind} | " +
                         " | ".join(mean_sd(rates[m]) for m in models) + " |")
    return "\n".join(lines)


# Categorical slots 1-6 of the default palette (dataviz skill), fixed per label
COLORS = dict(zip(KINDS, ("#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17")))


def plot(real, models, tag, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    cs = {m: {ch: [counts(r[m][ch]) for r in real] for ch in CHAINS} for m in models}
    used = [k for k in KINDS if any(c[k] for m in models for ch in CHAINS for c in cs[m][ch])]
    fig, axes = plt.subplots(1, len(CHAINS), figsize=(2.9 * len(CHAINS), 3.4), sharey=True)
    for ax, (ch, chain) in zip(axes, CHAINS.items()):
        bottom = [0.0] * len(models)
        for kind in used:
            h = [100 * statistics.mean(c[kind] / c["runs"] for c in cs[m][ch]) for m in models]
            ax.bar(range(len(models)), h, bottom=bottom, width=0.62, color=COLORS[kind],
                   edgecolor="white", linewidth=1.5, label=kind)
            bottom = [b + x for b, x in zip(bottom, h)]
        sd = [100 * statistics.stdev([c["fail"] / c["runs"] for c in cs[m][ch]])
              if len(real) > 1 else 0 for m in models]
        yerr = [[min(d, b) for d, b in zip(sd, bottom)], sd]     # no bar below 0%
        ax.errorbar(range(len(models)), bottom, yerr=yerr, fmt="none", ecolor="#555555",
                    elinewidth=1, capsize=3)
        ax.set_xticks(range(len(models)), models, fontsize=8)
        ax.set_title(f"{ch} ({len(chain)} skills)", fontsize=9)
        ax.grid(axis="y", alpha=0.3)
        ax.set_axisbelow(True)
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
    axes[0].set_ylabel("% of runs that broke", fontsize=9)
    handles, labels = axes[-1].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper right", fontsize=8, frameon=False, ncol=len(used))
    fig.suptitle(f"Experiment 3: which label breaks each chain ({tag}; error bar = sd of all "
                 f"failures over seeds)", fontsize=10, x=0.02, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    fig.savefig(path, dpi=130)
    plt.close(fig)


def main():
    p = argparse.ArgumentParser()
    add_world_args(p)
    p.add_argument("--predict", default="results/predict", help="where experiments.predict wrote")
    p.add_argument("--out", default="results/failures")
    a = p.parse_args()
    tag = world_tag(a)
    src = Path(a.predict) / f"{tag}.json"
    if not src.exists():
        raise SystemExit(f"no {src}: run experiments.predict for this world first")
    data = json.loads(src.read_text())
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{tag}.md").write_text(summary(data["real"], data["models"], tag) + "\n")
    plot(data["real"], data["models"], tag, out / f"{tag}.png")
    print(f"experiment 3, {tag}: {len(data['real'])} seeds, models {data['models']} -> "
          f"{out / tag}.md / .png")


if __name__ == "__main__":
    main()
