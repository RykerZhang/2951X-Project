"""A formal account of L2 (the professor's comment on the proposal: "a bit of a formal
articulation of how failures in the middle of skill execution happen").

    python -m experiments.l2_model          # after experiments.predict and experiments.knobs

No new runs: the model's numbers are computed exactly, and compared with the true-rule runs
already stored by Experiment 2 (results/predict/<world>.json) and Experiment 4
(results/knobs/knobs.json).

The model
---------
An option o = (I, pi, beta) fails in the middle of its execution (L2) when it starts inside its
initiation set, s0 in I, but pi does not reach the subgoal: P(L2 | s0) = 1 - P(pi reaches
beta | s0, s0 in I) > 0. With the true rules this needs randomness in the transitions; in this
world there is exactly one source of it, and one resource it eats:

    collect failures   every collect action fails with probability p   (Env collect_fail)
    pickaxe wear       every mining action costs 1 durability, failed or not; a new pickaxe
                       has D (Env pickaxe_durability); crafting any pickaxe resets it to D

A failed collect only costs a retry (the cell is still there), so time is never the problem;
the pickaxe is. A mining skill that still needs k items starts inside its I iff it has a
pickaxe with durability d >= k (skills/library.py, CollectNearest.initiation). It reaches its
subgoal iff its k-th successful swing comes within d swings:

    P(L2 | d, k) = P(Binomial(d, 1 - p) < k)

and if it succeeds after N swings, N ~ NegativeBinomial(k, 1 - p) cut at d:
P(N = n) = C(n - 1, k - 1) (1 - p)^k p^(n - k), n = k .. d, and it leaves durability d - N.
That leftover is the start state of the next mining skill, which needs d - N >= k' to start:

    P(L4 at the next mining skill) = P(d - N < k')        (a worn-out pickaxe, see predict.py)

So L2 and the worn-out L4 have one cause and differ only in WHEN the pickaxe runs out: during a
skill (L2) or between two skills (L4). Along a chain, skills that do not mine leave d alone and
crafting a pickaxe resets it to D, so the durability is a Markov chain over 0..D; pushing its
distribution through the chain's mining skills gives, exactly, P(L2 at skill i), P(L4 at skill
i) and P(chain ok) for any p and D. The needs k of a chain are fixed by the chain itself (the
inventory is deterministic once every skill succeeds), so they are read off one run of the
chain without randomness.

What the model leaves out: failures that are not caused by the randomness knobs. With the true
rules there is one: a rare L4 after place_furnace (the placement walk, see failures.md), which
also happens with p = 0. It is reported apart.

Output, in --out (default results/l2/):
    l2.md    the formulas, P(L2 | d, k), and the model against the stored runs
    l2.png   predicted vs measured P(L2) and P(worn-out L4), one dot per chain and setting
"""
import argparse
import json
from collections import defaultdict
from math import comb
from pathlib import Path

from env.world import Env, PICKAXES, features, use_map
from experiments.run import run_chain
from learning.models import TrueModel
from skills.library import CHAINS, MAIN_CHAINS, SKILLS, CollectNearest, Make


def p_l2(d: int, k: int, p: float) -> float:
    """P(L2 | a mining skill starts with durability d >= k and needs k items)."""
    if k <= 0:
        return 0.0
    q = 1 - p
    return max(0.0, 1 - sum(comb(n - 1, k - 1) * q ** k * p ** (n - k) for n in range(k, d + 1)))


def events(chain) -> list:
    """[(position, "mine", k) | (position, "reset", None)] for one chain: what each skill does
    to the durability, read off one run with the true rules and no randomness."""
    env = Env(seed=0)                                      # fixed layout, no knobs
    records = run_chain(env, chain, env.reset(), TrueModel())
    if len(records) != len(chain) or any(r["outcome"] != "ok" for r in records):
        raise ValueError(f"{chain}: does not succeed without randomness")
    out = []
    for i, (name, r) in enumerate(zip(chain, records)):
        sk = SKILLS[name]
        if isinstance(sk, CollectNearest) and sk.tool:
            out.append((i, "mine", sk.count - r["features"][sk.item]))
        elif isinstance(sk, Make) and sk.item in PICKAXES:
            out.append((i, "reset", None))
    return out


