# skill-chains: Where Do Skill Chains Break?

CSCI 2951X final project. This document is for everyone in the group. It covers what we study, the core concepts, the world and the skills, how to run things, **what every file does**, **what every result file and figure shows and how to read it**, the main findings, and progress. Chinese version: [README.zh.md](README.zh.md).

> In one sentence: we built a small game world (a simplified Crafter) in which hand-written skills hand off to each other in a fixed order to reach a goal (e.g. "make an iron pickaxe"). We look at which handoff drops the baton and why, whether the agent can tell what went wrong, and how to fix it.

---

## 1. What we study

### 1.1 An example

The task is "make a stone pickaxe"; the skills run in order:

```
get_wood → place_workbench → make_wood_pickaxe → mine_stone → walk_to_workbench → make_stone_pickaxe
```

Every skill works when tested on its own:
- `mine_stone` has the subgoal "enough stone in the inventory". It walks to the mine itself and stops when it has enough.
- `make_stone_pickaxe` always succeeds with 1 wood, 1 stone and the workbench nearby (in the 3×3 square around the agent).

But if the chain leaves out `walk_to_workbench`, it breaks. `mine_stone` ends correctly in the mine, but the workbench is in the base, so `make_stone_pickaxe` cannot start.

**Neither skill is wrong. The handoff between them breaks.** That is what we study. The "declared" chains (Section 3.4) break exactly like this.

### 1.2 Research questions, hypotheses and experiments (as in the proposal)

The research questions are:
- When a fixed-order skill chain fails, which kind of handoff fails (L1–L4)?
- Do the pairwise handoffs predict whole chains?
- Can the agent tell at runtime which kind it hit?
- How should each kind be fixed?

The hypotheses are:
- **H1**: most failures are L4 (handoff mismatch), and pairwise handoff success predicts whole chains.
- **H2**: with the true rules, L1 and L3 vanish but L4 stays.

| Experiment | Question | Code |
|---|---|---|
| Stage 0 | Are the learned rules I', T' right on their own? Does each skill succeed from valid states? | `experiments/stage0.py` |
| Exp 1 | Composition matrix: P(B succeeds right after A) | `experiments/matrix.py` |
| Exp 2 | Multiply matrix cells along a chain and compare with real chains | `experiments/predict.py` |
| Exp 3 | When whole chains fail, how often is each break type the cause (H1, H2)? | `experiments/failures.py` |
| Exp 4 | Change one factor at a time (training data, optimism, randomness) | `experiments/knobs.py` |
| Handbook, part 1 | Can the agent tell the break type from what it sees? | `experiments/runtime.py` |
| Handbook, part 2 | A fix per break type, and how much it helps | `experiments/fixes.py` |
| Formal account of L2 | The professor's comment: the probability of failing mid-execution | `experiments/l2_model.py` |
| When L4 dominates | From existing data only, reported apart | `experiments/l4_conditions.py` |

### 1.3 What we do not study

- **Skill selection.** The chain order is fixed in advance, and the controller makes no decisions while running.
- **LLMs.** The planner (`skills/planner.py`) only builds chains offline, before the experiments. It plays no part while chains run.
- **Learning the skills themselves.** The policies are scripts. We only learn "when can it start" (I') and "when is it done" (T').

---

## 2. Core concepts

### 2.1 A skill is an option

| Part | Meaning | Example (`make_stone_pickaxe`) |
|---|---|---|
| **I**: initiation set | states it can start in | 1 wood, 1 stone, workbench nearby |
| **π**: policy | what to do at each step | craft in place |
| **T**: termination (subgoal) | when it is done | a stone pickaxe in the inventory |

The **true rules** are the I and T written in the code. The **learned rules** I' and T' are decision trees (`TreeModel` in `learning/models.py`). They see only the features f(s): inventory, durability, region, and whether the workbench or furnace is nearby.

- Each skill is trained on n real runs, with n = 5 / 20 / 50 / 200. Training states come from "play" (`learning/data.py`): the agent plays a chain up to where the skill is used, then makes a few random detours.
- A skill may start when the I' estimate is ≥ 0.5, and it is done when the T' estimate is ≥ 0.5.
- "true" means the true I and T are used, i.e. perfect learning.

