"""Experiment 2 runner (experiments/predict.py)."""
import json
import subprocess
import sys
from types import SimpleNamespace

import pytest

pytest.importorskip("sklearn")

from experiments.predict import predict, one_seed
from skills.library import CHAINS


def test_prediction_is_the_first_step_times_the_cells():
    def c(b_ok, a_ok, b_done=0):
        return {"b_ok": b_ok, "a_ok": a_ok, "b_done": b_done}
    mx = {"chain": {"true": {"fam:x->y": c(8, 10), "fam:y->z": c(3, 6, b_done=2)}},
          "full": {"true": {"x->y": c(5, 10), "y->z": c(1, 2)}}}
    assert predict(0.5, ["x", "y", "z"], mx, "chain", "true", "fam") == [0.5, 0.4, 0.4 * 0.75]
    assert predict(0.5, ["x", "y", "z"], mx, "full", "true", "fam") == [0.5, 0.25, 0.125]


def test_a_prediction_of_zero_stays_zero_past_empty_cells():
    """A cell with no start inside the true I of A (never reached in the chain) is empty; once
    the prediction is 0 it does not turn into NaN."""
    def c(b_ok, a_ok):
        return {"b_ok": b_ok, "a_ok": a_ok, "b_done": 0}
    mx = {"chain": {"true": {"f:x->y": c(0, 10), "f:y->z": c(0, 0)}}}
    assert predict(1.0, ["x", "y", "z"], mx, "chain", "true", "f") == [1.0, 0.0, 0.0]


def test_true_rules_without_randomness_go_through_every_step():
    """The validation condition, seen through this runner: fixed layout, no randomness. The
    chains of the "moves" planner go through every step; the others fail only at a handoff."""
    a = SimpleNamespace(map="20x20", layout="fixed", collect_fail=0.0, durability=10, runs=3)
    out = one_seed((a, 0, ["true"]))["true"]
    for chain_name, chain in CHAINS.items():
        if chain_name.startswith("moves/"):
            assert out[chain_name]["ok_through"] == [3] * len(chain)
            assert out[chain_name]["labels"] == {"ok": 3}
        assert all(k == "ok" or k.startswith("L4") for k in out[chain_name]["labels"])


def test_ok_through_never_grows_along_a_chain():
    a = SimpleNamespace(map="20x20", layout="generated", collect_fail=0.2, durability=8, runs=5)
    out = one_seed((a, 0, ["true"]))["true"]
    for c in out.values():
        assert all(x >= y for x, y in zip(c["ok_through"], c["ok_through"][1:]))
        assert sum(c["labels"].values()) == 5 and c["labels"].get("ok", 0) == c["ok_through"][-1]


def test_predict_writes_json_summary_and_plot(tmp_path):
    world = ["--map", "10x10", "--layout", "generated"]
    subprocess.run([sys.executable, "-m", "experiments.matrix", *world, "--seeds", "2",
                    "--ns", "5", "--starts", "5", "--workers", "2", "--out", str(tmp_path)],
                   check=True)
    subprocess.run([sys.executable, "-m", "experiments.predict", *world, "--runs", "5",
                    "--workers", "2", "--matrix", str(tmp_path), "--out", str(tmp_path)],
                   check=True)
    data = json.loads((tmp_path / "generated+map10x10.json").read_text())
    assert data["models"] == ["true", "n=5"] and len(data["real"]) == 2
    curve = data["curves"]["n=5"]["v1/iron_pickaxe"]
    assert len(curve["real"]) == 2 and all(len(s) == 14 for s in curve["full"])
    assert "Whole chain by goal: real vs predicted" in (tmp_path / "generated+map10x10.md").read_text()
    assert (tmp_path / "generated+map10x10.png").stat().st_size > 0
    # a world with no matrix built for it is refused
    r = subprocess.run([sys.executable, "-m", "experiments.predict", "--map", "10x10",
                        "--layout", "fixed", "--matrix", str(tmp_path), "--out", str(tmp_path)],
                       capture_output=True, text=True)
    assert r.returncode != 0
