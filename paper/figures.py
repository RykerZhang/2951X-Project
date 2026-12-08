"""The figures of the paper, drawn at their printed size for a two-column layout.

    python -m paper.figures            # after all experiments: writes paper/figures/fig*.pdf

Nothing is run here: every number comes from the stored results (results/**/*.json) through the
same functions the experiment scripts use for their own reports and figures, so a figure and its
report always agree. The figures in results/ stay as they are; these are only re-laid out for
print (no titles in the image, the caption says it; one font size; one color per label in every
figure).

    fig1  schematic: the world, a chain, and where L1-L4 break          (column width)
    fig2  failure labels, main vs declared chains, worlds A and B       (text width)
          results/l4/l4.png
    fig3  matrix prediction vs real chain success, world B, n=5         (column width)
          results/predict/generated+fail0.2.png, the n=5 row
    fig4  Experiment 4, main-chain success against each factor          (text width)
          results/knobs/knobs.png, the top row
    fig5  the L2 model against the measured runs                        (column width)
          results/l2/l2.png
"""
import argparse
import json
import statistics
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Patch, Rectangle

from env.world import use_map
from experiments.fixes import chain_sets
from experiments.knobs import chain_stats, NO_WEAR
from experiments.l2_model import compare, events, sources
from experiments.l4_conditions import shares
from experiments.predict import goal_of, mean, whole
from skills.library import CHAINS, MAIN_CHAINS

COL, TEXT = 3.35, 7.0                     # inches: one column, the full text width
INK, MUTED, GRID = "#222222", "#666666", "#e6e6e6"
# one color per label, in every figure (dataviz categorical slots 1-5, in order)
LABEL = {"L1": "#257de0", "L2": "#f47230", "L2_detected": "#6a4ce2", "L3_early": "#00b894",
         "L3_late": "#f2a600", "L4": "#ee7fac", "other": "#008a17"}
# the learned models: one blue ramp, light = little data (validated as an ordinal ramp);
# the true rules in black
MODEL = {"true": INK, "n=5": "#84b9f3", "n=20": "#338ced", "n=50": "#1b64be",
         "n=200": "#0e3d7e"}
PAIR = ("#257de0", "#f47230")             # two kinds of dots (slots 1, 2)

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman", "Times", "DejaVu Serif"],
    "font.size": 8, "axes.titlesize": 8, "axes.labelsize": 8, "xtick.labelsize": 7,
    "ytick.labelsize": 7, "legend.fontsize": 7, "axes.edgecolor": MUTED,
    "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED, "text.color": INK,
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
    "grid.color": GRID, "grid.linewidth": 0.6, "axes.axisbelow": True,
    "pdf.fonttype": 42, "savefig.dpi": 300, "mathtext.fontset": "stix",
})


def save(fig, out, name):
    fig.savefig(out / f"{name}.pdf", bbox_inches="tight", pad_inches=0.02,
                metadata={"CreationDate": None})          # same figure, same bytes
    fig.savefig(out / f"{name}.png", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)


# ---------------------------------------------------------------- fig 1: schematic

def box(ax, x, y, w, h, text, face="#ffffff", edge=MUTED, size=7, weight="normal"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.12",
                                facecolor=face, edgecolor=edge, linewidth=0.8))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=size,
            weight=weight)


def arrow(ax, a, b, color=MUTED, style="-|>", lw=0.9, ls="-"):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle=style, mutation_scale=7, color=color,
                                 linewidth=lw, linestyle=ls, shrinkA=0, shrinkB=0))


def tag(ax, x, y, name, text, ha="center"):
    """A label marker: colored chip with the label's name, a short explanation beside it."""
    ax.add_patch(FancyBboxPatch((x - 0.36, y - 0.17), 0.72, 0.34,
                                boxstyle="round,pad=0,rounding_size=0.08",
                                facecolor=LABEL.get(name, LABEL["L3_early"]),
                                edgecolor="none"))
    ax.text(x, y, name, ha="center", va="center", fontsize=6.5, color="white", weight="bold")
    if text:
        ax.text(x, y - 0.32, text, ha=ha, va="top", fontsize=6, color=INK, linespacing=1.1)


