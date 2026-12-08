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

Only the main chains count (skills/library.py: MAIN_CHAINS, the chains that pass the proposal's
validation condition); the chains in NOT_VALIDATED are reported apart. Chains are grouped by
goal ("moves/iron_pickaxe": the chains the planner built for the iron pickaxe; see
skills/planner.py); the hand-written v1 chains are one more group, "v1". A group's numbers are the mean over its chains, so every chain counts
the same: they describe a typical chain for that goal. Chains are not pooled run by run: the
chains of a goal share prefixes and run in the same worlds, so one failure would be counted
once per chain that contains it.

Hypotheses (proposal): H1 most failures are L4; H2 with the true rules L1 and L3 vanish but L4
stays. Both are judged in the world without randomness; a world with the randomness knobs on is
one setting of Experiment 4 (the report says which). H1 is reported per chain family and per
distinct break point as well, so that many orderings of the same skills do not decide it.

Output, in --out (default results/failures/):
    <world>.md    tables, mean +- standard deviation over the seeds
    <world>.png   how often each label breaks the chains of each goal, per model
    <world>_l4.png  L4 per chain family and model, detected / undetected
"""
import argparse
import json
import statistics
from collections import defaultdict
from pathlib import Path

from env.cli import add_world_args, world_tag
from skills.library import CHAINS, MAIN_CHAINS, NOT_VALIDATED

# L2_detected (I' refused a start in I that would have failed) is kept apart from L2: the skill
# never ran, so it is an avoided risk, not a failure during execution. It still ends the chain.
KINDS = ("L1", "L2", "L2_detected", "L3_early", "L3_late", "L4", "other")
WHERE_MIN = 0.01            # "where" table: handoffs with at least 1% of the failed runs
BREAK_MIN = 0.01            # a break point breaks at least 1% of the runs of some chain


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
        if kind == "L2" and detected:
            kind = "L2_detected"
        out["fail"] += n
        out[kind] += n
        out["detected"] += n * detected
        if kind == "L4":
            out["L4_detected" if detected else "L4_undetected"] += n
        out[(pos, kind)] += n
    for key, n in entry.get("l4_worn_out", {}).items():
        out["L4_worn_out"] += n
    # the proposal's L1 also covers an I' that is too optimistic: the next skill started
    # outside its true I, which the labels call an undetected L4
    out["L1_proposal"] = out["L1"] + out["L4_undetected"]
    return out


def family(chain_name: str) -> str:
    """"moves" or "v1": the first part of the chain name."""
    return chain_name.split("/")[0]


def families() -> dict:
    """{family: [main chains]}; the chains that fail the validation condition are left out."""
    out = defaultdict(list)
    for name in MAIN_CHAINS:
        out[family(name)].append(name)
    return {f: out[f] for f in ("moves", "v1") if f in out}


def goal_of(chain_name: str) -> str:
    """The group of a chain: "<planner model>/<goal>" for planned chains, "v1" for the five
    hand-written ones."""
    return chain_name.split("#")[0] if "#" in chain_name else "v1"


def groups() -> dict:
    """{goal: [main chain names]}, in the order the goals first appear (v1 last)."""
    out = defaultdict(list)
    for name in MAIN_CHAINS:
        out[goal_of(name)].append(name)
    return dict(sorted(out.items(), key=lambda kv: kv[0] == "v1"))


def mean_sd(values, pct=True, digits=1) -> str:
    values = [v for v in values if v == v]
    if not values:
        return "-"
    f = 100 if pct else 1
    sd = statistics.stdev(values) if len(values) > 1 else 0.0
    return f"{f * statistics.mean(values):.{digits}f} ± {f * sd:.{digits}f}"


def mean(values):
    values = [v for v in values if v == v]
    return statistics.mean(values) if values else float("nan")


def share(c, key):
    return c[key] / c["fail"] if c["fail"] else float("nan")


def per_seed(cs, chains, fn) -> list:
    """For every seed: the mean over `chains` of fn(counts of that chain and seed)."""
    n_seeds = len(next(iter(cs.values())))
    return [mean([fn(cs[ch][s]) for ch in chains]) for s in range(n_seeds)]


def label_table(cs, gs, models, used, title_col) -> list[str]:
    """Share of failed runs per label, one row per group and model (H1)."""
    lines = [f"| {title_col} | model | failed runs | " + " | ".join(used) + " | detected |",
             "|---|---|---|" + "---|" * (len(used) + 1)]
    for g, chains in gs.items():
        for m in models:
            c = cs[m]
            lines.append(f"| {g} ({len(chains)}) | {m} | "
                         f"{mean_sd(per_seed(c, chains, lambda x: x['fail'] / x['runs']))} | " +
                         " | ".join(mean_sd(per_seed(c, chains, lambda x, k=k: share(x, k)))
                                    for k in used) +
                         f" | {mean_sd(per_seed(c, chains, lambda x: share(x, 'detected')))} |")
    return lines


def pooled_table(cs, gs, models, used) -> list[str]:
    """Share of failed runs per label, pooled over the group's chains and seeds (H1)."""
    lines = ["| chains | model | failed runs | " + " | ".join(used) + " |",
             "|---|---|---|" + "---|" * len(used)]
    for g, chains in gs.items():
        for m in models:
            tot = defaultdict(int)
            for ch in chains:
                for c in cs[m][ch]:
                    for k in ("runs", "fail", *used):
                        tot[k] += c[k]
            fail = tot["fail"]
            lines.append(f"| {g} ({len(chains)}) | {m} | {100 * fail / tot['runs']:.2f} | " +
                         " | ".join(f"{100 * tot[k] / fail:.1f}" if fail else "-" for k in used)
                         + " |")
    return lines


