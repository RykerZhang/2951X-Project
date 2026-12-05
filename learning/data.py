"""Training data for the learned I'_o and T'_o (owned by the learning lane).

One sample unit is one REAL RUN of a skill: put the agent in a start state, execute the skill's
policy until its true subgoal holds or MAP.max_steps actions are used up, and record
    I' example    (f(start state), did the run reach the subgoal?)
    T' examples   (f(s), is the subgoal reached in s?)  for every state s visited in the run,
                  each distinct example once per run (a run that is stuck repeats one state
                  up to MAP.max_steps times; counting it each time would swamp the T' data)
Labels come only from running the policy and from skill.subgoal (judged by the simulator).
skill.initiation is never called here: copying the true I into the labels would be cheating.

Where the start states come from is the `source` knob:
    "play"    (default; the "many random states" of the proposal) the agent plays the tech tree:
              it runs, with true termination, a chain that uses the skill up to the point where
              the skill is called, then makes 0..PLAY_DETOURS detours (skills drawn uniformly
              from all skills), and the skill starts wherever that left the agent. Every such
              state is reachable in the game, and it is near the states where the skill is
              used, but not the same: the detours move it (Experiment 2 asks whether that
              difference matters)
    "chain"   the states in which the skill is invoked when the chains in CHAINS are executed
              (with true termination), i.e. exactly the states the agent meets in the
              experiments. A control: training on the test distribution
    "random"  a uniformly random position and inventory (the recipe in README 2.3). Mostly
              states the game never reaches; crafting skills see almost no successes
Uniform random play (no chain) was tried and rejected: in 40 random skill calls per episode it
never reached a successful mine_iron or make_iron_pickaxe, so those skills would get no
positive examples at all.

A start state in which the subgoal already holds is "vacuous": the run does nothing and still
"succeeds". Such a run says nothing about whether the policy works, so by default it gives no
I' example (drop_vacuous=True). It still gives a T' example.

This module uses only the shared contracts of env/ and skills/ and never imports experiments/.
"""
import random
import warnings

from env.world import Env, features, FEATURE_NAMES, MAP, reachable
from skills.library import SKILLS, CHAINS

# Largest count of each item that a random start state may hold. World owner: when you add an
# item to the world, add it here too (test_random_states_vary_every_feature fails until you do).
INVENTORY_MAX = {"wood": 8, "stone": 6, "coal": 2, "iron": 2, "wood_pickaxe": 1,
                 "stone_pickaxe": 1, "iron_pickaxe": 1, "furnace": 1, "workbench": 1,
                 "wood_sword": 1, "stone_sword": 1, "iron_sword": 1}

# Worlds used for training and for held-out evaluation never share a seed with each other, nor
# with the experiment worlds (experiments/run.py uses seeds far below 10**9).
ENV_SEED_BASE = {"train": 10**9, "heldout": 2 * 10**9}

# Give up after TRIES * n attempts if a skill still has fewer than n I' examples.
TRIES = 20

# Largest number of random detours before the skill starts (source="play"). Fixed before
# looking at any experiment result.
PLAY_DETOURS = 3

SOURCES = ("play", "chain", "random")


def vec(s) -> tuple:
    """The feature vector f(s), in FEATURE_NAMES order. All a learned model may look at."""
    f = features(s)
    return tuple(f[k] for k in FEATURE_NAMES)


def random_state(env, rng):
    """A uniformly random start state: any empty cell the agent could have walked to, any
    inventory within INVENTORY_MAX, any remaining tool durability. The layout comes from
    env.reset(), so it follows env's layout."""
    inv = {item: rng.randint(0, top) for item, top in INVENTORY_MAX.items()}
    s = env.reset(inventory=inv)
    s.pos = rng.choice(sorted(reachable(s)))
    for tool, full in s.durability.items():
        s.durability[tool] = rng.randint(0, full)
    return s


def true_run(env, skill, s, max_steps=None):
    """Really execute `skill` from `s` with its TRUE termination. Same loop as
    experiments.run.in_D, but on the real env and keeping the visited states.
    max_steps defaults to the step limit of the current map (MAP.max_steps).
    Returns (visited states, reached the subgoal?)."""
    max_steps = max_steps or MAP.max_steps
    visited = [s]
    for t in range(max_steps):
        if skill.subgoal(s):
            return visited, True
        s, _ = env.step(s, skill.policy(s, t))
        visited.append(s)
    return visited, skill.subgoal(s)


