"""Tests for the world v2 (world owner). Only primitive actions are used here, never skills.
Most tests build a small state by hand (see world()), on the 10x10 test map unless a test
switches maps with use_map()."""
import pytest

from env.world import (Env, State, Craft, Move, Collect, features, FEATURE_NAMES, MAP, MAPS,
                       region, use_map, pickaxe_tier, reachable, walkable, TECH_TREE_TOTAL,
                       NEIGHBOURS, INVENTORY_CAP, Map)

# 10x10 test map regions used by the hand-built states: forest 0-3, base 4-5, mine 6-9
REGIONS = {"forest": range(0, 4), "base": range(4, 6), "mine": range(6, 10)}
BENCH = {"workbench": 1}


def world(pos=(5, 5), resources=None, stations=None, inventory=None, durability=None):
    inv = dict(inventory or {})
    dur = durability if durability is not None else \
        ({"pickaxe": 10} if pickaxe_tier(inv) else {})
    return State(pos, inv, dur, dict(stations or {}), dict(resources or {}), REGIONS)


def do(env, s, a, times=1):
    for _ in range(times):
        s, ok = env.step(s, a)
        assert ok, (a, s)
    return s


E, W, S_, N = (Collect(1, 0), Collect(-1, 0), Collect(0, 1), Collect(0, -1))


# ---------- walking ----------

def test_cannot_walk_off_map():
    env = Env(seed=0)
    _, ok = env.step(world(pos=(0, 0)), Move(-1, 0))
    assert ok is False


def test_only_empty_ground_can_be_walked_on():
    env = Env(seed=0)
    for blocker in ({"resources": {(6, 5): "tree"}}, {"resources": {(6, 5): "stone"}},
                    {"stations": {"workbench": (6, 5)}, "inventory": BENCH}):
        _, ok = env.step(world(**blocker), Move(1, 0))
        assert ok is False, blocker
    s, ok = env.step(world(), Move(1, 0))
    assert ok and s.pos == (6, 5)


def test_moves_are_one_step_to_a_neighbour():
    env = Env(seed=0)
    for a in (Move(2, 0), Move(1, 1), Move(0, 0)):
        _, ok = env.step(world(), a)
        assert ok is False, a


def test_step_does_not_modify_its_input():
    env = Env(seed=0)
    s = world(resources={(6, 5): "tree"})
    before = repr(s)
    env.step(s, E)
    env.step(s, Move(0, 1))
    assert repr(s) == before


# ---------- collecting ----------

def test_collect_acts_on_a_neighbouring_cell_only():
    env = Env(seed=0)
    s = world(resources={(7, 5): "tree"})
    for a in (Collect(2, 0), Collect(0, 0), E):                  # (6, 5) is empty
        _, ok = env.step(s, a)
        assert ok is False, a
    s2, ok = env.step(world(resources={(5, 4): "tree"}), N)
    assert ok and s2.inventory["wood"] == 1


def test_a_collected_cell_is_used_up_as_in_crafter():
    env = Env(seed=0)
    s = do(env, world(resources={(6, 5): "tree"}), E)
    assert (6, 5) not in s.resources and walkable(s, (6, 5))
    _, ok = env.step(s, E)
    assert ok is False


def test_trees_need_no_tool():
    env = Env(seed=0)
    s = do(env, world(resources={(6, 5): "tree"}), E)
    assert s.inventory == {"wood": 1}


def test_inventory_holds_at_most_nine_of_an_item():
    env = Env(seed=0)
    s = do(env, world(resources={(6, 5): "tree"}, inventory={"wood": INVENTORY_CAP}), E)
    assert s.inventory["wood"] == INVENTORY_CAP == 9


@pytest.mark.parametrize("kind", ["stone", "coal"])
def test_stone_and_coal_need_a_wood_pickaxe(kind):
    env = Env(seed=0)
    _, ok = env.step(world(resources={(6, 5): kind}), E)
    assert ok is False
    s, ok = env.step(world(resources={(6, 5): kind}, inventory={"wood_pickaxe": 1}), E)
    assert ok and s.inventory[kind] == 1


def test_iron_needs_a_stone_pickaxe():
    env = Env(seed=0)
    _, ok = env.step(world(resources={(6, 5): "iron"}, inventory={"wood_pickaxe": 1}), E)
    assert ok is False
    s, ok = env.step(world(resources={(6, 5): "iron"}, inventory={"stone_pickaxe": 1}), E)
    assert ok and s.inventory["iron"] == 1