def break_points(cs, models, runs) -> dict:
    """{model: {(previous skill, skill, label): {"chains": set, "max": highest % of runs of one
    chain}}} for every handoff that broke at least BREAK_MIN of the runs of some chain (summed
    over the seeds)."""
    out = {m: {} for m in models}
    for m in models:
        for ch in MAIN_CHAINS:
            chain = CHAINS[ch]
            total = defaultdict(int)
            for c in cs[m][ch]:
                for k, v in c.items():
                    if isinstance(k, tuple):
                        total[k] += v
            n = runs * len(cs[m][ch])
            for (pos, kind), v in total.items():
                if v / n < BREAK_MIN:
                    continue
                key = (chain[pos - 1] if pos else "(start)", chain[pos], kind)
                bp = out[m].setdefault(key, {"chains": set(), "max": 0.0})
                bp["chains"].add(ch)
                bp["max"] = max(bp["max"], v / n)
    return out


def summary(real, models, tag, knobs_on=False, validation=None) -> str:
    n_seeds = len(real)
    runs = real[0][models[0]][next(iter(CHAINS))]["runs"]
    cs = {m: {ch: [counts(r[m][ch]) for r in real] for ch in CHAINS} for m in models}
    used = [k for k in KINDS if any(c[k] for m in models for ch in CHAINS for c in cs[m][ch])]
    gs, fams = groups(), families()
    lines = [f"# Experiment 3, failure distribution: {tag}", "",
             f"This report counts how the chains of Experiment 2 broke; no new runs were made. "
             f"We used {n_seeds} seeds and {runs} runs of every chain per seed and model. The "
             f"{len(MAIN_CHAINS)} main chains fall into {len(gs)} groups: one per goal for the "
             f"planner's chains, and one group, v1, for the hand-written chains. Each failed run gets one label: the "
             f"first failure along the chain. A group's value is the mean over its chains. Cells "
             f"are the mean ± standard deviation over the seeds, in %.", "",
             "The labels: L1 means I' refused a start that would have worked. L2 means the start "
             "was fine but the run itself failed. L2_detected means I' refused a start inside I "
             "that would have failed; the skill never ran, so it is counted apart from L2 as an "
             "avoided risk, although the chain still stops there. L3_early and L3_late mean T' "
             "stopped too early "
             "or too late. L4 means the previous skill ended well, but its end state is outside "
             "the next skill's I. Detected means I' refused to start, so the agent knew it could "
             "not go on.", ""]
    if knobs_on:
        lines += ["World B: each world has its own layout, and the randomness knobs are on "
                  "(collect failures and/or a shorter pickaxe durability; Crafter has neither). "
                  "Every L2 here comes from the knobs, and so does every L4 marked \"worn-out "
                  "pickaxe\".", "",
                  "A failed collect only costs a retry, but every mining action, failed or not, "
                  "uses up pickaxe durability. With the true rules, a run breaks when the pickaxe "
                  "wears out. If that happens during a mining skill, it is L2: the skill started "
                  "inside its I and did not finish. If it happens between two skills, it is L4: "
                  "the next skill cannot start. So here L2 and the worn-out L4 have the same "
                  "cause and differ only in when it hits.", "",
                  "When I' refuses a start inside I, the labels try the skill once on a copy of "
                  "the world, with the same random numbers the real run would have used. So "
                  "whether such a refusal counts as L1 (it would have worked) or L2_detected (it "
                  "would have failed) depends on one random draw here.", ""]
    else:
        lines += ["World A: each world has its own layout, with no collect failures and no "
                  "wear knob. Nothing in the world can make a run fail, so L2 cannot occur here "
                  "(an L2 would mean a bug). That is why the plot has no L2 bars.", ""]
    if validation:
        lines += ["## Validation condition (proposal)", "",
                  "With the true rules and no randomness at all (fixed layout, no knobs), every "
                  "main chain should succeed. Chains that do not are reported separately and "
                  "never enter the main results. Which chains those are is decided on the main "
                  "map (20x20), so that every map runs the same chains. On another map such a "
                  "chain may pass.", "",
                  "| chain | label | main |", "|---|---|---|"]
        for ch, lab in validation.items():
            lines.append(f"| {ch} | {lab} | {'no' if ch in NOT_VALIDATED else 'yes'} |")
        lines.append("")

    lines += ["## H1: share of failed runs per label, by chain family", "",
              "Each chain family counts the same, however many chains it has. Only the first "
              "failure of a run is labeled, so a chain that breaks early hides any learning "
              "error that comes after it.", ""]
    lines += label_table(cs, fams, models, used, "family (chains)")
    lines += ["", "\"failed runs\" is a % of all runs. The label columns and \"detected\" are "
              "% of the failed runs; chains and seeds with no failed run are left out.", "",
              "The large sd at small n is not noise. The seeds split into trees that learned a "
              "rule wrong and trees that did not (see \"in how many seeds\" below).", ""]

    lines += ["## H1: share of failed runs per label, pooled", "",
              "The table above averages shares over chains and seeds, so a chain and seed with "
              "one failed run weighs as much as one with many. H1 asks what share of the "
              "failures are L4, so this table pools every failed run of the group's chains and "
              "seeds and counts each once. \"failed runs\" is a % of all runs; the label "
              "columns are % of the failed runs.", ""]
    lines += pooled_table(cs, {**fams, "main": list(MAIN_CHAINS)}, models, used)
    lines.append("")

    bps = break_points(cs, models, runs)
    lines += ["## H1: distinct break points", "",
              f"A break point is one handoff (previous skill -> skill) with one label that broke "
              f"at least {100 * BREAK_MIN:.0f}% of the runs of some chain. Each one counts once, "
              f"however many chains contain it, so different orderings of the same skills do not "
              f"inflate the count. Break points with different previous skills can still share a "
              f"cause, for example a skill that is called away from the workbench after several "
              f"different collecting skills.", "",
              "| model | break points | " + " | ".join(used) + " |",
              "|---|---|" + "---|" * len(used)]
    for m in models:
        lines.append(f"| {m} | {len(bps[m])} | " + " | ".join(
            str(sum(k[2] == kind for k in bps[m])) for kind in used) + " |")
    lines += ["", "| previous -> skill | label | families | chains | " +
              " | ".join(f"{m}: max % of a chain's runs" for m in models) + " |",
              "|---|---|---|---|" + "---|" * len(models)]
    keys = sorted({k for m in models for k in bps[m]},
                  key=lambda k: (k[2], -max(bps[m].get(k, {"max": 0})["max"] for m in models), k))
    for k in keys:
        chains = set().union(*(bps[m][k]["chains"] for m in models if k in bps[m]))
        lines.append(f"| {k[0]} -> {k[1]} | {k[2]} | "
                     f"{', '.join(sorted({family(c) for c in chains}))} | {len(chains)} | " +
                     " | ".join(f"{100 * bps[m][k]['max']:.1f}" if k in bps[m] else "-"
                                for m in models) + " |")
    lines.append("")

    lines += ["## H1: share of failed runs per label, by goal", ""]
    lines += label_table(cs, gs, models, used, "goal (chains)")
    lines.append("")

    extra = ["L4_detected", "L4_undetected"] + (["L4_worn_out"] if knobs_on else []) + \
        ["L1_proposal"]
    lines += ["## H2: % of runs broken by each label (compare true with the n's)", "",
              "L4 is split in two. Detected means I' refused to start, so the agent knew. "
              "Undetected means I' let the next skill start outside its true I."
              + (" L4_worn_out counts the L4 runs in which only a worn-out pickaxe kept the "
                 "next skill from starting, which is bad luck with the knobs." if knobs_on else "")
              + "", "",
              "L1_proposal = L1 + undetected L4. In the proposal, L1 also covers an I' that is "
              "too optimistic and starts the next skill outside its true I. Our labels charge "
              "that case to the handoff (L4). Both readings can be taken from this table.", "",
              "| family / goal | model | ok | " + " | ".join(used + extra) + " |",
              "|---|---|---|" + "---|" * (len(used) + len(extra))]
    for g, chains in {**fams, **gs}.items():
        for m in models:
            c = cs[m]
            lines.append(f"| {g} | {m} | "
                         f"{mean_sd(per_seed(c, chains, lambda x: 1 - x['fail'] / x['runs']))} | " +
                         " | ".join(mean_sd(per_seed(c, chains, lambda x, k=k: x[k] / x["runs"]))
                                    for k in used + extra) + " |")
    lines.append("")

    lines += ["## H2: in how many seeds did the learned rules make a learning error?", "",
              "One pair of trees is learned per seed. Without randomness, a tree is right or "
              "wrong the same way in every run, so for the learned models the bars mostly show "
              "the share of seeds whose tree learned a wrong rule.", "",
              "Each cell is the number of seeds in which at least one run of the group's chains "
              "broke with L1 or L3, out of all seeds. Errors hidden behind an earlier break are "
              "not counted, since only the first failure is labeled.", "",
              "| family / goal | " + " | ".join(models) + " |", "|---|" + "---|" * len(models)]
    for g, chains in {**fams, **gs}.items():
        cells = []
        for m in models:
            bad = sum(any(cs[m][ch][s][k] for ch in chains
                          for k in ("L1", "L3_early", "L3_late"))
                      for s in range(n_seeds))
            cells.append(f"{bad}/{n_seeds}")
        lines.append(f"| {g} | " + " | ".join(cells) + " |")
    lines.append("")

    # Where: which handoff (previous skill -> skill) gets which label, over all chains
    lines += ["## Where the chains break: handoffs", "",
              f"Failed runs of the {len(MAIN_CHAINS)} main chains, summed over chains and seeds "
              f"and sorted by the skill the label is charged to and the skill before it. Each "
              f"cell is a % of all failed runs of that model. Only handoffs with at least "
              f"{100 * WHERE_MIN:.0f}% for some model are shown. \"chains\" is the number of "
              f"chains in which the handoff occurs.", "",
              "| previous -> skill | label | chains | " + " | ".join(models) + " |",
              "|---|---|---|" + "---|" * len(models)]
    tally = {m: defaultdict(int) for m in models}
    in_chains = defaultdict(set)
    for m in models:
        for ch in MAIN_CHAINS:
            chain = CHAINS[ch]
            for c in cs[m][ch]:
                for k, v in c.items():
                    if isinstance(k, tuple):
                        pos, kind = k
                        prev = chain[pos - 1] if pos else "(start)"
                        tally[m][(prev, chain[pos], kind)] += v
                        in_chains[(prev, chain[pos], kind)].add(ch)
    total = {m: sum(tally[m].values()) for m in models}
    keys = sorted({k for m in models for k in tally[m]},
                  key=lambda k: (-max(tally[m][k] / total[m] for m in models if total[m]), k))
    for k in keys:
        if max(tally[m][k] / total[m] if total[m] else 0 for m in models) < WHERE_MIN:
            continue
        prev, skill, kind = k
        lines.append(f"| {prev} -> {skill} | {kind} | {len(in_chains[k])} | " + " | ".join(
            f"{100 * tally[m][k] / total[m]:.1f}" if total[m] else "-" for m in models) + " |")

    lines += ["", "## Chains that fail the validation condition (reported apart)", "",
              "These chains break even with the true rules and no randomness, so they are left "
              "out of every result above. Cells are % of runs per label, mean ± sd over the "
              "seeds.", "",
              "| chain | model | ok | " + " | ".join(used + extra) + " |",
              "|---|---|---|" + "---|" * (len(used) + len(extra))]
    for ch in NOT_VALIDATED:
        for m in models:
            lines.append(f"| {ch} | {m} | "
                         f"{mean_sd(per_seed(cs[m], [ch], lambda x: 1 - x['fail'] / x['runs']))} | "
                         + " | ".join(mean_sd(per_seed(cs[m], [ch], lambda x, k=k: x[k] / x["runs"]))
                                      for k in used + extra) + " |")
    return "\n".join(lines)