def uses(name, chains=CHAINS) -> list:
    """Every place where skill `name` is called in a chain, as (chain, index) pairs."""
    return [(chain, i) for chain in chains.values() for i, x in enumerate(chain) if x == name]


def play_state(env, chain, i, rng, skills=SKILLS, max_steps=None):
    """A start state for chain[i] drawn the "play" way (see the module docstring): reset env,
    run chain[:i] with true termination (whatever happens), then 0..PLAY_DETOURS random skills."""
    s = env.reset()
    for prev in chain[:i]:
        s = true_run(env, skills[prev], s, max_steps)[0][-1]
    everything = list(skills.values())
    for _ in range(rng.randint(0, PLAY_DETOURS)):
        s = true_run(env, rng.choice(everything), s, max_steps)[0][-1]
    return s


def collect(source, n, seed, split="train", skills=SKILLS, chains=CHAINS,
            drop_vacuous=True, max_steps=None, **env_kwargs) -> dict:
    """Collect n real runs per skill.

    source      "play", "chain" or "random" (see the module docstring)
    n           number of I' examples per skill
    seed        same arguments + same seed -> same data
    split       "train" or "heldout"; the two never share a world
    env_kwargs  randomness of the worlds, passed to Env (e.g. layout="generated")

    Returns {skill name: {"I": [(x, y), ...], "T": [(x, y), ...]}} with x = vec(state), y in {0, 1}.
    With source "play" or "chain", a skill that appears in no chain gets no data. A skill that could not
    reach n examples within TRIES * n attempts keeps what it has, and a warning names it.
    """
    if source not in SOURCES:
        raise ValueError(f"unknown source {source!r}; use one of {SOURCES}")
    rng = random.Random(f"{split}/{seed}")          # train and heldout draw different states too
    data = {name: {"I": [], "T": []} for name in skills}

    def new_env():
        return Env(seed=ENV_SEED_BASE[split] + rng.randrange(10**9), **env_kwargs)

    def full(name):
        return len(data[name]["I"]) >= n

    def run(env, skill, s):
        """Run `skill` from `s` for real; store the examples unless the skill is already full.
        Returns (end state, reached the subgoal?)."""
        vacuous = skill.subgoal(s)
        visited, ok = true_run(env, skill, s, max_steps)
        if not full(skill.name):
            if not (vacuous and drop_vacuous):
                data[skill.name]["I"].append((vec(s), int(ok)))
            # each distinct example once per run: a stuck run repeats one state up to
            # max_steps times, which would swamp the T' data and the Stage 0 T' scores
            data[skill.name]["T"].extend(dict.fromkeys(
                (vec(v), int(skill.subgoal(v))) for v in visited))
        return visited[-1], ok

    if source == "random":
        wanted = list(skills)
        for name in wanted:
            for _ in range(TRIES * n):
                if full(name):
                    break
                env = new_env()
                run(env, skills[name], random_state(env, rng))
    elif source == "play":
        wanted = sorted({name for chain in chains.values() for name in chain})
        for name in wanted:
            places = uses(name, chains)
            for _ in range(TRIES * n):
                if full(name):
                    break
                chain, i = rng.choice(places)
                env = new_env()
                run(env, skills[name], play_state(env, chain, i, rng, skills, max_steps))
    else:
        wanted = sorted({name for chain in chains.values() for name in chain})
        for _ in range(TRIES * n):
            todo = [chain for chain in chains.values() if not all(full(name) for name in chain)]
            if not todo:
                break
            for chain in todo:                      # one episode of every chain that still needs data
                env = new_env()
                s = env.reset()
                for name in chain:
                    s, ok = run(env, skills[name], s)
                    if not ok:                      # the chain breaks here; later skills are not reached
                        break

    short = {name: len(data[name]["I"]) for name in wanted if not full(name)}
    if short:
        warnings.warn(f"collect(source={source!r}, n={n}): fewer than n I' examples for {short}; "
                      f"these skills are rarely reached or their subgoal holds almost everywhere")
    return data
