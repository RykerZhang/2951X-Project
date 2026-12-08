"""When does L4 dominate? (H1, reported apart from the main results)

    python -m experiments.l4_conditions     # after experiments.fixes, knobs and l2_model

No new experiment: the tables come from runs already stored, plus one run per chain without
randomness (as the validation condition, experiments/failures.py) to name the handoff where a
chain breaks.

    1. A wrong model of the skills' effects. The planner's "declared" model believes that
       collecting leaves the agent where it was (skills/planner.py); its chains are not in the
       main results because they break even with the true rules. Their baseline runs in
       Experiment "fixes" (no fix: as Experiment 2, 10 seeds x 50 runs) against the main
       chains' runs in the same worlds and from the same models.
    2. A resource the skills share and use up at random: pickaxe wear. Experiment 4's
       durability settings (true rules) and the exact model of experiments/l2_model.py.

Output, in --out (default results/l4/):
    l4.md    the tables
    l4.png   % of runs per label, main vs declared chains, per world and model
"""
import argparse
import json
import statistics
from collections import Counter
from pathlib import Path

from env.world import Env, use_map
from experiments.fixes import chain_sets
from experiments.l2_model import events, chain_probs
from experiments.run import run_chain
from diagnostics.label import label
from learning.models import TrueModel
from skills.library import CHAINS, MAIN_CHAINS

KINDS = ("ok", "L1", "L2", "L2_detected", "L3_early", "L3_late", "L4", "other")
COLORS = {"ok": "#d9d9d9", "L1": "#257de0", "L2": "#f47230", "L2_detected": "#6a4ce2",
          "L3_early": "#00b894", "L3_late": "#f2a600", "L4": "#ee7fac", "other": "#008a17"}


def kind(key: str) -> str:
    """"L4_detected" -> "L4". L2_detected stays apart: I' refused a start that would have
    failed, so the skill never ran (an avoided risk, not a failure during execution)."""
    return key if key == "L2_detected" else key.removesuffix("_detected")


def shares(jobs, world, set_name, model) -> dict:
    """{kind: [% of runs per seed]} of the baseline runs (no fix)."""
    out = {k: [] for k in KINDS}
    for j in jobs:
        if j["world"] != world or j["set"] != set_name:
            continue
        runs = j["results"][model]["none"]["runs"]
        n = sum(runs.values())
        c = Counter()
        for key, v in runs.items():
            c[kind(key)] += v
        for k in KINDS:
            out[k].append(100 * c[k] / n)
    return out


def mean_sd(values) -> str:
    if not values:
        return "-"
    sd = statistics.stdev(values) if len(values) > 1 else 0.0
    return f"{statistics.mean(values):.1f} ± {sd:.1f}"


def where_declared() -> list:
    """[(chain, label, previous -> skill)] for the declared chains: one run each with the true
    rules and no randomness (on the current map; main() picks 20x20)."""
    out = []
    for name, chain in chain_sets()["declared"].items():
        env = Env(seed=0)
        lab, info = label(run_chain(env, chain, env.reset(), TrueModel()))
        pos = info.get("pos")
        out.append((name, lab, f"{chain[pos - 1]} -> {chain[pos]}" if pos else "-"))
    return out


def wear(knobs_path) -> tuple:
    """Experiment 4, true rules: per durability setting the mean % of L2 and of L4 over the
    main chains; and from the exact model the main chains with a worn-out L4 >= 50%."""
    rows = []
    if Path(knobs_path).exists():
        data = json.loads(Path(knobs_path).read_text())
        for name, st in data["settings"].items():
            if st["factor"] not in ("base", "durability"):
                continue
            c2 = c4 = n = 0
            for seed in data["results"][name]:
                for ch in MAIN_CHAINS:
                    e = seed["chains"]["true"][ch]
                    n += e["runs"]
                    for key, v in e["labels"].items():
                        k = kind(key.split("@")[0])
                        c2 += v * (k == "L2")
                        c4 += v * (k == "L4")
            rows.append((st["durability"], st["collect_fail"], 100 * c2 / n, 100 * c4 / n))
    rows.sort(key=lambda r: -r[0])
    evs = {ch: events(CHAINS[ch]) for ch in MAIN_CHAINS}
    heavy = []
    for D in (10, 9, 8, 7, 6):
        for ch in MAIN_CHAINS:
            l4 = sum(v for k, v in chain_probs(evs[ch], 0.2, D).items() if k[0] == "L4")
            if l4 >= 0.5:
                heavy.append((D, ch, 100 * l4))
    return rows, heavy