def plot_l4(real, models, tag, path):
    """L4 per family and model, split into detected / undetected (handbook: can the agent tell
    at runtime?)."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    cs = {m: {ch: [counts(r[m][ch]) for r in real] for ch in CHAINS} for m in models}
    fams = families()
    fig, axes = plt.subplots(1, len(fams), figsize=(3.6 * len(fams), 3.4), squeeze=False)
    # own y scale per family
    for ax, (f, chains) in zip(axes[0], fams.items()):
        bottom = [0.0] * len(models)
        for kind, color in (("L4_detected", "#ee7fac"), ("L4_undetected", "#8a3b66")):
            h = [100 * mean(per_seed(cs[m], chains, lambda x, k=kind: x[k] / x["runs"]))
                 for m in models]
            ax.bar(range(len(models)), h, bottom=bottom, width=0.62, color=color,
                   edgecolor="white", linewidth=1.5, label=kind.replace("_", " "))
            bottom = [b + x for b, x in zip(bottom, h)]
        ax.set_xticks(range(len(models)), models, fontsize=8)
        ax.set_title(f"{f} ({len(chains)} chains)", fontsize=9)
        ax.grid(axis="y", alpha=0.3)
        ax.set_axisbelow(True)
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
        top = max(bottom)
        if top > 0:
            ax.set_ylim(0, 1.15 * top)
            for x, b in enumerate(bottom):
                ax.text(x, b, f"{b:.1f}", ha="center", va="bottom", fontsize=7, color="#333333")
        else:
            ax.set_ylim(0, 1)
            ax.set_yticks([])
            ax.text(0.5, 0.5, "no L4 in any run", transform=ax.transAxes, ha="center",
                    va="center", fontsize=9, color="#555555")
    axes[0][0].set_ylabel("% of runs broken by L4", fontsize=9)
    handles, labels = axes[0][0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper left", bbox_to_anchor=(0.02, 0.91), fontsize=8,
               frameon=False, ncol=2)
    fig.suptitle(f"Experiment 3: L4 detected / undetected ({tag})\nmean over the family's "
                 f"chains; number = % of runs", fontsize=10, x=0.02, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.82))
    fig.savefig(path, dpi=130)
    plt.close(fig)


# Categorical slots 1-6 of the default palette (dataviz skill), fixed per label
COLORS = dict(zip(KINDS, ("#257de0", "#f47230", "#6a4ce2", "#00b894", "#f2a600", "#ee7fac",
                          "#008a17")))


SMALL = 1.5     # bar segments under 1.5 percentage points are written out next to the bar


def plot(real, models, tag, path, knobs_on=False):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Patch

    cs = {m: {ch: [counts(r[m][ch]) for r in real] for ch in CHAINS} for m in models}
    # every label always in the legend (same colors in every world); "other" only if it occurs
    kinds = [k for k in KINDS if k != "other" or
             any(c[k] for m in models for ch in CHAINS for c in cs[m][ch])]
    gs = groups()
    cols = 6
    rows = -(-len(gs) // cols)
    fig, axes = plt.subplots(rows, cols, figsize=(2.9 * cols, 3.0 * rows), sharey=True,
                             squeeze=False)
    for ax in axes.flat[len(gs):]:
        ax.axis("off")
    top = 1.0
    for ax, (g, chains) in zip(axes.flat, gs.items()):
        bottom = [0.0] * len(models)
        small = [[] for _ in models]
        for kind in kinds:
            h = [100 * mean(per_seed(cs[m], chains, lambda x, k=kind: x[k] / x["runs"]))
                 for m in models]
            ax.bar(range(len(models)), h, bottom=bottom, width=0.62, color=COLORS[kind],
                   edgecolor="white", linewidth=1.5)
            for i, v in enumerate(h):
                if 0 < v < SMALL:
                    small[i].append(f"{kind} {v:.1f}")
            bottom = [b + x for b, x in zip(bottom, h)]
        sd = []
        for m in models:
            v = per_seed(cs[m], chains, lambda x: x["fail"] / x["runs"])
            sd.append(100 * statistics.stdev(v) if len(v) > 1 else 0)
        yerr = [[min(d, b) for d, b in zip(sd, bottom)], sd]     # no bar below 0%
        ax.errorbar(range(len(models)), bottom, yerr=yerr, fmt="none", ecolor="#555555",
                    elinewidth=1, capsize=3)
        for i, lines in enumerate(small):         # too small to see: write them out
            if lines:
                ax.text(i, bottom[i] + sd[i] + 1, "\n".join(lines), ha="center", va="bottom",
                        fontsize=6, color="#333333")
        top = max(top, max(b + d for b, d in zip(bottom, sd)))
        ax.set_xticks(range(len(models)), models, fontsize=8)
        ax.set_title(f"{g} ({len(chains)} chain{'s' if len(chains) > 1 else ''})", fontsize=9)
        ax.grid(axis="y", alpha=0.3)
        ax.set_axisbelow(True)
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
    axes.flat[0].set_ylim(0, 1.12 * top)                      # room for the written labels
    for r in range(rows):
        axes[r][0].set_ylabel("% of runs that broke", fontsize=9)
    handles = [Patch(color=COLORS[k], label=k) for k in kinds]
    fig.legend(handles=handles, loc="upper right", fontsize=8, frameon=False, ncol=len(kinds))
    world = ("World B: collect failures / pickaxe wear on" if knobs_on else
             "World A: no collect failures, no pickaxe wear, so no L2 can occur")
    fig.suptitle(f"Experiment 3: which label breaks the chains of each goal ({tag}; mean over "
                 f"the goal's chains)\n{world}. Error bar = sd over seeds (for small n mostly "
                 f"seeds whose tree learned a rule wrong). Labels under {SMALL}% are written "
                 f"above the bar.", fontsize=10, x=0.02, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.92))
    fig.savefig(path, dpi=130)
    plt.close(fig)


def validation(map_name) -> dict:
    """{chain: label} with the true rules in the world without any randomness (fixed layout, no
    knobs): one run is enough, it is always the same."""
    from env.world import Env, use_map
    from experiments.run import run_chain
    from diagnostics.label import label
    from learning.models import TrueModel
    use_map(map_name)
    out = {}
    for name, chain in CHAINS.items():
        env = Env(seed=0)
        out[name] = label(run_chain(env, chain, env.reset(), TrueModel()))[0]
    return out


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
    args = data.get("args", {})
    knobs_on = bool(args.get("collect_fail")) or args.get("durability", 10) != 10
    (out / f"{tag}.md").write_text(summary(data["real"], data["models"], tag, knobs_on,
                                           validation(a.map)) + "\n")
    plot(data["real"], data["models"], tag, out / f"{tag}.png", knobs_on)
    plot_l4(data["real"], data["models"], tag, out / f"{tag}_l4.png")
    print(f"experiment 3, {tag}: {len(data['real'])} seeds, models {data['models']} -> "
          f"{out / tag}.md / .png")


if __name__ == "__main__":
    main()
