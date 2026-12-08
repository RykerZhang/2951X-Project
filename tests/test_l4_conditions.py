"""When does L4 dominate? (experiments/l4_conditions.py)"""
from experiments.l4_conditions import kind, shares, summary, KINDS


def job(world, set_name, runs):
    return {"world": world, "set": set_name,
            "results": {"true": {"none": {"runs": runs}}}}


def test_shares_pool_detected_labels():
    jobs = [job("A", "declared", {"ok": 1, "L4_detected": 2, "L4": 1}),
            job("A", "declared", {"ok": 4}), job("B", "declared", {"L2": 4})]
    sh = shares(jobs, "A", "declared", "true")
    assert kind("L2_detected") == "L2_detected" and kind("L4_detected") == "L4"
    assert sh["L4"] == [75.0, 0.0] and sh["ok"] == [25.0, 100.0] and set(sh) == set(KINDS)


def test_summary_reports_both_conditions():
    fixes = {"args": {"seeds": 1, "runs": 4, "ns": []},
             "jobs": [job(w, st, {"ok": 4}) for w in "AB" for st in ("main", "declared")]}
    md = summary(fixes, ["true"], [(10, 0.2, 5.8, 2.4)], [(7, "moves/iron_pickaxe#03", 100.0)],
                 [("declared/x", "L4", "mine_stone -> make_stone_pickaxe"), ("declared/y", "ok", "-")])
    assert "1 of the 2 declared chains break with L4" in md
    assert "| 7 | moves/iron_pickaxe#03 | 100.0 |" in md
