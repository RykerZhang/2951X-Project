"""Tests for the world (world owner). Only primitive actions are used here, never skills.
Coordinates are those of the main 10x5 map unless a test switches maps with use_map()."""
import pytest

from env.world import (Env, Craft, Move, Collect, features, FEATURE_NAMES, MAP, MAPS, region,
                       region_at, use_map, pickaxe_tier)

TREE = (0, 2)
WORKBENCH = (4, 2)                       # where reset() puts a workbench from the start inventory
FURNACE = (5, 2)                         # where reset() puts a furnace from the start inventory
BENCH = {"workbench": 1}                 # start inventory with a workbench already placed
STONE, IRON, COAL = (9, 2), (7, 2), (8, 2)


def walk(env, s, dx, n):
    for _ in range(n):
        s, ok = env.step(s, Move(dx, 0))
        assert ok
    return s


def do(env, s, a, times=1):
    for _ in range(times):
        s, ok = env.step(s, a)
        assert ok, (a, s)
    return s


# ---------- basics ----------

def test_cannot_walk_off_map():
    env = Env(seed=0)
    s = env.reset(pos=(0, 2))
    _, ok = env.step(s, Move(-1, 0))
    assert ok is False


def test_same_seed_same_world():
    a, b = Env(seed=7, layout="generated").reset(), Env(seed=7, layout="generated").reset()
    assert a == b


def test_step_does_not_modify_its_input():
    env = Env(seed=0)
    s = env.reset(pos=WORKBENCH, inventory={"wood": 1})
    before = repr(s)
    env.step(s, Craft("wood_pickaxe"))
    assert repr(s) == before


def test_trees_need_no_tool():
    env = Env(seed=0)
    s = do(env, env.reset(pos=TREE), Collect(), 3)
    assert s.inventory["wood"] == 3


# ---------- pickaxe tiers ----------

def test_wood_pickaxe_needs_the_workbench():
    env = Env(seed=0)
    _, ok = env.step(env.reset(pos=WORKBENCH, inventory={"wood": 1}), Craft("wood_pickaxe"))
    assert ok is False                                           # no workbench placed yet
    _, ok = env.step(env.reset(pos=(1, 2), inventory={"wood": 1, **BENCH}),
                     Craft("wood_pickaxe"))
    assert ok is False                                           # too far away
    s, ok = env.step(env.reset(pos=WORKBENCH, inventory={"wood": 1, **BENCH}),
                     Craft("wood_pickaxe"))
    assert ok and s.inventory == {"wood": 0, "wood_pickaxe": 1, **BENCH}


@pytest.mark.parametrize("pos, ok", [((5, 3), True), ((3, 1), True), ((6, 2), False),
                                     ((4, 4), False)])
def test_nearby_is_the_3x3_square_as_in_crafter(pos, ok):
    env = Env(seed=0)
    _, done = env.step(env.reset(pos=pos, inventory={"wood": 1, **BENCH}), Craft("wood_pickaxe"))
    assert done is ok
    assert features(env.reset(pos=pos, inventory=BENCH))["near_workbench"] == int(ok)


def test_workbench_costs_wood_and_is_placed_where_the_agent_stands():
    env = Env(seed=0)
    _, ok = env.step(env.reset(pos=(5, 0), inventory={"wood": 1}), Craft("workbench"))
    assert ok is False
    s = env.reset(pos=(5, 0), inventory={"wood": 2})
    assert "workbench" not in s.stations
    s, ok = env.step(s, Craft("workbench"))
    assert ok and s.stations["workbench"] == (5, 0) and s.inventory == {"wood": 0, **BENCH}


def test_stations_only_go_on_an_empty_cell():
    env = Env(seed=0)
    _, ok = env.step(env.reset(pos=TREE, inventory={"wood": 2}), Craft("workbench"))
    assert ok is False                                           # a tree is there
    _, ok = env.step(env.reset(pos=STONE, inventory={"stone": 4}), Craft("furnace"))
    assert ok is False                                           # a stone is there
    _, ok = env.step(env.reset(pos=WORKBENCH, inventory={"stone": 4, **BENCH}), Craft("furnace"))
    assert ok is False                                           # the workbench is there


def test_stone_pickaxe_needs_wood_and_stone():
    env = Env(seed=0)
    for inv in ({"wood": 1}, {"stone": 1}):
        _, ok = env.step(env.reset(pos=WORKBENCH, inventory={**inv, **BENCH}),
                         Craft("stone_pickaxe"))
        assert ok is False, inv
    s, ok = env.step(env.reset(pos=WORKBENCH, inventory={"wood": 1, "stone": 1, **BENCH}),
                     Craft("stone_pickaxe"))
    assert ok and s.inventory["stone_pickaxe"] == 1