def chain_probs(evs, p: float, D: int) -> dict:
    """{"ok": P, ("L2", i): P, ("L4", i): P}: the exact break probabilities of a chain with the
    true rules, when only the randomness knobs (p, D) can make it fail."""
    q = 1 - p
    dist = {None: 1.0}                                     # durability; None = no pickaxe yet
    out = defaultdict(float)
    for pos, kind, k in evs:
        if kind == "reset":
            dist = {D: sum(dist.values())}
            continue
        if k <= 0:
            continue
        new = defaultdict(float)
        for d, m in dist.items():
            if d is None or d < k:                         # cannot start: worn-out pickaxe
                out[("L4", pos)] += m
                continue
            ok = 0.0
            for n in range(k, d + 1):
                pn = comb(n - 1, k - 1) * q ** k * p ** (n - k)
                new[d - n] += m * pn
                ok += pn
            out[("L2", pos)] += m * max(0.0, 1 - ok)        # no -0 from rounding
        dist = new
    out["ok"] = sum(dist.values())
    return dict(out)


def measured(seeds_chains) -> dict:
    """Stored true-rule runs of one setting -> {chain: {"runs", "ok", ("L2", i), ("L4w", i),
    ("L4o", i)}} summed over the seeds; L4w = worn-out L4, L4o = any other L4."""
    out = {}
    for ch in MAIN_CHAINS:
        c = defaultdict(int)
        for seed in seeds_chains:
            e = seed[ch]
            c["runs"] += e["runs"]
            worn = defaultdict(int)
            for key, n in e.get("l4_worn_out", {}).items():
                worn[int(key.split("@")[1])] += n
            for key, n in e["labels"].items():
                if key == "ok":
                    c["ok"] += n
                    continue
                kind, pos = key.split("@")
                kind, pos = kind.removesuffix("_detected"), int(pos)
                if kind == "L4":
                    w = min(n, worn[pos])
                    c[("L4w", pos)] += w
                    c[("L4o", pos)] += n - w
                else:
                    c[(kind, pos)] += n
        out[ch] = dict(c)
    return out


def sources(predict_dir, knobs_path) -> list:
    """[(name, p, D, {chain: measured})] for every stored setting with generated layouts."""
    out = []
    for path in sorted(Path(predict_dir).glob("*.json")):
        data = json.loads(path.read_text())
        a = data["args"]
        out.append((f"Exp 2 {path.stem}", a["collect_fail"], a["durability"],
                    measured([r["true"] for r in data["real"]])))
    if Path(knobs_path).exists():
        data = json.loads(Path(knobs_path).read_text())
        for name, st in data["settings"].items():
            if st["layout"] != "generated" or st["factor"] == "optimism":
                continue                           # the model needs no layout; I' is no knob
            out.append((f"Exp 4 {name}", st["collect_fail"], st["durability"],
                        measured([r["chains"]["true"] for r in data["results"][name]])))
    return out


def compare(srcs, evs) -> list:
    """One row per (setting, chain): predicted and measured P(ok), P(L2), P(worn-out L4), and
    the measured L4 the model leaves out."""
    rows = []
    for name, p, D, meas in srcs:
        for ch in MAIN_CHAINS:
            pr, m = chain_probs(evs[ch], p, D), meas[ch]
            n = m["runs"]
            rows.append({
                "setting": name, "p": p, "D": D, "chain": ch, "runs": n,
                "ok": (pr["ok"], m.get("ok", 0) / n),
                "L2": (sum(v for k, v in pr.items() if k[0] == "L2"),
                       sum(v for k, v in m.items() if k[0] == "L2") / n),
                "L4w": (sum(v for k, v in pr.items() if k[0] == "L4"),
                        sum(v for k, v in m.items() if k[0] == "L4w") / n),
                "L4o": sum(v for k, v in m.items() if k[0] == "L4o") / n,
                "other": sum(v for k, v in m.items() if k[0] not in ("L2", "L4w", "L4o")) / n,
                "pos": {k: (pr.get(k, 0.0), m.get(("L4w" if k[0] == "L4" else k[0], k[1]), 0) / n)
                        for k in pr if k != "ok"},
            })
    return rows


