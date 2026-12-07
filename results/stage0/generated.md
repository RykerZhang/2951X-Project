# Stage 0: generated

Each skill model is learned and checked on its own here, outside full chains. Model: TreeModel(source=play, p_start=0.5, p_done=0.5). We used 30 seeds, and 300 held-out runs per skill for each of the three start-state distributions. Every cell is the mean ± standard deviation over the seeds.

The settings below were fixed for all experiments before the v2 runs, and we did not change them after seeing results. The decision trees are grown fully (min_samples_leaf = 1). The agent starts a skill when the I' estimate is at least 0.5 and stops it when the T' estimate is at least 0.5. Training starts are drawn the "play" way. In the T' data, each distinct state counts once per run.

## Check 2: the skill reaches its subgoal from states inside its true I

Share of held-out starts inside the true I that reached the subgoal. A value of 1.00 means the true I is exact. Anything lower can only come from things f(s) does not show, such as randomness or an occupied cell when placing something. This check does not depend on n.

| skill | play | chain | random |
|---|---|---|---|
| get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_sword | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_sword | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_iron_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_iron_sword | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |

## Training data of I': successful / failed runs

n is the number of real training runs per skill. How many of them succeeded depends on the skill. Training starts come from every chain that uses the skill, so a crafting skill is often started away from its station and fails. A tree that never saw a successful run can only answer "never start", which shows up as L1. A tree that never saw a failed run can only answer "always start".

Each cell gives the mean number of successful / failed runs over the seeds, then the number of seeds with no success and with no failure.

| skill | n=5 | n=20 | n=50 | n=200 |
|---|---|---|---|---|
| get_wood | 5.0 / 0.0 (no ok: 0/30, no fail: 30/30) | 20.0 / 0.0 (no ok: 0/30, no fail: 30/30) | 50.0 / 0.0 (no ok: 0/30, no fail: 30/30) | 200.0 / 0.0 (no ok: 0/30, no fail: 30/30) |
| place_workbench | 5.0 / 0.0 (no ok: 0/30, no fail: 30/30) | 20.0 / 0.0 (no ok: 0/30, no fail: 30/30) | 50.0 / 0.0 (no ok: 0/30, no fail: 30/30) | 200.0 / 0.0 (no ok: 0/30, no fail: 30/30) |
| walk_to_base | 5.0 / 0.0 (no ok: 0/30, no fail: 30/30) | 20.0 / 0.0 (no ok: 0/30, no fail: 30/30) | 50.0 / 0.0 (no ok: 0/30, no fail: 30/30) | 200.0 / 0.0 (no ok: 0/30, no fail: 30/30) |
| make_wood_pickaxe | 2.8 / 2.2 (no ok: 2/30, no fail: 2/30) | 12.4 / 7.6 (no ok: 0/30, no fail: 0/30) | 31.6 / 18.4 (no ok: 0/30, no fail: 0/30) | 125.0 / 75.0 (no ok: 0/30, no fail: 0/30) |
| make_wood_sword | 2.8 / 2.2 (no ok: 4/30, no fail: 3/30) | 12.5 / 7.5 (no ok: 0/30, no fail: 0/30) | 31.4 / 18.6 (no ok: 0/30, no fail: 0/30) | 123.8 / 76.2 (no ok: 0/30, no fail: 0/30) |
| mine_coal | 5.0 / 0.0 (no ok: 0/30, no fail: 30/30) | 20.0 / 0.0 (no ok: 0/30, no fail: 29/30) | 49.9 / 0.1 (no ok: 0/30, no fail: 27/30) | 199.9 / 0.1 (no ok: 0/30, no fail: 27/30) |
| mine_stone | 5.0 / 0.0 (no ok: 0/30, no fail: 30/30) | 20.0 / 0.0 (no ok: 0/30, no fail: 30/30) | 50.0 / 0.0 (no ok: 0/30, no fail: 29/30) | 199.9 / 0.1 (no ok: 0/30, no fail: 28/30) |
| place_furnace | 5.0 / 0.0 (no ok: 0/30, no fail: 30/30) | 20.0 / 0.0 (no ok: 0/30, no fail: 30/30) | 50.0 / 0.0 (no ok: 0/30, no fail: 30/30) | 200.0 / 0.0 (no ok: 0/30, no fail: 30/30) |
| walk_to_mine | 5.0 / 0.0 (no ok: 0/30, no fail: 30/30) | 20.0 / 0.0 (no ok: 0/30, no fail: 30/30) | 50.0 / 0.0 (no ok: 0/30, no fail: 30/30) | 200.0 / 0.0 (no ok: 0/30, no fail: 30/30) |
| walk_to_workbench | 5.0 / 0.0 (no ok: 0/30, no fail: 30/30) | 20.0 / 0.0 (no ok: 0/30, no fail: 30/30) | 50.0 / 0.0 (no ok: 0/30, no fail: 30/30) | 200.0 / 0.0 (no ok: 0/30, no fail: 30/30) |
| make_stone_pickaxe | 3.3 / 1.7 (no ok: 0/30, no fail: 4/30) | 13.4 / 6.6 (no ok: 0/30, no fail: 0/30) | 34.3 / 15.7 (no ok: 0/30, no fail: 0/30) | 136.7 / 63.3 (no ok: 0/30, no fail: 0/30) |
| make_stone_sword | 3.3 / 1.7 (no ok: 0/30, no fail: 4/30) | 13.8 / 6.2 (no ok: 0/30, no fail: 0/30) | 34.0 / 16.0 (no ok: 0/30, no fail: 0/30) | 128.5 / 71.5 (no ok: 0/30, no fail: 0/30) |
| mine_iron | 5.0 / 0.0 (no ok: 0/30, no fail: 30/30) | 20.0 / 0.0 (no ok: 0/30, no fail: 30/30) | 50.0 / 0.0 (no ok: 0/30, no fail: 30/30) | 200.0 / 0.0 (no ok: 0/30, no fail: 30/30) |
| make_iron_pickaxe | 3.6 / 1.4 (no ok: 0/30, no fail: 6/30) | 12.7 / 7.3 (no ok: 0/30, no fail: 0/30) | 33.8 / 16.2 (no ok: 0/30, no fail: 0/30) | 131.3 / 68.7 (no ok: 0/30, no fail: 0/30) |
| make_iron_sword | 3.5 / 1.5 (no ok: 0/30, no fail: 6/30) | 13.8 / 6.2 (no ok: 0/30, no fail: 0/30) | 34.7 / 15.3 (no ok: 0/30, no fail: 0/30) | 137.9 / 62.1 (no ok: 0/30, no fail: 0/30) |

