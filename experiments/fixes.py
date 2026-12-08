"""Handbook, part 2: how should the learning agent fix each break, and does the fix work?

    python -m experiments.fixes                   # worlds A and B, main and "declared" chains

Every fix is triggered by a symptom the agent sees at runtime (diagnostics/label.py,
label_runtime), never by the true label: the agent cannot see the true label.

    probe      (L1)        I' refused a start: start anyway, once. Whether T' then fires is
                           the label of a new I' example at that start state; I' is refit at
                           once, so later runs of the same seed learn from it.
    renew      (L2, worn-out L4)
                           before a mining skill that still needs k items, with durability d:
                           if d < k or P(L2 | d, k) > EPS (experiments/l2_model.py), first walk
                           to the workbench and craft a new pickaxe (renew_pickaxe below; wood
                           first if there is none). Also after a mining skill stalled with a
                           broken pickaxe: renew, then run the skill again. The agent knows p
                           here (it could estimate it from its own failed swings).
    backtrack  (L3_early)  a skill stalled (T' never fired, pickaxe not broken): an earlier
                           T' may have fired too early. Go back through the earlier collecting
                           skills, most recent first; collect one more of its item (at most
                           MAX_EXTRA) and replay the chain from there to the stalled skill
                           (walking back etc. may have to be redone). If that works, the chain
                           goes on; and the state in which the earlier T' fired becomes a
                           negative T' example only if the evidence is clean: the replayed
                           skills before the stalled one changed nothing but the position (no
                           item, durability or station), and the extra items were needed (fewer
                           of them are left than were collected: without them a recipe would
                           have lacked the item). Without these checks a replay that happened to
                           craft a new pickaxe, move a station, or walk past the workbench was
                           taken as evidence, and a few wrong examples ruined a T' learned from
                           5 (found in the first runs, 2026-12-06). Triggered by a
                           stall only: an early stop that shows as a refusal (I' right about the
                           missing item; 0.1% of the L3_early runs, results/runtime/) is left
                           to probe / bridge, which cannot repair it.
    bridge     (L4 from a wrong plan)
                           I' refused a start (after probe, if it is on and failed): try the
                           walking skills in the fixed order WALKS; after each, if I' now
                           accepts the skill, run it. No learning: a planner could learn the
                           skill effects from this, which is future work in the proposal.

The fixes were developed on these same seeds and worlds, so their numbers may be optimistic:
backtrack's learning rule was changed after the first runs (see above), and no confirmation on
new seeds was run. Setup: every chain of a chain set runs with no fix (baseline, as in
Experiment 2 but with until="runtime") and with each fix alone and all fixes together, in the
same worlds (seed * 100_000 + run) and from the same freshly trained model of the seed. The
fixed runs keep their own copy of the model, which learns over the runs of the seed (run by
run, every chain in turn). 10 seeds as in the proposal, 50 runs.

Chain sets: "main" (MAIN_CHAINS) and "declared" (the planner's other model, which believes
collecting leaves the agent where it was; it breaks at handoffs even with the true rules,
skills/library.py). Worlds: A (generated) and B (collect_fail 0.2).

Output, in --out (default results/fixes/):
    fixes.json   per world, chain set, seed, model, config: counts
    fixes.md     success with and without each fix, which baseline labels each fix repairs,
                 harm (baseline ok -> fixed not ok), learning over the runs, fix usage
"""
import argparse
import copy
import json
import statistics
import time
import warnings
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from types import SimpleNamespace

from env.world import Env, Craft, MAP, PICKAXES, features, use_map
from experiments.l2_model import p_l2
from experiments.matrix import StartA
from experiments.predict import tree_args
from experiments.run import run_chain, run_skill
from experiments.runtime import goal, USES_PICKAXE
from diagnostics.label import label, label_runtime
from learning.data import vec
from learning.models import TrueModel, TreeModel
from skills.library import SKILLS, CHAINS, MAIN_CHAINS, Skill, CollectNearest, has_pickaxe
from skills.planner import generated_chains

