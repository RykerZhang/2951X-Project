"""Experiment 3 of the proposal: where and how do full chains break?

    python -m experiments.matrix  --layout generated      # Experiment 1
    python -m experiments.predict --layout generated      # Experiment 2: runs the chains
    python -m experiments.failures --layout generated     # this: the failure distribution

No new runs: experiments.predict already ran every chain from the start of the game (every seed of
experiments.matrix x --runs runs per chain and model) and stored the label of every run (diagnostics.label.label,
first failure wins). This script counts those labels:

    L1        I' refused a start that would have worked
    L2        the start was fine, the run itself failed (random collect failure, broken pickaxe)
    L3_early  T' said "done" before the subgoal held
    L3_late   T' did not say "done" when the subgoal held
    L4        the previous skill ended well, but its end state is outside the next skill's I
    detected  (L4, L2) I' refused to start, so the agent knew it could not go on

Chains are grouped by planner model and goal ("declared/iron_pickaxe": the chains the planner
of model "declared" built for the iron pickaxe; see skills/planner.py); the five hand-written v1
chains are one more group, "v1". A group's numbers are the mean over its chains, so every chain counts
the same: they describe a typical chain for that goal. Chains are not pooled run by run: the
chains of a goal share prefixes and run in the same worlds, so one failure would be counted
once per chain that contains it.

Hypotheses (proposal): H1 most failures are L4; H2 with the true rules L1 and L3 vanish but L4
stays.

Output, in --out (default results/failures/):
    <world>.md    tables, mean +- standard deviation over the seeds
    <world>.png   how often each label breaks the chains of each goal, per model
"""
import argparse
import json
import statistics
from collections import defaultdict
from pathlib import Path

from env.cli import add_world_args, world_tag
from skills.library import CHAINS

KINDS = ("L1", "L2", "L3_early", "L3_late", "L4", "other")
WHERE_MIN = 0.01            # "where" table: handoffs with at least 1% of the failed runs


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


def goal_of(chain_name: str) -> str:
    """The group of a chain: "<planner model>/<goal>" for planned chains, "v1" for the five
    hand-written ones."""
    return chain_name.split("#")[0] if "#" in chain_name else "v1"


def groups() -> dict:
    """{goal: [chain names]}, in the order the goals first appear (v1 last)."""
    out = defaultdict(list)
    for name in CHAINS:
        out[goal_of(name)].append(name)
    return dict(sorted(out.items(), key=lambda kv: kv[0] == "v1"))


def mean_sd(values, pct=True) -> str:
    values = [v for v in values if v == v]
    if not values:
        return "-"
    f = 100 if pct else 1
    sd = statistics.stdev(values) if len(values) > 1 else 0.0
    return f"{f * statistics.mean(values):.1f} ± {f * sd:.1f}"


def mean(values):
    values = [v for v in values if v == v]
    return statistics.mean(values) if values else float("nan")


def share(c, key):
    return c[key] / c["fail"] if c["fail"] else float("nan")


def per_seed(cs, chains, fn) -> list:
    """For every seed: the mean over `chains` of fn(counts of that chain and seed)."""
    n_seeds = len(next(iter(cs.values())))
    return [mean([fn(cs[ch][s]) for ch in chains]) for s in range(n_seeds)]


