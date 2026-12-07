# Stage 0: generated+fail0.2+map40x40

Each skill model is learned and checked on its own here, outside full chains. Model: TreeModel(source=play, p_start=0.5, p_done=0.5). We used 10 seeds, and 300 held-out runs per skill for each of the three start-state distributions. Every cell is the mean ± standard deviation over the seeds.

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
| mine_coal | 0.95 ± 0.01 | 0.95 ± 0.01 | 0.95 ± 0.01 |
| mine_stone | 0.90 ± 0.02 | 0.92 ± 0.01 | 0.87 ± 0.02 |
| place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_sword | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.96 ± 0.01 |
| make_iron_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | - |
| make_iron_sword | 1.00 ± 0.00 | 1.00 ± 0.00 | - |

## Training data of I': successful / failed runs

n is the number of real training runs per skill. How many of them succeeded depends on the skill. Training starts come from every chain that uses the skill, so a crafting skill is often started away from its station and fails. A tree that never saw a successful run can only answer "never start", which shows up as L1. A tree that never saw a failed run can only answer "always start".

Each cell gives the mean number of successful / failed runs over the seeds, then the number of seeds with no success and with no failure.

| skill | n=5 | n=20 | n=50 | n=200 |
|---|---|---|---|---|
| get_wood | 5.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 20.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 50.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 200.0 / 0.0 (no ok: 0/10, no fail: 10/10) |
| place_workbench | 5.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 20.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 50.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 200.0 / 0.0 (no ok: 0/10, no fail: 10/10) |
| walk_to_base | 5.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 20.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 50.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 200.0 / 0.0 (no ok: 0/10, no fail: 10/10) |
| make_wood_pickaxe | 2.8 / 2.2 (no ok: 0/10, no fail: 0/10) | 12.3 / 7.7 (no ok: 0/10, no fail: 0/10) | 30.4 / 19.6 (no ok: 0/10, no fail: 0/10) | 122.8 / 77.2 (no ok: 0/10, no fail: 0/10) |
| make_wood_sword | 2.0 / 3.0 (no ok: 1/10, no fail: 0/10) | 12.9 / 7.1 (no ok: 0/10, no fail: 0/10) | 28.9 / 21.1 (no ok: 0/10, no fail: 0/10) | 120.0 / 80.0 (no ok: 0/10, no fail: 0/10) |
| mine_coal | 4.2 / 0.8 (no ok: 0/10, no fail: 4/10) | 18.0 / 2.0 (no ok: 0/10, no fail: 1/10) | 43.6 / 6.4 (no ok: 0/10, no fail: 0/10) | 177.0 / 23.0 (no ok: 0/10, no fail: 0/10) |
| mine_stone | 4.6 / 0.4 (no ok: 0/10, no fail: 6/10) | 17.0 / 3.0 (no ok: 0/10, no fail: 0/10) | 44.4 / 5.6 (no ok: 0/10, no fail: 0/10) | 178.8 / 21.2 (no ok: 0/10, no fail: 0/10) |
| place_furnace | 4.7 / 0.3 (no ok: 0/10, no fail: 7/10) | 19.5 / 0.5 (no ok: 0/10, no fail: 6/10) | 48.3 / 1.7 (no ok: 0/10, no fail: 1/10) | 192.8 / 7.2 (no ok: 0/10, no fail: 0/10) |
| walk_to_mine | 5.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 20.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 50.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 200.0 / 0.0 (no ok: 0/10, no fail: 10/10) |
| walk_to_workbench | 5.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 20.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 50.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 200.0 / 0.0 (no ok: 0/10, no fail: 10/10) |
| make_stone_pickaxe | 2.9 / 2.1 (no ok: 0/10, no fail: 1/10) | 12.8 / 7.2 (no ok: 0/10, no fail: 0/10) | 32.6 / 17.4 (no ok: 0/10, no fail: 0/10) | 132.4 / 67.6 (no ok: 0/10, no fail: 0/10) |
| make_stone_sword | 3.1 / 1.9 (no ok: 0/10, no fail: 1/10) | 13.3 / 6.7 (no ok: 0/10, no fail: 0/10) | 33.7 / 16.3 (no ok: 0/10, no fail: 0/10) | 125.5 / 74.5 (no ok: 0/10, no fail: 0/10) |
| mine_iron | 5.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 20.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 49.7 / 0.3 (no ok: 0/10, no fail: 7/10) | 199.3 / 0.7 (no ok: 0/10, no fail: 4/10) |
| make_iron_pickaxe | 3.2 / 1.8 (no ok: 0/10, no fail: 1/10) | 10.9 / 9.1 (no ok: 0/10, no fail: 0/10) | 30.2 / 19.8 (no ok: 0/10, no fail: 0/10) | 120.8 / 79.2 (no ok: 0/10, no fail: 0/10) |
| make_iron_sword | 2.9 / 2.1 (no ok: 0/10, no fail: 0/10) | 12.3 / 7.7 (no ok: 0/10, no fail: 0/10) | 32.1 / 17.9 (no ok: 0/10, no fail: 0/10) | 126.7 / 73.3 (no ok: 0/10, no fail: 0/10) |