## Check 1: the learned I' agrees with the true I

### held-out starts: play

| skill | n=5 | n=20 | n=50 | n=200 |
|---|---|---|---|---|
| get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_pickaxe | 0.87 ± 0.21 | 0.99 ± 0.04 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_sword | 0.84 ± 0.22 | 0.98 ± 0.05 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_pickaxe | 0.85 ± 0.20 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_sword | 0.89 ± 0.14 | 0.99 ± 0.05 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_iron_pickaxe | 0.83 ± 0.17 | 0.97 ± 0.02 | 0.99 ± 0.02 | 1.00 ± 0.00 |
| make_iron_sword | 0.82 ± 0.16 | 0.98 ± 0.01 | 0.98 ± 0.02 | 1.00 ± 0.00 |

### held-out starts: chain

| skill | n=5 | n=20 | n=50 | n=200 |
|---|---|---|---|---|
| get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_pickaxe | 0.88 ± 0.31 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_sword | 0.87 ± 0.35 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_pickaxe | 0.90 ± 0.22 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_sword | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_iron_pickaxe | 0.93 ± 0.13 | 0.98 ± 0.02 | 1.00 ± 0.01 | 1.00 ± 0.00 |
| make_iron_sword | 0.95 ± 0.14 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |

### held-out starts: random

| skill | n=5 | n=20 | n=50 | n=200 |
|---|---|---|---|---|
| get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_workbench | 0.77 ± 0.03 | 0.77 ± 0.03 | 0.77 ± 0.03 | 0.77 ± 0.03 |
| walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_pickaxe | 0.77 ± 0.34 | 0.95 ± 0.17 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_sword | 0.73 ± 0.38 | 0.93 ± 0.20 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_coal | 0.75 ± 0.02 | 0.76 ± 0.05 | 0.76 ± 0.05 | 0.76 ± 0.04 |
| mine_stone | 0.61 ± 0.02 | 0.61 ± 0.02 | 0.61 ± 0.02 | 0.62 ± 0.07 |
| place_furnace | 0.43 ± 0.02 | 0.43 ± 0.02 | 0.43 ± 0.02 | 0.43 ± 0.02 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 0.49 ± 0.03 | 0.49 ± 0.03 | 0.49 ± 0.03 | 0.49 ± 0.03 |
| make_stone_pickaxe | 0.68 ± 0.39 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_sword | 0.66 ± 0.39 | 0.98 ± 0.11 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron | 0.65 ± 0.03 | 0.65 ± 0.03 | 0.65 ± 0.03 | 0.65 ± 0.03 |
| make_iron_pickaxe | 0.64 ± 0.42 | 0.99 ± 0.01 | 1.00 ± 0.01 | 1.00 ± 0.00 |
| make_iron_sword | 0.61 ± 0.41 | 0.99 ± 0.01 | 0.99 ± 0.01 | 1.00 ± 0.00 |

## I' against the real outcome of the run (accuracy)

### held-out starts: play

| skill | n=5 | n=20 | n=50 | n=200 |
|---|---|---|---|---|
| get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_pickaxe | 0.87 ± 0.21 | 0.99 ± 0.04 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_sword | 0.84 ± 0.22 | 0.98 ± 0.05 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_pickaxe | 0.85 ± 0.20 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_sword | 0.89 ± 0.14 | 0.99 ± 0.05 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_iron_pickaxe | 0.83 ± 0.17 | 0.97 ± 0.02 | 0.99 ± 0.02 | 1.00 ± 0.00 |
| make_iron_sword | 0.82 ± 0.16 | 0.98 ± 0.01 | 0.98 ± 0.02 | 1.00 ± 0.00 |

