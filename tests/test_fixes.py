"""Handbook part 2: the fixes (experiments/fixes.py)."""
import subprocess
import sys
import warnings

from env.world import Env, features
from experiments.fixes import Agent, chain_sets, RenewPickaxe

from learning.data import vec
from learning.models import TrueModel, TreeModel
from skills.library import CHAINS, SKILLS


class EarlyIron(TrueModel):
    """T' of mine_iron fires at once (an L3_early), and I' of make_iron_pickaxe ignores the
    iron (optimistic, as the n = 5 trees are): the chain then stalls at make_iron_pickaxe,
    the symptom backtrack answers. Everything else is right."""
    def is_done(self, skill, s):
        return skill.name == "mine_iron" or super().is_done(skill, s)

    def can_start(self, skill, s):
        f = features(s)
        if skill.name == "make_iron_pickaxe":
            return f["near_workbench"] == 1 and f["near_furnace"] == 1
        return super().can_start(skill, s)


def test_backtrack_repairs_an_early_stop():
    chain = CHAINS["moves/iron_pickaxe#00"]
    env = Env(seed=0)
    assert not Agent(env, EarlyIron(), (), 0.0, 10).run(chain, env.reset())
    env = Env(seed=0)
    agent = Agent(env, EarlyIron(), ("backtrack",), 0.0, 10)
    assert agent.run(chain, env.reset()) and agent.used["backtrack"] >= 1


def test_bridge_repairs_a_wrong_plan():
    """The "declared" plan calls make_stone_pickaxe right after mine_stone, away from the
    workbench (an L4 even with the true rules); walking to the workbench repairs it."""
    chain = chain_sets()["declared"]["declared/stone_pickaxe#00"]
    assert chain[-2:] == ["mine_stone", "make_stone_pickaxe"]
    env = Env(seed=0)
    assert not Agent(env, TrueModel(), (), 0.0, 10).run(chain, env.reset())
    env = Env(seed=0)
    agent = Agent(env, TrueModel(), ("bridge",), 0.0, 10)
    assert agent.run(chain, env.reset()) and agent.used["bridge"] == 1


def test_renew_resets_the_pickaxe_and_uses_one_wood():
    from experiments.run import run_skill
    env = Env(seed=0)
    s = env.reset()
    for name in ("get_wood", "place_workbench", "make_wood_pickaxe", "mine_stone"):
        s, rec, _ = run_skill(env, SKILLS[name], s, TrueModel())
    f = features(s)
    agent = Agent(env, TrueModel(), ("renew",), 0.2, 10)
    s2, ok = agent.renew(s)
    assert ok and features(s2)["durability"] == 10 and features(s2)["wood"] == f["wood"] - 1
    assert RenewPickaxe(10).subgoal(s2)


def test_needs_renew_uses_the_l2_model():
    env = Env(seed=0)
    from experiments.run import run_skill
    s = env.reset()
    for name in ("get_wood", "place_workbench", "make_wood_pickaxe"):
        s, _, _ = run_skill(env, SKILLS[name], s, TrueModel())
    mine = SKILLS["mine_stone"]                             # needs 6, durability 10
    assert not Agent(env, TrueModel(), ("renew",), 0.0, 10).needs_renew(mine, s)
    assert Agent(env, TrueModel(), ("renew",), 0.3, 10).needs_renew(mine, s)   # P(L2) = 15%
    s.durability["pickaxe"] = 5                              # cannot even start
    assert Agent(env, TrueModel(), ("renew",), 0.0, 10).needs_renew(mine, s)
    assert not Agent(env, TrueModel(), ("renew",), 0.0, 10).needs_renew(SKILLS["get_wood"], s)


def test_a_tree_learns_one_more_example():
    warnings.simplefilter("ignore")
    m = TreeModel(seed=0, n=5)
    s = Env(seed=0).reset()
    x = vec(s)
    before, p0 = len(m.data["get_wood"]["T"]), m.prob("T", "get_wood", x)
    for _ in range(3):
        m.add_example("T", "get_wood", x, 1)
    assert len(m.data["get_wood"]["T"]) == before + 3
    assert m.prob("T", "get_wood", x) > p0                   # refit, and the cache was cleared


def test_runs_and_resummarizes(tmp_path):
    args = [sys.executable, "-m", "experiments.fixes", "--map", "10x10", "--worlds", "A",
            "--sets", "main", "--seeds", "1", "--runs", "1", "--ns", "5", "--workers", "1",
            "--out", str(tmp_path)]
    subprocess.run(args, check=True, capture_output=True)
    md = (tmp_path / "fixes.md").read_text()
    assert "## World A, main chains" in md and "| n=5 |" in md
    subprocess.run(args + ["--resummarize"], check=True, capture_output=True)
    assert (tmp_path / "fixes.md").read_text() == md


def test_backtrack_learns_only_from_a_clean_replay():
    """The iron case: the replay (walk back, furnace already there) changes nothing but the
    position, so the early T' is taught; a replay that crafts or places is not evidence."""
    taught = []

    class Spy(EarlyIron):
        def add_example(self, kind, name, x, y):
            taught.append((kind, name, y))

    chain = CHAINS["moves/iron_pickaxe#00"]
    env = Env(seed=0)
    assert Agent(env, Spy(), ("backtrack",), 0.0, 10).run(chain, env.reset())
    assert taught == [("T", "mine_iron", 0)]

    env = Env(seed=0)
    agent = Agent(env, TrueModel(), ("backtrack",), 0.0, 10)
    s = env.reset()
    from experiments.run import run_skill
    for name in ("get_wood", "place_workbench"):
        s, _, _ = run_skill(env, SKILLS[name], s, TrueModel())
    # crafting before the last skill changes the inventory: not clean
    _, ok, clean = agent.replay(["make_wood_pickaxe", "make_wood_sword"], s)
    assert ok and not clean
    _, ok, clean = agent.replay(["walk_to_forest", "walk_to_workbench", "make_wood_sword"], s)
    assert ok and clean                                     # walking only: clean
