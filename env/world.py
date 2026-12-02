"""The world (owned by the world owner).

Only defines what the world looks like and what can be done in it: map, state, the three
primitive actions, randomness, and the features f(s). No skills appear here. The signatures
of State / step / features are a shared contract -- announce any change in the group chat first.

World spec: a simplified version of the Crafter tech tree (crafter/data.yaml; Hafner 2021).
    Items     wood, stone, coal, iron, wood_pickaxe, stone_pickaxe, iron_pickaxe, furnace,
              workbench
    Stations  workbench, furnace: placed by the agent (Craft("workbench"), Craft("furnace")) on
              the cell where it stands. As in Crafter, a station can only be placed on an empty
              cell: no resource (tree, stone, ...) and no other station there.
              inventory["workbench"] / inventory["furnace"] count how many were placed; they are
              NOT carried items. Placing another one moves the one station to the new cell.
    Recipes   (quantities as in Crafter, crafter/data.yaml; "nearby" as in Crafter: the station
              is in the 3x3 square around the agent, diagonals included, see nearby())
              workbench     <- 2 wood                    anywhere empty (places the station)
              furnace       <- 4 stone                   anywhere empty (places the station)
              wood_pickaxe  <- 1 wood                    nearby workbench
              stone_pickaxe <- 1 wood + 1 stone          nearby workbench
              iron_pickaxe  <- 1 wood + 1 coal + 1 iron  nearby workbench and furnace
    Collect   tree -> wood                  no tool
              stone -> stone, coal -> coal  need a wood pickaxe or better
              iron -> iron                  needs a stone pickaxe or better
              Mining (anything but trees) also needs durability > 0 and costs 1 durability.
    Resources never run out: one cell gives any number of items.

Differences from Crafter (written down for the paper):
    - The agent has no facing direction. It collects the resource on its own cell and places a
      station on its own cell; in Crafter it acts on the cell it faces.
    - Nothing blocks movement: the agent walks over trees, ores and stations. In Crafter they
      are not walkable, so the agent has to walk around them.
    - Resources never run out: one cell gives any number of items. In Crafter a collected cell
      is used up (a tree becomes grass, stone / coal / iron become path).
    - No swords, diamonds, saplings, monsters, hunger, or day/night.
    - Pickaxes have one shared durability (a randomness knob); Crafter tools never wear out.
    - "A pickaxe or better" instead of Crafter's exact tool: the two only differ in states the
      tech tree cannot reach (a stone pickaxe without a wood pickaxe), e.g. random start states.

Maps: the main experiments use MAPS["20x10"], the extra experiment MAPS["40x20"]; "10x5" is
only for fast unit tests. Pick one with use_map() before creating any Env; everything else reads
the current map through MAP. Every map has three regions (forest | base | mine) from west to east.

Layouts (Env(layout=...)):
    "fixed"      the map's default layout: every object on the start row. No randomness; used
                 only for the validation condition (true rules -> every chain succeeds).
    "generated"  a new world every episode, drawn by fixed rules (like Minecraft / Crafter
                 world generation: random, but never arbitrary). Rules, with the ranges per map
                 in Map.gen:
                   - region widths: forest and base widths drawn from their ranges, the mine
                     takes the rest, so the borders move from world to world
                   - trees: a random number of them, anywhere in the forest
                   - stone, coal: a random number of each, anywhere in the mine
                   - iron: rarer and deeper -- only in the eastern (deeper) half of the mine
                   - start: anywhere in the forest
                   - every kind of resource appears at least once and no two objects share a
                     cell, so every world can be finished
                 The rules are part of the spec: they are fixed before looking at any results
                 and are never tuned to make some break type more or less frequent.

Behaviour that is deliberate (written down so nobody "fixes" it by accident):
    - Mining costs 1 durability even when the collect_fail roll then fails.
    - Crafting any pickaxe resets the durability to full; all pickaxes share one durability.
    - The fixed layouts do not follow the generation rules (e.g. iron is not always deep); they
      only have to make every chain succeed.
"""
from __future__ import annotations

import copy
import random
from dataclasses import dataclass


# ---------- Maps ----------
@dataclass
class Map:
    width: int
    height: int
    regions: dict            # region name -> range of x
    start: tuple             # where the agent starts
    trees: list
    workbench: tuple         # where reset() puts a workbench given in the start inventory
    mine: dict               # resource kind -> default cell, in placement order
    furnace: tuple           # where reset() puts a furnace given in the start inventory
    max_steps: int           # per-skill step limit of the execution loop, 2 x (width + height)
    gen: dict                # ranges (lo, hi) for the generated layout; see the module docstring


