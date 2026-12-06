"""The planner that builds the v2 chains (skills/planner.py)."""
from env.world import Env
from experiments.run import run_chain
from diagnostics.label import label
from learning.models import TrueModel
from skills.library import SKILLS, CHAINS
from skills.planner import (GOALS, MODELS, CHAINS_PER_GOAL, all_plans, valid, start_features,
                            generated_chains, effect)


def generated():
    """Every chain the planner builds, both models (the experiments use only "moves")."""
    return generated_chains(SKILLS)


def test_experiments_use_the_moves_chains_and_the_v1_controls():
    moves = {k: v for k, v in generated().items() if k.startswith("moves/")}
    assert {k: v for k, v in CHAINS.items() if not k.startswith("v1/")} == moves


def model_goal(name):
    model, rest = name.split("/")
    return model, rest.split("#")[0]


def test_every_goal_has_chains_and_at_most_the_cap():
    per = {(m, g): [k for k in generated() if model_goal(k) == (m, g)]
           for m in MODELS for g in GOALS}
    assert all(1 <= len(v) <= CHAINS_PER_GOAL for v in per.values()), per


def test_chains_are_valid_non_redundant_plans_that_end_with_the_goal():
    for name, plan in generated().items():
        model, goal = model_goal(name)
        assert valid(plan, SKILLS, goal, model), name
        assert getattr(SKILLS[plan[-1]], "item", None) == goal
        assert all(not valid(plan[:i] + plan[i + 1:], SKILLS, goal, model)
                   for i in range(len(plan)))


def test_chains_are_the_same_every_time():
    assert generated_chains(SKILLS) == generated()
    for model in MODELS:                 # no plan twice for one model (short plans can be the
        plans = [tuple(v) for k, v in generated().items() if k.startswith(model + "/")]
        assert len(set(plans)) == len(plans)          # same for both models)


def test_declared_effects_are_only_the_subgoals():
    f = start_features()
    f, places = SKILLS["get_wood"].declared(f, {})
    f, places = SKILLS["place_workbench"].declared(f, places)
    assert f["near_workbench"] == 1 and places == {"workbench": 0}
    f2, _ = SKILLS["get_wood"].declared({**f, "wood": 0}, places)
    assert f2["near_workbench"] == 1 and f2["wood"] == 8     # collecting: position unchanged
    f3, _ = SKILLS["walk_to_mine"].declared(f, places)
    assert f3["near_workbench"] == 0 and f3["region"] == 2   # a walk replaces the position


def test_the_two_planner_models_differ_only_in_what_collecting_does_to_the_position():
    f, places = effect(SKILLS["get_wood"], start_features(), {}, "declared")
    f, places = effect(SKILLS["place_workbench"], f, places, "declared")
    for model, near in (("declared", 1), ("moves", 0)):
        f2, _ = effect(SKILLS["mine_stone"], {**f, "wood_pickaxe": 1, "durability": 10},
                       places, model)
        assert f2["near_workbench"] == near and f2["stone"] == 6
    for model in MODELS:                                     # crafting never moves the agent
        f2, _ = effect(SKILLS["make_wood_pickaxe"], f, places, model)
        assert f2["near_workbench"] == 1


def test_chains_are_not_filtered_by_real_success():
    """The planner never checks real success: chains of the "declared" model break at a
    handoff even with the true rules (it believes collecting leaves the agent next to the
    workbench). That is why the experiments leave this model out (skills/library.py)."""
    labels = {}
    for name, c in generated().items():
        env = Env(seed=0)
        labels.setdefault(name.split("/")[0], set()).add(
            label(run_chain(env, c, env.reset(), TrueModel()))[0])
    assert "L4" in labels["declared"] and "ok" in labels["declared"]


def test_the_shortest_goal_has_one_plan():
    for model in MODELS:
        assert all_plans("wood_pickaxe", SKILLS, model) == [["get_wood", "place_workbench",
                                                             "make_wood_pickaxe"]]