def fig1(out):
    fig, ax = plt.subplots(figsize=(COL, 2.45))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 7.15)
    ax.axis("off")

    # the world: three regions, west to east
    regions = (("forest", 0.0, 3.2, "#e3f1e0", "trees"),
               ("base", 3.2, 6.0, "#f4efe2", "workbench, furnace"),
               ("mine", 6.0, 10.0, "#e7e7ea", "stone, coal, iron"))
    for name, x0, x1, face, what in regions:
        ax.add_patch(Rectangle((x0, 5.75), x1 - x0, 1.35, facecolor=face, edgecolor="white",
                               linewidth=1.5))
        ax.text((x0 + x1) / 2, 6.8, name, ha="center", va="center", fontsize=7.5,
                weight="bold")
        ax.text((x0 + x1) / 2, 6.45, what, ha="center", va="center", fontsize=6,
                color=MUTED)
    # the agent's way through the chain: (1) mine stone, (2) walk back, (3) craft
    arrow(ax, (7.75, 6.0), (5.15, 6.0), color=INK, lw=0.8)
    for x, n in ((8.0, "1"), (6.45, "2"), (4.85, "3")):
        ax.add_patch(plt.Circle((x, 6.0), 0.2, facecolor="white", edgecolor=INK,
                                linewidth=0.7, zorder=4))
        ax.text(x, 6.0, n, ha="center", va="center", fontsize=5.8, zorder=5)

    # one chain: three options, each with its learned start test I' and stop test T'
    xs, w, y, h = (0.05, 3.6, 7.15), 2.7, 3.55, 1.55
    names = ("mine_stone", "walk_to_workbench", "make_stone_pickaxe")
    where = ("in the mine", "mine \u2192 base", "at the base")
    for x, name, place in zip(xs, names, where):
        box(ax, x, y, w, h, "")
        ax.text(x + w / 2, y + h - 0.3, name, ha="center", va="center", fontsize=5.6,
                weight="bold")
        n = str(xs.index(x) + 1)
        ax.add_patch(plt.Circle((x + 0.32, y + h - 0.74), 0.18, facecolor="white",
                                edgecolor=INK, linewidth=0.7, zorder=4))
        ax.text(x + 0.32, y + h - 0.74, n, ha="center", va="center", fontsize=5.5, zorder=5)
        ax.text(x + w / 2 + 0.15, y + h - 0.74, place, ha="center", va="center", fontsize=5.8,
                color=MUTED, style="italic")
        for gx, g in ((x + 0.08, "I\u2032"), (x + w - 0.58, "T\u2032")):
            ax.add_patch(Rectangle((gx, y + 0.1), 0.5, 0.5, facecolor="#efefef",
                                   edgecolor="none"))
            ax.text(gx + 0.25, y + 0.35, g, ha="center", va="center", fontsize=6.5)
        ax.text(x + w / 2, y + 0.35, "\u03c0", ha="center", va="center", fontsize=7,
                color=MUTED)
    for x0, x1 in zip(xs[:-1], xs[1:]):
        arrow(ax, (x0 + w, y + 0.35), (x1, y + 0.35), color=INK)
        tag(ax, (x0 + w + x1) / 2, y + 0.95, "L4", "")

    # where L1-L3 break: chips under the part of the option that fails
    for x, name in ((xs[1] + 0.33, "L1"), (xs[0] + w / 2, "L2"), (xs[2] + w - 0.33, "L3")):
        tag(ax, x, 2.8, name, "")
        arrow(ax, (x, 2.98), (x, y + 0.02), color=MUTED, lw=0.6)

    # what each label means
    lines = (("L1", "I\u2032 refuses a start that would have worked"),
             ("L2", "good start, but the run fails (e.g. the pickaxe breaks)"),
             ("L3", "T\u2032 stops the skill too early or too late"),
             ("L4", "the previous skill ended well, but its end state is\n"
                    "outside the next skill's true I (a handoff break)"))
    yy = 1.95
    for name, text in lines:
        tag(ax, 0.5, yy, name, "")
        ax.text(1.0, yy, text, ha="left", va="center" if "\n" not in text else "top",
                fontsize=6.3, linespacing=1.15,
                transform=ax.transData) if "\n" not in text else \
            ax.text(1.0, yy + 0.17, text, ha="left", va="top", fontsize=6.3,
                    linespacing=1.15)
        yy -= 0.52
    save(fig, out, "fig1")


# ---------------------------------------------------------------- fig 2: failure labels

