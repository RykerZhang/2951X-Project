import random

import pytest

from env.world import Env, MAP, MAPS, nearby, features, use_map
from skills.library import SKILLS, CHAINS
from learning.models import TrueModel
from experiments.run import run_chain, in_D
from diagnostics.label import label


def test_validation_condition():
    """Validation condition: with true I/T and no randomness, every chain succeeds
    (L1-L3 must be 0)."""
    for chain in CHAINS.values():
        env = Env(seed=0)
        records = run_chain(env, chain, env.reset(), TrueModel())
        assert label(records)[0] == "ok", records


def test_each_skill_from_D_reaches_subgoal():
    """Every skill, started from a state in D with no randomness, always reaches its subgoal."""
    starts = {
        "get_wood": dict(pos=(1, 2)),
        "place_workbench": dict(pos=(4, 2), inventory={"wood": 2}),
        "walk_to_forest": dict(pos=(8, 2)),
        "walk_to_base": dict(pos=(1, 2)),
        "walk_to_mine": dict(pos=(4, 2)),
        "walk_to_workbench": dict(pos=(9, 4), inventory={"workbench": 1}),
        "walk_to_furnace": dict(pos=(0, 0), inventory={"furnace": 1}),
        "make_wood_pickaxe": dict(pos=(4, 2), inventory={"wood": 1, "workbench": 1}),
        "mine_stone": dict(pos=(6, 2), inventory={"wood_pickaxe": 1}),
        "mine_coal": dict(pos=(6, 0), inventory={"wood_pickaxe": 1}),
        "mine_iron": dict(pos=(9, 4), inventory={"stone_pickaxe": 1}),
        "make_stone_pickaxe": dict(pos=(5, 2), inventory={"wood": 1, "stone": 1,
                                                          "workbench": 1}),
        "place_furnace": dict(pos=(9, 0), inventory={"stone": 4}),
        "make_iron_pickaxe": dict(pos=(4, 2), inventory={"wood": 1, "coal": 1, "iron": 1,
                                                         "furnace": 1, "workbench": 1}),
    }
    assert set(starts) == set(SKILLS)                     # every skill has a test
    for name, kw in starts.items():
        env = Env(seed=0)
        s = env.reset(**kw)
        assert SKILLS[name].initiation(features(s)), name
        assert in_D(env, SKILLS[name], s), name


def test_wrong_pickaxe_tier_is_outside_I():
    """mine_iron with only a wood pickaxe: the world refuses, and so does the true I."""
    env = Env(seed=0)
    s = env.reset(pos=(7, 2), inventory={"wood_pickaxe": 1})
    assert not SKILLS["mine_iron"].initiation(features(s))
    assert not in_D(env, SKILLS["mine_iron"], s)


@pytest.mark.parametrize("name", list(MAPS))
def test_validation_condition_on_both_maps(name):
    use_map(name)
    for chain_name, chain in CHAINS.items():
        env = Env(seed=0)
        records = run_chain(env, chain, env.reset(), TrueModel())
        assert label(records)[0] == "ok", (name, chain_name, records)


def test_chain_lengths():
    assert {k: len(v) for k, v in CHAINS.items()} == \
        {"wood_pickaxe": 4, "stone": 6, "stone_pickaxe": 8, "furnace": 9, "iron_pickaxe": 14}


@pytest.mark.parametrize("name", list(MAPS))
def test_true_I_is_exactly_D_without_randomness(name):
    """The true I of every skill holds exactly where a run succeeds (D), in random states of
    generated worlds with no other randomness. The one gap f(s) cannot see: a station can only
    be placed on an empty cell."""
    from learning.data import random_state
    use_map(name)
    rng = random.Random(0)
    for i in range(150):
        env = Env(seed=i, layout="generated")
        s = random_state(env, rng)
        on_empty = s.pos not in s.resources and s.pos not in s.stations.values()
        for skill_name, skill in SKILLS.items():
            in_I, in_d = skill.initiation(features(s)), in_D(env, skill, s)
            if skill_name.startswith("place_") and not on_empty and not skill.subgoal(s):
                assert not in_d, (i, skill_name)
                continue
            assert in_I == in_d, (name, i, skill_name, features(s), s.pos)


# ---------- walking ----------

def test_walk_to_rejects_unknown_targets():
    from skills.library import WalkTo
    with pytest.raises(ValueError):
        WalkTo("tree")


def test_walk_to_workbench_ends_next_to_it_in_every_generated_world():
    """From anywhere, walking to the workbench ends on or next to it (no randomness in walking)."""
    skill, rng = SKILLS["walk_to_workbench"], random.Random(0)
    for seed in range(200):
        env = Env(seed=seed, layout="generated")
        s = env.reset(pos=(rng.randrange(MAP.width), rng.randrange(MAP.height)),
                      inventory={"workbench": 1})
        assert skill.initiation(features(s)) and in_D(env, skill, s), seed
        for t in range(MAP.max_steps):
            if skill.subgoal(s):
                break
            s, _ = env.step(s, skill.policy(s, t))
        assert nearby(s.pos, s.stations["workbench"]), seed


def test_walk_to_furnace_needs_a_furnace():
    env = Env(seed=0)
    skill = SKILLS["walk_to_furnace"]
    s = env.reset(pos=(0, 0))
    assert not skill.initiation(features(s)) and not in_D(env, skill, s)