FIXES = ("probe", "renew", "backtrack", "bridge")
CONFIGS = ("none",) + FIXES + ("all",)
EPS = 0.05             # renew if a mining skill would fail with more than this probability
MAX_EXTRA = 2          # backtrack: extra items per earlier collecting skill
WALKS = ("walk_to_workbench", "walk_to_furnace", "walk_to_base", "walk_to_mine",
         "walk_to_forest")
WORLDS = {"A": dict(layout="generated", collect_fail=0.0, durability=10),
          "B": dict(layout="generated", collect_fail=0.2, durability=10)}


class RenewPickaxe(Skill):
    """Repair skill of the renew fix: craft a wood pickaxe at the workbench, which resets the
    shared durability to full (env/world.py). Hand-written by the agent's designer, so it
    runs with its true I and T."""
    name = "renew_pickaxe"

    def __init__(self, full):
        self.full = full

    def subgoal(self, s):
        return s.durability.get("pickaxe", 0) >= self.full

    def initiation(self, f):
        return f["wood"] >= 1 and f["near_workbench"] == 1 and \
            any(f[p] >= 1 for p in PICKAXES)

    def policy(self, s, t):
        return Craft("wood_pickaxe")


def chain_sets() -> dict:
    return {"main": {ch: CHAINS[ch] for ch in MAIN_CHAINS},
            "declared": generated_chains(SKILLS, models=("declared",))}


def done(rec) -> bool:
    return bool(rec.get("stopped_by_T_learned"))


def knows(model, name) -> bool:
    """Has the model learned I' and T' of this skill? (A learned model only knows the skills
    that ran during its training; the true rules know every skill.)"""
    trees = getattr(model, "trees", None)
    return trees is None or (name in trees["I"] and name in trees["T"])


