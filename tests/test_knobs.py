"""Experiment 4 runner (experiments/knobs.py)."""
import json
import subprocess
import sys

import pytest

pytest.importorskip("sklearn")

from experiments.knobs import settings


def test_every_setting_differs_from_the_base_in_one_factor():
    sets = settings(0.1)
    base = sets["base"]
    knobs = ("layout", "collect_fail", "durability", "p_start", "min_leaf", "min_leaf_I")
    for name, s in sets.items():
        if s["factor"] == "optimism":    # p_start, with an I' tree of min_leaf 5 for all three
            assert s["min_leaf_I"] == 5 and s["min_leaf"] == base["min_leaf"]   # T' untouched
            assert all(s[k] == base[k] for k in ("layout", "collect_fail", "durability"))
        elif name != "base":
            assert sum(s[k] != base[k] for k in knobs) == 1, name
    assert {s["level"] for s in sets.values() if s["factor"] == "collect_fail"} == \
        {0.0, 0.05, 0.2, 0.3}                          # 0.1 is the base itself


def test_knobs_writes_json_summary_and_plot(tmp_path):
    subprocess.run([sys.executable, "-m", "experiments.knobs", "--base-fail", "0.1",
                    "--map", "10x10", "--seeds", "1", "--starts", "2", "--runs", "2",
                    "--ns", "5", "--workers", "6", "--out", str(tmp_path)], check=True)
    data = json.loads((tmp_path / "knobs.json").read_text())
    assert set(data["results"]) == set(settings(0.1))
    md = (tmp_path / "knobs.md").read_text()
    for section in ("## Training data", "## Factor: optimism", "## Factor: layout",
                    "## Factor: collect_fail", "## Factor: durability"):
        assert section in md, section
    assert (tmp_path / "knobs.png").stat().st_size > 0
    # the report can be rebuilt from the stored runs alone
    (tmp_path / "knobs.md").unlink()
    subprocess.run([sys.executable, "-m", "experiments.knobs", "--base-fail", "0.1",
                    "--out", str(tmp_path), "--resummarize"], check=True)
    assert (tmp_path / "knobs.md").read_text() == md


def test_matrix_means_leave_out_pairs_of_chains_that_fail_validation():
    from experiments.knobs import main_pairs
    pairs = main_pairs()
    assert ("v1", "walk_to_workbench", "make_iron_pickaxe") not in pairs
    assert ("moves", "place_furnace", "make_iron_pickaxe") in pairs
