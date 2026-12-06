"""Skill library (owned by the skills owner). Version v2; v1 is the git tag v1-world.

Each skill defines only these functions and only guarantees its own subgoal; it does not know
which skill comes before or after it:
    subgoal(s)    T_o: is the subgoal reached? (full state, judged by the simulator)
    initiation(f) I_o: can the skill start? (may only look at the features f(s))
    policy(s, t)  what to do at step t (a fixed script)
    declared(f, places) / declared_done(f, places)
                  what the skill DECLARES it achieves, written on features: its subgoal and
                  nothing else (see skills/planner.py, which builds chains from these). places
                  maps a placed station to the region id it was placed in.
    moves         whether the policy moves the agent (walking and collecting skills do)
The execution loop lives in experiments/run.py; skills never run themselves.

The true initiation I_o of every skill is written so that, in a world with no randomness, it
holds exactly when a run of the skill would succeed (D_o), as far as f(s) can tell. The world
generation rules (env/world.py) make sure resources are always enough and reachable, so the
only gaps left are things f(s) cannot see: the random rolls of the world, and whether a free
cell is next to the agent when placing a station. A start outside I_o is a handoff problem
(L4); a start inside I_o that still fails comes from such a gap (L2).

Shared design conventions (follow them; never change a skill to create or avoid a break type):
    - Walking finds a shortest path over empty ground (breadth-first search, neighbours tried in
      the fixed order E, W, S, N) and stops as soon as it has arrived. There is one navigation
      skill, WalkTo(target); each target gives one skill walk_to_<target>:
        target is a region (forest, base, mine)        -> arrived when inside the region
        target is a station (workbench, furnace)       -> arrived when it is nearby (3x3)
      It does not know which skill comes next; the chain says where to walk.
    - Crafting skills act in place and never move; placing skills put the station on the first
      free neighbouring cell (E, W, S, N) that walls nothing off (never wall yourself in). If
      no neighbouring cell can take it without walling something off (e.g. the agent stands
      at the end of a mined tunnel), the placing skill first walks to the nearest cell that
      has such a neighbour. This walk is rare and not declared (moves stays False): like any
      undeclared side effect, it can only show up as a handoff break (L4). Their initiation is
      read off the recipe in env/world.py (items needed, stations nearby).
    - Collecting skills walk, from wherever the agent is, to the nearest reachable cell next to
      the resource in its home region (forest for trees, mine otherwise) and collect until they
      hold enough; "enough" is what the whole tech tree uses of that item. (v1: they had to
      start in the home region; with path-finding that limit is no longer real.)
"""
from collections import deque

from env.world import (Move, Collect, Craft, State, region, nearby, walkable, NEIGHBOURS,
                       blocks_nothing,
                       PICKAXES, PLACED, RECIPES, REGION_ID, INVENTORY_CAP, tech_tree_total,
                       MAP)

# What a newly made pickaxe declares about its durability: a new, usable pickaxe. The planner
# only needs "enough"; the real durability is the Env knob.
NEW_PICKAXE_DURABILITY = 10


class Skill:
    name = ""
    moves = False            # does the policy move the agent? (its designer always knows)

    def subgoal(self, s: State) -> bool:
        raise NotImplementedError

    def initiation(self, f: dict) -> bool:
        raise NotImplementedError

    def policy(self, s: State, t: int):
        raise NotImplementedError

    def declared(self, f: dict, places: dict) -> tuple[dict, dict]:
        """(features, places) after the skill, as far as its declared subgoal says."""
        raise NotImplementedError

    def declared_done(self, f: dict, places: dict) -> bool:
        """Is the declared subgoal already true in the abstract state f?"""
        raise NotImplementedError


def first_step(s: State, goals) -> Move:
    """The first move of a shortest path over empty ground from s.pos to any cell in `goals`
    (breadth-first, neighbours in the fixed order E, W, S, N). Move(0, 0) -- which fails and
    keeps the agent in place -- if the agent is already there or no goal can be reached."""
    goals = set(goals)
    if s.pos in goals:
        return Move(0, 0)
    first, todo = {s.pos: None}, deque([s.pos])
    while todo:
        x, y = todo.popleft()
        for dx, dy in NEIGHBOURS:
            c = (x + dx, y + dy)
            if c in first or not walkable(s, c):
                continue
            first[c] = first[(x, y)] or (dx, dy)
            if c in goals:
                return Move(*first[c])
            todo.append(c)
    return Move(0, 0)


