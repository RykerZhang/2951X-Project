"""Chains built by a symbolic planner from what the skills declare (world v2).

The planner knows nothing about the real world. It plans on features f(s), starting from the
features of a fresh game (empty inventory, in the forest), and it knows each skill only through
    skill.initiation(f)                 the precondition (the true I, written on features)
    skill.declared(f, places)           the effect the skill declares: its subgoal, and nothing
                                        else (frame assumption: whatever a skill does not
                                        declare is assumed unchanged)
    skill.moves                         (model "moves" only) whether the skill moves the agent
The agent's position (region, which stations are nearby) is one variable: a walk declares a new
position and replaces it. Two planner models differ only in what they know about the other
skills that move the agent (the collecting skills, which walk to their resource):
    "declared"  only the subgoals: collecting is assumed to leave the agent where it was
    "moves"     also skill.moves: after collecting, where the agent is is unknown (no station
                is assumed nearby, the region is unknown)
Where the planner's assumptions are wrong, a chain breaks at a handoff (L4) even with the true
rules. Chains are never filtered by whether they really succeed.

For every goal (every item of RECIPES) and model the planner lists every plan that
    - starts each skill inside its precondition and only when its declared subgoal is not
      already true,
    - only walks when a later skill (before the next walk) needs the walk,
    - stops as soon as the goal item is made, and
    - is not redundant: dropping any one skill makes the plan invalid or misses the goal,
and only uses the skills for the items the goal needs (its recipe, recursively, plus the
pickaxe each raw material needs). From these, CHAINS_PER_GOAL plans per goal and model are
drawn once, uniformly, with a fixed random seed (all of them if there are fewer).
"""
import random

from env.world import FEATURE_NAMES, RECIPES, COLLECT, REGION_ID

CHAINS_PER_GOAL = 20
MAX_LEN = 20
SEED = "planner/v2"
MODELS = ("declared", "moves")
GOALS = list(RECIPES)                     # every item that can be made or placed
POSITION = ["region"] + [k for k in FEATURE_NAMES if k.startswith("near_")]
UNKNOWN_REGION = -1


def start_features() -> dict:
    f = {k: 0 for k in FEATURE_NAMES}
    f["region"] = REGION_ID["forest"]     # every game starts in the forest
    return f


def effect(skill, f, places, model):
    """The abstract state after `skill`, as the planner of `model` believes it."""
    f, places = skill.declared(f, places)
    if model == "moves" and skill.moves and not skill.name.startswith("walk_to_"):
        f = {**f, **{k: 0 for k in POSITION}, "region": UNKNOWN_REGION}
    return f, places


def needed_items(goal) -> set:
    """The goal and, recursively, what making it needs: recipe items, stations nearby, and for a
    raw material the weakest pickaxe that can collect it."""
    raw_tool = {item: tool for item, tool in COLLECT.values()}
    out, todo = set(), [goal]
    while todo:
        x = todo.pop()
        if x in out:
            continue
        out.add(x)
        if x in RECIPES:
            todo += list(RECIPES[x]["needs"]) + RECIPES[x]["nearby"]
        elif raw_tool.get(x):
            todo.append(raw_tool[x])
    return out


def relevant_skills(goal, skills) -> list:
    items = needed_items(goal)
    return [name for name, sk in skills.items()
            if name.startswith("walk_to_") or getattr(sk, "item", None) in items]


def valid(plan, skills, goal, model="moves") -> bool:
    """Does `plan` run in the abstract model (every skill inside its precondition) and make the
    goal?"""
    f, places = start_features(), {}
    for name in plan:
        if not skills[name].initiation(f):
            return False
        f, places = effect(skills[name], f, places, model)
    return f[goal] >= 1


def all_plans(goal, skills, model="moves", max_len=MAX_LEN) -> list:
    names = relevant_skills(goal, skills)
    goal_skill = next(n for n in names if getattr(skills[n], "item", None) == goal)
    found = []

    def needed_walk(f, before_walk, sk) -> bool:
        """Is sk possible now only because of the last walk (same inventory, old position)?"""
        return not sk.initiation({**f, **{k: before_walk[k] for k in POSITION}})

    def dfs(f, places, plan, walk):
        # walk = None, or (features before the last walk, has a later skill needed it?)
        if len(plan) >= max_len:
            return
        for name in names:
            sk = skills[name]
            is_walk = name.startswith("walk_to_")
            if is_walk and walk is not None and not walk[1]:
                continue                          # the last walk was not needed by anything
            if sk.declared_done(f, places) or not sk.initiation(f):
                continue
            f2, places2 = effect(sk, f, places, model)
            used = walk is not None and (walk[1] or needed_walk(f, walk[0], sk))
            if name == goal_skill:
                if walk is None or used:
                    found.append(plan + [name])
                continue
            dfs(f2, places2, plan + [name], (f, False) if is_walk else
                (walk and (walk[0], used)))

    dfs(start_features(), {}, [], None)
    return [plan for plan in found
            if all(not valid(plan[:i] + plan[i + 1:], skills, goal, model)
                   for i in range(len(plan)))]


def generated_chains(skills, models=MODELS) -> dict:
    """{"<model>/<goal>#<k>": plan}: CHAINS_PER_GOAL plans per goal and model, drawn once with a
    fixed seed (the draws of a model do not depend on which models come before it)."""
    out = {}
    for model in models:
        rng = random.Random(f"{SEED}/{model}")
        for goal in GOALS:
            plans = all_plans(goal, skills, model)
            picked = plans if len(plans) <= CHAINS_PER_GOAL else \
                [plans[i] for i in sorted(rng.sample(range(len(plans)), CHAINS_PER_GOAL))]
            for k, plan in enumerate(picked):
                out[f"{model}/{goal}#{k:02d}"] = plan
    return out
