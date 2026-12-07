"""Handbook part 1 (experiments/runtime.py)."""
import subprocess
import sys

from experiments.runtime import goal, check
from skills.library import CHAINS


def test_goal_of_a_chain():
    assert goal(CHAINS["moves/iron_pickaxe#00"]) == {"iron_pickaxe": 1}
    assert goal(CHAINS["v1/stone"]) == {"stone": 6}


def test_check_against_experiment_2(tmp_path):
    import json
    res = [{"true": {ch: {"labels": {"ok": 2}} for ch in CHAINS}}]
    p = tmp_path / "w.json"
    p.write_text(json.dumps({"args": {"runs": 2}, "real": res}))
    assert "same true labels" in check(res, ["true"], p, 2)
    bad = [{"true": {ch: {"labels": {"ok": 1, "L2@3": 1}} for ch in CHAINS}}]
    assert "MISMATCH" in check(bad, ["true"], p, 2)
    assert "Not checked" in check(res, ["true"], tmp_path / "none.json", 2)


def test_runs_and_resummarizes(tmp_path):
    args = [sys.executable, "-m", "experiments.runtime", "--map", "10x10", "--layout",
            "generated", "--collect-fail", "0.2", "--seeds", "1", "--runs", "3", "--ns", "5",
            "--out", str(tmp_path)]
    subprocess.run(args, check=True, capture_output=True)
    md = (tmp_path / "generated+fail0.2+map10x10.md").read_text()
    assert "## true" in md and "## n=5" in md
    subprocess.run(args + ["--resummarize"], check=True, capture_output=True)
    assert (tmp_path / "generated+fail0.2+map10x10.md").read_text() == md