def safe_spot(s: State):
    """Where to place a station without walling anything off: the nearest cell the agent can
    walk to (its own cell first, then breadth-first, neighbours in the order E, W, S, N) that
    has a free neighbouring cell on which a station leaves every other reachable cell
    reachable. Returns (cell, (dx, dy)), the offset from cell to that neighbour, or None."""
    seen, todo = {s.pos}, deque([s.pos])
    while todo:
        c = todo.popleft()
        at_c = State(c, s.inventory, s.durability, s.stations, s.resources, s.regions)
        for dx, dy in NEIGHBOURS:
            n = (c[0] + dx, c[1] + dy)
            if walkable(s, n) and blocks_nothing(at_c, n):
                return c, (dx, dy)
        for dx, dy in NEIGHBOURS:
            n = (c[0] + dx, c[1] + dy)
            if n not in seen and walkable(s, n):
                seen.add(n)
                todo.append(n)
    return None


def cells_of(s: State, region_name: str):
    xs = s.regions[region_name]
    return ((x, y) for x in xs for y in range(MAP.height))


# ---------- Navigation ----------
REGIONS = ("forest", "base", "mine")              # west to east
STATIONS = ("workbench", "furnace")


class WalkTo(Skill):
    """Walk to `target`, a region or a station (see the conventions above).
    Initiation: always for a region; for a station, the station must have been placed."""

    def __init__(self, target: str):
        if target not in REGIONS + STATIONS:
            raise ValueError(f"unknown target {target!r}")
        self.target = target
        self.name = f"walk_to_{target}"
        self.moves = True

    def subgoal(self, s):
        if self.target in REGIONS:
            return region(s) == self.target
        cell = s.stations.get(self.target)
        return cell is not None and nearby(s.pos, cell)

    def initiation(self, f):
        return self.target in REGIONS or f[self.target] >= 1

    def policy(self, s, t):
        if self.target in REGIONS:
            return first_step(s, cells_of(s, self.target))
        if self.target not in s.stations:            # nothing to walk to: stand still
            return Move(0, 0)
        sx, sy = s.stations[self.target]
        return first_step(s, ((sx + dx, sy + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1)))

    # Declared: where the agent is now. A walk moves the agent, so it replaces everything the
    # abstract state says about the agent's position (region and which stations are nearby).
    def declared(self, f, places):
        f = dict(f)
        for st in STATIONS:
            f[f"near_{st}"] = 0
        if self.target in REGIONS:
            f["region"] = REGION_ID[self.target]
        else:
            f["region"] = places[self.target]
            f[f"near_{self.target}"] = 1
        return f, places

    def declared_done(self, f, places):
        if self.target in REGIONS:
            return f["region"] == REGION_ID[self.target]
        return f[f"near_{self.target}"] == 1


# ---------- Collecting ----------
def has_pickaxe(f, worst) -> bool:
    """f shows a pickaxe of tier `worst` or better (what the world requires for mining)."""
    return any(f[p] >= 1 for p in PICKAXES[PICKAXES.index(worst):])


class CollectNearest(Skill):
    """Walk next to the nearest reachable cell of `kind` in its home region and collect it,
    until `count` items are held. Every world has enough reachable `kind` (env/world.py), and
    the walk works from anywhere, so (unlike v1) the agent need not start in the home region.
    Initiation: already holding `count`, or else, if `tool` is set, carrying that pickaxe or
    better with durability for every collect still needed."""

    def __init__(self, name, kind, item, count, region_id, tool=None):
        self.name, self.kind, self.item, self.count = name, kind, item, count
        self.region_id, self.tool = region_id, tool
        self.moves = True

    def subgoal(self, s):
        return s.inventory.get(self.item, 0) >= self.count

    def initiation(self, f):
        need = self.count - f[self.item]
        if need <= 0:
            return True
        return self.tool is None or (has_pickaxe(f, self.tool) and f["durability"] >= need)

    def policy(self, s, t):
        home = REGIONS[self.region_id]               # the resource's region, not the agent's:
        for dx, dy in NEIGHBOURS:                    # the cell next to it may be across a border
            c = (s.pos[0] + dx, s.pos[1] + dy)
            if s.resources.get(c) == self.kind and region(s, c) == home:
                return Collect(dx, dy)
        targets = [p for p, k in s.resources.items() if k == self.kind and region(s, p) == home]
        return first_step(s, ((x + dx, y + dy) for x, y in targets for dx, dy in NEIGHBOURS))

    # Declared: "I hold `count` of the item". Nothing else (frame assumption): it does not say
    # that it walks around or that it uses up pickaxe durability.
    def declared(self, f, places):
        f = dict(f)
        f[self.item] = min(INVENTORY_CAP, max(f[self.item], self.count))
        return f, places

    def declared_done(self, f, places):
        return f[self.item] >= self.count


