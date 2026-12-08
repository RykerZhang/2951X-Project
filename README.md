# skill-chains: Where Do Skill Chains Break?

CSCI 2951X final project. This document is for everyone in the group. It covers, in order: the research questions, the basic concepts, the world and the skills, how to run things, what each file is for, how to read each result file and figure, and finally where the results and the work stand. Chinese version: [README.zh.md](README.zh.md).

We built a small, simplified version of Crafter in which hand-written skills run one after another in a fixed order to reach a goal, such as making an iron pickaxe. We study where these chains break, why, whether the agent can tell what went wrong, and how to fix it.

---

## 1. What we study

### 1.1 An example

The task is to make a stone pickaxe, with the skills in this order:

```
get_wood → place_workbench → make_wood_pickaxe → mine_stone → walk_to_workbench → make_stone_pickaxe
```

Each skill works when tested on its own. `mine_stone` has the subgoal "enough stone in the inventory": it walks to the mine, mines, and stops when it has enough. `make_stone_pickaxe` succeeds every time it has 1 wood, 1 stone and the workbench nearby (within the 3×3 square around the agent).

Without `walk_to_workbench` the chain breaks. `mine_stone` ends correctly in the mine, but the workbench is in the base, so `make_stone_pickaxe` cannot start. Neither skill is wrong; the problem is the handoff, and that is what we study. The declared chains in the experiments (Section 3.4) break in exactly this way.

### 1.2 Research questions, hypotheses and experiments

The research questions are the ones in the proposal. When a fixed-order skill chain fails, which kind of handoff fails (L1–L4)? Do the pairwise handoffs predict whole chains? Can the agent tell at runtime which kind it hit? How should each kind be fixed?

The two hypotheses:

- H1: most failures are L4 (handoff mismatch), and pairwise handoff success predicts whole chains.
- H2: with the true rules, L1 and L3 disappear but L4 remains.

| Experiment | Content | Code |
|---|---|---|
| Stage 0 | Are the learned I' and T' right on their own? Does each skill succeed from valid states? | `experiments/stage0.py` |
| Exp 1 | Composition matrix: P(B succeeds right after A) | `experiments/matrix.py` |
| Exp 2 | Multiply matrix cells along a chain and compare with real chains | `experiments/predict.py` |
| Exp 3 | The share of each break type when whole chains fail; tests H1 and H2 | `experiments/failures.py` |
| Exp 4 | Change one factor at a time (training data, optimism, randomness) and see how failures change | `experiments/knobs.py` |
| Handbook, part 1 | Can the agent tell the break type from what it can observe? | `experiments/runtime.py` |
| Handbook, part 2 | A fix for each break type, and its effect | `experiments/fixes.py` |
| Formal model of L2 | The probability of failing mid-execution, as the professor asked for | `experiments/l2_model.py` |
| When L4 dominates | From existing data only, reported separately | `experiments/l4_conditions.py` |

### 1.3 What we do not study

- Skill selection. The chain order is fixed in advance, and the controller makes no decisions while running.
- LLMs. The planner (`skills/planner.py`) only builds chains offline, before the experiments, and plays no part at run time.
- Learning the skills themselves. The skills' actions are fixed scripts. We only learn when a skill can start (I') and when it is done (T').

---

## 2. Basic concepts

### 2.1 Skills are options

Each skill is an option with three parts:

| Part | Meaning | Example: `make_stone_pickaxe` |
|---|---|---|
| I, initiation set | states in which it can start | 1 wood, 1 stone, workbench nearby |
| π, policy | what to do at each step | craft in place |
| T, termination (subgoal) | when it is done | a stone pickaxe in the inventory |

The true rules are the I and T written in the code. The learned rules I' and T' are decision trees (`TreeModel` in `learning/models.py`). They only see the state's features f(s): the inventory, the durability, the region, and whether the workbench and furnace are nearby.

Each skill is trained on n real runs, with n = 5, 20, 50 or 200. The training start states come from "play" (`learning/data.py`): the agent plays a chain that uses the skill up to that point, then runs a few random extra skills. A skill starts when I' estimates the success probability at 0.5 or more, and it is done when T''s estimate is 0.5 or more. In the result tables, "true" means the true I and T are used, i.e. perfect learning.

### 2.2 The four kinds of breaks

Each failed run gets one label: the first failure along the chain.

```
previous skill ends ─L4/L1─▶ A starts ─L2─▶ A runs ─L3─▶ A ends ─L4/L1─▶ B starts ...
```

| Label | Meaning | Example here |
|---|---|---|
| L1 | The state could start, but the learned I' says no (I' is too pessimistic) | an n=5 tree never saw a success and learned "never start" |
| L2 | Started inside the true I, failed partway through | the pickaxe wears out while mining stone |
| L3_early | T' says done, but the subgoal is not reached | stopped after 1 iron, so the iron pickaxe later lacks iron |
| L3_late | The subgoal was reached, but T' does not stop | never happened in our world |
| L4 | The previous skill ended correctly, but its end state is outside the next skill's true I | after mining stone the agent is in the mine; the stone pickaxe needs the workbench nearby |

