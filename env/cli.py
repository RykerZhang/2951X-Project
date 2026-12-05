"""Command-line knobs of the world, shared by experiments/run.py and learning/report.py so that
both scripts build exactly the same worlds from the same flags."""
from env.world import Env, MAPS, use_map


def add_world_args(p):
    """Add --map and the three randomness knobs of Env to an argparse parser."""
    g = p.add_argument_group("world")
    g.add_argument("--map", choices=MAPS, default="20x20",
                   help="20x20 = main experiments, 40x40 = extra experiment, 10x10 = tests only")
    g.add_argument("--layout", choices=Env.LAYOUTS, default="fixed",
                   help="fixed = default layout (validation), generated = new world each episode")
    g.add_argument("--collect-fail", type=float, default=0.0, help="Env collect_fail")
    g.add_argument("--durability", type=int, default=10, help="Env pickaxe_durability")


def apply_world_args(a) -> dict:
    """Switch to the chosen map and return the Env keyword arguments for the parsed flags."""
    use_map(a.map)
    return {"layout": a.layout, "collect_fail": a.collect_fail,
            "pickaxe_durability": a.durability}


def world_tag(a) -> str:
    """Short name of the world settings for log file names; defaults are left out."""
    tag = a.layout
    if a.collect_fail:
        tag += f"+fail{a.collect_fail}"
    if a.durability != 10:
        tag += f"+dur{a.durability}"
    if a.map != "20x20":
        tag += f"+map{a.map}"
    return tag