MAPS = {
    "10x5": Map(width=10, height=5,
                regions={"forest": range(0, 4), "base": range(4, 6), "mine": range(6, 10)},
                start=(1, 2), trees=[(0, 2), (2, 2), (1, 0)], workbench=(4, 2),
                mine={"stone": (9, 2), "iron": (7, 2), "coal": (8, 2)},
                furnace=(5, 2), max_steps=30,
                gen={"forest_width": (3, 4), "base_width": (2, 2),
                     "tree": (2, 3), "stone": (2, 3), "coal": (1, 1), "iron": (1, 1)}),
    "20x10": Map(width=20, height=10,
                 regions={"forest": range(0, 9), "base": range(9, 11), "mine": range(11, 20)},
                 start=(2, 5), trees=[(0, 5), (4, 5), (2, 0)], workbench=(9, 5),
                 mine={"stone": (19, 5), "iron": (14, 5), "coal": (16, 5)},
                 furnace=(10, 5), max_steps=60,
                 gen={"forest_width": (7, 10), "base_width": (2, 4),
                      "tree": (3, 5), "stone": (3, 6), "coal": (1, 2), "iron": (1, 1)}),
    "40x20": Map(width=40, height=20,
                 regions={"forest": range(0, 19), "base": range(19, 21), "mine": range(21, 40)},
                 start=(4, 10), trees=[(0, 10), (8, 10), (4, 0)], workbench=(19, 10),
                 mine={"stone": (39, 10), "iron": (28, 10), "coal": (32, 10)},
                 furnace=(20, 10), max_steps=120,
                 gen={"forest_width": (14, 20), "base_width": (3, 6),
                      "tree": (6, 10), "stone": (6, 12), "coal": (2, 4), "iron": (1, 2)}),
}
# The current map. Always read it as MAP.<field> at call time: use_map() changes this object in
# place, so `from env.world import MAP` stays valid, but a copy of MAP.width would go stale.
MAP = copy.deepcopy(MAPS["20x10"])


def use_map(name: str) -> None:
    """Switch every module to map `name` (a key of MAPS). Call it before creating any Env."""
    MAP.__dict__.update(copy.deepcopy(MAPS[name]).__dict__)


REGION_ID = {"forest": 0, "base": 1, "mine": 2}

# ---------- Tech tree ----------
PICKAXES = ["wood_pickaxe", "stone_pickaxe", "iron_pickaxe"]     # from worst to best

PLACED = ("workbench", "furnace")                                # recipes that place a station
RECIPES = {
    "workbench":     {"needs": {"wood": 2},                       "nearby": []},
    "wood_pickaxe":  {"needs": {"wood": 1},                       "nearby": ["workbench"]},
    "stone_pickaxe": {"needs": {"wood": 1, "stone": 1},           "nearby": ["workbench"]},
    "iron_pickaxe":  {"needs": {"wood": 1, "coal": 1, "iron": 1}, "nearby": ["workbench",
                                                                             "furnace"]},
    "furnace":       {"needs": {"stone": 4},                      "nearby": []},
}

# Resource cell -> (item it gives, worst pickaxe that can mine it, or None for no tool)
COLLECT = {"tree":  ("wood", None),
           "stone": ("stone", "wood_pickaxe"),
           "coal":  ("coal", "wood_pickaxe"),
           "iron":  ("iron", "stone_pickaxe")}


@dataclass
class State:
    pos: tuple[int, int]
    inventory: dict[str, int]
    durability: dict[str, int]
    stations: dict[str, tuple[int, int]]
    resources: dict[tuple[int, int], str]
    regions: dict[str, range]        # region name -> range of x; differs between generated worlds


@dataclass(frozen=True)
class Move:
    dx: int
    dy: int


@dataclass(frozen=True)
class Collect:
    pass


@dataclass(frozen=True)
class Craft:
    item: str


def region_at(regions: dict, pos) -> str:
    """Name of the region that contains `pos`, for the given region borders."""
    return next(name for name, xs in regions.items() if pos[0] in xs)


def region(s: State, pos=None) -> str:
    """Name of the region of `pos` (default: the agent's position) in the world of state s."""
    return region_at(s.regions, s.pos if pos is None else pos)


def nearby(pos, target) -> bool:
    """Crafter's "nearby": target is in the 3x3 square centred on pos (diagonals included)."""
    return abs(pos[0] - target[0]) <= 1 and abs(pos[1] - target[1]) <= 1


def pickaxe_tier(inventory) -> int:
    """0 = no pickaxe, 1 = wood, 2 = stone, 3 = iron (the best one carried)."""
    return max([i + 1 for i, p in enumerate(PICKAXES) if inventory.get(p, 0) >= 1], default=0)