L4 has three cases. L4_detected means I' also says the skill cannot start, so the agent knows it is stuck. L4_undetected means I' wrongly lets the skill start, and it then fails. The proposal's "optimistic L1" is L4_undetected, so the tables also have a column L1_proposal = L1 + L4_undetected. L4_worn_out means the pickaxe has too little durability for the next mining skill to start.

L2 also has L2_detected: the state is inside the true I, but this run would fail, and I' did not let it start. The skill never ran, so it is not a failure during execution, and the tables and figures count it apart from L2 (in violet). "Would fail" comes from one try on a copy of the world with the same random numbers, so in world B whether a refusal counts as L1 or L2_detected depends on one random draw.

The labels are assigned by `label()` in `diagnostics/label.py`, which uses the simulator's ground truth (the true I and T and the outcome of each run).

### 2.3 The L2 formula

This is the formal account the professor asked for. The only randomness during execution is that each collect action fails with probability p. In addition, every mining action costs 1 pickaxe durability, whether it succeeds or not. A new pickaxe has durability D, and crafting any pickaxe resets the durability to D. A mining skill that still needs k items and starts with durability d (d ≥ k, i.e. inside I) fails with probability

    P(L2 | d, k) = P(Binomial(d, 1 − p) < k)

When it succeeds, the number of swings it used follows a negative binomial distribution cut off at d, and the durability left is where the next mining skill starts. If that is less than the next skill's k, the run is an L4_worn_out. So L2 and the worn-out L4 have the same cause, the pickaxe running out, and differ only in when it runs out: during a skill (L2) or between two skills (L4). Treating the durability as a Markov chain along the chain gives the exact P(L2) and P(L4) at every step and the chain's success rate. Code and validation: `experiments/l2_model.py`.

### 2.4 Runtime symptoms

The agent cannot see the true I, T or the labels. It sees f(s) at the start and end of each skill, whether I' let a skill start, whether T' fired, whether an action had no effect, and its own goal. `label_runtime()` in `diagnostics/label.py` turns only this information into a symptom:

| Symptom | What the agent sees | Labels possible by the rules | What we measured |
|---|---|---|---|
| `ok` | every T' fired and the goal is in the inventory | ok, L3_early, L4 | always ok |
| `refused_first` | I' refused the first skill | L1, L2 | never happened |
| `refused_pickaxe_broken` | a mining skill was refused with durability 0 | L4, L1, L2, L3 | always L4 (worn out) |
| `refused` | any other skill was refused | L1, L2, L3, L4 | a mix of L1, L2_detected and L4_detected |
| `stalled_pickaxe_broken` | a mining skill's T' never fired, durability 0 at the end | L2, L3, L4, other | mostly L2: 100% with the true rules, 99.6% at n=200, 81% at n=5; the rest is L4_undetected |
| `stalled` | a skill's T' never fired before the step limit | L2, L3, L4, other | in world A at n=5, 97% L3_early, i.e. an earlier skill stopped too early |
| `goal_missing` | every T' fired but the goal is not in the inventory | L3_early, L4 | never happened |

---

## 3. World, skills and chains

### 3.1 The world

The code is in `env/world.py`. It is a simplified version of the Crafter tech tree (Hafner 2021). The map has three regions from west to east: forest, base and mine.

