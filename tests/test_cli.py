"""The world flags of the scripts really reach the worlds (experiments/run.py, learning/report.py)."""
import argparse
import sys

import pytest

from env import world
from env.cli import add_world_args, apply_world_args, world_tag


def parse(*argv):
    p = argparse.ArgumentParser()
    add_world_args(p)
    return p.parse_args(list(argv))


def test_defaults_are_the_deterministic_main_map():
    a = parse()
    assert apply_world_args(a) == {"layout": "fixed", "collect_fail": 0.0,
                                   "pickaxe_durability": 10}
    assert world.MAP.width == 20 and world_tag(a) == "fixed"


def test_every_flag_is_passed_on_and_named():
    a = parse("--map", "40x40", "--layout", "generated", "--collect-fail", "0.3",
              "--durability", "6")
    assert apply_world_args(a) == {"layout": "generated", "collect_fail": 0.3,
                                   "pickaxe_durability": 6}
    assert world.MAP.width == 40
    assert world_tag(a) == "generated+fail0.3+dur6+map40x40"


@pytest.mark.parametrize("model", ["true", "tree"])
def test_run_builds_its_worlds_from_the_flags(model, monkeypatch, tmp_path):
    if model == "tree":
        pytest.importorskip("sklearn")
    from experiments import run
    from learning import data
    seen = []

    class Spy(world.Env):
        def __init__(self, seed=0, **kw):
            seen.append(kw)
            super().__init__(seed=seed, **kw)

    monkeypatch.setattr(run, "Env", Spy)
    monkeypatch.setattr(data, "Env", Spy)                 # the worlds the trees train in
    monkeypatch.setattr(sys, "argv", ["run", "--model", model, "--seeds", "1", "--runs", "1",
                                      "--n", "3", "--collect-fail", "0.25", "--durability", "7",
                                      "--out", str(tmp_path)])
    run.main()
    assert seen and all(kw == {"layout": "fixed", "collect_fail": 0.25,
                               "pickaxe_durability": 7} for kw in seen)
    assert (tmp_path / f"{model}{'-play-n3-learnboth-ps0.5-pd0.5' if model == 'tree' else ''}"
            f"+fixed+fail0.25+dur7.jsonl").exists()
