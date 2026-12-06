import random

import pytest

from env.world import Env, MAP, MAPS, nearby, features, use_map, reachable, NEIGHBOURS
from skills.library import SKILLS, CHAINS, V1_CHAINS, NOT_VALIDATED, MAIN_CHAINS
from skills.planner import GOALS
from learning.models import TrueModel
from learning.data import random_state
from experiments.run import run_chain, in_D
from diagnostics.label import label


@pytest.mark.parametrize("name", ["10x10", "20x20"])
def test_validation_condition(name):
    """The proposal's validation condition: with the true I/T and no randomness (fixed layout,
    no knobs) every main chain succeeds, and every goal is reached. The one chain kept apart
    (NOT_VALIDATED) fails, at a handoff, on the main map."""
    use_map(name)
    reached = set()
    for chain_name, chain in CHAINS.items():
        env = Env(seed=0)
        lab, _ = label(run_chain(env, chain, env.reset(), TrueModel()))
        if chain_name in NOT_VALIDATED:
            assert lab in ("ok", "L4"), (name, chain_name, lab)
            if name == "20x20":
                assert lab == "L4", chain_name
            continue
        assert lab == "ok", (name, chain_name, lab)
        if "#" in chain_name:
            reached.add(chain_name.split("/")[1].split("#")[0])
    assert set(GOALS) <= reached


def test_no_failure_but_l4_in_generated_worlds_with_true_rules():
    """The world never makes a run fail (env/world.py): with the true rules and no randomness,
    generated worlds give no L2 either."""
    use_map("20x20")
    for chain_name, chain in CHAINS.items():
        for seed in range(5):
            env = Env(seed=seed, layout="generated")
            lab, _ = label(run_chain(env, chain, env.reset(), TrueModel()))
            assert lab in ("ok", "L4"), (chain_name, seed, lab)


@pytest.mark.parametrize("name", ["10x10", "20x20"])
def test_true_I_is_exactly_D_without_randomness(name):
    """The true I of every skill holds exactly where a run succeeds (D), in random states of
    generated worlds with no other randomness. The one gap f(s) cannot see: a station can only
    be placed on a free neighbouring cell."""
    use_map(name)
    rng = random.Random(0)
    for i in range(60):
        env = Env(seed=i, layout="generated")
        s = random_state(env, rng)
        free = any((s.pos[0] + dx, s.pos[1] + dy) in reachable(s) for dx, dy in NEIGHBOURS)
        for skill_name, skill in SKILLS.items():
            in_I, in_d = skill.initiation(features(s)), in_D(env, skill, s)
            if skill_name.startswith("place_") and not free and not skill.subgoal(s):
                assert not in_d, (i, skill_name)
                continue
            assert in_I == in_d, (name, i, skill_name, features(s), s.pos)


def test_wrong_pickaxe_tier_is_outside_I():
    """mine_iron with only a wood pickaxe: the world refuses, and so does the true I."""
    env = Env(seed=0, layout="generated")
    s = env.reset(inventory={"wood_pickaxe": 1})
    iron = next(c for c, k in s.resources.items() if k == "iron")
    s.pos = next((iron[0] + dx, iron[1] + dy) for dx, dy in NEIGHBOURS
                 if (iron[0] + dx, iron[1] + dy) in reachable(s))
    assert not SKILLS["mine_iron"].initiation(features(s))
    assert not in_D(env, SKILLS["mine_iron"], s)


def test_skills_cover_the_tech_tree():
    assert set(SKILLS) == {
        "walk_to_forest", "walk_to_base", "walk_to_mine", "walk_to_workbench", "walk_to_furnace",
        "get_wood", "mine_stone", "mine_coal", "mine_iron", "place_workbench", "place_furnace",
        "make_wood_pickaxe", "make_stone_pickaxe", "make_iron_pickaxe", "make_wood_sword",
        "make_stone_sword", "make_iron_sword"}


def test_v1_chains_are_kept_as_controls():
    assert {k: len(v) for k, v in V1_CHAINS.items()} == \
        {"v1/wood_pickaxe": 4, "v1/stone": 6, "v1/stone_pickaxe": 8, "v1/furnace": 9,
         "v1/iron_pickaxe": 14}
    assert all(CHAINS[k] == v for k, v in V1_CHAINS.items())


# ---------- walking ----------

def test_walk_to_rejects_unknown_targets():
    from skills.library import WalkTo
    with pytest.raises(ValueError):
        WalkTo("tree")


def test_walk_to_workbench_ends_next_to_it_in_every_generated_world():
    """From anywhere reachable, walking to the workbench ends next to it, around obstacles."""
    skill, rng = SKILLS["walk_to_workbench"], random.Random(0)
    for seed in range(100):
        env = Env(seed=seed, layout="generated")
        s = env.reset(inventory={"workbench": 1})
        s.pos = rng.choice(sorted(reachable(s)))
        assert skill.initiation(features(s)) and in_D(env, skill, s), seed
        for t in range(MAP.max_steps):
            if skill.subgoal(s):
                break
            s, _ = env.step(s, skill.policy(s, t))
        assert nearby(s.pos, s.stations["workbench"]), seed


def test_walk_to_furnace_needs_a_furnace():
    env = Env(seed=0)
    skill = SKILLS["walk_to_furnace"]
    s = env.reset()
    assert not skill.initiation(features(s)) and not in_D(env, skill, s)


def test_collecting_moves_the_agent_and_uses_up_cells():
    """What collecting does but does not declare: it walks, and the cells are gone afterwards."""
    env = Env(seed=0, layout="generated")
    s0 = env.reset()
    s, skill = s0, SKILLS["get_wood"]
    for t in range(MAP.max_steps):
        if skill.subgoal(s):
            break
        s, _ = env.step(s, skill.policy(s, t))
    assert s.inventory["wood"] == 8 and s.pos != s0.pos
    assert sum(k == "tree" for k in s0.resources.values()) - \
        sum(k == "tree" for k in s.resources.values()) == 8


def test_placing_never_walls_the_agent_in():
    """The agent stands at the end of a 1-wide tunnel: every free neighbouring cell would wall
    something off, so the placing skill first walks out, then places without walling anything
    off."""
    use_map("10x10")
    env = Env(seed=0)
    s = env.reset(inventory={"wood": 2})
    corridor = {(x, 0) for x in range(5)}
    open_ground = {(x, y) for x in range(5, MAP.width) for y in range(MAP.height)}
    s.resources = {(x, y): "stone" for x in range(MAP.width) for y in range(MAP.height)
                   if (x, y) not in corridor | open_ground}
    s.stations, s.pos = {}, (0, 0)
    before = reachable(s)
    skill = SKILLS["place_workbench"]
    assert skill.initiation(features(s))
    for t in range(MAP.max_steps):
        if skill.subgoal(s):
            break
        s, _ = env.step(s, skill.policy(s, t))
    assert skill.subgoal(s)
    assert reachable(s) == before - {s.stations["workbench"]}
