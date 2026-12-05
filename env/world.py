"""The world (owned by the world owner). Version v2; v1 is the git tag v1-world.

Only defines what the world looks like and what can be done in it: map, state, the three
primitive actions, randomness, and the features f(s). No skills appear here. The signatures
of State / step / features are a shared contract -- announce any change in the group chat first.

World spec: a simplified version of the Crafter tech tree (crafter/data.yaml; Hafner 2021).
    Items     wood, stone, coal, iron, wood/stone/iron pickaxe, wood/stone/iron sword,
              furnace, workbench
    Stations  workbench, furnace: placed by the agent (Craft(item, dx, dy)) on an ADJACENT cell
              (one of the 4 neighbours) that is empty: no resource, no station, not the agent.
              inventory["workbench"] / inventory["furnace"] count how many were placed; they are
              NOT carried items. Placing another one moves the one station to the new cell.
    Recipes   (quantities as in Crafter, crafter/data.yaml; "nearby" as in Crafter: the station
              is in the 3x3 square around the agent, diagonals included, see nearby())
              workbench     <- 2 wood                    adjacent empty cell
              furnace       <- 4 stone                   adjacent empty cell
              wood_pickaxe  <- 1 wood                    nearby workbench
              stone_pickaxe <- 1 wood + 1 stone          nearby workbench
              iron_pickaxe  <- 1 wood + 1 coal + 1 iron  nearby workbench and furnace
              wood_sword    <- 1 wood                    nearby workbench
              stone_sword   <- 1 wood + 1 stone          nearby workbench
              iron_sword    <- 1 wood + 1 coal + 1 iron  nearby workbench and furnace
    Collect   Collect(dx, dy) acts on an ADJACENT cell (one of the 4 neighbours):
              tree -> wood                  no tool
              stone -> stone, coal -> coal  need a wood pickaxe or better
              iron -> iron                  needs a stone pickaxe or better
              Mining (anything but trees) also needs durability > 0 and costs 1 durability.
              As in Crafter, one cell gives one item and is then used up (it becomes empty
              ground: a tree becomes grass, stone / coal / iron become path).
    Walking   Move(dx, dy) to a neighbouring cell. As in Crafter, only empty ground (grass,
              path) can be walked on: trees, stone, coal, iron and stations block the way.
    Inventory as in Crafter, at most 9 of each item (more is dropped).
    The whole tech tree (every recipe once) uses wood 8, stone 6, coal 2, iron 2.

Differences from Crafter (written down for the paper):
    - The agent has no facing direction. Collect and Craft name the neighbouring cell they act
      on, which is Crafter's "turn, then act" in one step.
    - No swords' use (no monsters), no diamonds, saplings, water, lava, hunger, or day/night.
      Diamonds were left out on purpose: on the main map their number would come from the
      "every world can be finished" rule below, not from the generation densities.
    - The mine is open ground with scattered stone, coal and iron, so walking needs no
      tunnelling; Crafter's mountains are mostly solid stone.
    - Only one station of each kind: placing a second one moves it (Crafter allows several).
    - Pickaxes have one shared durability (a randomness knob); Crafter tools never wear out.
    - "A pickaxe or better" instead of Crafter's exact tool: the two only differ in states the
      tech tree cannot reach (a stone pickaxe without a wood pickaxe), e.g. random start states.

Maps: the main experiments use MAPS["20x20"], the extra experiment MAPS["40x40"]; "10x10" is
only for fast unit tests. Pick one with use_map() before creating any Env; everything else reads
the current map through MAP. Every map has three regions (forest | base | mine) from west to east.

World generation (both layouts), by fixed rules fixed before looking at any results and never
tuned to make some break type more or less frequent:
    - region widths: forest and base widths drawn from their ranges (Map.gen), the mine takes
      the rest, so the borders move from world to world
    - every forest cell is a tree with probability DENSITY["tree"] (0.2, as in Crafter's
      forests); the base is empty ground
    - every mine cell is stone / coal with probabilities DENSITY["stone"] / DENSITY["coal"];
      iron (DENSITY["iron"]) only in the eastern (deeper) half of the mine, as in Crafter where
      iron is rarer and deeper than coal
    - start: an empty cell anywhere in the forest
    - every world can be finished, and the world itself never makes a run fail: every region
      can be reached from the start, and for every resource at least TECH_TREE_TOTAL cells can
      be reached (stood next to) from the start. A drawn world that breaks this rule is thrown
      away and drawn again (the same seed always gives the same world)
    layout "fixed" is the one world drawn this way from a fixed seed (no episode-to-episode
    randomness; the validation condition); layout "generated" draws a new world each episode.

Behaviour that is deliberate (written down so nobody "fixes" it by accident):
    - Mining costs 1 durability even when the collect_fail roll then fails.
    - Crafting any pickaxe resets the durability to full; all pickaxes share one durability.
"""
from __future__ import annotations