class Agent:
    """Runs one chain with the given fixes; counts what the fixes did in self.used."""

    def __init__(self, env, model, fixes, p, full):
        self.env, self.model, self.fixes, self.p = env, model, fixes, p
        self.renew_skill = RenewPickaxe(full)
        self.used = Counter()

    def skill(self, sk, s, model=None):
        s, rec, _ = run_skill(self.env, sk, s, model or self.model, truth=False)
        return s, rec

    # ---------- renew ----------
    def renew(self, s) -> tuple:
        steps = ([] if features(s)["wood"] >= 1 else [SKILLS["get_wood"]]) + \
            [SKILLS["walk_to_workbench"]]
        for sk in steps:
            if not knows(self.model, sk.name) or not self.model.can_start(sk, s):
                return s, False
            s, rec = self.skill(sk, s)
            if not done(rec):
                return s, False
        s, rec = self.skill(self.renew_skill, s, TrueModel())
        self.used["renew"] += 1
        return s, done(rec)

    def needs_renew(self, sk, s) -> bool:
        if not (isinstance(sk, CollectNearest) and sk.tool):
            return False
        f = features(s)
        k = sk.count - f[sk.item]
        if k <= 0 or not has_pickaxe(f, sk.tool):
            return False
        return f["durability"] < k or p_l2(f["durability"], k, self.p) > EPS

    # ---------- probe ----------
    def probe(self, sk, s) -> tuple:
        x = vec(s)
        s, rec = self.skill(sk, s, StartA(self.model, sk.name))
        self.model.add_example("I", sk.name, x, done(rec))
        self.used["probe"] += 1
        return s, done(rec)

    # ---------- bridge ----------
    def bridge(self, sk, s) -> tuple:
        for name in WALKS:
            w = SKILLS[name]
            if name == sk.name or not knows(self.model, name) or not self.model.can_start(w, s):
                continue
            s, rec = self.skill(w, s)
            if done(rec) and self.model.can_start(sk, s):
                self.used["bridge"] += 1
                s, rec = self.skill(sk, s)
                return s, done(rec)
        return s, False

    # ---------- backtrack ----------
    def collect_one(self, sk, s) -> tuple:
        before = s.inventory.get(sk.item, 0)
        for t in range(MAP.max_steps):
            s, _ = self.env.step(s, sk.policy(s, t))
            if s.inventory.get(sk.item, 0) > before:
                return s, True
        return s, False

    def backtrack(self, chain, i, s, fired) -> tuple:
        """Collect one more item of an earlier collecting skill j, then replay chain[j+1..i]
        (the skills in between may have to be redone: walking back, ...)."""
        for j in range(i - 1, -1, -1):
            prev = SKILLS[chain[j]]
            if not isinstance(prev, CollectNearest) or j not in fired:
                continue
            for extra in range(1, MAX_EXTRA + 1):
                s, got = self.collect_one(prev, s)
                if not got:
                    break
                self.used["backtrack"] += 1
                s, ok, clean = self.replay(chain[j + 1:i + 1], s)
                if ok:
                    # learn only if the extra items were needed: without them some recipe
                    # would have lacked prev.item (fewer than `extra` left after the crafts)
                    needed = s.inventory.get(prev.item, 0) < extra
                    if clean and needed:
                        self.model.add_example("T", prev.name, fired[j], 0)
                    else:
                        self.used["backtrack_unclear"] += 1
                    return s, True
        return s, False

    def replay(self, names, s) -> tuple:
        """Run names in turn -> (state, all done, clean). clean = the skills before the last one
        changed nothing but the agent's position (no item, durability or station), so the extra
        item alone made the last one work."""
        def stuff(s):
            return dict(s.inventory), dict(s.durability), dict(s.stations)
        before = stuff(s)
        for k, name in enumerate(names):
            sk = SKILLS[name]
            if k == len(names) - 1:
                clean = stuff(s) == before
            if not self.model.can_start(sk, s):
                return s, False, False
            s, rec = self.skill(sk, s)
            if not done(rec):
                return s, False, False
        return s, True, clean

    # ---------- the chain ----------
    def run(self, chain, s) -> bool:
        fired = {}                          # i -> vec of the state in which T'_i fired
        for i, name in enumerate(chain):
            sk = SKILLS[name]
            if "renew" in self.fixes and self.needs_renew(sk, s):
                s, _ = self.renew(s)
            s, rec = self.skill(sk, s)
            ok = done(rec)
            if not ok and not rec["in_I_learned"]:                       # refused
                if "probe" in self.fixes:
                    s, ok = self.probe(sk, s)
                if not ok and "bridge" in self.fixes:
                    s, ok = self.bridge(sk, s)
            elif not ok:                                                # stalled
                # the symptom decides the fix (label_runtime): a broken pickaxe is renew's,
                # whether or not renew is on; only the other stalls are backtrack's
                if sk.name in USES_PICKAXE and features(s)["durability"] == 0:
                    if "renew" in self.fixes:
                        s, renewed = self.renew(s)
                        if renewed and self.model.can_start(sk, s):
                            s, rec = self.skill(sk, s)
                            ok = done(rec)
                elif "backtrack" in self.fixes and i > 0:
                    s, ok = self.backtrack(chain, i, s, fired)
            if not ok:
                return False
            fired[i] = vec(s)
        return all(s.inventory.get(item, 0) >= n for item, n in goal(chain).items())


def true_key(lab, info) -> str:
    return lab + ("_detected" if info.get("detected") else "")


