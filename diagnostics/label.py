"""Failure labeling (owned by the attribution lane). Reads only log records; never imports
the environment code.

label()          T1 rules: uses ground truth (in_I, in_D, ...), i.e. the simulator's view
label_runtime()  T2 rules: may only use fields the agent can observe -- TODO once T2 is defined
"""


def label(records: list[dict]) -> tuple[str, dict]:
    """All records of one chain (in time order) -> (label, extra info).
    For each skill, check in order: start (L3 late / L4 / L1) -> execution (L2) -> end (L3 early).
    The first check that fails is the label of the chain.

    Extra info: "pos" = index of the skill the label is charged to; "detected" (L4, L2) = the
    agent's I' refused to start, so the agent knew it could not go on; "never_stopped" (L3_late)
    = T' never fired although T was reached, so the skill ran out of steps."""
    for i, r in enumerate(records):
        o = r["outcome"]
        if o == "ok":
            continue
        if o in ("stuck", "fail_at_start") and i > 0 \
                and records[i - 1].get("next_ok_if_stopped_at_T_true"):
            return "L3_late", {"pos": i - 1}
        if not r["in_I"]:
            return "L4", {"pos": i, "detected": o == "stuck"}
        if o == "stuck":
            # I' refused a start that is in I. If the run would really have succeeded (in D)
            # this is L1; if not, I' correctly avoided an L2 failure (L2, detected).
            if r["in_D"]:
                return "L1", {"pos": i}
            return "L2", {"pos": i, "detected": True}
        if o in ("fail_at_start", "fail_mid"):
            if not r["in_D"]:
                return "L2", {"pos": i}
            # In D but failed: T' never said done although T was reached -> stopped too late.
            if r.get("T_true_reached"):
                return "L3_late", {"pos": i, "never_stopped": True}
            return "other", {"pos": i}
        if o == "wrong_stop":
            return "L3_early", {"pos": i}
        return "other", {"pos": i}
    return "ok", {}


def label_runtime(records: list[dict]) -> tuple[str, dict]:
    """TODO attribution lane (once T2 is defined): infer the label from fields the agent can see,
    e.g. in_I_learned, outcome, the step at which the failure happened, features.
    Must NOT read ground-truth fields such as in_I, in_D, T_true_at_stop."""
    raise NotImplementedError