import copy
import random
from collections import deque
from dataclasses import dataclass


# ---------- Maps ----------
@dataclass
class Map:
    width: int
    height: int
    gen: dict                # ranges (lo, hi) of the region widths; see the module docstring

    @property
    def max_steps(self) -> int:
        """Per-skill step limit of the execution loop: width x height, enough for any path on
        the map, so a skill never fails for lack of steps when a path exists."""
        return self.width * self.height


MAPS = {
    "10x10": Map(width=10, height=10, gen={"forest_width": (4, 4), "base_width": (2, 2)}),
    "20x20": Map(width=20, height=20, gen={"forest_width": (7, 10), "base_width": (2, 4)}),
    "40x40": Map(width=40, height=40, gen={"forest_width": (14, 20), "base_width": (3, 6)}),
}
# The current map. Always read it as MAP.<field> at call time: use_map() changes this object in
# place, so `from env.world import MAP` stays valid, but a copy of MAP.width would go stale.
MAP = copy.deepcopy(MAPS["20x20"])


def use_map(name: str) -> None:
    """Switch every module to map `name` (a key of MAPS). Call it before creating any Env."""
    MAP.__dict__.update(copy.deepcopy(MAPS[name]).__dict__)


REGION_ID = {"forest": 0, "base": 1, "mine": 2}

# Probability that a cell of the resource's home region holds the resource (see the docstring)
DENSITY = {"tree": 0.2, "stone": 0.3, "coal": 0.07, "iron": 0.05}

# ---------- Tech tree ----------
PICKAXES = ["wood_pickaxe", "stone_pickaxe", "iron_pickaxe"]     # from worst to best
SWORDS = ["wood_sword", "stone_sword", "iron_sword"]
INVENTORY_CAP = 9                                                # as in Crafter

PLACED = ("workbench", "furnace")                                # recipes that place a station
RECIPES = {
    "workbench":     {"needs": {"wood": 2},                       "nearby": []},
    "wood_pickaxe":  {"needs": {"wood": 1},                       "nearby": ["workbench"]},
    "stone_pickaxe": {"needs": {"wood": 1, "stone": 1},           "nearby": ["workbench"]},
    "iron_pickaxe":  {"needs": {"wood": 1, "coal": 1, "iron": 1}, "nearby": ["workbench",
                                                                             "furnace"]},
    "furnace":       {"needs": {"stone": 4},                      "nearby": []},
    "wood_sword":    {"needs": {"wood": 1},                       "nearby": ["workbench"]},
    "stone_sword":   {"needs": {"wood": 1, "stone": 1},           "nearby": ["workbench"]},
    "iron_sword":    {"needs": {"wood": 1, "coal": 1, "iron": 1}, "nearby": ["workbench",
                                                                             "furnace"]},
}

# Resource cell -> (item it gives, worst pickaxe that can mine it, or None for no tool)
COLLECT = {"tree":  ("wood", None),
           "stone": ("stone", "wood_pickaxe"),
           "coal":  ("coal", "wood_pickaxe"),
           "iron":  ("iron", "stone_pickaxe")}
HOME = {"tree": "forest", "stone": "mine", "coal": "mine", "iron": "deep"}


def tech_tree_total(item) -> int:
    """How many of `item` the whole tech tree uses (every recipe once)."""
    return sum(r["needs"].get(item, 0) for r in RECIPES.values())


TECH_TREE_TOTAL = {kind: tech_tree_total(item) for kind, (item, _) in COLLECT.items()}

NEIGHBOURS = ((1, 0), (-1, 0), (0, 1), (0, -1))                 # fixed order: E, W, S, N


@dataclass
class State:
    pos: tuple[int, int]
    inventory: dict[str, int]
    durability: dict[str, int]
    stations: dict[str, tuple[int, int]]
    resources: dict[tuple[int, int], str]
    regions: dict[str, range]        # region name -> range of x; differs between generated worlds

    def copy(self) -> "State":
        """A copy that shares nothing mutable with self (faster than copy.deepcopy)."""
        return State(self.pos, dict(self.inventory), dict(self.durability), dict(self.stations),
                     dict(self.resources), self.regions)


@dataclass(frozen=True)
class Move:
    dx: int
    dy: int


@dataclass(frozen=True)
class Collect:
    dx: int = 0          # the neighbouring cell to act on; (0, 0) acts on nothing and fails
    dy: int = 0


@dataclass(frozen=True)
class Craft:
    item: str
    dx: int = 0          # for stations: the neighbouring cell to place it on
    dy: int = 0