- The items are wood, stone, coal and iron, plus wood, stone and iron pickaxes and swords. The workbench and furnace are stations placed on the map, not items in the inventory.
- The recipes use Crafter's quantities. A workbench takes 2 wood and a furnace 4 stone. A wood pickaxe or sword takes 1 wood; a stone pickaxe or sword takes 1 wood and 1 stone. An iron pickaxe or sword takes 1 wood, 1 coal and 1 iron, with both the workbench and the furnace nearby.
- Trees need no tool. Stone and coal need a wood pickaxe or better, and iron needs a stone pickaxe or better. Each cell can be collected once, and mining costs pickaxe durability.
- The agent can only walk on empty ground; trees, stone, ores and stations block the way.
- The main experiments use a 20×20 map and the extra experiment a 40×40 map; 10×10 is only for unit tests. Every map can complete the whole tech tree: there are enough resources and they are reachable.
- The differences from Crafter are listed at the top of `env/world.py`, for example: no facing direction, no monsters or diamonds, and one durability shared by all pickaxes.
- The full spec (in Chinese) is in [docs/spec.md](docs/spec.md): map generation, recipes, actions, the 16 features, each skill's I and T, all chains, and where each break type actually comes from.

### 3.2 World conditions

| Name | Setting | Used for | Tag in result file names |
|---|---|---|---|
| Validation | fixed map, no randomness | with the true rules every main chain should succeed; otherwise there is a bug | none |
| World A | a new map every episode, no collect failures and no wear | main results; failures come only from layout changes and learning error | `generated` |
| World B | world A plus collect failure rate 0.2 and pickaxe durability 10 | main results, with randomness during execution as well | `generated+fail0.2` |
| 40×40 | worlds A and B on the 40×40 map | extra experiment: do the findings hold on a bigger map? | `...+map40x40` |
| Exp 4 base | the same as world B | one factor changed at a time | none |

### 3.3 Skills

There are 17 skills in `skills/library.py`:

| Kind | Skills |
|---|---|
| Walking | `walk_to_forest`, `walk_to_base`, `walk_to_mine`, `walk_to_workbench`, `walk_to_furnace` |
| Collecting | `get_wood`, `mine_stone`, `mine_coal`, `mine_iron`. They walk to the nearest resource and collect as much as the whole tech tree needs. |
| Placing | `place_workbench`, `place_furnace` |
| Crafting | `make_wood_pickaxe`, `make_stone_pickaxe`, `make_iron_pickaxe`, `make_wood_sword`, `make_stone_sword`, `make_iron_sword`. They craft in place and never move. |

Each skill only guarantees its own subgoal and does not know which skills come before or after it. We agreed never to change a skill to create or avoid a break type.

### 3.4 Chains

| Chains | Count | Origin | Used in |
|---|---|---|---|
| Main chains (`MAIN_CHAINS`) | 18 | 14 `moves/...` chains come from the planner, which knows that collecting skills move the agent: 4 each for the iron pickaxe and the iron sword, 1 for every other goal. The other 4 are the `v1/...` chains, hand-written for the old world. | all main results |
| `v1/iron_pickaxe` | 1 | hand-written | fails the validation condition (it breaks at L4 even without randomness), reported separately |
| Declared chains | 36 | the planner's other model, which assumes that collecting leaves the agent where it was; that assumption is wrong | only the fixes and the L4-conditions report |

### 3.5 Seeds and runs

The main results (Stage 0, Exp 1–3, Handbook part 1) use 30 seeds and 200 runs of every chain per seed. Exp 4 and the fixes use 10 seeds, as in the proposal, and 50 runs of every chain. Tables show the mean ± standard deviation over the seeds. The large standard deviation at n=5 is not noise: in some seeds the trees learned a rule wrong and in others they did not.

---

## 4. How to run

```bash
pip install -r requirements.txt
```

```bash
python -m pytest -q
```

The commands below reproduce everything. For world B add `--collect-fail 0.2`, and for the 40×40 map add `--map 40x40`. Set `--workers` to your number of CPU cores.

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

Some scripts depend on others: `matrix` runs before `predict`, and `predict` before `failures`; `l2_model` needs `predict` and `knobs`; `l4_conditions` needs `fixes` and `knobs`. The raw numbers are stored in `results/**/*.json`. They are too large for git, and the same commands rebuild them exactly. To rebuild only the reports from the stored json, add `--resummarize` to `stage0`, `matrix`, `predict`, `runtime`, `fixes` or `knobs`. `failures`, `l2_model` and `l4_conditions` only read stored data anyway, so just run them again.

