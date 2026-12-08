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
    assert c["L4_detected"] == 14 and c["L4_undetected"] == 41 and c["L4_worn_out"] == 0


def test_counts_keep_l2_detected_apart():
    c = counts({"runs": 10, "labels": {"ok": 5, "L2@3": 2, "L2_detected@4": 3}})
    assert c["L2"] == 2 and c["L2_detected"] == 3 and c["fail"] == 5 and c["detected"] == 3
    assert c[(4, "L2_detected")] == 3 and c[(3, "L2")] == 2


def test_worn_out_l4_needs_only_a_new_pickaxe():
    """mine_coal cannot start with 1 durability left for 2 coal: an L4 from a worn-out pickaxe.
    Without a pickaxe at all it is not."""
    from experiments.predict import worn_out
    from skills.library import SKILLS
    from env.world import FEATURE_NAMES
    f = {k: 0 for k in FEATURE_NAMES}
    f.update(wood_pickaxe=1, durability=1, region=2)
    world = {"pickaxe_durability": 8}
    assert worn_out(SKILLS["mine_coal"], f, world)
    assert not worn_out(SKILLS["mine_coal"], {**f, "wood_pickaxe": 0, "durability": 0}, world)
    assert not worn_out(SKILLS["mine_coal"], {**f, "durability": 2}, world)    # can start


def test_failures_reads_the_runs_of_experiment_2(tmp_path):
    world = ["--map", "10x10", "--layout", "generated"]
    subprocess.run([sys.executable, "-m", "experiments.matrix", *world, "--seeds", "2",
                    "--ns", "5", "--starts", "5", "--workers", "2", "--out", str(tmp_path)],
                   check=True)
    subprocess.run([sys.executable, "-m", "experiments.predict", *world, "--runs", "5",
                    "--workers", "2", "--matrix", str(tmp_path), "--out", str(tmp_path / "p")],
                   check=True)
    subprocess.run([sys.executable, "-m", "experiments.failures", *world,
                    "--predict", str(tmp_path / "p"), "--out", str(tmp_path / "f")], check=True)
    md = (tmp_path / "f" / "generated+map10x10.md").read_text()
    for section in ("H1: share of failed runs per label, by chain family",
                    "H1: distinct break points", "H2: % of runs broken by each label",
                    "H2: in how many seeds", "Where the chains break"):
        assert section in md, section
    assert "World A: each world has its own layout" in md
    assert "## Validation condition (proposal)" in md
    assert "## Chains that fail the validation condition (reported apart)" in md
    assert "L1_proposal" in md
    assert (tmp_path / "f" / "generated+map10x10.png").stat().st_size > 0
    assert (tmp_path / "f" / "generated+map10x10_l4.png").stat().st_size > 0
    # Experiment 2's report can be rebuilt from the stored runs alone
    md2 = (tmp_path / "p" / "generated+map10x10.md").read_text()
    subprocess.run([sys.executable, "-m", "experiments.predict", *world, "--matrix", str(tmp_path),
                    "--out", str(tmp_path / "p"), "--resummarize"], check=True)
    assert (tmp_path / "p" / "generated+map10x10.md").read_text() == md2
    # no Experiment 2 runs for this world -> refused
    r = subprocess.run([sys.executable, "-m", "experiments.failures", "--map", "10x10",
                        "--predict", str(tmp_path), "--out", str(tmp_path / "f")],
                       capture_output=True, text=True)
    assert r.returncode != 0 and "experiments.predict" in r.stderr