def test_a_better_pickaxe_also_works():
    env = Env(seed=0)
    for kind in ("stone", "iron"):
        _, ok = env.step(world(resources={(6, 5): kind}, inventory={"iron_pickaxe": 1}), E)
        assert ok, kind


def test_pickaxe_tier():
    assert pickaxe_tier({}) == 0
    assert pickaxe_tier({"wood_pickaxe": 1}) == 1
    assert pickaxe_tier({"wood_pickaxe": 1, "stone_pickaxe": 1}) == 2
    assert pickaxe_tier({"iron_pickaxe": 1, "wood_pickaxe": 0}) == 3


# ---------- durability ----------

def test_mining_uses_durability_shared_by_all_mining():
    env = Env(seed=0)
    s = world(resources={(6, 5): "stone", (4, 5): "coal"}, inventory={"wood_pickaxe": 1},
              durability={"pickaxe": 1})
    s = do(env, s, E)
    _, ok = env.step(s, W)
    assert ok is False and s.durability["pickaxe"] == 0


def test_failed_collect_still_costs_durability():
    """Documented behaviour (see the env/world.py docstring)."""
    env = Env(seed=0, collect_fail=1.0)
    s = world(resources={(6, 5): "stone"}, inventory={"wood_pickaxe": 1})
    s2, ok = env.step(s, E)
    assert not ok and s2.durability["pickaxe"] == s.durability["pickaxe"] - 1
    assert s2.resources == s.resources                           # nothing was used up


def test_crafting_any_pickaxe_resets_the_durability():
    env = Env(seed=0, pickaxe_durability=5)
    s = world(stations={"workbench": (5, 4)},
              inventory={"wood_pickaxe": 1, "wood": 1, "stone": 1, **BENCH},
              durability={"pickaxe": 0})
    s = do(env, s, Craft("stone_pickaxe"))
    assert s.durability["pickaxe"] == 5


# ---------- stations ----------

def test_workbench_costs_two_wood_and_goes_on_an_adjacent_empty_cell():
    env = Env(seed=0)
    _, ok = env.step(world(inventory={"wood": 1}), Craft("workbench", 1, 0))
    assert ok is False                                           # not enough wood
    s, ok = env.step(world(inventory={"wood": 2}), Craft("workbench", 1, 0))
    assert ok and s.stations["workbench"] == (6, 5) and s.inventory == {"wood": 0, **BENCH}
    assert not walkable(s, (6, 5))                               # stations block the way


@pytest.mark.parametrize("where", [{"resources": {(6, 5): "tree"}},
                                   {"stations": {"furnace": (6, 5)}},
                                   {"pos": (9, 5)}])             # east of (9, 5) is off the map
def test_stations_only_go_on_an_empty_cell(where):
    env = Env(seed=0)
    kw = {"inventory": {"wood": 2}, **where}
    _, ok = env.step(world(**kw), Craft("workbench", 1, 0))
    assert ok is False


def test_stations_are_not_placed_on_the_agent_or_far_away():
    env = Env(seed=0)
    for d in ((0, 0), (2, 0), (1, 1)):
        _, ok = env.step(world(inventory={"wood": 2}), Craft("workbench", *d))
        assert ok is False, d


def test_furnace_costs_four_stone_and_needs_no_workbench():
    env = Env(seed=0)
    _, ok = env.step(world(inventory={"stone": 3}), Craft("furnace", 0, 1))
    assert ok is False
    s, ok = env.step(world(inventory={"stone": 4}), Craft("furnace", 0, 1))
    assert ok and s.stations["furnace"] == (5, 6) and s.inventory == {"stone": 0, "furnace": 1}


# ---------- crafting ----------

@pytest.mark.parametrize("pos, ok", [((6, 6), True), ((4, 4), True), ((7, 5), False),
                                     ((5, 7), False)])
def test_nearby_is_the_3x3_square_as_in_crafter(pos, ok):
    env = Env(seed=0)
    s = world(pos=pos, stations={"workbench": (5, 5)}, inventory={"wood": 1, **BENCH})
    _, done = env.step(s, Craft("wood_pickaxe"))
    assert done is ok
    assert features(s)["near_workbench"] == int(ok)