---

## 5. What each file is for

### Code

| File | Purpose |
|---|---|
| `env/world.py` | the world: map generation, state, the three primitive actions (move, collect, craft or place), the randomness parameters, features f(s) |
| `env/cli.py` | world flags shared by all scripts (`--map`, `--layout`, `--collect-fail`, `--durability`), so the same flags build the same worlds |
| `skills/library.py` | the 17 skills (I, π, T and the effect each skill declares) and all chains; `MAIN_CHAINS` are the main chains |
| `skills/planner.py` | symbolic planner that builds chains from the skills' declared effects only, with two models, moves and declared |
| `learning/data.py` | collects training data by running skills for real and recording I' and T' examples |
| `learning/models.py` | `TrueModel` (true rules) and `TreeModel` (decision-tree I' and T'). `TreeModel` can add examples while running, which the fixes use. |
| `learning/report.py` | prints the rules a `TreeModel` learned and each skill's accuracy |
| `diagnostics/label.py` | `label()` labels each run L1–L4 from ground truth; `label_runtime()` gives the symptom from what the agent can see |
| `experiments/run.py` | execution loop: how skills and chains run and what is recorded |
| `experiments/stage0.py` | Stage 0 |
| `experiments/matrix.py` | Exp 1, composition matrix |
| `experiments/predict.py` | Exp 2, matrix prediction against whole chains |
| `experiments/failures.py` | Exp 3, failure distribution, H1/H2, validation condition |
| `experiments/knobs.py` | Exp 4, one factor at a time |
| `experiments/runtime.py` | Handbook part 1, true labels against runtime symptoms |
| `experiments/l2_model.py` | the L2 formula, compared with the stored runs |
| `experiments/fixes.py` | Handbook part 2, four fixes (probe, renew, backtrack, bridge) |
| `experiments/l4_conditions.py` | when L4 dominates; reads existing data, runs nothing new |
| `analysis/plots.py` | an early plotting plan, no longer used; each experiment script now makes its own figures |
| `paper/figures.py` | the paper's five figures and Tables 3–4 (candidate diagnosis and repair strategies, and the evidence from our testbed), drawn at two-column size into `paper/figures/` (PDF and PNG); reads stored results only |
| `conftest.py` | lets pytest find the project root; every test starts on the 10×10 map |
| `requirements.txt` | pinned versions (scikit-learn 1.2.2), so the same seed trains exactly the same trees |

### Tests (`tests/`)

| File | What it tests |
|---|---|
| `test_world.py` | map generation, actions, recipes, durability; the same seed gives the same result |
| `test_skills.py` | every skill reaches its subgoal from states in its I; the validation condition |
| `test_planner.py` | the planner's chains are valid and not redundant |
| `test_learning.py` | training data and decision trees |
| `test_label.py` | cases for `label()` and `label_runtime()` |
| `test_cli.py` | command-line flags |
| `test_stage0.py`, `test_matrix.py`, `test_predict.py`, `test_failures.py`, `test_knobs.py`, `test_runtime.py`, `test_l2_model.py`, `test_fixes.py`, `test_l4_conditions.py` | each experiment script runs, rebuilds from its json, and its main logic works |

---

## 6. How to read the result files and figures

Each folder under `results/` belongs to one experiment. In file names, `generated` is world A, `generated+fail0.2` is world B, and `+map40x40` marks the 40×40 map. In tables, "true" means the true rules and "n=5/20/50/200" means trees trained on that many runs.

### `results/stage0/`: Stage 0

One `.md` per world, tables only. Check 2 asks whether each skill completes from inside its true I. Another table lists the successful and failed runs in I''s training data. Check 1 is how often I' agrees with the true I, and check 3 is whether T' stops at the right time. Each check is measured on three kinds of start states: play, chain and random.

In world A, check 2 is 1.00 everywhere, so the true I is correct. At n=5 some skills' I' agree only about 0.87 of the time, because their training data may contain no success at all. From n=20 on, agreement on play and chain starts is essentially 1.00. Random starts are different: `place_furnace` agrees only 0.43 of the time from n=5 to n=200, and `walk_to_workbench` 0.49, because most random starts are states never seen in training. The start distribution changes how a single skill scores, the same effect that makes the full matrix of Exp 1–2 underestimate whole chains.

