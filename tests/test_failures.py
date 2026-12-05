"""Experiment 3 runner (experiments/failures.py)."""
import json
import subprocess
import sys

import pytest

from experiments.failures import parse, counts

pytest.importorskip("sklearn")


def test_parse_splits_kind_detected_and_position():
    assert parse("ok") == ("ok", False, None)
    assert parse("L4_detected@13") == ("L4", True, 13)
    assert parse("L3_early@4") == ("L3_early", False, 4)
    assert parse("L2_detected@0") == ("L2", True, 0)


def test_counts_add_up_to_the_failed_runs():
    c = counts({"runs": 200, "labels": {"ok": 126, "L4@13": 41, "L4_detected@6": 14,
                                        "L2@6": 7, "L2@5": 12}})
    assert c["fail"] == 74 and c["fail"] + 126 == c["runs"]
    assert c["L4"] == 55 and c["L2"] == 19 and c["detected"] == 14
    assert c[(13, "L4")] == 41 and c[(6, "L2")] == 7 and c["L1"] == 0


def test_failures_reads_the_runs_of_experiment_2(tmp_path):
    world = ["--map", "10x10", "--layout", "generated"]
    subprocess.run([sys.executable, "-m", "experiments.matrix", *world, "--seeds", "2",
                    "--ns", "5", "--starts", "5", "--workers", "2", "--out", str(tmp_path)],
                   check=True)
    subprocess.run([sys.executable, "-m", "experiments.predict", *world, "--runs", "5",
                    "--workers", "2", "--matrix", str(tmp_path), "--out", str(tmp_path)],
                   check=True)
    subprocess.run([sys.executable, "-m", "experiments.failures", *world,
                    "--predict", str(tmp_path), "--out", str(tmp_path / "f")], check=True)
    md = (tmp_path / "f" / "generated+map10x10.md").read_text()
    assert "Share of failed runs per label (H1)" in md and "Where the chains break" in md
    assert (tmp_path / "f" / "generated+map10x10.png").stat().st_size > 0
    # no Experiment 2 runs for this world -> refused
    r = subprocess.run([sys.executable, "-m", "experiments.failures", "--map", "10x10",
                        "--predict", str(tmp_path), "--out", str(tmp_path / "f")],
                       capture_output=True, text=True)
    assert r.returncode != 0 and "experiments.predict" in r.stderr