def summary(rows, evs) -> str:
    lines = ["# A formal account of L2 (and of the worn-out L4)", "",
             "The model is in experiments/l2_model.py. With the true rules there is only one "
             "source of randomness: a collect fails with probability p. Every mining action, "
             "failed or not, costs 1 pickaxe durability, and a new pickaxe has D. A mining "
             "skill that still needs k items starts inside its I exactly when its durability d "
             "is at least k. It then fails (L2) with probability", "",
             "    P(L2 | d, k) = P(Binomial(d, 1 - p) < k)", "",
             "If it succeeds, the number of swings it took follows NegativeBinomial(k, 1 - p), "
             "cut at d. Whatever durability is left is where the next mining skill starts. If "
             "that is below the next skill's own k, the next skill cannot start, which is an "
             "L4 with a worn-out pickaxe.", "",
             "So L2 and the worn-out L4 have one cause, the pickaxe running out. The only "
             "difference is when it runs out: during a skill (L2) or between two skills (L4). "
             "Pushing the durability distribution through a chain gives the exact probability "
             "of both at every skill, for any p and D.", "",
             "## P(L2 | d, k): one mining skill", "",
             "Rows are the durability d at the start. Columns are the items still needed, k, "
             "and the failure probability p. A '·' means d < k: the start is outside I, so it "
             "would be an L4, not an L2.", ""]
    ks, ps = (2, 6), (0.05, 0.1, 0.2, 0.3)
    lines += ["| d | " + " | ".join(f"k={k}, p={p}" for k in ks for p in ps) + " |",
              "|---|" + "---|" * (len(ks) * len(ps))]
    for d in range(1, 11):
        lines.append(f"| {d} | " + " | ".join(
            "·" if d < k else f"{100 * p_l2(d, k, p):.1f}%" for k in ks for p in ps) + " |")
    lines += ["", "## The needs of the main chains", "",
              "For each chain: how many items (k) each mining skill still needs, and at which "
              "positions a new pickaxe is made, which resets the durability to D. Read off one "
              "run without randomness.", "",
              "| chain | mining skills (position: skill k) | new pickaxe at |", "|---|---|---|"]
    for ch in MAIN_CHAINS:
        mine = ", ".join(f"{i}: {CHAINS[ch][i]} {k}" for i, kind, k in evs[ch] if kind == "mine")
        reset = ", ".join(str(i) for i, kind, _ in evs[ch] if kind == "reset")
        lines.append(f"| {ch} | {mine or '-'} | {reset or '-'} |")

    lines += ["", "## The model against the stored true-rule runs", "",
              "We compare the model with every stored setting that has generated layouts: all "
              "runs of Experiment 2, and the true-rule runs of Experiment 4. Values are means "
              "over the main chains, in % of runs, written as predicted / measured.", "",
              "\"other L4\" is L4 that the model does not cover, meaning L4 not caused by a "
              "worn-out pickaxe. With the true rules there is one such case: a rare L4 after "
              "place_furnace. When no neighbouring cell can take the furnace without walling "
              "something off, the skill first walks to a cell that has one, so the agent may "
              "no longer be next to the workbench. The measured ok is lower by this amount. \"max abs. error\" is the "
              "largest difference over the main chains in L2 and in worn-out L4, the two things "
              "the model predicts, in percentage points. \"± 2 se\" is twice the largest "
              "binomial standard error of a measured cell, which is how far measured values "
              "scatter by chance with this many runs. The two maxima can come from different "
              "chains, so they are only a rough check.", "",
              "The last column is the check chain by chain: the number of main chains whose "
              "measured value is within 2 binomial standard errors of the prediction, with the "
              "standard error computed from the predicted probability and the runs per chain. "
              "Every chain passes for L2 in every setting. For the worn-out L4, the chains that "
              "miss are always iron chains (pickaxe and sword share the same prefix, so they come "
              "in pairs), and the model predicts too low there. The largest gap is 1.75 "
              "percentage points (collect_fail 0.1, chains #02); all others are under 1 point, "
              "often 1 run in 500 against a predicted 0.01-0.1%, where a normal-approximation "
              "band is too narrow to mean much. The main settings (Experiment 2, 2000-6000 "
              "runs per chain) pass for every chain. Read this column as a description, not as "
              "independent tests: chains that share a prefix come in pairs.", "",
              "| setting | p | D | runs per chain | ok | L2 | worn-out L4 | other L4 | "
              "max abs. error | ± 2 se | chains within 2 se (L2 / worn-out L4) |",
              "|---|---|---|---|---|---|---|---|---|---|---|"]
    by = defaultdict(list)
    for r in rows:
        by[r["setting"]].append(r)
    for name, rs in sorted(by.items(), key=lambda kv: (kv[0].startswith("Exp 4"),
                                                       kv[1][0]["p"], -kv[1][0]["D"], kv[0])):
        def avg(key, i):
            return 100 * sum(r[key][i] for r in rs) / len(rs)
        err = max(abs(r[k][0] - r[k][1]) for r in rs for k in ("L2", "L4w"))
        se = max(2 * (r[k][1] * (1 - r[k][1]) / r["runs"]) ** 0.5
                 for r in rs for k in ("L2", "L4w"))
        within = [sum(abs(r[k][0] - r[k][1]) <= 2 * (r[k][0] * (1 - r[k][0]) / r["runs"]) ** 0.5
                      + 1e-12 for r in rs) for k in ("L2", "L4w")]
        lines.append(f"| {name} | {rs[0]['p']} | {rs[0]['D']} | {rs[0]['runs']} | "
                     f"{avg('ok', 0):.1f} / {avg('ok', 1):.1f} | {avg('L2', 0):.1f} / "
                     f"{avg('L2', 1):.1f} | {avg('L4w', 0):.1f} / {avg('L4w', 1):.1f} | "
                     f"{100 * sum(r['L4o'] for r in rs) / len(rs):.2f} | {100 * err:.1f} | "
                     f"{100 * se:.1f} | {within[0]}/{len(rs)} / {within[1]}/{len(rs)} |")
    return "\n".join(lines) + "\n"