def test_wood_pickaxe_needs_a_workbench():
    env = Env(seed=0)
    _, ok = env.step(world(inventory={"wood": 1}), Craft("wood_pickaxe"))
    assert ok is False
    s, ok = env.step(world(stations={"workbench": (5, 4)}, inventory={"wood": 1, **BENCH}),
                     Craft("wood_pickaxe"))
    assert ok and s.inventory == {"wood": 0, "wood_pickaxe": 1, **BENCH}


@pytest.mark.parametrize("item", ["stone_pickaxe", "stone_sword"])
def test_stone_tools_need_wood_and_stone(item):
    env = Env(seed=0)
    near = {"stations": {"workbench": (5, 4)}}
    for inv in ({"wood": 1}, {"stone": 1}):
        _, ok = env.step(world(**near, inventory={**inv, **BENCH}), Craft(item))
        assert ok is False, inv
    s, ok = env.step(world(**near, inventory={"wood": 1, "stone": 1, **BENCH}), Craft(item))
    assert ok and s.inventory[item] == 1


@pytest.mark.parametrize("item", ["iron_pickaxe", "iron_sword"])
def test_iron_tools_need_workbench_and_furnace_nearby(item):
    env = Env(seed=0)
    inv = {"wood": 1, "coal": 1, "iron": 1, "furnace": 1, **BENCH}
    _, ok = env.step(world(stations={"workbench": (5, 4)}, inventory=inv), Craft(item))
    assert ok is False                                           # no furnace placed
    far = world(stations={"workbench": (5, 4), "furnace": (5, 7)}, inventory=inv)
    _, ok = env.step(far, Craft(item))
    assert ok is False                                           # furnace outside the 3x3
    s, ok = env.step(world(stations={"workbench": (5, 4), "furnace": (6, 6)}, inventory=inv),
                     Craft(item))
    assert ok and s.inventory[item] == 1


@pytest.mark.parametrize("missing", ["wood", "coal", "iron"])
def test_iron_pickaxe_needs_wood_coal_and_iron(missing):
    env = Env(seed=0)
    inv = {"wood": 1, "coal": 1, "iron": 1, "furnace": 1, **BENCH, missing: 0}
    s = world(stations={"workbench": (5, 4), "furnace": (6, 6)}, inventory=inv)
    _, ok = env.step(s, Craft("iron_pickaxe"))
    assert ok is False


def test_the_whole_tech_tree_uses_crafter_quantities():
    assert TECH_TREE_TOTAL == {"tree": 8, "stone": 6, "coal": 2, "iron": 2}


# ---------- reset and generation ----------

def test_unknown_layout_is_rejected():
    with pytest.raises(ValueError):
        Env(layout="noisy")


def test_start_position_must_be_empty():
    s = Env(seed=0).reset()
    tree = next(c for c, k in s.resources.items() if k == "tree")
    with pytest.raises(ValueError):
        Env(seed=0).reset(pos=tree)


def test_reset_places_stations_only_if_the_inventory_has_them():
    env = Env(seed=0)
    assert env.reset().stations == {}
    s = env.reset(inventory={"furnace": 1, **BENCH})
    assert set(s.stations) == {"workbench", "furnace"}
    assert all(region(s, c) == "base" and c in reachable(s) | {c} for c in s.stations.values())


@pytest.mark.parametrize("name", list(MAPS))
def test_fixed_layout_is_one_world_for_every_seed(name):
    use_map(name)
    worlds = {repr(Env(seed=seed).reset()) for seed in range(10)}
    assert len(worlds) == 1


@pytest.mark.parametrize("name", list(MAPS))
def test_generated_worlds_follow_the_rules(name):
    use_map(name)
    g = MAP.gen
    home = {"tree": "forest", "stone": "mine", "coal": "mine", "iron": "mine"}
    for seed in range(100 if name != "40x40" else 20):
        s = Env(seed=seed, layout="generated").reset()
        r = s.regions
        # region borders: forest | base | mine tile the map, widths within the ranges
        assert [x for k in ("forest", "base", "mine") for x in r[k]] == list(range(MAP.width))
        assert g["forest_width"][0] <= len(r["forest"]) <= g["forest_width"][1]
        assert g["base_width"][0] <= len(r["base"]) <= g["base_width"][1]
        # every resource in its home region, iron only in the deeper half, base empty
        for cell, kind in s.resources.items():
            assert region(s, cell) == home[kind], (seed, kind, cell)
        deep = r["mine"].start + len(r["mine"]) // 2
        assert all(c[0] >= deep for c, k in s.resources.items() if k == "iron")
        # start: empty cell in the forest; the world can be finished from it
        assert region(s) == "forest" and walkable(s, s.pos)
        reach = reachable(s)
        for kind, need in TECH_TREE_TOTAL.items():
            ok = sum(1 for (x, y), k in s.resources.items() if k == kind and
                     any((x + dx, y + dy) in reach for dx, dy in NEIGHBOURS))
            assert ok >= need, (seed, kind)
        for xs in r.values():
            assert any(x in xs for x, _ in reach)