def fig2(out, fixes_path):
    fixes = json.loads(Path(fixes_path).read_text())
    models = ["true"] + [f"n={n}" for n in fixes["args"]["ns"]]
    kinds = ["L1", "L2", "L2_detected", "L3_early", "L3_late", "L4", "other"]
    sh = {(w, st, m): shares(fixes["jobs"], w, st, m) for w in ("A", "B")
          for st in ("main", "declared") for m in models}
    used = [k for k in kinds if any(v[k] and statistics.mean(v[k]) > 0 for v in sh.values())]
    fig, axes = plt.subplots(1, 2, figsize=(TEXT, 2.15), sharey=True)
    for ax, world, title in zip(axes, ("A", "B"),
                                ("World A: layouts random, no collect failures",
                                 "World B: as A, plus collect failures (p = 0.2)")):
        ticks, ticklabels = [], []
        for g, set_name in enumerate(("main", "declared")):
            for i, m in enumerate(models):
                x = g * (len(models) + 1) + i
                one = sh[(world, set_name, m)]
                bottom = 0.0
                for k in used:
                    h = statistics.mean(one[k]) if one[k] else 0.0
                    if h > 0:
                        ax.bar(x, h, bottom=bottom, color=LABEL[k], width=0.72,
                               edgecolor="white", linewidth=0.8)
                    bottom += h
                # spread over the seeds: sd of the share of runs that broke
                per_seed = [sum(one[k][i] for k in kinds if one[k])
                            for i in range(len(one["L1"]))]
                sd = statistics.stdev(per_seed) if len(per_seed) > 1 else 0.0
                if sd > 0:
                    ax.errorbar(x, bottom, yerr=[[min(sd, bottom)], [sd]], fmt="none",
                                ecolor=INK, elinewidth=0.7, capsize=1.8)
                ax.text(x, bottom + sd + 1.5, f"{bottom:.1f}", ha="center", va="bottom",
                        fontsize=6, color=MUTED)
                ticks.append(x)
                ticklabels.append(m)
        ax.set_xticks(ticks, ticklabels)
        ax.tick_params(axis="x", length=0)
        ax.grid(axis="x", visible=False)
        tr = ax.get_xaxis_transform()
        for g, label in enumerate((f"main chains ({len(MAIN_CHAINS)})",
                                   f"declared chains ({len(chain_sets()['declared'])})")):
            ax.text(g * (len(models) + 1) + (len(models) - 1) / 2, -0.2, label, ha="center",
                    va="top", fontsize=7, transform=tr)
        ax.set_title(title, loc="left")
        ax.set_ylim(0, 115)
        ax.set_yticks(range(0, 101, 20))
        ax.set_xlim(-0.7, 2 * len(models) + 0.7)
    axes[0].set_ylabel("% of runs that broke")
    fig.legend(handles=[Patch(color=LABEL[k], label=k) for k in used], loc="lower center",
               bbox_to_anchor=(0.5, 1.0), ncol=len(used), frameon=False, handlelength=1.2)
    fig.tight_layout(w_pad=1.5)
    save(fig, out, "fig2")


# ---------------------------------------------------------------- fig 3: matrix vs chains

def fig3(out, predict_path, model="n=5"):
    data = json.loads(Path(predict_path).read_text())
    cv = data["curves"]
    fig, axes = plt.subplots(1, 2, figsize=(COL, 1.95), sharey=True)
    kinds = (("planner chains", "o", PAIR[0], lambda n: goal_of(n) != "v1"),
             ("hand-written chains", "s", PAIR[1], lambda n: goal_of(n) == "v1"))
    for ax, v, title in zip(axes, ("chain", "full"),
                            ("A from states met in chains", "A from random states in $I_A$")):
        ax.plot([0, 1], [0, 1], color="#9a9a9a", lw=0.8, ls=(0, (3, 2)), zorder=1)
        for label, marker, color, keep in kinds:
            names = [n for n in MAIN_CHAINS if keep(n)]
            ax.scatter([mean(whole(cv, model, n, v)) for n in names],
                       [mean(whole(cv, model, n, "real")) for n in names], s=16,
                       marker=marker, color=color, edgecolor="white", linewidth=0.6,
                       zorder=3, label=label)
        err = [mean(whole(cv, model, n, v)) - mean(whole(cv, model, n, "real"))
               for n in MAIN_CHAINS]
        ax.text(0.97, 0.04, f"mean error {statistics.mean(err):+.3f}".replace("-", "\u2212"),
                ha="right",
                va="bottom", fontsize=6.5, transform=ax.transAxes)
        ax.set_xlim(-0.03, 1.03)
        ax.set_ylim(-0.03, 1.03)
        ax.set_aspect("equal")
        ax.set_xticks([0, 0.5, 1])
        ax.set_yticks([0, 0.5, 1])
        ax.set_title(title, fontsize=7)
        ax.set_xlabel("predicted (product of cells)", fontsize=7)
    axes[0].set_ylabel("real chain success", fontsize=7)
    fig.legend(*axes[0].get_legend_handles_labels(), loc="lower center",
               bbox_to_anchor=(0.5, 0.98), ncol=2, frameon=False, handletextpad=0.2)
    fig.tight_layout(w_pad=0.8)
    save(fig, out, "fig3")


# ---------------------------------------------------------------- fig 4: Experiment 4