@pytest.mark.parametrize("cell", [STONE, COAL])
def test_stone_and_coal_need_a_wood_pickaxe(cell):
    env = Env(seed=0)
    _, ok = env.step(env.reset(pos=cell), Collect())
    assert ok is False
    s, ok = env.step(env.reset(pos=cell, inventory={"wood_pickaxe": 1}), Collect())
    assert ok and s.inventory[{STONE: "stone", COAL: "coal"}[cell]] == 1


def test_iron_needs_a_stone_pickaxe():
    env = Env(seed=0)
    _, ok = env.step(env.reset(pos=IRON, inventory={"wood_pickaxe": 1}), Collect())
    assert ok is False
    s, ok = env.step(env.reset(pos=IRON, inventory={"wood_pickaxe": 1, "stone_pickaxe": 1}),
                     Collect())
    assert ok and s.inventory["iron"] == 1


def test_a_better_pickaxe_also_works():
    env = Env(seed=0)
    for cell in (STONE, IRON):
        _, ok = env.step(env.reset(pos=cell, inventory={"iron_pickaxe": 1}), Collect())
        assert ok, cell


def test_pickaxe_tier():
    assert pickaxe_tier({}) == 0
    assert pickaxe_tier({"wood_pickaxe": 1}) == 1
    assert pickaxe_tier({"wood_pickaxe": 1, "stone_pickaxe": 1}) == 2
    assert pickaxe_tier({"iron_pickaxe": 1, "wood_pickaxe": 0}) == 3


# ---------- durability ----------

def test_mining_uses_durability():
    env = Env(seed=0, pickaxe_durability=1)
    s = env.reset(pos=STONE, inventory={"wood_pickaxe": 1})
    s, ok1 = env.step(s, Collect())
    _, ok2 = env.step(s, Collect())
    assert ok1 and not ok2


def test_all_mining_shares_one_durability():
    env = Env(seed=0, pickaxe_durability=2)
    s = env.reset(pos=STONE, inventory={"wood_pickaxe": 1})
    s = do(env, s, Collect(), 2)
    s = walk(env, s, -1, STONE[0] - COAL[0])
    _, ok = env.step(s, Collect())
    assert ok is False


def test_failed_collect_still_costs_durability():
    """Documented behaviour (see the env/world.py docstring)."""
    env = Env(seed=0, collect_fail=1.0)
    s = env.reset(pos=STONE, inventory={"wood_pickaxe": 1})
    s2, ok = env.step(s, Collect())
    assert not ok and s2.durability["pickaxe"] == s.durability["pickaxe"] - 1


def test_crafting_any_pickaxe_resets_the_durability():
    env = Env(seed=0, pickaxe_durability=5)
    s = env.reset(pos=WORKBENCH, inventory={"wood_pickaxe": 1, "wood": 1, "stone": 1, **BENCH})
    s.durability["pickaxe"] = 0
    s = do(env, s, Craft("stone_pickaxe"))
    assert s.durability["pickaxe"] == 5


# ---------- furnace station and the iron pickaxe ----------

def test_furnace_costs_four_stone_and_is_placed_where_the_agent_stands():
    env = Env(seed=0)
    _, ok = env.step(env.reset(pos=(9, 0), inventory={"stone": 3}), Craft("furnace"))
    assert ok is False
    s = env.reset(pos=(9, 0), inventory={"stone": 4})            # no workbench needed
    assert "furnace" not in s.stations
    s2, ok = env.step(s, Craft("furnace"))
    assert ok and s2.inventory["furnace"] == 1 and s2.inventory["stone"] == 0
    assert s2.stations["furnace"] == (9, 0)


def test_iron_pickaxe_needs_workbench_and_furnace_nearby():
    env = Env(seed=0)
    inv = {"wood": 1, "coal": 1, "iron": 1, **BENCH}
    _, ok = env.step(env.reset(pos=WORKBENCH, inventory=inv), Craft("iron_pickaxe"))
    assert ok is False                                           # no furnace at all
    far = env.reset(pos=WORKBENCH, inventory={**inv, "furnace": 1})
    far.stations["furnace"] = (5, 4)                             # outside the 3x3 of (4, 2)
    _, ok = env.step(far, Craft("iron_pickaxe"))
    assert ok is False
    s, ok = env.step(env.reset(pos=WORKBENCH, inventory={**inv, "furnace": 1}),
                     Craft("iron_pickaxe"))                      # furnace at (5, 2)
    assert ok and s.inventory["iron_pickaxe"] == 1 and s.inventory["furnace"] == 1