In world B, check 2 is not 1.00 everywhere: `mine_stone` scores 0.91, 0.93 and 0.87 on play, chain and random starts, and `mine_coal` 0.95–0.96. The durability is enough to start the skill, but a few missed collects can use it up during the run, which is where L2 comes from (see `results/l2/`).

### `results/matrix/`: Exp 1

One `.md` per world, tables only. Each cell is P(B succeeds | A succeeded), in two versions. In the full version, the one in the proposal, A starts from random states inside its true I. In the chain version, A starts from the states a chain actually reaches.

A lower value means a weaker handoff. The weakest cells of the full version are those where a random start lacks something B needs, such as a pickaxe or a nearby workbench, which the earlier skills of a real chain would already have provided.

### `results/predict/`: Exp 2

`<world>.md` has the tables and `<world>.png` the scatter plot. Each dot in the figure is one chain. The x-axis is the predicted success rate (the product of matrix cells) and the y-axis the real success rate. The left column uses the chain-version matrix and the right column the full matrix; each row is one model (true, n=5, n=20, n=200). A dot on the dashed line is an exact prediction, and a dot above it means the prediction was too low. Blue dots are planner chains and orange dots the hand-written v1 chains.

The chain version predicts almost exactly; with the true rules the mean error is 0.000. The full version is consistently too low, by 0.27 on average, and only 10 of the 18 chains are within ±0.10. The chain version's start states are designed to be close to the chain's own, but they are not the same: they are pooled over the chains of a family, the earlier part is run with the true termination, only starts inside A's true I are kept, and the worlds are a different set. So its accuracy is a measured result, not a given. But its start states already contain what the earlier skills left, so it cannot show that pairwise information is enough. What we can conclude is that the success of a handoff depends on the distribution of start states, and that the proposal's full matrix, measured from random states, consistently underestimates whole chains.

### `results/failures/`: Exp 3

Three kinds of files: `<world>.md`, `<world>.png` and `<world>_l4.png`.

In `<world>.png`, each group of bars is the chains for one goal (for example, `moves/iron_pickaxe` is all the iron-pickaxe chains), and each bar is one model. The bar height is the percentage of runs that failed, and the colour is the break type: L1 blue, L2 orange, L2_detected violet, L3_early green, L4 pink. The thin line is the standard deviation of the total failure rate across seeds. When a segment is too small to see, its value is written above the bar. World A has no randomness during execution, so L2 cannot occur there, and its figure has no L2.

`<world>_l4.png` shows only L4, per chain family (moves, v1) and model, with detected and undetected in two colours. "no L4 in any run" marks a panel with no L4 at all.

The md files also have the validation condition, H1 counted by chain family and by break point, the H2 table, how many seeds learned a rule wrong, and exactly which handoff broke.

With the true rules, L1 and L3 are 0, so H2 holds (that half follows from the true model itself). H1 asks what share of the failures are L4; the table "H1: share of failed runs per label, pooled" counts every failed run of a group of chains and all seeds once. For the 18 main chains: in world A with the true rules and from n=20 on, only 0.13% of runs fail, and 100% of those failures are L4, all because `place_furnace` sometimes has to step aside before it can place the furnace. At n=5, 19.3% of runs fail, 86.1% of them L1 and only 0.5% L4. In world B with the true rules, 8.8% of runs fail, 74.2% of them L2 and 25.8% L4, almost all from pickaxe wear. As a share of all runs, the 14 moves chains have L1 15.6% and L3_early 3.3% in world A at n=5, and L2 7.7% and L4 2.9% in world B with the true rules. From n=20 on, the learned rules do about as well as the true ones.

### `results/knobs/`: Exp 4

`knobs.md` lists the success rate and the share of each label for every factor and setting; the figure is `knobs.png`. Its three columns are the three factors: the optimism of I' (a higher p_start is more pessimistic), the collect failure rate, and the pickaxe durability (lower to the right; "no wear" on the far left is the control in which the pickaxe never wears out). The top row is the main-chain success rate and the bottom row the mean full-matrix cell; each line is one model.

A pessimistic I' mostly affects n=5: at p_start 0.8, success drops to 12%. The collect failure rate and the durability affect every model. Without wear, the true rules succeed 100% of the time, so L2 and the worn-out L4 are caused entirely by wear; a failed collect only means the agent tries again.

### `results/l2/`: the L2 formula against the measured runs

