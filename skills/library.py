"""Skill library (owned by the skills owner).

Each skill defines only three functions and only guarantees its own subgoal; it does not know
which skill comes before or after it:
    subgoal(s)    T_o: is the subgoal reached? (full state, judged by the simulator)
    initiation(f) I_o: can the skill start? (may only look at the features f(s))
    policy(s, t)  what to do at step t (a fixed script)
The execution loop lives in experiments/run.py; skills never run themselves.

The true initiation I_o of every skill is written so that, in a world with no randomness, it
holds exactly when a run of the skill would succeed (D_o), as far as f(s) can tell. The only
gaps left are things f(s) cannot see: the random rolls of the world, and whether the cell under
the agent is empty when placing a station. A start outside I_o is a handoff problem (L4); a
start inside I_o that still fails comes from such a gap (L2).

Shared design conventions (follow them; never change a skill to create or avoid a break type):
    - There is one navigation skill, WalkTo(target); each target gives one skill walk_to_<target>
      with its own subgoal (and its own learned I' / T'). It walks x first, then y, like
      CollectNearest, and stops as soon as it has arrived:
        target is a region (forest, base, mine)        -> arrived when inside the region
        target is a station (workbench, furnace)       -> arrived when it is nearby (3x3)
      It does not know which skill comes next; the chain says where to walk.
    - Crafting and placing skills act in place and never move; their initiation is read off the
      recipe in env/world.py (items needed, stations nearby)
    - Collecting skills walk to the nearest cell of the resource in the current region and
      collect until they hold enough; "enough" is what the whole tech tree uses of that item
"""
from env.world import Move, Collect, Craft, State, region, nearby, PICKAXES, PLACED, RECIPES


class Skill:
    name = ""

    def subgoal(self, s: State) -> bool:
        raise NotImplementedError

    def initiation(self, f: dict) -> bool:
        raise NotImplementedError

    def policy(self, s: State, t: int):
        raise NotImplementedError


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

    def subgoal(self, s):
        if self.target in REGIONS:
            return region(s) == self.target
        cell = s.stations.get(self.target)
        return cell is not None and nearby(s.pos, cell)

    def initiation(self, f):
        return self.target in REGIONS or f[self.target] >= 1

    def policy(self, s, t):
        if self.target in REGIONS:
            here, there = REGIONS.index(region(s)), REGIONS.index(self.target)
            return Move(1 if there > here else -1, 0)
        if self.target not in s.stations:            # nothing to walk to: stand still
            return Move(0, 0)
        tx, ty = s.stations[self.target]
        if tx != s.pos[0]:
            return Move(1 if tx > s.pos[0] else -1, 0)
        return Move(0, 1 if ty > s.pos[1] else -1)


# ---------- Collecting ----------
def has_pickaxe(f, worst) -> bool:
    """f shows a pickaxe of tier `worst` or better (what the world requires for mining)."""
    return any(f[p] >= 1 for p in PICKAXES[PICKAXES.index(worst):])


class CollectNearest(Skill):
    """Walk to the nearest cell of `kind` in the current region (x first, then y) and collect
    there until `count` items are held. Every world has `kind` in its home region `region_id`.
    Initiation: already holding `count`, or else in `region_id` and, if `tool` is set, carrying
    that pickaxe or better with durability for every collect still needed."""

    def __init__(self, name, kind, item, count, region_id, tool=None):
        self.name, self.kind, self.item, self.count = name, kind, item, count
        self.region_id, self.tool = region_id, tool

    def subgoal(self, s):
        return s.inventory.get(self.item, 0) >= self.count

    def initiation(self, f):
        need = self.count - f[self.item]
        if need <= 0:
            return True
        if f["region"] != self.region_id:
            return False
        return self.tool is None or (has_pickaxe(f, self.tool) and f["durability"] >= need)

    def policy(self, s, t):
        if s.resources.get(s.pos) == self.kind:
            return Collect()
        here = region(s)
        cells = [p for p, k in s.resources.items() if k == self.kind and region(s, p) == here]
        if not cells:                                # nothing to collect here: stand still
            return Move(0, 0)
        tx, ty = min(cells, key=lambda p: abs(p[0] - s.pos[0]) + abs(p[1] - s.pos[1]))
        if tx != s.pos[0]:
            return Move(1 if tx > s.pos[0] else -1, 0)
        return Move(0, 1 if ty > s.pos[1] else -1)


# ---------- Crafting and placing ----------
class Make(Skill):
    """Craft `item` once, in place (make_<item>), or place the station `item` on the agent's cell
    (place_<item>). Initiation: `item` is already held (nothing to do), or the recipe's items
    are held and its stations are nearby."""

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
        return Craft(self.item)


def tech_tree_total(item) -> int:
    """How many of `item` the whole tech tree uses (all recipes once)."""
    return sum(r["needs"].get(item, 0) for r in RECIPES.values())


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
                              "iron_pickaxe")),
]}

# Chains used in the experiments (fixed order; the controller just calls them in sequence).
# Each chain extends the previous one; the longest has 14 skills and visits the mine twice,
# because iron can only be mined after going back to the base for a stone pickaxe.
# The workbench is placed in the base; the furnace as soon as the stone for it is there, i.e.
# next to the workbench after the first mine trip (build the base once, the usual way to play).
# Decided before the main experiments and not changed to remove any break: placing the furnace
# only right before make_iron_pickaxe would remove the L4 there (worth a sentence in the paper).
_WOOD = ["get_wood", "walk_to_base", "place_workbench", "make_wood_pickaxe"]
_STONE = _WOOD + ["walk_to_mine", "mine_stone"]
_STONE_PICKAXE = _STONE + ["walk_to_workbench", "make_stone_pickaxe"]
CHAINS = {
    "wood_pickaxe":  _WOOD,                                                       # 4
    "stone":         _STONE,                                                      # 6
    "stone_pickaxe": _STONE_PICKAXE,                                              # 8
    "furnace":       _STONE_PICKAXE + ["place_furnace"],                          # 9
    "iron_pickaxe":  _STONE + ["mine_coal", "walk_to_workbench", "make_stone_pickaxe",  # 14
                               "place_furnace", "walk_to_mine", "mine_iron", "walk_to_workbench",
                               "make_iron_pickaxe"],
}