@pytest.mark.parametrize("missing", ["wood", "coal", "iron"])
def test_iron_pickaxe_needs_wood_coal_and_iron(missing):
    env = Env(seed=0)
    inv = {"wood": 1, "coal": 1, "iron": 1, "furnace": 1, **BENCH, missing: 0}
    _, ok = env.step(env.reset(pos=WORKBENCH, inventory=inv), Craft("iron_pickaxe"))
    assert ok is False


def test_reset_places_stations_only_if_the_inventory_has_them():
    env = Env(seed=0)
    assert env.reset().stations == {}
    assert env.reset(inventory={"furnace": 1}).stations == {"furnace": FURNACE}
    assert env.reset(inventory=BENCH).stations == {"workbench": WORKBENCH}


def test_near_furnace_feature():
    env = Env(seed=0)
    assert features(env.reset(pos=FURNACE))["near_furnace"] == 0         # no furnace yet
    s = env.reset(pos=FURNACE, inventory={"furnace": 1})
    assert features(s)["near_furnace"] == 1
    s = walk(env, s, 1, 2)
    assert features(s)["near_furnace"] == 0


# ---------- randomness ----------

def test_collect_fail_knob():
    always, never = Env(seed=0, collect_fail=1.0), Env(seed=0, collect_fail=0.0)
    for env, expected in ((always, False), (never, True)):
        s = env.reset(pos=TREE)
        for _ in range(20):
            s, ok = env.step(s, Collect())
            assert ok is expected


def test_unknown_layout_is_rejected():
    with pytest.raises(ValueError):
        Env(layout="noisy")


@pytest.mark.parametrize("name", list(MAPS))
def test_fixed_layout_is_the_default_layout(name):
    use_map(name)
    for seed in range(20):
        s = Env(seed=seed).reset(inventory={"furnace": 1, **BENCH})
        assert s.pos == MAP.start and s.regions == MAP.regions
        assert s.resources == {**{t: "tree" for t in MAP.trees},
                               **{cell: kind for kind, cell in MAP.mine.items()}}
        assert s.stations == {"workbench": MAP.workbench, "furnace": MAP.furnace}


@pytest.mark.parametrize("name", list(MAPS))
def test_generated_worlds_follow_the_rules(name):
    use_map(name)
    g = MAP.gen
    home = {"tree": "forest", "stone": "mine", "coal": "mine", "iron": "mine",
            "workbench": "base", "furnace": "base"}
    for seed in range(300):
        s = Env(seed=seed, layout="generated").reset(inventory={"furnace": 1, **BENCH})
        r = s.regions
        # region borders: forest | base | mine tile the map, widths within the ranges
        assert [x for k in ("forest", "base", "mine") for x in r[k]] == list(range(MAP.width))
        assert g["forest_width"][0] <= len(r["forest"]) <= g["forest_width"][1]
        assert g["base_width"][0] <= len(r["base"]) <= g["base_width"][1]
        assert len(r["mine"]) >= 2
        # counts within the ranges, so every kind appears at least once
        kinds = list(s.resources.values())
        for kind in ("tree", "stone", "coal", "iron"):
            assert g[kind][0] <= kinds.count(kind) <= g[kind][1], (seed, kind)
        # every object in its home region, iron only in the deeper half, no overlaps
        for cell, kind in list(s.resources.items()) + [(c, k) for k, c in s.stations.items()]:
            assert region(s, cell) == home[kind], (seed, kind, cell)
        deep = r["mine"].start + len(r["mine"]) // 2
        assert all(c[0] >= deep for c, k in s.resources.items() if k == "iron")
        cells = list(s.resources) + list(s.stations.values())
        assert len(cells) == len(set(cells)), (seed, cells)
        assert region(s) == "forest"


def test_generated_worlds_differ():
    worlds = {repr(Env(seed=seed, layout="generated").reset()) for seed in range(50)}
    assert len(worlds) == 50


def test_region_borders_move_between_generated_worlds():
    use_map("20x10")
    borders = {Env(seed=seed, layout="generated").reset().regions["base"].start
               for seed in range(100)}
    assert len(borders) > 1


