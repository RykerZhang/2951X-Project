"""The formal model of L2 (experiments/l2_model.py)."""
import json
from math import isclose

from experiments.l2_model import p_l2, events, chain_probs, measured, compare, summary
from skills.library import CHAINS, MAIN_CHAINS


def test_one_skill():
    assert p_l2(6, 6, 0.2) == 1 - 0.8 ** 6           # every swing must hit
    assert p_l2(10, 2, 0.0) == 0.0 and p_l2(10, 0, 0.5) == 0.0
    assert p_l2(7, 6, 0.2) < p_l2(6, 6, 0.2)          # more durability, fewer L2


def test_needs_of_a_chain():
    assert events(CHAINS["moves/iron_pickaxe#02"]) == [
        (2, "reset", None), (3, "mine", 6), (4, "mine", 2), (6, "reset", None),
        (7, "mine", 2), (10, "reset", None)]


def test_chain_probabilities_add_up_and_vanish_without_randomness():
    for ch in MAIN_CHAINS:
        evs = events(CHAINS[ch])
        for p, D in ((0.0, 10), (0.2, 10), (0.3, 6)):
            pr = chain_probs(evs, p, D)
            assert isclose(sum(pr.values()), 1.0)
        assert {k: v for k, v in chain_probs(evs, 0.0, 10).items() if v} == {"ok": 1.0}


def test_worn_out_l4_is_certain_when_d_cannot_cover_both_skills():
    """mine_stone needs 6 and mine_coal right after needs 2, no new pickaxe in between: with
    D = 6 the coal can never start once the stone succeeded."""
    pr = chain_probs(events(CHAINS["moves/iron_pickaxe#02"]), 0.2, 6)
    assert isclose(pr[("L4", 4)], 0.8 ** 6) and isclose(pr[("L2", 3)], 1 - 0.8 ** 6)


def test_measured_splits_worn_out_l4():
    seeds = [{ch: {"runs": 10, "labels": {"ok": 7, "L2@3": 1, "L4_detected@4": 2},
                   "l4_worn_out": {"L4_detected@4": 1}} for ch in MAIN_CHAINS}]
    m = measured(seeds)[MAIN_CHAINS[0]]
    assert m == {"runs": 10, "ok": 7, ("L2", 3): 1, ("L4w", 4): 1, ("L4o", 4): 1}
    rows = compare([("x", 0.2, 10, measured(seeds))], {ch: events(CHAINS[ch])
                                                      for ch in MAIN_CHAINS})
    assert len(rows) == len(MAIN_CHAINS) and "P(L2 | d, k)" in summary(rows, {
        ch: events(CHAINS[ch]) for ch in MAIN_CHAINS})
