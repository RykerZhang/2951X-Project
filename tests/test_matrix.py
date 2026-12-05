"""Experiment 1 runner (experiments/matrix.py)."""
import copy
import json
import random
import subprocess
import sys

import pytest

pytest.importorskip("sklearn")

from env.world import features
from experiments.matrix import (PAIRS, FULL_PAIRS, FULL_SKILLS, StartA, start_states,
                                full_start_states, pair_runs, failure)
from experiments.run import run_chain
from learning.models import TrueModel
from skills.library import SKILLS, CHAINS


def test_pairs_are_exactly_the_neighbours_in_the_chains():
    expected = {(c[i], c[i + 1]) for c in CHAINS.values() for i in range(len(c) - 1)}
    assert set(PAIRS) == expected and len(PAIRS) == len(expected)


def test_start_states_are_inside_the_true_I_of_A_and_reproducible():
    world = dict(layout="generated")
    starts = start_states("walk_to_mine", "mine_iron", 0, 15, world)
    assert len(starts) == 15
    assert all(SKILLS["walk_to_mine"].initiation(features(s)) for _, s in starts)
    # played toward the place before mine_iron: the stone pickaxe is already made
    assert all(s.inventory.get("stone_pickaxe", 0) for _, s in starts)
    again = start_states("walk_to_mine", "mine_iron", 0, 15, world)
    assert [repr(s) for _, s in starts] == [repr(s) for _, s in again]


def test_full_matrix_covers_every_ordered_pair_of_the_chain_skills():
    used = {name for chain in CHAINS.values() for name in chain}
    assert set(FULL_SKILLS) == used
    assert len(FULL_PAIRS) == len(used) * (len(used) - 1)
    assert set(PAIRS) <= set(FULL_PAIRS)


def test_full_start_states_come_from_any_use_of_A():
    """walk_to_mine is also used on the way to mine stone, before any stone pickaxe exists:
    the full matrix keeps those starts (the chain version does not)."""
    world = dict(layout="generated")
    starts = full_start_states("walk_to_mine", 0, 40, world)
    assert len(starts) == 40
    assert all(SKILLS["walk_to_mine"].initiation(features(s)) for _, s in starts)
    assert {bool(s.inventory.get("stone_pickaxe", 0)) for _, s in starts} == {True, False}
    again = full_start_states("walk_to_mine", 0, 40, world)
    assert [repr(s) for _, s in starts] == [repr(s) for _, s in again]


def test_pair_runs_match_running_the_two_skills_as_a_chain():
    """Running A once and then each B on a copy gives the same outcome and label as running
    the chain [A, B], in a world with randomness."""
    world = dict(layout="generated", collect_fail=0.2, pickaxe_durability=8)
    rng = random.Random(0)
    model = TrueModel()
    for a in ("mine_stone", "walk_to_workbench", "make_stone_pickaxe"):
        for env, s in full_start_states(a, 1, 25, world):
            bs = [b for b in FULL_SKILLS if b != a]
            a_ok, res = pair_runs(copy.deepcopy(env), copy.deepcopy(s), a, bs, model)
            for b in rng.sample(bs, 3):
                recs = run_chain(copy.deepcopy(env), [a, b], copy.deepcopy(s), StartA(model, a))
                if not a_ok:
                    assert recs[0]["outcome"] != "ok" and res == failure(recs)
                elif res[b] == "done":
                    assert SKILLS[b].subgoal(_end_of_a(env, s, a, model))
                elif len(recs) == 2 and recs[1]["outcome"] == "ok":
                    assert res[b] == "ok", (a, b)
                else:
                    assert res[b] == failure(recs), (a, b)


def _end_of_a(env, s, a, model):
    from experiments.run import extend_chain
    return extend_chain(copy.deepcopy(env), [a], copy.deepcopy(s), StartA(model, a), [], None)[1]


def test_b_with_nothing_to_do_is_counted_apart():
    """After walk_to_mine the wood pickaxe is already in the bag: make_wood_pickaxe is "done",
    not run, and not part of the cell. (Main map: on the tiny test map, extra collecting in the
    play detours can use up the few stones there are.)"""
    from env.world import use_map
    use_map("20x20")
    world = dict(layout="generated")
    for env, s in full_start_states("walk_to_mine", 0, 10, world):
        a_ok, res = pair_runs(copy.deepcopy(env), copy.deepcopy(s), "walk_to_mine",
                              ["make_wood_pickaxe", "mine_stone"], TrueModel())
        assert a_ok and res["make_wood_pickaxe"] == "done" and res["mine_stone"] in ("ok", "done")


def test_matrix_writes_json_and_summary(tmp_path):
    subprocess.run([sys.executable, "-m", "experiments.matrix", "--map", "10x10",
                    "--layout", "generated", "--seeds", "2", "--ns", "5", "--starts", "5",
                    "--workers", "2", "--out", str(tmp_path)], check=True)
    data = json.loads((tmp_path / "generated+map10x10.json").read_text())
    for version in ("chain", "full"):
        cell = data["results"][0][version]["true"]["get_wood->walk_to_base"]
        assert cell["starts"] == 5 and 0 <= cell["b_ok"] <= cell["a_ok"] <= 5
        assert set(data["results"][1][version]) == {"true", "n=5"}
    assert len(data["results"][0]["full"]["true"]) == len(FULL_PAIRS)
    md = (tmp_path / "generated+map10x10.md").read_text()
    assert "## Full matrix: P(B ok | A ok)" in md and "chain version vs full matrix" in md
