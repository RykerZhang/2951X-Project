"""Per-skill report for the learned I' and T' (owned by the learning lane).

    python -m learning.report --n 200 --layout generated
    python -m learning.report --n 200 --layout generated --collect-fail 0.2 --map 40x40

Stage 0 of the proposal: trains one TreeModel, prints the learned rules, and checks every skill
on held-out real runs from ALL start-state distributions ("play", "chain", "random"), whichever
one the model was trained on. A model can look accurate on one distribution and still be wrong
on the states the chain hands to it, so read them all. The held-out worlds are never used for
training. The same seed and knobs give exactly the trees that experiments.run trains for that
seed.

The three checks of Stage 0:
    I' vs the true I     I["agree_true_I"]: how often I' says the same as the true I
    skill from valid     skill["success_in_I"]: of the held-out starts inside the true I, the
    states               fraction whose run reached the subgoal (1.0 without randomness)
    T' stops right       the T columns below

What the error columns mean for the chain (fractions of all held-out examples, so
acc + the two error columns = 1):
    false_accept   I' says "can start" but the real run fails     -> L2 or undetected L4
    false_reject   I' says "cannot start" but the run would work  -> L1
    false_done     T' says "done" but the subgoal is not reached  -> L3 early
    missed_done    the subgoal is reached but T' says "not done"  -> L3 late
"""
import argparse

from env.cli import add_world_args, apply_world_args, world_tag
from env.world import FEATURE_NAMES
from skills.library import SKILLS

from learning.data import collect, SOURCES
from learning.models import TreeModel

ERRORS = {"I": ("false_accept", "false_reject"), "T": ("false_done", "missed_done")}


def evaluate(model, data) -> dict:
    """Score the trees of `model` on `data` (the output of learning.data.collect).
    The truth is the label in the data: the outcome of the real run (I') or skill.subgoal (T').
    Returns {skill: {"I": {"n", "acc", "false_accept", "false_reject", "agree_true_I"},
                     "T": {"n", "acc", "false_done", "missed_done"},
                     "skill": {"n_in_I", "success_in_I"}}};
    a skill/kind without a tree or without data is left out."""
    threshold = {"I": model.p_start, "T": model.p_done}
    out = {}
    for name, d in data.items():
        for kind, (false_yes, false_no) in ERRORS.items():
            rows = d[kind]
            if not rows or name not in model.trees[kind]:
                continue
            says = [model.prob(kind, name, x) >= threshold[kind] for x, _ in rows]
            n = len(rows)
            out.setdefault(name, {})[kind] = {
                "n": n,
                "acc": sum(yes == bool(y) for yes, (_, y) in zip(says, rows)) / n,
                false_yes: sum(yes and not y for yes, (_, y) in zip(says, rows)) / n,
                false_no: sum(not yes and bool(y) for yes, (_, y) in zip(says, rows)) / n,
            }
            if kind == "I":
                true_I = [SKILLS[name].initiation(dict(zip(FEATURE_NAMES, x))) for x, _ in rows]
                out[name]["I"]["agree_true_I"] = sum(a == b for a, b in zip(says, true_I)) / n
                inside = [y for (_, y), t in zip(rows, true_I) if t]
                out[name]["skill"] = {"n_in_I": len(inside),
                                      "success_in_I": sum(inside) / len(inside) if inside
                                      else float("nan")}
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--n", type=int, default=200)
    p.add_argument("--source", choices=SOURCES, default="play")
    add_world_args(p)
    p.add_argument("--p-start", type=float, default=0.5)
    p.add_argument("--p-done", type=float, default=0.5)
    p.add_argument("--heldout", type=int, default=500, help="held-out runs per skill")
    a = p.parse_args()
    world = apply_world_args(a)

    model = TreeModel(seed=a.seed, n=a.n, source=a.source, p_start=a.p_start, p_done=a.p_done, **world)
    scores = {src: evaluate(model, collect(src, a.heldout, a.seed, split="heldout", **world))
              for src in SOURCES}

    print(f"TreeModel(seed={a.seed}, n={a.n}, source={a.source}, p_start={a.p_start}, "
          f"p_done={a.p_done}), worlds: {world_tag(a)}")
    for name, d in model.data.items():
        print(f"\n===== {name} =====")
        for kind, what in (("I", "runs succeeded"), ("T", "states with the subgoal reached")):
            rows = d[kind]
            if not rows:
                print(f"{kind}': no training data")
                continue
            share = sum(y for _, y in rows) / len(rows)
            print(f"{kind}' rules  (trained on {len(rows)} examples, {share:.0%} {what})")
            print(model.rules(kind, name), end="")
            for src in SOURCES:
                m = scores[src].get(name, {}).get(kind)
                if m:
                    print(f"  held-out {src:<6} " +
                          "  ".join(f"{k}={v}" if k == "n" else f"{k}={v:.2f}"
                                    for k, v in m.items()))
        for src in SOURCES:
            m = scores[src].get(name, {}).get("skill")
            if m:
                print(f"skill from valid states, held-out {src:<6} n_in_I={m['n_in_I']}  "
                      f"success_in_I={m['success_in_I']:.2f}")


if __name__ == "__main__":
    main()