## Check 1: the learned I' agrees with the true I

### held-out starts: play

| skill | n=5 | n=20 | n=50 | n=200 |
|---|---|---|---|---|
| get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_pickaxe | 0.96 ± 0.08 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_sword | 0.88 ± 0.26 | 0.98 ± 0.05 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_coal | 0.93 ± 0.04 | 0.95 ± 0.07 | 0.97 ± 0.05 | 0.99 ± 0.01 |
| mine_stone | 0.98 ± 0.03 | 0.91 ± 0.09 | 0.96 ± 0.03 | 0.97 ± 0.02 |
| place_furnace | 0.97 ± 0.03 | 0.97 ± 0.03 | 1.00 ± 0.01 | 1.00 ± 0.00 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_pickaxe | 0.84 ± 0.22 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_sword | 0.94 ± 0.10 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.99 ± 0.01 | 1.00 ± 0.00 |
| make_iron_pickaxe | 0.72 ± 0.17 | 0.92 ± 0.05 | 0.96 ± 0.04 | 1.00 ± 0.00 |
| make_iron_sword | 0.81 ± 0.19 | 0.94 ± 0.03 | 0.97 ± 0.03 | 1.00 ± 0.00 |

### held-out starts: chain

| skill | n=5 | n=20 | n=50 | n=200 |
|---|---|---|---|---|
| get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_sword | 0.80 ± 0.42 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_coal | 0.95 ± 0.03 | 0.97 ± 0.05 | 0.98 ± 0.05 | 1.00 ± 0.00 |
| mine_stone | 0.99 ± 0.02 | 0.97 ± 0.04 | 0.98 ± 0.03 | 0.99 ± 0.01 |
| place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_pickaxe | 0.87 ± 0.32 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_sword | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.01 | 1.00 ± 0.00 |
| make_iron_pickaxe | 0.83 ± 0.22 | 0.96 ± 0.08 | 0.99 ± 0.01 | 1.00 ± 0.00 |
| make_iron_sword | 0.91 ± 0.23 | 1.00 ± 0.01 | 1.00 ± 0.00 | 1.00 ± 0.00 |

### held-out starts: random

| skill | n=5 | n=20 | n=50 | n=200 |
|---|---|---|---|---|
| get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_workbench | 0.78 ± 0.03 | 0.78 ± 0.03 | 0.78 ± 0.03 | 0.78 ± 0.03 |
| walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_pickaxe | 0.86 ± 0.30 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_sword | 0.96 ± 0.12 | 0.88 ± 0.26 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_coal | 0.83 ± 0.09 | 0.90 ± 0.09 | 0.94 ± 0.02 | 0.95 ± 0.03 |
| mine_stone | 0.63 ± 0.06 | 0.58 ± 0.12 | 0.57 ± 0.10 | 0.66 ± 0.05 |
| place_furnace | 0.59 ± 0.25 | 0.64 ± 0.28 | 0.93 ± 0.18 | 1.00 ± 0.00 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 0.50 ± 0.02 | 0.50 ± 0.02 | 0.50 ± 0.02 | 0.50 ± 0.02 |
| make_stone_pickaxe | 0.71 ± 0.39 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_sword | 0.69 ± 0.41 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron | 0.64 ± 0.02 | 0.64 ± 0.02 | 0.65 ± 0.04 | 0.70 ± 0.07 |
| make_iron_pickaxe | 0.62 ± 0.38 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_iron_sword | 0.81 ± 0.23 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |

## I' against the real outcome of the run (accuracy)

### held-out starts: play

| skill | n=5 | n=20 | n=50 | n=200 |
|---|---|---|---|---|
| get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_pickaxe | 0.96 ± 0.08 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_sword | 0.88 ± 0.26 | 0.98 ± 0.05 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_coal | 0.90 ± 0.04 | 0.92 ± 0.04 | 0.94 ± 0.03 | 0.95 ± 0.01 |
| mine_stone | 0.90 ± 0.02 | 0.87 ± 0.05 | 0.90 ± 0.03 | 0.91 ± 0.01 |
| place_furnace | 0.97 ± 0.03 | 0.97 ± 0.03 | 1.00 ± 0.01 | 1.00 ± 0.00 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_pickaxe | 0.84 ± 0.22 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_sword | 0.94 ± 0.10 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.99 ± 0.01 | 1.00 ± 0.00 |
| make_iron_pickaxe | 0.72 ± 0.17 | 0.92 ± 0.05 | 0.96 ± 0.04 | 1.00 ± 0.00 |
| make_iron_sword | 0.81 ± 0.19 | 0.94 ± 0.03 | 0.97 ± 0.03 | 1.00 ± 0.00 |