def summary(real, models, tag) -> str:
    n_seeds = len(real)
    runs = real[0][models[0]][next(iter(CHAINS))]["runs"]
    cs = {m: {ch: [counts(r[m][ch]) for r in real] for ch in CHAINS} for m in models}
    used = [k for k in KINDS if any(c[k] for m in models for ch in CHAINS for c in cs[m][ch])]
    gs = groups()
    lines = [f"# Experiment 3, failure distribution: {tag}", "",
             f"{n_seeds} seeds, {runs} runs of every chain per seed and model (the runs of "
             f"experiments.predict), {len(CHAINS)} chains in {len(gs)} groups (goal of the "
             f"chain; v1 = the five hand-written chains). Every failed run has one label, the "
             f"first failure along the chain. A group's value is the mean over its chains; "
             f"cells: mean ± standard deviation over the seeds, in %.", "",
             "L1 = I' refused a start that would have worked; L2 = good start, the run itself "
             "failed; L3_early / L3_late = T' stopped too early / too late; L4 = the previous "
             "skill ended well but its end state is outside the next skill's I; detected = I' "
             "refused to start, so the agent knew it could not go on.", ""]

    lines += ["## Share of failed runs per label (H1)", "",
              "| goal (chains) | model | failed runs | " + " | ".join(used) + " | detected |",
              "|---|---|---|" + "---|" * (len(used) + 1)]
    for g, chains in gs.items():
        for m in models:
            c = cs[m]
            lines.append(f"| {g} ({len(chains)}) | {m} | "
                         f"{mean_sd(per_seed(c, chains, lambda x: x['fail'] / x['runs']))} | " +
                         " | ".join(mean_sd(per_seed(c, chains, lambda x, k=k: share(x, k)))
                                    for k in used) +
                         f" | {mean_sd(per_seed(c, chains, lambda x: share(x, 'detected')))} |")
    lines += ["", "failed runs = % of all runs; the label columns and detected = % of the "
              "failed runs (chains and seeds with no failed run left out).", ""]

    lines += ["## % of runs broken by each label (H2: compare true with the n's)", "",
              "| goal | model | ok | " + " | ".join(used) + " | of which detected |",
              "|---|---|---|" + "---|" * (len(used) + 1)]
    for g, chains in gs.items():
        for m in models:
            c = cs[m]
            lines.append(f"| {g} | {m} | "
                         f"{mean_sd(per_seed(c, chains, lambda x: 1 - x['fail'] / x['runs']))} | " +
                         " | ".join(mean_sd(per_seed(c, chains, lambda x, k=k: x[k] / x["runs"]))
                                    for k in used) +
                         f" | {mean_sd(per_seed(c, chains, lambda x: x['detected'] / x['runs']))} |")
    lines.append("")

    # Where: which handoff (previous skill -> skill) gets which label, over all chains
    lines += ["## Where the chains break: handoffs", "",
              f"Failed runs of all {len(CHAINS)} chains, summed over chains and seeds, by the "
              f"skill the label is charged to and the skill before it. % of all failed runs of "
              f"that model; handoffs with at least {100 * WHERE_MIN:.0f}% for some model. "
              f"chains = in how many chains the handoff occurs.", "",
              "| previous -> skill | label | chains | " + " | ".join(models) + " |",
              "|---|---|---|" + "---|" * len(models)]
    tally = {m: defaultdict(int) for m in models}
    in_chains = defaultdict(set)
    for m in models:
        for ch, chain in CHAINS.items():
            for c in cs[m][ch]:
                for k, v in c.items():
                    if isinstance(k, tuple):
                        pos, kind = k
                        prev = chain[pos - 1] if pos else "(start)"
                        tally[m][(prev, chain[pos], kind)] += v
                        in_chains[(prev, chain[pos], kind)].add(ch)
    total = {m: sum(tally[m].values()) for m in models}
    keys = sorted({k for m in models for k in tally[m]},
                  key=lambda k: -max(tally[m][k] / total[m] for m in models if total[m]))
    for k in keys:
        if max(tally[m][k] / total[m] if total[m] else 0 for m in models) < WHERE_MIN:
            continue
        prev, skill, kind = k
        lines.append(f"| {prev} -> {skill} | {kind} | {len(in_chains[k])} | " + " | ".join(
            f"{100 * tally[m][k] / total[m]:.1f}" if total[m] else "-" for m in models) + " |")
    return "\n".join(lines)


# Categorical slots 1-6 of the default palette (dataviz skill), fixed per label
COLORS = dict(zip(KINDS, ("#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17")))


def plot(real, models, tag, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    cs = {m: {ch: [counts(r[m][ch]) for r in real] for ch in CHAINS} for m in models}
    used = [k for k in KINDS if any(c[k] for m in models for ch in CHAINS for c in cs[m][ch])]
    gs = groups()
    cols = 6
    rows = -(-len(gs) // cols)
    fig, axes = plt.subplots(rows, cols, figsize=(2.9 * cols, 3.0 * rows), sharey=True,
                             squeeze=False)
    for ax in axes.flat[len(gs):]:
        ax.axis("off")
    for ax, (g, chains) in zip(axes.flat, gs.items()):
        bottom = [0.0] * len(models)
        for kind in used:
            h = [100 * mean(per_seed(cs[m], chains, lambda x, k=kind: x[k] / x["runs"]))
                 for m in models]
            ax.bar(range(len(models)), h, bottom=bottom, width=0.62, color=COLORS[kind],
                   edgecolor="white", linewidth=1.5, label=kind)
            bottom = [b + x for b, x in zip(bottom, h)]
        sd = []
        for m in models:
            v = per_seed(cs[m], chains, lambda x: x["fail"] / x["runs"])
            sd.append(100 * statistics.stdev(v) if len(v) > 1 else 0)
        yerr = [[min(d, b) for d, b in zip(sd, bottom)], sd]     # no bar below 0%
        ax.errorbar(range(len(models)), bottom, yerr=yerr, fmt="none", ecolor="#555555",
                    elinewidth=1, capsize=3)
        ax.set_xticks(range(len(models)), models, fontsize=8)
        ax.set_title(f"{g} ({len(chains)} chain{'s' if len(chains) > 1 else ''})", fontsize=9)
        ax.grid(axis="y", alpha=0.3)
        ax.set_axisbelow(True)
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
    for r in range(rows):
        axes[r][0].set_ylabel("% of runs that broke", fontsize=9)
    handles, labels = axes.flat[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper right", fontsize=8, frameon=False, ncol=len(used))
    fig.suptitle(f"Experiment 3: which label breaks the chains of each goal ({tag}; mean over "
                 f"the goal's chains; error bar = sd over seeds)", fontsize=10, x=0.02, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.94))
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