def region_at(regions: dict, pos) -> str:
    """Name of the region that contains `pos`, for the given region borders."""
    return next(name for name, xs in regions.items() if pos[0] in xs)


def region(s: State, pos=None) -> str:
    """Name of the region of `pos` (default: the agent's position) in the world of state s."""
    return region_at(s.regions, s.pos if pos is None else pos)


def nearby(pos, target) -> bool:
    """Crafter's "nearby": target is in the 3x3 square centred on pos (diagonals included)."""
    return abs(pos[0] - target[0]) <= 1 and abs(pos[1] - target[1]) <= 1


def in_map(cell) -> bool:
    return 0 <= cell[0] < MAP.width and 0 <= cell[1] < MAP.height


def walkable(s: State, cell) -> bool:
    """Empty ground: inside the map, no resource and no station on it."""
    return in_map(cell) and cell not in s.resources and cell not in s.stations.values()


def adjacent(a, b) -> bool:
    return abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1


def pickaxe_tier(inventory) -> int:
    """0 = no pickaxe, 1 = wood, 2 = stone, 3 = iron (the best one carried)."""
    return max([i + 1 for i, p in enumerate(PICKAXES) if inventory.get(p, 0) >= 1], default=0)


def blocks_nothing(s: State, cell) -> bool:
    """Would a station on `cell` leave every other cell the agent can reach now reachable?"""
    before = reachable(s)
    t = State(s.pos, s.inventory, s.durability, {**s.stations, "_": cell}, s.resources,
              s.regions)
    return reachable(t) == before - {cell}


def reachable(s: State, start=None) -> set:
    """All empty cells the agent can walk to from `start` (default: its position)."""
    start = start or s.pos
    seen, todo = {start}, deque([start])
    while todo:
        x, y = todo.popleft()
        for dx, dy in NEIGHBOURS:
            c = (x + dx, y + dy)
            if c not in seen and walkable(s, c):
                seen.add(c)
                todo.append(c)
    return seen