@pytest.mark.parametrize("layout", ["fixed", "generated"])
def test_same_seed_same_episode(layout):
    """Determinism over a whole episode (collect rolls included), not just reset()."""
    def episode(seed):
        env = Env(seed=seed, layout=layout, collect_fail=0.3)
        s, trace = env.reset(pos=(0, 2)), []
        for a in [Collect()] * 10 + [Move(1, 0)] * 3 + [Collect()] * 5:
            s, ok = env.step(s, a)
            trace.append((repr(s), ok))
        return trace
    assert episode(3) == episode(3)
    assert episode(3) != episode(4)


# ---------- maps ----------

@pytest.mark.parametrize("name", list(MAPS))
def test_map_is_well_formed(name):
    m = MAPS[name]
    xs = [x for r in ("forest", "base", "mine") for x in m.regions[r]]
    assert xs == list(range(m.width))                    # regions tile the map west to east
    assert m.max_steps == 2 * (m.width + m.height)
    at = lambda pos: region_at(m.regions, pos)
    assert at(m.start) == "forest"
    assert all(at(t) == "forest" for t in m.trees)
    assert all(at(c) == "mine" for c in m.mine.values())
    assert at(m.workbench) == at(m.furnace) == "base"
    assert adjacent_cells(m.workbench, m.furnace)
    row = m.start[1]                                     # fixed layout: the start row
    assert m.workbench[1] == row and all(c[1] == row for c in m.mine.values())


def adjacent_cells(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1


def test_use_map_changes_the_shared_map_in_place():
    from env import world
    m = world.MAP
    use_map("20x10")
    assert m is world.MAP and m.width == 20 and m.height == 10
    s = Env(seed=0).reset(inventory=BENCH)
    assert s.pos == (2, 5) and s.stations["workbench"] == (9, 5)
    _, ok = Env(seed=0).step(Env(seed=0).reset(pos=(19, 9)), Move(1, 0))
    assert ok is False
    use_map("10x5")
    assert m.width == 10


# ---------- the whole tech tree ----------

def longest_chain_by_hand(env):
    """The 14-skill chain (wood -> workbench -> wood pickaxe -> stone, coal -> stone pickaxe,
    furnace -> iron -> iron pickaxe), played with primitive actions on the default 10x5 layout."""
    s = env.reset()                                              # (1, 2)
    s = walk(env, s, -1, 1)                                      # tree at (0, 2)
    s = do(env, s, Collect(), 5)
    s = walk(env, s, 1, 4)                                       # (4, 2), in the base
    s = do(env, s, Craft("workbench"))                           # workbench at (4, 2)
    s = do(env, s, Craft("wood_pickaxe"))
    s = walk(env, s, 1, 5)                                       # stone at (9, 2)
    s = do(env, s, Collect(), 5)
    s = walk(env, s, -1, 1)                                      # coal at (8, 2)
    s = do(env, s, Collect())
    s = walk(env, s, -1, 3)                                      # (5, 2), next to the workbench
    s = do(env, s, Craft("stone_pickaxe"))
    s = do(env, s, Craft("furnace"))                             # furnace station at (5, 2)
    s = walk(env, s, 1, 2)                                       # iron at (7, 2)
    s = do(env, s, Collect())
    s = walk(env, s, -1, 2)                                      # (5, 2): workbench + furnace
    s = do(env, s, Craft("iron_pickaxe"))
    return s


def test_whole_tech_tree_is_reachable_in_the_fixed_layout():
    s = longest_chain_by_hand(Env(seed=0))
    inv = {k: v for k, v in s.inventory.items() if v}
    assert inv == {"wood_pickaxe": 1, "stone_pickaxe": 1, "iron_pickaxe": 1, "furnace": 1,
                   **BENCH}
    assert s.durability["pickaxe"] == 10                         # just made a new pickaxe


# ---------- features ----------

def test_features_follow_feature_names():
    f = features(Env(seed=0).reset())
    assert list(f) == FEATURE_NAMES


def test_feature_order_is_fixed():
    """learning.data.vec() relies on the order; from now on new features are only appended."""
    assert FEATURE_NAMES[:13] == ["wood", "stone", "coal", "iron", "wood_pickaxe",
                                  "stone_pickaxe", "iron_pickaxe", "furnace", "workbench",
                                  "durability", "region", "near_workbench", "near_furnace"]


def test_same_seed_gives_unrelated_randomness_on_different_maps():
    """Otherwise results on 20x10 and 40x20 would be correlated seed by seed."""
    draws = {}
    for name in ("20x10", "40x20"):
        use_map(name)
        draws[name] = [Env(seed=seed).rng.random() for seed in range(20)]
    use_map("10x5")
    assert all(a != b for a, b in zip(draws["20x10"], draws["40x20"]))