class Env:
    """Randomness knobs:
    layout             "fixed" (the map's default layout, no randomness) or "generated" (a new
                       world every episode, drawn by the rules in the module docstring)
    collect_fail       probability that a single collect action fails
    pickaxe_durability durability of the pickaxe; each mining action costs 1
    With layout="fixed", collect_fail=0 and enough durability, the world is fully deterministic.
    All randomness goes through self.rng so runs are reproducible. The random stream depends on
    the map as well as the seed, so the same seed gives unrelated worlds on different maps.
    """

    LAYOUTS = ("fixed", "generated")

    def __init__(self, seed=0, layout="fixed", collect_fail=0.0, pickaxe_durability=10):
        if layout not in self.LAYOUTS:
            raise ValueError(f"unknown layout {layout!r}; use one of {self.LAYOUTS}")
        self.rng = random.Random(f"{MAP.width}x{MAP.height}/{seed}")
        self.layout = layout
        self.collect_fail = collect_fail
        self.pickaxe_durability = pickaxe_durability

    def _free_cell(self, xs, taken):
        """A random cell with x in `xs` that no other object uses yet."""
        while True:
            cell = (self.rng.choice(list(xs)), self.rng.randrange(MAP.height))
            if cell not in taken:
                taken.add(cell)
                return cell

    def _generate(self):
        """One world drawn by the generation rules -> (regions, resources, taken, start).
        The order of the draws is fixed, so a given seed always gives the same world."""
        g = self.rng
        fw = g.randint(*MAP.gen["forest_width"])
        bw = g.randint(*MAP.gen["base_width"])
        regions = {"forest": range(0, fw), "base": range(fw, fw + bw),
                   "mine": range(fw + bw, MAP.width)}
        mine = regions["mine"]
        deep = range(mine.start + len(mine) // 2, mine.stop)
        taken, resources = set(), {}
        for kind, xs in (("tree", regions["forest"]), ("stone", mine), ("coal", mine),
                         ("iron", deep)):
            for _ in range(g.randint(*MAP.gen[kind])):
                resources[self._free_cell(xs, taken)] = kind
        start = (g.choice(list(regions["forest"])), g.randrange(MAP.height))
        return regions, resources, taken, start

    def reset(self, pos=None, inventory=None) -> State:
        if self.layout == "fixed":
            regions = dict(MAP.regions)
            resources = {**{t: "tree" for t in MAP.trees},
                         **{cell: kind for kind, cell in MAP.mine.items()}}
            start, taken = MAP.start, set(resources)
        else:
            regions, resources, taken, start = self._generate()
        stations = {}
        inv = dict(inventory or {})
        for st in PLACED:                       # a station placed earlier: put it in the base
            if inv.get(st, 0) >= 1:
                stations[st] = getattr(MAP, st) if self.layout == "fixed" else \
                    self._free_cell(regions["base"], taken)
        dur = {"pickaxe": self.pickaxe_durability} if pickaxe_tier(inv) else {}
        return State(pos or start, inv, dur, stations, resources, regions)

    def step(self, s: State, a) -> tuple[State, bool]:
        """Apply one action and return (new state, success). Does not modify the input state."""
        s = copy.deepcopy(s)
        if isinstance(a, Move):
            nx, ny = s.pos[0] + a.dx, s.pos[1] + a.dy
            if 0 <= nx < MAP.width and 0 <= ny < MAP.height:
                s.pos = (nx, ny)
                return s, True
            return s, False

        if isinstance(a, Collect):
            kind = s.resources.get(s.pos)
            if kind is None:
                return s, False
            item, tool = COLLECT[kind]
            if tool:
                if pickaxe_tier(s.inventory) < PICKAXES.index(tool) + 1 \
                        or s.durability.get("pickaxe", 0) <= 0:
                    return s, False
                s.durability["pickaxe"] -= 1
            if self.rng.random() < self.collect_fail:
                return s, False
            s.inventory[item] = s.inventory.get(item, 0) + 1
            return s, True

        if isinstance(a, Craft):
            r = RECIPES[a.item]
            if any(st not in s.stations or not nearby(s.pos, s.stations[st])
                   for st in r["nearby"]):
                return s, False
            if a.item in PLACED and (s.pos in s.resources or s.pos in s.stations.values()):
                return s, False                 # stations only go on an empty cell
            if any(s.inventory.get(k, 0) < v for k, v in r["needs"].items()):
                return s, False
            for k, v in r["needs"].items():
                s.inventory[k] -= v
            s.inventory[a.item] = s.inventory.get(a.item, 0) + 1
            if a.item in PICKAXES:
                s.durability["pickaxe"] = self.pickaxe_durability
            if a.item in PLACED:
                s.stations[a.item] = s.pos
            return s, True

        raise ValueError(f"unknown action {a}")


# ---------- Features f(s): all that initiation sets and learned models may see ----------
# learning.data.vec() relies on this order. It was rebuilt when the stations became placed by
# the agent (as in Crafter); from now on append only.
ITEMS = ["wood", "stone", "coal", "iron", "wood_pickaxe", "stone_pickaxe", "iron_pickaxe",
         "furnace", "workbench"]
FEATURE_NAMES = ITEMS + ["durability", "region", "near_workbench", "near_furnace"]


def features(s: State) -> dict:
    f = {item: s.inventory.get(item, 0) for item in ITEMS}
    f.update(durability=s.durability.get("pickaxe", 0), region=REGION_ID[region(s)])
    for st in PLACED:
        f[f"near_{st}"] = int(st in s.stations and nearby(s.pos, s.stations[st]))
    return f