class Env:
    """Randomness knobs:
    layout             "fixed" (one world drawn from a fixed seed; no episode-to-episode
                       randomness) or "generated" (a new world every episode)
    collect_fail       probability that a single collect action fails
    pickaxe_durability durability of the pickaxe; each mining action costs 1
    With layout="fixed", collect_fail=0 and enough durability, the world is fully deterministic.
    All randomness goes through self.rng (and, for layout="fixed", one fixed generator), so runs
    are reproducible. The random stream depends on the map as well as the seed, so the same seed
    gives unrelated worlds on different maps.
    """

    LAYOUTS = ("fixed", "generated")

    def __init__(self, seed=0, layout="fixed", collect_fail=0.0, pickaxe_durability=10):
        if layout not in self.LAYOUTS:
            raise ValueError(f"unknown layout {layout!r}; use one of {self.LAYOUTS}")
        self.rng = random.Random(f"{MAP.width}x{MAP.height}/{seed}")
        self.layout = layout
        self.collect_fail = collect_fail
        self.pickaxe_durability = pickaxe_durability

    @staticmethod
    def _draw(g):
        """One draw of the generation rules -> (regions, resources, start)."""
        fw = g.randint(*MAP.gen["forest_width"])
        bw = g.randint(*MAP.gen["base_width"])
        regions = {"forest": range(0, fw), "base": range(fw, fw + bw),
                   "mine": range(fw + bw, MAP.width)}
        mine = regions["mine"]
        deep = range(mine.start + len(mine) // 2, mine.stop)
        resources = {}
        for x in range(MAP.width):
            for y in range(MAP.height):
                r = g.random()
                if x in regions["forest"]:
                    if r < DENSITY["tree"]:
                        resources[(x, y)] = "tree"
                elif x in mine:
                    if r < DENSITY["stone"]:
                        resources[(x, y)] = "stone"
                    elif r < DENSITY["stone"] + DENSITY["coal"]:
                        resources[(x, y)] = "coal"
                    elif x in deep and r < DENSITY["stone"] + DENSITY["coal"] + DENSITY["iron"]:
                        resources[(x, y)] = "iron"
        free = [(x, y) for x in regions["forest"] for y in range(MAP.height)
                if (x, y) not in resources]
        start = g.choice(free) if free else (0, 0)
        return regions, resources, start

    @staticmethod
    def finishable(regions, resources, start) -> bool:
        """The generation rule: every region has a cell that can be reached from the start, and
        for every resource at least TECH_TREE_TOTAL cells have a reachable empty neighbour.
        (Small pockets of empty ground walled in by resources are allowed: no skill ever needs
        them, and they are common in the mine.)"""
        s = State(start, {}, {}, {}, resources, regions)
        if not walkable(s, start):
            return False
        reach = reachable(s)
        if any(not any(x in xs for x, _ in reach) for xs in regions.values()):
            return False
        for kind, need in TECH_TREE_TOTAL.items():
            ok = sum(1 for (x, y), k in resources.items() if k == kind and
                     any((x + dx, y + dy) in reach for dx, dy in NEIGHBOURS))
            if ok < need:
                return False
        return True

    def _generate(self, g):
        while True:
            regions, resources, start = self._draw(g)
            if self.finishable(regions, resources, start):
                return regions, resources, start

    def reset(self, pos=None, inventory=None) -> State:
        """A new episode. `inventory` may hold stations already placed: they are put on random
        empty cells of the base. `pos` must be an empty cell."""
        g = random.Random(f"fixed/{MAP.width}x{MAP.height}") if self.layout == "fixed" \
            else self.rng
        regions, resources, start = self._generate(g)
        stations = {}
        inv = dict(inventory or {})
        for st in PLACED:                       # a station placed earlier: put it in the base,
            if inv.get(st, 0) >= 1:             # on a cell that walls nothing off
                s0 = State(start, {}, {}, stations, resources, regions)
                cells = sorted(c for c in reachable(s0) if c[0] in regions["base"]
                               and c != (pos or start) and walkable(s0, c))
                g.shuffle(cells)
                stations[st] = next((c for c in cells if blocks_nothing(s0, c)), cells[0])
        dur = {"pickaxe": self.pickaxe_durability} if pickaxe_tier(inv) else {}
        s = State(pos or start, inv, dur, stations, resources, regions)
        if not walkable(s, s.pos):
            raise ValueError(f"start position {s.pos} is not an empty cell")
        return s

    def step(self, s: State, a) -> tuple[State, bool]:
        """Apply one action and return (new state, success). Does not modify the input state."""
        s = s.copy()
        if isinstance(a, Move):
            target = (s.pos[0] + a.dx, s.pos[1] + a.dy)
            if adjacent(s.pos, target) and walkable(s, target):
                s.pos = target
                return s, True
            return s, False

        if isinstance(a, Collect):
            target = (s.pos[0] + a.dx, s.pos[1] + a.dy)
            kind = s.resources.get(target)
            if kind is None or not adjacent(s.pos, target):
                return s, False
            item, tool = COLLECT[kind]
            if tool:
                if pickaxe_tier(s.inventory) < PICKAXES.index(tool) + 1 \
                        or s.durability.get("pickaxe", 0) <= 0:
                    return s, False
                s.durability["pickaxe"] -= 1
            if self.rng.random() < self.collect_fail:
                return s, False
            del s.resources[target]                         # used up, as in Crafter
            s.inventory[item] = min(INVENTORY_CAP, s.inventory.get(item, 0) + 1)
            return s, True

        if isinstance(a, Craft):
            r = RECIPES[a.item]
            if any(st not in s.stations or not nearby(s.pos, s.stations[st])
                   for st in r["nearby"]):
                return s, False
            target = (s.pos[0] + a.dx, s.pos[1] + a.dy)
            if a.item in PLACED and not (adjacent(s.pos, target) and walkable(s, target)):
                return s, False                 # stations only go on an empty adjacent cell
            if any(s.inventory.get(k, 0) < v for k, v in r["needs"].items()):
                return s, False
            for k, v in r["needs"].items():
                s.inventory[k] -= v
            s.inventory[a.item] = min(INVENTORY_CAP, s.inventory.get(a.item, 0) + 1)
            if a.item in PICKAXES:
                s.durability["pickaxe"] = self.pickaxe_durability
            if a.item in PLACED:
                s.stations[a.item] = target
            return s, True

        raise ValueError(f"unknown action {a}")


# ---------- Features f(s): all that initiation sets and learned models may see ----------
# learning.data.vec() relies on this order: append only (v2 appended the swords).
ITEMS = ["wood", "stone", "coal", "iron", "wood_pickaxe", "stone_pickaxe", "iron_pickaxe",
         "furnace", "workbench"]
FEATURE_NAMES = ITEMS + ["durability", "region", "near_workbench", "near_furnace"] + SWORDS


def features(s: State) -> dict:
    """f(s) as a dict whose keys are FEATURE_NAMES, in that order."""
    f = {item: s.inventory.get(item, 0) for item in ITEMS}
    f.update(durability=s.durability.get("pickaxe", 0), region=REGION_ID[region(s)])
    for st in PLACED:
        f[f"near_{st}"] = int(st in s.stations and nearby(s.pos, s.stations[st]))
    f.update({item: s.inventory.get(item, 0) for item in SWORDS})
    return f