def one_job(job) -> dict:
    """One world, chain set and seed: every model and config."""
    wname, set_name, seed, a = job
    w = WORLDS[wname]
    use_map(a.map)
    world = {"layout": w["layout"], "collect_fail": w["collect_fail"],
             "pickaxe_durability": w["durability"]}
    warnings.simplefilter("ignore")
    chains = chain_sets()[set_name]
    out = {}
    for mname in ["true"] + [f"n={n}" for n in a.ns]:
        base_model = TrueModel() if mname == "true" else TreeModel(
            seed=seed, n=int(mname.removeprefix("n=")), **tree_args(SimpleNamespace()), **world)
        models = {c: copy.deepcopy(base_model) for c in CONFIGS if c != "none"}
        res = {c: {"ok": Counter(), "runs": Counter(), "used": Counter(), "half": [0, 0]}
               for c in CONFIGS}
        for run in range(a.runs):
            for ch, chain in chains.items():
                env = Env(seed=seed * 100_000 + run, **world)
                records = run_chain(env, chain, env.reset(), base_model, until="runtime")
                lab = true_key(*label(records))
                base_ok = label_runtime(records, goal(chain), USES_PICKAXE)[0] == "ok"
                res["none"]["runs"][lab] += 1
                res["none"]["ok"][lab] += base_ok
                res["none"]["half"][run >= a.runs // 2] += base_ok
                for c in CONFIGS[1:]:
                    env = Env(seed=seed * 100_000 + run, **world)
                    agent = Agent(env, models[c], FIXES if c == "all" else (c,),
                                  w["collect_fail"], w["durability"])
                    ok = agent.run(chain, env.reset())
                    res[c]["runs"][lab] += 1
                    res[c]["ok"][lab] += ok
                    res[c]["half"][run >= a.runs // 2] += ok
                    res[c]["used"].update(agent.used)
        out[mname] = {c: {k: (dict(v) if isinstance(v, Counter) else v) for k, v in r.items()}
                      for c, r in res.items()}
    return {"world": wname, "set": set_name, "seed": seed, "results": out}


def mean_sd(values, digits=1) -> str:
    values = [v for v in values if v == v]
    if not values:
        return "-"
    sd = statistics.stdev(values) if len(values) > 1 else 0.0
    return f"{statistics.mean(values):.{digits}f} ± {sd:.{digits}f}"


def summary(data, a) -> str:
    jobs = data["jobs"]
    models = ["true"] + [f"n={n}" for n in a.ns]
    sets = chain_sets()
    lines = ["# Handbook, part 2: do the fixes work?", "",
             f"Each fix is triggered by a symptom the agent can see at runtime, never by the "
             f"true label. probe answers a refused start (L1): start anyway, once, and learn "
             f"from what happens. renew answers pickaxe wear (L2 and the worn-out L4): craft a "
             f"new pickaxe before a mining skill that cannot start or would fail with probability above "
             f"EPS = {EPS}, or after a stall with a broken pickaxe. backtrack answers a stall "
             f"(L3_early): go back to an earlier collecting skill, collect up to MAX_EXTRA = "
             f"{MAX_EXTRA} more items, and replay the chain from there. bridge answers a refused "
             f"start (L4 from a wrong plan; with probe on, only once probe has failed): try the "
             f"walking skills in a fixed order until I' accepts the skill.", "",
             "The fixes were developed on these same seeds and worlds. backtrack's learning "
             "rule was changed after the first runs, when wrong examples were found (see the "
             "docstring of experiments/fixes.py), and no confirmation on new seeds was run, so "
             "the success numbers below may be optimistic. The fixes also use knowledge of the "
             "skills: renew knows the true collect failure probability, backtrack knows which "
             "skills collect, and bridge tries a fixed list of walking skills.", "",
             f"We used {a.seeds} seeds x {a.runs} runs of every chain, for each world, chain "
             f"set, model and configuration, on the {a.map} map. World A has generated layouts and no randomness knobs; world B "
             f"adds collect failures with probability 0.2. Every configuration runs in "
             f"the same worlds and starts from the same freshly trained model of the seed. "
             f"\"none\" means no fix; it is the baseline, as in Experiment 2. \"all\" means "
             f"all four fixes together. A run succeeds if the goal is in the inventory at the "
             f"end.", "",
             f"There are two chain sets. main has the {len(sets['main'])} main chains. declared "
             f"has {len(sets['declared'])} chains from a planner model that believes collecting "
             f"leaves the agent where it was. Those chains break even with the true rules, so "
             f"they are not in the main results.", "",
             "The labels are those of the baseline run. L1 means I' refused a start that would "
             "have worked. L2 means the start was fine but the run failed; _detected means I' "
             "refused a start that would have failed. L3_early means T' fired before the "
             "subgoal held. L4 means the previous skill ended well, but its end state is "
             "outside the next skill's I; _detected means I' refused.", ""]
    for wname in WORLDS:
        for set_name in ("main", "declared"):
            js = [j for j in jobs if j["world"] == wname and j["set"] == set_name]
            if not js:
                continue
            lines += [f"## World {wname}, {set_name} chains", "",
                      "### Success (% of runs, mean ± sd over the seeds)", "",
                      "| model | " + " | ".join(CONFIGS) + " |", "|---|" + "---|" * len(CONFIGS)]
            for m in models:
                cells = []
                for c in CONFIGS:
                    per = [100 * sum(j["results"][m][c]["ok"].values()) /
                           sum(j["results"][m][c]["runs"].values()) for j in js]
                    cells.append(mean_sd(per))
                lines.append(f"| {m} | " + " | ".join(cells) + " |")
            lines += ["", "### Which breaks each fix repairs", "",
                      "Each row is a label of the baseline run, with its share of all runs. "
                      "Each cell is the % of those runs that reach the goal under that "
                      "configuration, summed over the seeds. The ok row shows harm: if a fix "
                      "breaks runs that worked without it, the value drops below 100.", ""]
            for m in models:
                runs = Counter()
                oks = {c: Counter() for c in CONFIGS}
                for j in js:
                    for c in CONFIGS:
                        oks[c].update(j["results"][m][c]["ok"])
                    runs.update(j["results"][m]["none"]["runs"])
                total = sum(runs.values())
                labs = sorted(runs, key=lambda k: (k != "ok", -runs[k]))
                lines += [f"{m}:", "", "| baseline label | % of runs | " + " | ".join(CONFIGS)
                          + " |", "|---|---|" + "---|" * len(CONFIGS)]
                for lab in labs:
                    lines.append(f"| {lab} | {100 * runs[lab] / total:.2f} | " + " | ".join(
                        f"{100 * oks[c][lab] / runs[lab]:.1f}" for c in CONFIGS) + " |")
                lines.append("")
            lines += ["### Learning over the runs and fix usage", "",
                      "Success in the first and the second half of a seed's runs, and how often "
                      "each fix acted per run. The runs with fixes keep learning from one run to "
                      "the next; the baseline does not.", "",
                      "| model | config | first half | second half | probe | renew | backtrack "
                      "| (not learned: replay not clean) | bridge |",
                      "|---|---|---|---|---|---|---|---|---|"]
            for m in models:
                for c in CONFIGS:
                    half = [sum(j["results"][m][c]["half"][h] for j in js) for h in (0, 1)]
                    n = sum(sum(j["results"][m][c]["runs"].values()) for j in js)
                    used = Counter()
                    for j in js:
                        used.update(j["results"][m][c]["used"])
                    lines.append(f"| {m} | {c} | {200 * half[0] / n:.1f} | "
                                 f"{200 * half[1] / n:.1f} | " +
                                 " | ".join(f"{used[f] / n:.3f}" for f in
                                            ("probe", "renew", "backtrack", "backtrack_unclear",
                                             "bridge")) + " |")
            lines.append("")
    return "\n".join(lines)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--map", default="20x20")
    p.add_argument("--worlds", nargs="+", default=list(WORLDS))
    p.add_argument("--sets", nargs="+", default=["main", "declared"])
    p.add_argument("--seeds", type=int, default=10, help="as in the proposal")
    p.add_argument("--runs", type=int, default=50)
    p.add_argument("--ns", type=int, nargs="+", default=[5, 20, 200])
    p.add_argument("--workers", type=int, default=10)
    p.add_argument("--out", default="results/fixes")
    p.add_argument("--resummarize", action="store_true", help="rewrite fixes.md from fixes.json")
    a = p.parse_args()
    out = Path(a.out)
    if a.resummarize:
        data = json.loads((out / "fixes.json").read_text())
        (out / "fixes.md").write_text(summary(data, SimpleNamespace(**data["args"])) + "\n")
        print(f"fixes: summary rewritten from {out / 'fixes.json'}")
        return
    t0 = time.time()
    jobs = [(w, st, seed, a) for w in a.worlds for st in a.sets for seed in range(a.seeds)]
    with ProcessPoolExecutor(a.workers) as ex:
        results = list(ex.map(one_job, jobs))
    data = {"args": vars(a), "jobs": results}
    out.mkdir(parents=True, exist_ok=True)
    (out / "fixes.json").write_text(json.dumps(data))
    (out / "fixes.md").write_text(summary(data, a) + "\n")
    print(f"fixes: {len(jobs)} jobs, {time.time() - t0:.0f}s -> {out}/fixes.json / .md")


if __name__ == "__main__":
    main()