`l2.md` has the formulas, a table of P(L2 | d, k), how much each chain needs to mine, and the predicted and measured rates. In `l2.png`, the left panel is L2 and the right panel the worn-out L4. Each dot is one main chain in one setting; the x-axis is the formula's value and the y-axis the measured value, and the colour marks the setting (the Exp 2 worlds and the Exp 4 settings). In the main world B experiment (6000 runs per chain) the largest error is 0.7 percentage points; over the Experiment 4 settings (500 runs per chain) it is 3.2 points, and the model is slightly low for the worn-out L4 on a few iron chains, by at most 1.75 points. The table's last column checks chain by chain whether the measured value is within 2 binomial standard errors. Read it as a description only: the iron pickaxe and iron sword chains share a prefix and come in pairs, and some events happen once in 500 runs, so it is not a set of independent tests.

### `results/runtime/`: Handbook part 1

One `.md` per world with confusion tables, no figure. In the first table each row is a symptom, and its cells show the distribution of true labels behind it. "one label" is 100 when a symptom corresponds to a single label. "same skill" says whether the skill that showed the symptom is the one that actually went wrong. The second table goes the other way and shows the symptoms each true label appears as. The script checks run by run that the true labels here are identical to Exp 2's.

`refused_pickaxe_broken` is always L4 (worn out). `stalled_pickaxe_broken` is mostly L2: 100% with the true rules, 99.6% at n=200, 81% at n=5. `refused` cannot be told apart: in world B at n=200 it is 26% L1, 24% L2_detected and 50% L4_detected. L3_early shows up as a later skill stalling. In world A at n=5, 97% of `stalled` runs are L3_early, but the skill that went wrong is an earlier one ("same skill" is only 3%), so the agent has to look back.

### `results/fixes/`: Handbook part 2

Only `fixes.md`, in four parts: worlds A and B, each with the main and the declared chains. Each part has a success table and a table of which labels each fix repaired (and whether it broke runs that used to succeed). It also shows how results change over the runs as the models learn, and how often each fix was used.

Each fix is triggered by a runtime symptom; the agent never sees the true label:

| Fix | For | What it does |
|---|---|---|
| probe | L1 | when I' refuses, start anyway once and add the outcome to I' as a new example |
| renew | L2, worn-out L4 | estimate the risk with the L2 formula; above 5%, first walk back to the workbench and make a new pickaxe |
| backtrack | L3_early | on a stall, go back to an earlier collecting skill, collect one more item and replay the rest; only when the evidence is reliable, teach T' that stopping there was too early |
| bridge | L4 caused by a planner error | when refused, walk to each place in turn until I' lets the skill start |

Success rates before and after:

- World A, n=5: 79.0%, and 90.6% with all four fixes.
- World B: true rules 91.8% → 100%; n=20 89.5% → 99.6%; n=200 90.7% → 99.4%; n=5 69.6% → 86.8%.
- Declared chains, true rules: 11.1%, and 38.6% with bridge.

There is one side effect. In world B at n=5, renew leaves 2 wood pickaxes in the inventory, a state the trees never saw in training, and a few seeds do slightly worse. The backtrack learning rule was also changed twice: a replay that happened to make a new pickaxe, or happened to pass the workbench, was being taken as evidence that T' had stopped too early. Details are at the top of `experiments/fixes.py`.

Read these numbers with two limits in mind. The fixes were tested on the same seeds they were developed on, with no confirmation on new seeds, so they may be optimistic. They also use a fair amount of knowledge about the skills: renew knows the true collect failure probability, backtrack knows which skills collect, and bridge tries a fixed list of walking skills. They are mechanism-specific repairs for a known skill structure, not a general diagnosis algorithm.

### `results/l4/`: when L4 dominates

`l4.md` and `l4.png`. The figure shows world A on the left and world B on the right. On each side, the left group is the main chains and the right group the declared chains. Each bar is one model, the colours are break types, and the height is the percentage of runs that failed. L2_detected is drawn apart from L2 (in violet). The comparison is a controlled one: the declared chains come from a planner model that does not know collecting moves the agent, so they systematically leave out the walk back. It shows that a wrong planner model causes L4, not how common L4 is in general.

