"""Hand-built cases for the labeling rules. TODO attribution lane: grow this to at least
10 cases, covering L3_late and other."""
from diagnostics.label import label

OK = {"outcome": "ok", "in_I": True, "in_D": True}


def rec(**kw):
    base = {"in_I": True, "in_I_learned": True, "in_D": True, "outcome": "ok",
            "next_ok_if_stopped_at_T_true": None}
    base.update(kw)
    return base


def test_l4_undetected():
    assert label([OK, rec(in_I=False, in_D=False, outcome="fail_at_start")]) == \
        ("L4", {"pos": 1, "detected": False})


def test_l4_detected():
    assert label([OK, rec(in_I=False, in_I_learned=False, outcome="stuck")])[1]["detected"]


def test_l1():
    assert label([OK, rec(in_I_learned=False, outcome="stuck")])[0] == "L1"


def test_l2():
    assert label([rec(in_D=False, outcome="fail_mid")])[0] == "L2"


def test_l3_early():
    assert label([rec(outcome="wrong_stop")])[0] == "L3_early"


def test_earliest_failure_wins():
    recs = [rec(outcome="wrong_stop"), rec(in_I=False, outcome="fail_at_start")]
    assert label(recs)[0] == "L3_early"


def test_refusing_a_start_that_would_fail_is_l2_detected():
    """In I but not in D, and I' refused: the agent avoided an L2 failure; not an L1."""
    assert label([OK, rec(in_I_learned=False, in_D=False, outcome="stuck")]) == \
        ("L2", {"pos": 1, "detected": True})


def test_never_stopping_after_reaching_t_is_l3_late():
    assert label([OK, rec(outcome="fail_mid", T_true_reached=True)]) == \
        ("L3_late", {"pos": 1, "never_stopped": True})


def test_failing_inside_d_without_reaching_t_is_other():
    assert label([rec(outcome="fail_mid", T_true_reached=False)])[0] == "other"


def test_never_stopping_in_a_real_run():
    """A model whose T' never fires: walk_to_forest reaches its subgoal, keeps going until the step
    limit, and the chain is labeled L3_late at that skill."""
    from env.world import Env
    from experiments.run import run_chain
    from learning.models import TrueModel

    class NeverDone(TrueModel):
        def is_done(self, skill, s):
            return False

    env = Env(seed=0)
    records = run_chain(env, ["walk_to_forest", "get_wood"], env.reset(pos=(5, 2)), NeverDone())
    assert records[0]["T_true_reached"] and not records[0]["stopped_by_T_learned"]
    assert label(records) == ("L3_late", {"pos": 0, "never_stopped": True})