### 2.2 The four kinds of breaks (one label per failure: the first one along the chain)

```
previous skill ends ─L4/L1─▶ A starts ─L2─▶ A runs ─L3─▶ A ends ─L4/L1─▶ B starts ...
```

| Label | In plain words | Example here |
|---|---|---|
| **L1** wrong judgement (too pessimistic) | the state could start, but the learned I' says no, so the chain stalls for nothing | an n=5 tree never saw a success and learned "never start" |
| **L2** fails mid-execution | started inside the true I, failed halfway | the pickaxe wears out while mining stone |
| **L3_early** stops too early | T' says "done" but the subgoal is not reached | stops after 1 iron; making the iron pickaxe later lacks iron |
| **L3_late** stops too late | the subgoal was reached but T' does not stop | never happened in our world |
| **L4** handoff mismatch | the previous skill ended correctly, but its end state is outside the next skill's true I | after mining, the agent is in the mine; the stone pickaxe needs the workbench nearby |

L4 has three sub-labels:
- **L4_detected**: I' also says "cannot start", so the agent knows it is stuck.
- **L4_undetected**: I' wrongly says "can start", and the skill fails once it runs. The proposal's "optimistic L1" is this case, so the tables also have **L1_proposal = L1 + L4_undetected**.
- **L4_worn_out**: only a worn-out pickaxe keeps the next mining skill from starting.

L2 has **L2_detected**: the state is inside the true I but this run would fail, and I' refused to start.

The labeling code is `label()` in `diagnostics/label.py`. It uses the simulator's ground truth (the true I and T, and the outcome of each run).

### 2.3 The L2 formula (the professor's request for a formal account)

The world has one source of randomness:
- every collect action fails with probability p;
- every mining action, failed or not, costs 1 durability;
- a new pickaxe has durability D, and crafting any pickaxe resets the durability to D.

A mining skill that still needs k items and starts with durability d (d ≥ k, i.e. inside I) fails with probability

    P(L2 | d, k) = P(Binomial(d, 1 − p) < k)

If it succeeds, the swings it used follow a negative binomial cut at d. The durability left over is the next mining skill's start. If that is below the next skill's k, the run is an **L4_worn_out**.

So **L2 and the worn-out L4 have one cause (the pickaxe runs out) and differ only in when it runs out**: during a skill (L2) or between two skills (L4). Pushing the durability distribution, a Markov chain, through the chain gives exact P(L2) and P(L4) at every step, and the chain's success rate. Code and validation: `experiments/l2_model.py`.

### 2.4 Runtime symptoms (what the agent can see)

The agent never sees the true I, T or the labels. It sees:
- f(s) at the start and end of each skill;
- whether I' let a skill start, and whether T' fired;
- whether an action had no effect;
- its own goal.

`label_runtime()` (`diagnostics/label.py`) turns these into a symptom:

| Symptom | What the agent sees | Labels possible by the rules | What it mostly was |
|---|---|---|---|
| `ok` | every T' fired, the goal is in the inventory | ok, L3_early, L4 | 100% ok |
| `refused_first` | I' refused the first skill | L1, L2 | never happened |
| `refused_pickaxe_broken` | a mining skill was refused, durability 0 | L4, L1, L2, L3 | 100% L4 (worn out) |
| `refused` | any other skill was refused | L1, L2, L3, L4 | a mix of L1, L2_detected, L4_detected |
| `stalled_pickaxe_broken` | a mining skill's T' never fired, durability 0 at the end | L2, L3, L4, other | mostly L2 (true rules 100%, n=200 99.6%, n=5 81%; the rest undetected L4) |
| `stalled` | a skill's T' never fired (out of steps) | L2, L3, L4, other | world A n=5: 97% L3_early (an earlier skill stopped too early) |
| `goal_missing` | every T' fired, the goal is not in the inventory | L3_early, L4 | never happened |

---