# ---------- Crafting and placing ----------
class Make(Skill):
    """Craft `item` once, in place (make_<item>), or place the station `item` on the first free
    neighbouring cell that walls nothing off, walking first if there is none (place_<item>). Initiation: `item` is already held (nothing to do), or the
    recipe's items are held and its stations are nearby."""

    def __init__(self, item):
        self.item = item
        self.name = f"{'place' if item in PLACED else 'make'}_{item}"
        self.recipe = RECIPES[item]

    def subgoal(self, s):
        return s.inventory.get(self.item, 0) >= 1

    def initiation(self, f):
        if f[self.item] >= 1:
            return True
        return all(f[k] >= v for k, v in self.recipe["needs"].items()) and \
            all(f[f"near_{st}"] == 1 for st in self.recipe["nearby"])

    def policy(self, s, t):
        if self.item in PLACED:
            spot = safe_spot(s)
            if spot is not None:                     # a cell that walls nothing off: place
                cell, (dx, dy) = spot                # there, after walking next to it if needed
                return Craft(self.item, dx, dy) if cell == s.pos else first_step(s, [cell])
            free = [(dx, dy) for dx, dy in NEIGHBOURS
                    if walkable(s, (s.pos[0] + dx, s.pos[1] + dy))]
            if free:                                 # no such cell anywhere: any free one
                return Craft(self.item, *free[0])
        return Craft(self.item)

    # Declared: "I hold the item" (the recipe's items are used up). A new pickaxe is a usable
    # one; a placed station is next to the agent, in the agent's region.
    def declared(self, f, places):
        f = dict(f)
        for k, v in self.recipe["needs"].items():
            f[k] -= v
        f[self.item] = min(INVENTORY_CAP, f[self.item] + 1)
        if self.item in PICKAXES:
            f["durability"] = NEW_PICKAXE_DURABILITY
        if self.item in PLACED:
            f[f"near_{self.item}"] = 1
            places = {**places, self.item: f["region"]}
        return f, places

    def declared_done(self, f, places):
        return f[self.item] >= 1


SKILLS = {sk.name: sk for sk in [
    *(WalkTo(target) for target in REGIONS + STATIONS),
    CollectNearest("get_wood", "tree", "wood", tech_tree_total("wood"), region_id=0),
    CollectNearest("mine_stone", "stone", "stone", tech_tree_total("stone"), region_id=2,
                   tool="wood_pickaxe"),
    CollectNearest("mine_coal", "coal", "coal", tech_tree_total("coal"), region_id=2,
                   tool="wood_pickaxe"),
    CollectNearest("mine_iron", "iron", "iron", tech_tree_total("iron"), region_id=2,
                   tool="stone_pickaxe"),
    *(Make(item) for item in ("workbench", "furnace", "wood_pickaxe", "stone_pickaxe",
                              "iron_pickaxe", "wood_sword", "stone_sword", "iron_sword")),
]}

# The five hand-written chains of v1, kept unchanged as controls (names "v1/<goal>").
# Each extends the previous one; the longest has 14 skills and visits the mine twice. The
# workbench is placed in the base; the furnace as soon as the stone for it is there, next to
# the workbench after the first mine trip (build the base once, the usual way to play).
_WOOD = ["get_wood", "walk_to_base", "place_workbench", "make_wood_pickaxe"]
_STONE = _WOOD + ["walk_to_mine", "mine_stone"]
_STONE_PICKAXE = _STONE + ["walk_to_workbench", "make_stone_pickaxe"]
V1_CHAINS = {
    "v1/wood_pickaxe":  _WOOD,                                                    # 4
    "v1/stone":         _STONE,                                                   # 6
    "v1/stone_pickaxe": _STONE_PICKAXE,                                           # 8
    "v1/furnace":       _STONE_PICKAXE + ["place_furnace"],                       # 9
    "v1/iron_pickaxe":  _STONE + ["mine_coal", "walk_to_workbench", "make_stone_pickaxe",  # 14
                                  "place_furnace", "walk_to_mine", "mine_iron",
                                  "walk_to_workbench", "make_iron_pickaxe"],
}

# Chains used in the experiments: the v1 controls, then the chains the planner of model "moves"
# builds from the skills' declared subgoals (skills/planner.py). Fixed order; the controller just
# calls them in sequence.
#
# The proposal's validation condition: with the true rules and no randomness (fixed layout, no
# knobs) a chain should succeed. The chains of the planner model "declared" (which assumes that
# collecting leaves the agent where it was) mostly do not: they skip the walk back to the
# workbench and break at a handoff every time. They are left out (decided 2026-12-05); the
# planner can still build them (skills/planner.py). v1/iron_pickaxe also fails the validation
# condition (walking to the workbench does not bring the agent next to the furnace on every map)
# and is kept as the one example of such a chain: it runs in every experiment but is reported
# apart, never in the main results (NOT_VALIDATED).
from skills.planner import generated_chains  # noqa: E402  (needs SKILLS above)

CHAINS = {**V1_CHAINS, **generated_chains(SKILLS, models=("moves",))}
NOT_VALIDATED = ("v1/iron_pickaxe",)
MAIN_CHAINS = [name for name in CHAINS if name not in NOT_VALIDATED]