def plot(rows, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 2, figsize=(9, 4.4))
    settings = sorted({r["setting"] for r in rows})
    cmap = plt.get_cmap("tab20")
    for ax, key, title in ((axes[0], "L2", "L2 (pickaxe runs out during a skill)"),
                           (axes[1], "L4w", "worn-out L4 (runs out between skills)")):
        top = max(max(r[key]) for r in rows) * 100 * 1.05
        ax.plot([0, top], [0, top], "--", color="#999999", linewidth=1)
        for i, s in enumerate(settings):
            rs = [r for r in rows if r["setting"] == s]
            ax.scatter([100 * r[key][0] for r in rs], [100 * r[key][1] for r in rs], s=12,
                       color=cmap(i % 20), label=s)
        ax.set_xlabel("predicted by the model (% of runs)", fontsize=8)
        ax.set_ylabel("measured, true rules (% of runs)", fontsize=8)
        ax.set_title(title, fontsize=9)
        ax.grid(alpha=0.3)
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
    axes[1].legend(fontsize=6, frameon=False, loc="upper left", bbox_to_anchor=(1.02, 1))
    fig.suptitle("Formal model of L2 vs the stored runs: one dot per main chain and setting",
                 fontsize=10, x=0.02, ha="left")
    fig.tight_layout()
    fig.savefig(path, dpi=130)
    plt.close(fig)


def main():
    pa = argparse.ArgumentParser()
    pa.add_argument("--predict", default="results/predict")
    pa.add_argument("--knobs", default="results/knobs/knobs.json")
    pa.add_argument("--out", default="results/l2")
    a = pa.parse_args()
    use_map("20x20")
    evs = {ch: events(CHAINS[ch]) for ch in MAIN_CHAINS}
    srcs = sources(a.predict, a.knobs)       # p = 0 too: there the model must say 0
    rows = compare(srcs, evs)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "l2.md").write_text(summary(rows, evs))
    plot(rows, out / "l2.png")
    print(f"l2 model: {len(srcs)} settings x {len(MAIN_CHAINS)} chains -> {out}/l2.md / .png")


if __name__ == "__main__":
    main()