## 3. World, skills and chains

### 3.1 The world (`env/world.py`)

The world is a simplified Crafter tech tree (Hafner 2021). The map has three regions from west to east: forest | base | mine.

- **Items**:
  - wood, stone, coal, iron;
  - wood/stone/iron pickaxe and wood/stone/iron sword;
  - workbench and furnace. These are stations placed on the map, not carried items.
- **Recipes** (Crafter's quantities):
  - workbench ← 2 wood;
  - furnace ← 4 stone;
  - wood pickaxe or sword ← 1 wood;
  - stone pickaxe or sword ← 1 wood + 1 stone;
  - iron pickaxe or sword ← 1 wood + 1 coal + 1 iron, with the workbench and the furnace both nearby.
- **Collecting**:
  - tree → wood (no tool);
  - stone and coal need a wood pickaxe or better;
  - iron needs a stone pickaxe or better.

  Each cell gives one item and is used up. Mining costs durability.
- **Walking**: only on empty ground. Trees, stone, ores and stations block the way.
- **Maps**:
  - 20×20 for the main experiments;
  - 40×40 for the extra experiment;
  - 10×10 for unit tests only.

  Every world can finish the whole tech tree: resources are always enough and reachable.
- All differences from Crafter are listed at the top of `env/world.py`: no facing direction, no monsters or diamonds, one shared pickaxe durability, and so on.
- The full spec (in Chinese) is in [docs/spec.md](docs/spec.md): map generation, recipes, actions, the 16 features, every skill's I and T, all chains, and where each break type comes from in the measured results.

### 3.2 World conditions

| Name | Setting | Used for | Tag in result file names |
|---|---|---|---|
| Validation | fixed map, no randomness | with the true rules every main chain must succeed; a failure means a bug | — |
| **World A** | a new map every episode (random positions); no collect failures, no wear | main results: only position randomness and learning error | `generated` |
| **World B** | world A + collect failure 0.2, durability 10 | main results: randomness during execution too | `generated+fail0.2` |
| 40×40 | worlds A / B on the larger map | extra experiment: do the findings hold on a bigger map? | `...+map40x40` |
| Exp 4 base | world B | one factor changed at a time | — |

### 3.3 Skills (`skills/library.py`, 17 skills)

| Kind | Skills |
|---|---|
| Walking | `walk_to_forest`, `walk_to_base`, `walk_to_mine`, `walk_to_workbench`, `walk_to_furnace` |
| Collecting | `get_wood`, `mine_stone`, `mine_coal`, `mine_iron` (walk to the nearest resource and collect what the whole tech tree needs) |
| Placing | `place_workbench`, `place_furnace` |
| Crafting | `make_wood_pickaxe`, `make_stone_pickaxe`, `make_iron_pickaxe`, `make_wood_sword`, `make_stone_sword`, `make_iron_sword` (craft in place, never move) |

Convention: each skill guarantees only its own subgoal and does not know which skills come before or after it. **Never change a skill to create or avoid a break type.**

### 3.4 Chains

| Chains | Count | Origin | Used in |
|---|---|---|---|
| **Main chains** (`MAIN_CHAINS`) | 18 | 14 `moves/...` chains, built by the planner when it knows that collecting moves the agent (4 each for the iron pickaxe and the iron sword, 1 for every other goal); 4 `v1/...` chains, hand-written for the old world | all main results |
| `v1/iron_pickaxe` | 1 | hand-written | fails the validation condition (L4 even without randomness); reported apart |
| **Declared chains** | 36 | the planner's other model, which wrongly believes that collecting leaves the agent where it was | only the fixes and "when L4 dominates" |

### 3.5 Seeds and runs

- Main results (Stage 0, Exp 1–3, Handbook part 1): 30 seeds, 200 runs of every chain per seed.
- Exp 4 and the fixes: 10 seeds (the proposal's number), 50 runs of every chain.
- Every table reports the mean ± standard deviation over the seeds. The large sd at n=5 is not noise: in some seeds the trees learned a rule wrong and in others they did not.

---

## 4. How to run

```bash
pip install -r requirements.txt
```

```bash
python -m pytest -q
```

To reproduce everything, run the commands below in order. For world B add `--collect-fail 0.2`, and for the 40×40 map add `--map 40x40`. Set `--workers` to your number of CPU cores.

```bash
python -m experiments.stage0   --layout generated --workers 10
```

```bash
python -m experiments.matrix   --layout generated --workers 10
```

```bash
python -m experiments.predict  --layout generated --workers 10
```

```bash
python -m experiments.failures --layout generated
```

```bash
python -m experiments.runtime  --layout generated --workers 10
```

```bash
python -m experiments.knobs --base-fail 0.2 --workers 10
```

```bash
python -m experiments.l2_model
```

```bash
python -m experiments.fixes --workers 10
```

```bash
python -m experiments.l4_conditions
```

Dependencies between scripts:
- `matrix` → `predict` → `failures`;
- `l2_model` needs `predict` and `knobs`;
- `l4_conditions` needs `fixes` and `knobs`.

The raw numbers are stored in `results/**/*.json`. They are too large for git, and the same commands rebuild them exactly. To rewrite only the md files and the figures, most scripts accept `--resummarize`.

---

## 5. What every file does

### Code

| File | What it does |
|---|---|
| `env/world.py` | the world: map generation, state, the three primitive actions (move, collect, craft/place), randomness knobs, features f(s) |
| `env/cli.py` | world flags shared by all scripts (`--map`, `--layout`, `--collect-fail`, `--durability`), so the same flags build the same worlds |
| `skills/library.py` | the 17 skills (I, π, T, and the effect each skill declares) and all chains; `MAIN_CHAINS` are the main chains |
| `skills/planner.py` | symbolic planner that builds chains only from the skills' declared effects; two models, "moves" and "declared" |
| `learning/data.py` | collects training data: runs skills for real and records I' and T' examples |
| `learning/models.py` | `TrueModel` (true rules) and `TreeModel` (decision-tree I', T'). A `TreeModel` can add examples while running, which the fixes use. |
| `learning/report.py` | prints the rules a `TreeModel` learned and each skill's accuracy |
| `diagnostics/label.py` | `label()`: L1–L4 from ground truth; `label_runtime()`: the symptom from what the agent can see |
| `experiments/run.py` | execution loop: how a skill and a chain run, and what gets logged |
| `experiments/stage0.py` | Stage 0 |
| `experiments/matrix.py` | Exp 1: composition matrix |
| `experiments/predict.py` | Exp 2: matrix prediction vs whole chains |
| `experiments/failures.py` | Exp 3: failure distribution, H1/H2, validation condition |
| `experiments/knobs.py` | Exp 4: one factor at a time |
| `experiments/runtime.py` | Handbook part 1: true label vs runtime symptom |
| `experiments/l2_model.py` | the L2 formula, compared with the stored runs |
| `experiments/fixes.py` | Handbook part 2: four fixes (probe, renew, backtrack, bridge) |
| `experiments/l4_conditions.py` | when L4 dominates (no new runs, existing data only) |
| `analysis/plots.py` | an early plotting plan, no longer used: every experiment script now makes its own figures |
| `conftest.py` | lets pytest find the project root; every test starts on the 10×10 test map |
| `requirements.txt` | pinned versions (scikit-learn 1.2.2), so the same seed trains exactly the same trees |

### Tests (`tests/`)

| File | Tests |
|---|---|
| `test_world.py` | map generation, actions, recipes, durability, same seed → same result |
| `test_skills.py` | every skill reaches its subgoal from states in its I; the validation condition |
| `test_planner.py` | the planner's chains are valid and not redundant |
| `test_learning.py` | training data and decision trees |
| `test_label.py` | `label()` and `label_runtime()` cases |
| `test_cli.py` | command-line flags |
| `test_stage0.py`, `test_matrix.py`, `test_predict.py`, `test_failures.py`, `test_knobs.py`, `test_runtime.py`, `test_l2_model.py`, `test_fixes.py`, `test_l4_conditions.py` | each experiment script runs, rebuilds from its json, and its key logic holds |

---

## 6. Results: what every file and figure shows, and how to read it

Each folder under `results/` belongs to one experiment.
- In file names, `generated` = world A, `generated+fail0.2` = world B, and `+map40x40` = the 40×40 map.
- In tables, "true" means the true rules, and "n=5/20/50/200" means trees trained on that many runs.

### `results/stage0/`: are the learned rules right? (Stage 0)

- **Files**: one `.md` per world (tables only, no figure).
- **Contents**: each check is measured on three start-state distributions (play / chain / random).
  - Check 2: does each skill reach its subgoal from inside its true I?
  - Successful and failed runs in I''s training data.
  - Check 1: how often I' agrees with the true I.
  - Check 3: does T' stop at the right time?
- **How to read**:
  - In world A, Check 2 is 1.00 everywhere: the true I is exact, with no bugs.
  - At n=5 some skills' I' agree only about 0.87 of the time, because their training data may have no success at all. At n ≥ 20 agreement is essentially 1.00.

### `results/matrix/`: composition matrix (Exp 1)

- **Files**: one `.md` per world (tables only).
- **Contents**: each cell is P(B ok | A ok), in two versions.
  - **full** (the proposal's): A starts from random states inside its true I.
  - **chain**: A starts from the states a chain actually meets.
- **How to read**: a lower value means a weaker handoff. The weakest full cells are those where a random start lacks something B needs (no pickaxe, workbench not nearby) that a real chain would have prepared earlier.

### `results/predict/`: do pairwise handoffs predict whole chains? (Exp 2)

- **Files**: `<world>.md` (tables) and `<world>.png` (scatter plot).
- **How to read the figure**:
  - Each dot is one chain. The x-axis is the predicted success (the product of matrix cells), and the y-axis is the real success.
  - The left column uses the chain-version matrix and the right column the full matrix. Each row is one model: true, n=5, n=20, n=200.
  - A dot on the dashed line is an exact prediction; a dot above it means the prediction was too low.
  - Blue dots are planner chains; orange dots are hand-written v1 chains.
- **Finding**: the chain version is almost exact (mean error 0.000 with the true rules). The full version is systematically low: on average by 0.27, and only 10 of 18 chains are within ±0.10. So **pairwise handoffs do predict whole chains, if the handoffs are measured in the states the chain actually meets**; measured from random states they underestimate.

### `results/failures/`: where do whole chains break? (Exp 3, H1 and H2)

- **Files**: `<world>.md` (tables), `<world>.png`, `<world>_l4.png`.
- **How to read `<world>.png`**:
  - Each group of bars is the chains for one goal (e.g. `moves/iron_pickaxe` = all iron-pickaxe chains), and each bar is one model.
  - Bar height = % of runs that failed; colour = break type (L1 blue, L2 orange, L3_early green, L4 pink).
  - The thin line is the seed-to-seed sd of the total failure rate. Segments too small to see have their values written above the bar.
  - World A's figure has no L2 because world A has no randomness during execution, so L2 cannot occur.
- **How to read `<world>_l4.png`**: L4 only, per chain family (moves, v1) and model, split into detected and undetected. "no L4 in any run" means that panel had none.
- **The md also has**: the validation condition, H1 by chain family and by distinct break point, the H2 table, in how many seeds the trees learned a rule wrong, and exactly which handoff broke.
- **Findings**:
  - **H2 holds**: with the true rules L1 and L3 are 0.
  - **H1 does not hold for the main chains.**
    - In world A with the true rules, only 0.2% of runs fail. All of them are L4, from `place_furnace` occasionally having to step aside to place the furnace.
    - At n=5, world A's failures are mostly L1 (15.6% of runs) and L3_early (3.3%).
    - In world B, failures are mostly L2 (7.7%). L4 is 2.9%, and almost all of it is from pickaxe wear.
  - From n ≥ 20 the learned rules are almost as good as the true ones.

### `results/knobs/`: one factor at a time (Exp 4)

- **Files**: `knobs.md` (success rate and share of each label per factor and setting) and `knobs.png`.
- **How to read the figure**:
  - The three columns are the three factors:
    - optimism of I' (higher p_start = more pessimistic);
    - collect failure rate;
    - pickaxe durability (lower to the right; "no wear" on the far left is the control that never wears out).
  - The top row is the main-chain success rate; the bottom row is the mean full-matrix cell.
  - Each line is one model.
- **Findings**:
  - A pessimistic I' mainly hurts n=5: at p_start 0.8, success drops to 12%.
  - Collect failures and durability affect every model.
  - Without wear, the true rules succeed 100% of the time. **L2 and the worn-out L4 come entirely from wear**; a failed collect only costs a retry.

### `results/l2/`: the L2 formula vs measured runs

- **Files**: `l2.md` (the formulas, a table of P(L2 | d, k), each chain's needs, predicted vs measured) and `l2.png`.
- **How to read the figure**:
  - The left panel is L2 and the right panel is the worn-out L4.
  - Each dot is one main chain × one setting. The x-axis is the formula's prediction and the y-axis is the measured rate.
  - The colour is the setting: an Exp 2 world or an Exp 4 setting.
  - Dots on the dashed line mean the formula is right.
- **Finding**: every setting matches within 2 standard errors, so L2 has an exact formal account.

### `results/runtime/`: can the agent tell its break? (Handbook part 1)

- **Files**: one `.md` per world (confusion tables, no figure).
- **How to read**:
  - Each row of the first table is a symptom, and its cells are the distribution of true labels behind it.
  - "one label" = 100 means the symptom identifies its label.
  - "same skill" says whether the skill that showed the symptom is the skill that actually went wrong.
  - The second table reads the other way: how each true label shows up.
  - The script checks run by run that the true labels are identical to Exp 2's.
- **Findings**:
  - `refused_pickaxe_broken` → 100% L4 (worn out).
  - `stalled_pickaxe_broken` → mostly L2 (true rules 100%, n=200 99.6%, n=5 81%).
  - `refused` is ambiguous (world B n=200: L1 26%, L2_detected 24%, L4_detected 50%).
  - L3_early shows up as a **later skill stalling** (97% of `stalled` in world A n=5). The skill that went wrong is an earlier one ("same skill" only 3%), so the agent must look back.

### `results/fixes/`: do the fixes work? (Handbook part 2)

- **Files**: `fixes.md` (no figure), in four parts: world A/B × main/declared chains. Each part has:
  - a success table;
  - which labels each fix repairs, and whether it breaks runs that used to succeed;
  - learning over the runs, and how often each fix was used.
- **The four fixes**: each is triggered by a runtime symptom; the agent never sees the true label.

| Fix | For | What it does |
|---|---|---|
| probe | L1 | when I' refuses, start anyway once, and add the outcome to I' as a new example |
| renew | L2, worn-out L4 | compute the risk with the L2 formula; above 5%, first walk back to the workbench and craft a new pickaxe |
| backtrack | L3_early | on a stall, go back to an earlier collecting skill, collect one more, and replay; teach T' a negative example only when the evidence is clean |
| bridge | L4 from a wrong plan | when refused, try walking to each place in turn until I' accepts |

- **Findings** (success rate, before → after):
  - World A n=5: 79.0% → 90.6% with all fixes.
  - World B:
    - true rules: 91.8% → 100%;
    - n=20: 89.5% → 99.6%;
    - n=200: 90.7% → 99.4%;
    - n=5: 69.6% → 86.8%.
  - Declared chains (true rules): 11.1% → 38.6% with bridge.
  - The only side effect: in world B at n=5, renew leaves 2 wood pickaxes in the inventory, a state the trees never saw in training, and a few seeds drop slightly.
  - Lesson: learning from repairs must guard against wrong attribution. The backtrack learning rule was fixed twice for this; see the top of `experiments/fixes.py`.

### `results/l4/`: when does L4 dominate? (existing data only)

- **Files**: `l4.md` and `l4.png`.
- **How to read the figure**:
  - World A is on the left and world B on the right.
  - On each side, the left group is the main chains and the right group the declared chains.
  - Each bar is one model, colours are break types, and height is the % of runs that failed.
- **Findings**:
  1. **The chain designer's model of the skills' effects is wrong.** With the true rules, the declared chains break at L4 in 89% (world A) and 80% (world B) of runs, against 0–2.4% for the main chains.
  2. **The skills share a resource that runs out at random** (pickaxe wear).
     - Lowering durability from 10 to 7 raises L4 from 2.4% to 17.8%, but L2 grows faster.
     - Only single chains reach 100% L4 at durability 7: those that mine stone and coal back to back without a new pickaxe.

### `results/v1/`: results on the old world

Stage 0 and Exp 1–3 on the v1 world (git tag `v1-world`). Kept for the record only; not used in the paper.

---

## 7. Main findings (one page)

1. **Validation passes.** With the true rules and no randomness, all 18 main chains succeed. `v1/iron_pickaxe` does not and is reported apart.
2. **H2 holds.** With the true rules, L1 and L3 vanish. What remains is L4 (world A, 0.2%) and the L2 / L4 caused by pickaxe wear (world B).
3. **H1 does not hold for the main chains.** L4 is not the most common break.
   - Learning error mostly causes L1 and L3_early.
   - Randomness during execution mostly causes L2.
   - L4 dominates only when the chain designer's model of the skills' effects is wrong (declared chains: 80–89%).
4. **Pairwise handoffs predict whole chains, if measured in chain states.** The chain-version matrix is almost exact; the full matrix (random starts) underestimates by 0.27 on average.
5. **Training data.** n=5 is unstable; from n ≥ 20 the learned rules are almost as good as the true ones.
6. **L2 has an exact formula**, and it matches the measured runs.
7. **Runtime identification is partial.** The two broken-pickaxe symptoms identify their labels. "Refused" is ambiguous. L3_early shows up as a later stall, so the agent must look back.
8. **All four fixes help.** With all fixes, world B reaches nearly 100% at n ≥ 20, and bridge repairs part of the wrongly designed chains.

**When writing conclusions**: we designed the world, so the shares depend on the design. Write "**in the world and skills we built**…". Prefer patterns that hold across conditions, such as "more data lowers L1, L4 barely changes", and before/after comparisons within one world. All knobs and thresholds were fixed before looking at results. None were tuned to make a break type more or less common.

---

## 8. Progress

**Done**:
- world v2, 17 skills, the planner, decision-tree learning;
- labels (ground truth and runtime);
- Stage 0, Exp 1–4, the L2 formula, both parts of the handbook, the L4-conditions report;
- the 20×20 and 40×40 maps;
- all tests pass.

**Not done yet**:
- Writing the paper (8 pages, double column). The outline (in Chinese) is in [docs/paper_outline.md](docs/paper_outline.md): what each section says, its pages, its figures and tables, and the key numbers.
- Optional: Figure 1 (system overview), a handbook summary table, and figures redrawn at double-column size.
- Optional: the runtime experiment on 40×40, and the optimism settings in world A.

---

## 9. References

- Sutton, Precup & Singh (1999). Between MDPs and semi-MDPs: A framework for temporal abstraction in reinforcement learning. *Artificial Intelligence*.
- Konidaris & Barto (2009). Skill discovery in continuous reinforcement learning domains using skill chaining. *NeurIPS*.
- Konidaris, Kaelbling & Lozano-Perez (2018). From skills to symbols: Learning symbolic representations for abstract high-level planning. *JAIR*.
- Konidaris (2019). On the necessity of abstraction. *Current Opinion in Behavioral Sciences*.
- Bagaria, Senthil, Slivinski & Konidaris (2021). Robustly learning composable options in deep reinforcement learning. *IJCAI*.
- Hafner (2021). Benchmarking the spectrum of agent capabilities (Crafter). *ICLR 2022*.
- Kaelbling & Lozano-Perez. Rationally Engineering Rational Robots.

Please check every source and year before submission.