def test_generated_worlds_differ():
    worlds = {repr(Env(seed=seed, layout="generated").reset()) for seed in range(50)}
    assert len(worlds) == 50


def test_same_seed_same_world():
    a, b = Env(seed=7, layout="generated").reset(), Env(seed=7, layout="generated").reset()
    assert a == b


def test_region_borders_move_between_generated_worlds():
    use_map("20x20")
    borders = {Env(seed=seed, layout="generated").reset().regions["base"].start
               for seed in range(100)}
    assert len(borders) > 1


@pytest.mark.parametrize("layout", ["fixed", "generated"])
def test_same_seed_same_episode(layout):
    """Determinism over a whole episode (collect rolls included), not just reset()."""
    def episode(seed):
        env = Env(seed=seed, layout=layout, collect_fail=0.5)
        s, trace = env.reset(), []
        for _ in range(30):
            trees = [(dx, dy) for dx, dy in NEIGHBOURS
                     if s.resources.get((s.pos[0] + dx, s.pos[1] + dy)) == "tree"]
            a = Collect(*trees[0]) if trees else \
                next(Move(dx, dy) for dx, dy in NEIGHBOURS
                     if walkable(s, (s.pos[0] + dx, s.pos[1] + dy)))
            s, ok = env.step(s, a)
            trace.append((repr(s), ok))
        return trace
    assert episode(3) == episode(3)
    assert episode(3) != episode(4)


def test_collect_fail_knob():
    always, never = Env(seed=0, collect_fail=1.0), Env(seed=0, collect_fail=0.0)
    for env, expected in ((always, False), (never, True)):
        _, ok = env.step(world(resources={(6, 5): "tree"}), E)
        assert ok is expected


# ---------- maps ----------

@pytest.mark.parametrize("name", list(MAPS))
def test_step_limit_allows_any_path(name):
    m = MAPS[name]
    assert m.max_steps == m.width * m.height


def test_main_maps_are_square():
    assert {k: (m.width, m.height) for k, m in MAPS.items()} == \
        {"10x10": (10, 10), "20x20": (20, 20), "40x40": (40, 40)}


def test_use_map_changes_the_shared_map_in_place():
    from env import world as w
    m = w.MAP
    use_map("20x20")
    assert m is w.MAP and m.width == 20 and m.height == 20 and m.max_steps == 400
    use_map("10x10")
    assert m.width == 10


def test_same_seed_gives_unrelated_randomness_on_different_maps():
    """Otherwise results on 20x20 and 40x40 would be correlated seed by seed."""
    draws = {}
    for name in ("20x20", "40x40"):
        use_map(name)
        draws[name] = [Env(seed=seed).rng.random() for seed in range(20)]
    assert all(a != b for a, b in zip(draws["20x20"], draws["40x40"]))


# ---------- features ----------

def test_features_follow_feature_names():
    f = features(Env(seed=0).reset())
    assert list(f) == FEATURE_NAMES


def test_feature_order_is_fixed():
    """learning.data.vec() relies on the order; new features are only appended (v2: swords)."""
    assert FEATURE_NAMES == ["wood", "stone", "coal", "iron", "wood_pickaxe",
                             "stone_pickaxe", "iron_pickaxe", "furnace", "workbench",
                             "durability", "region", "near_workbench", "near_furnace",
                             "wood_sword", "stone_sword", "iron_sword"]


def test_near_furnace_feature():
    s = world(stations={"furnace": (6, 5)}, inventory={"furnace": 1})
    assert features(s)["near_furnace"] == 1
    s.pos = (3, 5)
    assert features(s)["near_furnace"] == 0
    assert features(world())["near_furnace"] == 0                # no furnace yet