def summary(fixes, models, rows, heavy, where) -> str:
    jobs = fixes["jobs"]
    a = fixes["args"]
    lines = ["# When does L4 dominate?", "",
             "L4 is a handoff break: the previous skill ended well, but its end state is "
             "outside the next skill's true I. In the main results L4 is rare, so H1 is not "
             "supported. This report looks at two conditions under which L4 does become "
             "common. It is kept apart from the main results, and nothing new was run for it "
             "(see the docstring of experiments/l4_conditions.py).", "",
             "## 1. A wrong model of the skills' effects: the declared chains", "",
             f"These are the baseline runs of experiments/fixes.py, with no fix: {a['seeds']} "
             f"seeds x {a['runs']} runs of every chain. We compare the {len(MAIN_CHAINS)} main "
             f"chains with the {len(chain_sets()['declared'])} declared chains in the same "
             f"worlds and with the same models. Cells are % of runs per label, mean ± sd over "
             f"the seeds. L4 includes its _detected runs. L2_detected is kept apart from L2: I' "
             f"refused a start that would have failed, so the skill never ran.", ""]
    for world in ("A", "B"):
        lines += [f"### World {world}", "",
                  "| chains | model | " + " | ".join(KINDS) + " |",
                  "|---|---|" + "---|" * len(KINDS)]
        for set_name in ("main", "declared"):
            for m in models:
                sh = shares(jobs, world, set_name, m)
                lines.append(f"| {set_name} | {m} | " + " | ".join(mean_sd(sh[k]) for k in KINDS)
                             + " |")
        lines.append("")
    hand = Counter(w for _, lab, w in where if lab == "L4")
    lines += ["### Where the declared chains break (true rules, no randomness)", "",
              f"{sum(lab == 'L4' for _, lab, _ in where)} of the {len(where)} declared chains "
              f"break with L4, and {sum(lab == 'ok' for _, lab, _ in where)} succeed. The "
              f"handoffs where they break:", "",
              "| previous -> skill | chains | why |", "|---|---|---|"]
    def why(prev):
        if prev.startswith(("mine_", "get_")):
            return ("the workbench is not nearby. The planner believes collecting leaves the "
                    "agent where it was, but the agent walked to the resources")
        if prev == "place_furnace":
            return ("the agent is still at the mine, where it collected, and placed the "
                    "furnace there. The workbench is not nearby")
        return ""
    for w, n in hand.most_common():
        lines.append(f"| {w} | {n} | {why(w.split(' -> ')[0])} |")
    lines += ["", "## 2. A resource the skills share and use up at random: pickaxe wear", "",
              "These are Experiment 4's true-rule runs with collect_fail 0.2, averaged over the "
              "main chains. More wear makes L4 grow, because the pickaxe runs out between two "
              "skills. But L2, where it runs out during a skill, grows faster. On average, wear "
              "alone never makes L4 the most common break.", "",
              "| durability | collect_fail | L2 % | L4 % |", "|---|---|---|---|"]
    for D, p, l2, l4 in rows:
        lines.append(f"| {'no wear' if D >= 1000 else D} | {p} | {l2:.1f} | {l4:.1f} |")
    lines += ["", "Single chains are a different story: some break mostly or always at a "
              "handoff. The table lists the main chains whose worn-out L4 is at least 50% "
              "according to the exact model of experiments/l2_model.py, with collect_fail "
              "0.2.", "",
              "| durability | chain | P(worn-out L4) % |", "|---|---|---|"]
    for D, ch, v in heavy:
        lines.append(f"| {D} | {ch} | {v:.1f} |")
    if not heavy:
        lines.append("| - | none | - |")
    lines += ["", "These are the chains that mine stone and coal (6 + 2) back to back with one "
              "pickaxe. With a durability below 8, once the first of the two succeeds the "
              "second can never start. With exactly 8 it can start only if no swing failed.",
              ""]
    return "\n".join(lines)


def plot(fixes, models, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    jobs = fixes["jobs"]
    fig, axes = plt.subplots(1, 2, figsize=(10, 4), sharey=True)
    for ax, world in zip(axes, ("A", "B")):
        xs, labels = [], []
        for g, set_name in enumerate(("main", "declared")):
            for i, m in enumerate(models):
                x = g * (len(models) + 1) + i
                sh = shares(jobs, world, set_name, m)
                bottom = 0.0
                for k in KINDS[1:]:
                    h = statistics.mean(sh[k]) if sh[k] else 0.0
                    ax.bar(x, h, bottom=bottom, color=COLORS[k], width=0.75,
                           edgecolor="white", linewidth=1, label=k if x == 0 else None)
                    bottom += h
                xs.append(x)
                labels.append(m)
        ax.set_xticks(xs, labels, fontsize=7)
        tr = ax.get_xaxis_transform()
        ax.text((len(models) - 1) / 2, -0.25, "main chains", ha="center", fontsize=8, transform=tr)
        ax.text(len(models) + 1 + (len(models) - 1) / 2, -0.25, "declared chains", ha="center",
                fontsize=8, transform=tr)
        ax.set_title(f"world {world}", fontsize=9)
        ax.set_ylim(0, 100)
        ax.grid(axis="y", alpha=0.3)
        ax.set_axisbelow(True)
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
    axes[0].set_ylabel("% of runs that broke", fontsize=9)
    from matplotlib.patches import Patch
    fig.legend(handles=[Patch(color=COLORS[k], label=k) for k in KINDS[1:]], loc="upper left",
               bbox_to_anchor=(0.02, 0.88), fontsize=8, frameon=False, ncol=len(KINDS) - 1)
    fig.suptitle("When does L4 dominate? Baseline runs (no fix), same worlds and models.\n"
                 "The declared chains come from a planner with a wrong model of the skills' "
                 "effects (collecting leaves the agent where it was).", fontsize=10, x=0.02,
                 ha="left")
    fig.tight_layout(rect=(0, 0.06, 1, 0.84))
    fig.savefig(path, dpi=130)
    plt.close(fig)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--fixes", default="results/fixes/fixes.json")
    p.add_argument("--knobs", default="results/knobs/knobs.json")
    p.add_argument("--out", default="results/l4")
    a = p.parse_args()
    fixes = json.loads(Path(a.fixes).read_text())
    models = ["true"] + [f"n={n}" for n in fixes["args"]["ns"]]
    use_map("20x20")
    rows, heavy = wear(a.knobs)
    where = where_declared()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "l4.md").write_text(summary(fixes, models, rows, heavy, where))
    plot(fixes, models, out / "l4.png")
    print(f"l4 conditions -> {out}/l4.md / .png")


if __name__ == "__main__":
    main()