def fig4(out, knobs_path):
    data = json.loads(Path(knobs_path).read_text())
    sets, results = data["settings"], data["results"]
    models = ["true"] + [f"n={n}" for n in data["args"]["ns"]]
    fig, axes = plt.subplots(1, 3, figsize=(TEXT, 1.95), sharey=True)
    for ax, factor, title, xlabel in zip(
            axes, ("optimism", "collect_fail", "durability"),
            ("Optimism of I′", "Collect failures", "Pickaxe wear"),
            ("p_start of I′ (higher = more pessimistic)", "collect failure probability p",
             "pickaxe durability D (\u221e = no wear)")):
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
        for m in models:
            per = [[100 * v for v in chain_stats(results[n], m)["ok"]] for n in names]
            ok = [statistics.mean(v) for v in per]
            sd = [statistics.stdev(v) if len(v) > 1 else 0.0 for v in per]
            ax.fill_between(xs, [max(0, o - d) for o, d in zip(ok, sd)],
                            [min(100, o + d) for o, d in zip(ok, sd)], color=MODEL[m],
                            alpha=0.10 if m != "true" else 0.08, linewidth=0, zorder=1)
            ax.plot(xs, ok, color=MODEL[m], lw=1.4 if m != "true" else 1.2,
                    ls=(0, (4, 2)) if m == "true" else "-", marker="o", markersize=2.8,
                    label="true rules" if m == "true" else m, zorder=3 if m == "true" else 2)
        if factor == "durability":
            ax.invert_xaxis()                         # more wear to the right
            ax.set_xticks(xs, ["\u221e" if x == 11 else str(x) for x in xs])
        ax.set_title(title, loc="left")
        ax.set_xlabel(xlabel)
        ax.set_ylim(0, 102)
    axes[0].set_ylabel("main chains that succeed (%)")
    fig.legend(*axes[0].get_legend_handles_labels(), loc="lower center",
               bbox_to_anchor=(0.5, 1.0), ncol=len(models), frameon=False)
    fig.tight_layout(w_pad=1.2)
    save(fig, out, "fig4")


# ---------------------------------------------------------------- fig 5: the L2 model

def fig5(out, predict_dir, knobs_path):
    use_map("20x20")
    evs = {ch: events(CHAINS[ch]) for ch in MAIN_CHAINS}
    rows = compare(sources(predict_dir, knobs_path), evs)
    fig, axes = plt.subplots(1, 2, figsize=(COL, 1.95))
    groups = (("Experiment 2", "o", PAIR[0], lambda r: r["setting"].startswith("Exp 2")),
              ("Experiment 4", "^", PAIR[1], lambda r: r["setting"].startswith("Exp 4")))
    for ax, key, title in ((axes[0], "L2", "L2: runs out during a skill"),
                           (axes[1], "L4w", "worn-out L4: between skills")):
        top = 105
        ax.plot([0, top], [0, top], color="#9a9a9a", lw=0.8, ls=(0, (3, 2)), zorder=1)
        for label, marker, color, keep in groups:
            rs = [r for r in rows if keep(r)]
            ax.scatter([100 * r[key][0] for r in rs], [100 * r[key][1] for r in rs], s=11,
                       marker=marker, color=color, edgecolor="white", linewidth=0.5,
                       zorder=3, label=label, alpha=0.9)
        ax.set_xlim(-3, top)
        ax.set_ylim(-3, top)
        ax.set_aspect("equal")
        ax.set_xticks([0, 50, 100])
        ax.set_yticks([0, 50, 100])
        ax.set_title(title, fontsize=7)
        ax.set_xlabel("predicted (% of runs)", fontsize=7)
    axes[0].set_ylabel("measured (% of runs)", fontsize=7)
    fig.legend(*axes[0].get_legend_handles_labels(), loc="lower center",
               bbox_to_anchor=(0.5, 0.98), ncol=2, frameon=False, handletextpad=0.2)
    fig.tight_layout(w_pad=0.8)
    save(fig, out, "fig5")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", default="paper/figures")
    p.add_argument("--only", nargs="*", help="e.g. fig2 fig4")
    a = p.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    jobs = {"fig1": lambda: fig1(out),
            "fig2": lambda: fig2(out, "results/fixes/fixes.json"),
            "fig3": lambda: fig3(out, "results/predict/generated+fail0.2.json"),
            "fig4": lambda: fig4(out, "results/knobs/knobs.json"),
            "fig5": lambda: fig5(out, "results/predict", "results/knobs/knobs.json")}
    for name, job in jobs.items():
        if not a.only or name in a.only:
            job()
            print(f"{name} -> {out / name}.pdf / .png")


if __name__ == "__main__":
    main()