### held-out starts: chain

| skill | n=5 | n=20 | n=50 | n=200 |
|---|---|---|---|---|
| get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_sword | 0.80 ± 0.42 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_coal | 0.92 ± 0.03 | 0.94 ± 0.03 | 0.95 ± 0.02 | 0.96 ± 0.01 |
| mine_stone | 0.92 ± 0.01 | 0.91 ± 0.02 | 0.91 ± 0.03 | 0.93 ± 0.01 |
| place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_pickaxe | 0.87 ± 0.32 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_sword | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.01 | 1.00 ± 0.00 |
| make_iron_pickaxe | 0.83 ± 0.22 | 0.96 ± 0.08 | 0.99 ± 0.01 | 1.00 ± 0.00 |
| make_iron_sword | 0.91 ± 0.23 | 1.00 ± 0.01 | 1.00 ± 0.00 | 1.00 ± 0.00 |

### held-out starts: random

| skill | n=5 | n=20 | n=50 | n=200 |
|---|---|---|---|---|
| get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_workbench | 0.78 ± 0.03 | 0.78 ± 0.03 | 0.78 ± 0.03 | 0.78 ± 0.03 |
| walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_pickaxe | 0.86 ± 0.30 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_sword | 0.96 ± 0.12 | 0.88 ± 0.26 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_coal | 0.81 ± 0.11 | 0.89 ± 0.08 | 0.93 ± 0.02 | 0.93 ± 0.03 |
| mine_stone | 0.58 ± 0.10 | 0.56 ± 0.12 | 0.56 ± 0.12 | 0.70 ± 0.05 |
| place_furnace | 0.59 ± 0.25 | 0.64 ± 0.28 | 0.93 ± 0.18 | 1.00 ± 0.00 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 0.50 ± 0.02 | 0.50 ± 0.02 | 0.50 ± 0.02 | 0.50 ± 0.02 |
| make_stone_pickaxe | 0.71 ± 0.39 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_sword | 0.69 ± 0.41 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron | 0.61 ± 0.03 | 0.61 ± 0.03 | 0.64 ± 0.05 | 0.70 ± 0.10 |
| make_iron_pickaxe | 0.62 ± 0.38 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_iron_sword | 0.81 ± 0.23 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |

## Check 3: the learned T' says done exactly when the subgoal holds (accuracy)

### held-out states: play

| skill | n=5 | n=20 | n=50 | n=200 |
|---|---|---|---|---|
| get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_workbench | 1.00 ± 0.01 | 1.00 ± 0.01 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_base | 0.99 ± 0.04 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_pickaxe | 0.99 ± 0.02 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_sword | 1.00 ± 0.01 | 1.00 ± 0.01 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_furnace | 1.00 ± 0.01 | 0.99 ± 0.01 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_pickaxe | 0.96 ± 0.06 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_sword | 0.95 ± 0.05 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_iron_pickaxe | 0.99 ± 0.02 | 0.99 ± 0.01 | 0.99 ± 0.02 | 1.00 ± 0.00 |
| make_iron_sword | 0.92 ± 0.15 | 1.00 ± 0.01 | 1.00 ± 0.01 | 1.00 ± 0.00 |

### held-out states: chain

| skill | n=5 | n=20 | n=50 | n=200 |
|---|---|---|---|---|
| get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_sword | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_sword | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_iron_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_iron_sword | 0.90 ± 0.21 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |

### held-out states: random

| skill | n=5 | n=20 | n=50 | n=200 |
|---|---|---|---|---|
| get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_workbench | 0.85 ± 0.19 | 0.82 ± 0.19 | 0.89 ± 0.18 | 0.93 ± 0.15 |
| walk_to_base | 0.98 ± 0.06 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_pickaxe | 0.63 ± 0.20 | 0.73 ± 0.23 | 0.74 ± 0.23 | 0.79 ± 0.22 |
| make_wood_sword | 0.95 ± 0.15 | 0.95 ± 0.15 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_furnace | 0.79 ± 0.22 | 0.75 ± 0.21 | 0.88 ± 0.20 | 1.00 ± 0.00 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_pickaxe | 0.76 ± 0.25 | 0.77 ± 0.25 | 0.77 ± 0.24 | 0.78 ± 0.24 |
| make_stone_sword | 0.75 ± 0.27 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_iron_pickaxe | 0.81 ± 0.25 | 0.76 ± 0.25 | 0.86 ± 0.23 | 0.95 ± 0.16 |
| make_iron_sword | 0.85 ± 0.24 | 0.95 ± 0.16 | 0.95 ± 0.16 | 1.00 ± 0.00 |

