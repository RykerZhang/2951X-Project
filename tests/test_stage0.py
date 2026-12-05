"""Stage 0 runner (experiments/stage0.py): a tiny run writes both files with every check."""
import json
import subprocess
import sys

import pytest

pytest.importorskip("sklearn")


def test_stage0_writes_json_and_summary(tmp_path):
    subprocess.run([sys.executable, "-m", "experiments.stage0", "--map", "10x10",
                    "--layout", "generated", "--seeds", "2", "--ns", "5", "--heldout", "10",
                    "--workers", "2", "--out", str(tmp_path)], check=True)
    data = json.loads((tmp_path / "generated+map10x10.json").read_text())
    assert len(data["results"]) == 2
    checks = data["results"][0]["5"]["play"]["make_wood_pickaxe"]
    assert {"I", "T", "skill"} <= set(checks)
    assert "agree_true_I" in checks["I"] and "success_in_I" in checks["skill"]
    text = (tmp_path / "generated+map10x10.md").read_text()
    assert "Check 1" in text and "Check 2" in text and "Check 3" in text