### held-out starts: chain

| skill | n=5 | n=20 | n=50 | n=200 |
|---|---|---|---|---|
| get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_pickaxe | 0.88 ± 0.31 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_sword | 0.87 ± 0.35 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_pickaxe | 0.90 ± 0.22 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_sword | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_iron_pickaxe | 0.93 ± 0.13 | 0.98 ± 0.02 | 1.00 ± 0.01 | 1.00 ± 0.00 |
| make_iron_sword | 0.95 ± 0.14 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |

### held-out starts: random

| skill | n=5 | n=20 | n=50 | n=200 |
|---|---|---|---|---|
| get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_workbench | 0.77 ± 0.03 | 0.77 ± 0.03 | 0.77 ± 0.03 | 0.77 ± 0.03 |
| walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_pickaxe | 0.77 ± 0.34 | 0.95 ± 0.17 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_sword | 0.73 ± 0.38 | 0.93 ± 0.20 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_coal | 0.75 ± 0.02 | 0.76 ± 0.05 | 0.76 ± 0.05 | 0.76 ± 0.04 |
| mine_stone | 0.61 ± 0.02 | 0.61 ± 0.02 | 0.61 ± 0.02 | 0.62 ± 0.07 |
| place_furnace | 0.43 ± 0.02 | 0.43 ± 0.02 | 0.43 ± 0.02 | 0.43 ± 0.02 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 0.49 ± 0.03 | 0.49 ± 0.03 | 0.49 ± 0.03 | 0.49 ± 0.03 |
| make_stone_pickaxe | 0.68 ± 0.39 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_sword | 0.66 ± 0.39 | 0.98 ± 0.11 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron | 0.65 ± 0.03 | 0.65 ± 0.03 | 0.65 ± 0.03 | 0.65 ± 0.03 |
| make_iron_pickaxe | 0.64 ± 0.42 | 0.99 ± 0.01 | 1.00 ± 0.01 | 1.00 ± 0.00 |
| make_iron_sword | 0.61 ± 0.41 | 0.99 ± 0.01 | 0.99 ± 0.01 | 1.00 ± 0.00 |

## Check 3: the learned T' says done exactly when the subgoal holds (accuracy)

### held-out states: play

| skill | n=5 | n=20 | n=50 | n=200 |
|---|---|---|---|---|
| get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_base | 0.98 ± 0.05 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_pickaxe | 0.96 ± 0.11 | 1.00 ± 0.01 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_sword | 0.96 ± 0.10 | 1.00 ± 0.01 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_coal | 0.99 ± 0.07 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_stone | 0.99 ± 0.02 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_pickaxe | 0.98 ± 0.04 | 0.99 ± 0.02 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_sword | 0.97 ± 0.04 | 0.99 ± 0.03 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron | 0.98 ± 0.05 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_iron_pickaxe | 0.98 ± 0.02 | 0.99 ± 0.02 | 0.99 ± 0.01 | 1.00 ± 0.00 |
| make_iron_sword | 0.97 ± 0.07 | 0.99 ± 0.02 | 1.00 ± 0.01 | 1.00 ± 0.00 |

### held-out states: chain

| skill | n=5 | n=20 | n=50 | n=200 |
|---|---|---|---|---|
| get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_pickaxe | 0.97 ± 0.13 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_sword | 0.97 ± 0.13 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_coal | 0.99 ± 0.05 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_stone | 1.00 ± 0.01 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_sword | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron | 0.99 ± 0.03 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_iron_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_iron_sword | 0.98 ± 0.09 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |

### held-out states: random

| skill | n=5 | n=20 | n=50 | n=200 |
|---|---|---|---|---|
| get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_workbench | 0.79 ± 0.18 | 0.82 ± 0.18 | 0.83 ± 0.19 | 0.93 ± 0.15 |
| walk_to_base | 0.97 ± 0.07 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_pickaxe | 0.64 ± 0.20 | 0.73 ± 0.22 | 0.75 ± 0.22 | 0.78 ± 0.21 |
| make_wood_sword | 0.81 ± 0.25 | 0.97 ± 0.13 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_coal | 0.98 ± 0.12 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_stone | 0.95 ± 0.16 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_furnace | 0.72 ± 0.19 | 0.72 ± 0.19 | 0.77 ± 0.20 | 0.93 ± 0.15 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_pickaxe | 0.70 ± 0.24 | 0.78 ± 0.24 | 0.80 ± 0.24 | 0.79 ± 0.23 |
| make_stone_sword | 0.85 ± 0.24 | 0.97 ± 0.13 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron | 0.92 ± 0.22 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_iron_pickaxe | 0.62 ± 0.21 | 0.69 ± 0.24 | 0.71 ± 0.24 | 0.85 ± 0.23 |
| make_iron_sword | 0.74 ± 0.25 | 0.88 ± 0.22 | 0.97 ± 0.13 | 1.00 ± 0.00 |

