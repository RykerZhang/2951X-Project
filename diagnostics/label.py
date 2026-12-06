"""Failure labeling (owned by the attribution lane). Reads only log records; never imports
the environment code.

label()          T1 rules: uses ground truth (in_I, in_D, ...), i.e. the simulator's view
label_runtime()  T2 rules: only the fields the agent can observe (RUNTIME_FIELDS)
"""

# What the agent sees of one skill run: which skill, what it observed when the skill started and
# ended (features f(s), learning/data.py), whether its own I' let it start, whether its own T'
# fired, and whether some action had no effect. Never in_I, in_D, T_true_*, outcome.
RUNTIME_FIELDS = ("skill", "features", "end_features", "in_I_learned", "stopped_by_T_learned",
                  "action_failed")

# Symptom -> the labels (label()) it can come from, by the rules of label(). Any T' that fired
# before the symptom may have fired wrongly (T' said done, the subgoal did not hold): label()
# then charges that earlier skill (L3_early, or L4 if it had started outside its I), so every
# symptom after the first skill keeps those two. The handbook question "can a break be
# identified at runtime?" is how many of these a symptom keeps in practice
# (experiments/runtime.py measures it).
CANDIDATES = {
    "ok":                     ("ok", "L3_early", "L4"),   # a wrong early stop made up for later
    "refused_first":          ("L1", "L2"),               # no previous skill
    "refused_pickaxe_broken": ("L4", "L1", "L2", "L3_late", "L3_early"),
    "refused":                ("L1", "L2", "L3_late", "L4", "L3_early"),
    "stalled_pickaxe_broken": ("L2", "L4", "L3_late", "other", "L3_early"),
    "stalled":                ("L2", "L3_late", "L4", "other", "L3_early"),
    "goal_missing":           ("L3_early", "L4"),
}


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


def label_runtime(records: list[dict], goal: dict | None = None,
                  uses_pickaxe=frozenset()) -> tuple[str, dict]:
    """The break as the agent itself sees it, from RUNTIME_FIELDS only (records of a chain run
    with until="runtime": it stops only where the agent would). Returns (symptom, info), info =
    {"pos": skill index, "candidates": CANDIDATES[symptom]}.

    goal          {item: count} the chain is for (the agent knows its task); checked in the
                  last record's end features when every T' fired
    uses_pickaxe  names of the skills that mine with a pickaxe (the agent knows its skills'
                  tools, as it knows whether they move); a pickaxe is broken when the
                  observed durability is 0

    Symptoms, first one along the chain:
        refused_first           I' refused the first skill
        refused_pickaxe_broken  I' refused a mining skill while the pickaxe is broken
        refused                 I' refused any other start
        stalled_pickaxe_broken  T' never fired in a mining skill that ended with a broken pickaxe
        stalled                 T' never fired (the skill ran out of steps)
        goal_missing            every T' fired, but the goal is not in the inventory
        ok                      every T' fired and the goal is in the inventory"""
    for i, r in enumerate(records):
        r = {k: r[k] for k in RUNTIME_FIELDS if k in r}      # nothing else may be read
        broken = r["skill"] in uses_pickaxe
        if not r["in_I_learned"]:
            sym = "refused_first" if i == 0 else \
                "refused_pickaxe_broken" if broken and r["features"]["durability"] == 0 else \
                "refused"
            return sym, {"pos": i, "candidates": CANDIDATES[sym]}
        if not r["stopped_by_T_learned"]:
            sym = "stalled_pickaxe_broken" if broken and r["end_features"]["durability"] == 0 \
                else "stalled"
            return sym, {"pos": i, "candidates": CANDIDATES[sym]}
    end = records[-1]["end_features"]
    if goal and any(end[item] < n for item, n in goal.items()):
        return "goal_missing", {"pos": len(records) - 1, "candidates": CANDIDATES["goal_missing"]}
    return "ok", {"candidates": CANDIDATES["ok"]}