L4 becomes common in two situations. The first is when the chain designer's assumptions about what the skills do are wrong. With the true rules, the declared chains break at L4 in 89% of runs in world A and 80% in world B, against 0–2.4% for the main chains. The second is when skills share a resource that runs out at random, here the pickaxe durability. Lowering it from 10 to 7 raises L4 from 2.4% to 17.8%, but L2 grows faster. Only a few chains break at L4 100% of the time at durability 7: those that mine stone and coal back to back without a new pickaxe in between.

### `results/v1/`: results on the old world

Stage 0 and Exp 1–3 on the v1 world (git tag `v1-world`). Kept as a record only; the paper does not use them.

---

## 7. Findings so far

1. The validation condition holds: with the true rules and no randomness, all 18 main chains succeed. `v1/iron_pickaxe` does not and is reported separately.
2. H2 holds, but its first half follows from the definitions: with the true rules, I' and T' are the true I and T, so L1 and L3 cannot happen, in the proposal's taxonomy as well. What the experiment does test is that L4 remains, and it is small: 0.2% in world A (the extra walk when placing the furnace) and 2.9% in world B (almost all pickaxe wear).
3. H1's prediction that most failures are L4 is supported only under some conditions, counting pooled shares of the failed runs. With no randomness during execution and correct rules, failures are very rare and 100% of them are L4, all from one cause (the extra walk when placing the furnace). With little data, failures are mostly L1 (86% in world A and 75% in world B at n=5). With randomness during execution, L2 is more than half of the failures with the true rules and at n=200 (74%, 60%) and the largest kind at n=20 (47%). For H1's other prediction, that pairwise handoffs predict whole chains, see item 4. As a share of all runs, the main chains rarely break at handoffs. L4 also dominates in two situations we constructed: when the planner uses a wrong model of the skills' effects (declared chains, 80–89%; a controlled comparison, not a natural rate), and, for single chains, when skills share a pickaxe that wears out (100% L4 at durability 7).
4. The proposal's matrix (the full version, random starts) does not predict whole chains: with the true rules it underestimates by 0.23–0.27 on average. The chain version (start states designed to be close to the chain's) is almost exact; the fit is measured, but its start states already contain what earlier skills left, so it cannot show that only adjacent dependencies matter. What we can conclude is that the success of a handoff depends on the distribution of start states.
5. Results at n=5 are unstable; from n=20 on, the learned rules do about as well as the true ones.
6. L2 has an exact formula, and it matches the measured runs. L2 and the worn-out L4 have the same cause and differ only in when the pickaxe runs out, so L1–L4 say where a run failed, not necessarily why.
7. Only some breaks can be identified at runtime. Each of the two broken-pickaxe symptoms corresponds to a single label. Refusals cannot be told apart. L3_early appears as a later skill stalling, so the agent has to look back for the cause.
8. All four fixes help, given a known skill structure. With all of them, the main chains in world B go from 89.5% to 99.6% at n=20, from 90.7% to 99.4% at n=200, and from 69.6% to 86.8% at n=5, where the standard deviation across seeds is still 27.7 points; the declared chains reach at most 38.6%. The fixes were tested on the seeds they were developed on, so the numbers may be optimistic.

When writing conclusions, keep in mind that we designed the world, so the share of each break type depends on that design. Write "in the world and skills we built…". Prefer patterns that hold across conditions, for example that more data lowers L1 while L4 barely changes, and before/after comparisons within one world. v1 was a pilot. The v2 world, thresholds and tree hyperparameters were frozen before the final runs (world B's collect failure probability of 0.2 was picked in a pilot), and nothing was tuned afterwards to make a break type more or less common. The no-wear control of Experiment 4 was added after the first sweep, and the fixes were developed on the same seeds they were tested on. The paper should say so.

---

## 8. Progress

Done: world v2, the 17 skills, the planner, decision-tree learning, ground-truth labels and runtime symptoms, Stage 0, Exp 1–4, the L2 formula, both parts of the handbook, the L4-conditions report, runs on both the 20×20 and the 40×40 map; all tests pass.

Not done yet:

- Writing the paper (8 pages, double column). The outline (in Chinese) is in [docs/paper_outline.md](docs/paper_outline.md): what each section covers, how many pages it gets, and which figures, tables and numbers it uses.
- Optional: Figure 1 of the paper (a system diagram), a handbook summary table, and figures redrawn at double-column size.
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

Check every source and year before submission.
