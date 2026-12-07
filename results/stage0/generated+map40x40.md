# Stage 0: generated+map40x40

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
| mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_sword | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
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
| make_wood_pickaxe | 2.8 / 2.2 (no ok: 0/10, no fail: 0/10) | 12.3 / 7.7 (no ok: 0/10, no fail: 0/10) | 30.4 / 19.6 (no ok: 0/10, no fail: 0/10) | 122.4 / 77.6 (no ok: 0/10, no fail: 0/10) |
| make_wood_sword | 2.0 / 3.0 (no ok: 1/10, no fail: 0/10) | 12.9 / 7.1 (no ok: 0/10, no fail: 0/10) | 28.9 / 21.1 (no ok: 0/10, no fail: 0/10) | 120.1 / 79.9 (no ok: 0/10, no fail: 0/10) |
| mine_coal | 5.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 20.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 49.9 / 0.1 (no ok: 0/10, no fail: 9/10) | 199.9 / 0.1 (no ok: 0/10, no fail: 9/10) |
| mine_stone | 5.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 20.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 49.9 / 0.1 (no ok: 0/10, no fail: 9/10) | 200.0 / 0.0 (no ok: 0/10, no fail: 10/10) |
| place_furnace | 5.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 20.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 50.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 200.0 / 0.0 (no ok: 0/10, no fail: 10/10) |
| walk_to_mine | 5.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 20.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 50.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 200.0 / 0.0 (no ok: 0/10, no fail: 10/10) |
| walk_to_workbench | 5.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 20.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 50.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 200.0 / 0.0 (no ok: 0/10, no fail: 10/10) |
| make_stone_pickaxe | 3.1 / 1.9 (no ok: 0/10, no fail: 1/10) | 13.2 / 6.8 (no ok: 0/10, no fail: 0/10) | 33.4 / 16.6 (no ok: 0/10, no fail: 0/10) | 133.9 / 66.1 (no ok: 0/10, no fail: 0/10) |
| make_stone_sword | 3.1 / 1.9 (no ok: 0/10, no fail: 1/10) | 13.4 / 6.6 (no ok: 0/10, no fail: 0/10) | 33.8 / 16.2 (no ok: 0/10, no fail: 0/10) | 125.7 / 74.3 (no ok: 0/10, no fail: 0/10) |
| mine_iron | 5.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 20.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 50.0 / 0.0 (no ok: 0/10, no fail: 10/10) | 200.0 / 0.0 (no ok: 0/10, no fail: 10/10) |
| make_iron_pickaxe | 3.6 / 1.4 (no ok: 0/10, no fail: 3/10) | 11.9 / 8.1 (no ok: 0/10, no fail: 0/10) | 32.9 / 17.1 (no ok: 0/10, no fail: 0/10) | 131.8 / 68.2 (no ok: 0/10, no fail: 0/10) |
| make_iron_sword | 3.0 / 2.0 (no ok: 0/10, no fail: 0/10) | 13.4 / 6.6 (no ok: 0/10, no fail: 0/10) | 34.6 / 15.4 (no ok: 0/10, no fail: 0/10) | 139.8 / 60.2 (no ok: 0/10, no fail: 0/10) |

## Check 1: the learned I' agrees with the true I

### held-out starts: play

| skill | n=5 | n=20 | n=50 | n=200 |
|---|---|---|---|---|
| get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_pickaxe | 0.96 ± 0.08 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_sword | 0.88 ± 0.26 | 0.98 ± 0.05 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_pickaxe | 0.85 ± 0.20 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_sword | 0.94 ± 0.10 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_iron_pickaxe | 0.84 ± 0.15 | 0.97 ± 0.02 | 0.99 ± 0.02 | 1.00 ± 0.00 |
| make_iron_sword | 0.85 ± 0.17 | 0.98 ± 0.02 | 0.99 ± 0.01 | 1.00 ± 0.00 |

### held-out starts: chain

| skill | n=5 | n=20 | n=50 | n=200 |
|---|---|---|---|---|
| get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_sword | 0.80 ± 0.42 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_pickaxe | 0.88 ± 0.19 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_sword | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_iron_pickaxe | 0.97 ± 0.02 | 0.98 ± 0.02 | 0.99 ± 0.01 | 1.00 ± 0.00 |
| make_iron_sword | 0.93 ± 0.16 | 1.00 ± 0.00 | 1.00 ± 0.01 | 1.00 ± 0.00 |

### held-out starts: random

| skill | n=5 | n=20 | n=50 | n=200 |
|---|---|---|---|---|
| get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_workbench | 0.78 ± 0.03 | 0.78 ± 0.03 | 0.78 ± 0.03 | 0.78 ± 0.03 |
| walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_pickaxe | 0.86 ± 0.30 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_sword | 0.96 ± 0.12 | 0.88 ± 0.26 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_coal | 0.75 ± 0.01 | 0.75 ± 0.01 | 0.77 ± 0.04 | 0.77 ± 0.05 |
| mine_stone | 0.62 ± 0.03 | 0.62 ± 0.03 | 0.62 ± 0.03 | 0.62 ± 0.03 |
| place_furnace | 0.43 ± 0.03 | 0.43 ± 0.03 | 0.43 ± 0.03 | 0.43 ± 0.03 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 0.50 ± 0.02 | 0.50 ± 0.02 | 0.50 ± 0.02 | 0.50 ± 0.02 |
| make_stone_pickaxe | 0.73 ± 0.37 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_sword | 0.69 ± 0.41 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron | 0.64 ± 0.02 | 0.64 ± 0.02 | 0.64 ± 0.02 | 0.64 ± 0.02 |
| make_iron_pickaxe | 0.57 ± 0.47 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_iron_sword | 0.76 ± 0.27 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |

## I' against the real outcome of the run (accuracy)

### held-out starts: play

| skill | n=5 | n=20 | n=50 | n=200 |
|---|---|---|---|---|
| get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_pickaxe | 0.96 ± 0.08 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_sword | 0.88 ± 0.26 | 0.98 ± 0.05 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_pickaxe | 0.85 ± 0.20 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_sword | 0.94 ± 0.10 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_iron_pickaxe | 0.84 ± 0.15 | 0.97 ± 0.02 | 0.99 ± 0.02 | 1.00 ± 0.00 |
| make_iron_sword | 0.85 ± 0.17 | 0.98 ± 0.02 | 0.99 ± 0.01 | 1.00 ± 0.00 |

### held-out starts: chain

| skill | n=5 | n=20 | n=50 | n=200 |
|---|---|---|---|---|
| get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_sword | 0.80 ± 0.42 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_pickaxe | 0.88 ± 0.19 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_sword | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_iron_pickaxe | 0.97 ± 0.02 | 0.98 ± 0.02 | 0.99 ± 0.01 | 1.00 ± 0.00 |
| make_iron_sword | 0.93 ± 0.16 | 1.00 ± 0.00 | 1.00 ± 0.01 | 1.00 ± 0.00 |

### held-out starts: random

| skill | n=5 | n=20 | n=50 | n=200 |
|---|---|---|---|---|
| get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_workbench | 0.78 ± 0.03 | 0.78 ± 0.03 | 0.78 ± 0.03 | 0.78 ± 0.03 |
| walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_pickaxe | 0.86 ± 0.30 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_sword | 0.96 ± 0.12 | 0.88 ± 0.26 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_coal | 0.75 ± 0.01 | 0.75 ± 0.01 | 0.77 ± 0.04 | 0.77 ± 0.05 |
| mine_stone | 0.62 ± 0.03 | 0.62 ± 0.03 | 0.62 ± 0.03 | 0.62 ± 0.03 |
| place_furnace | 0.43 ± 0.03 | 0.43 ± 0.03 | 0.43 ± 0.03 | 0.43 ± 0.03 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 0.50 ± 0.02 | 0.50 ± 0.02 | 0.50 ± 0.02 | 0.50 ± 0.02 |
| make_stone_pickaxe | 0.73 ± 0.37 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_sword | 0.69 ± 0.41 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron | 0.64 ± 0.02 | 0.64 ± 0.02 | 0.64 ± 0.02 | 0.64 ± 0.02 |
| make_iron_pickaxe | 0.57 ± 0.47 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_iron_sword | 0.76 ± 0.27 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |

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
| mine_stone | 0.99 ± 0.02 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_pickaxe | 0.98 ± 0.04 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_sword | 0.98 ± 0.04 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron | 0.98 ± 0.06 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_iron_pickaxe | 0.99 ± 0.02 | 0.99 ± 0.02 | 0.99 ± 0.02 | 1.00 ± 0.00 |
| make_iron_sword | 0.94 ± 0.11 | 0.99 ± 0.01 | 0.99 ± 0.02 | 1.00 ± 0.00 |

### held-out states: chain

| skill | n=5 | n=20 | n=50 | n=200 |
|---|---|---|---|---|
| get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_sword | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_stone | 1.00 ± 0.01 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_sword | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron | 0.99 ± 0.03 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_iron_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_iron_sword | 0.95 ± 0.16 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |

### held-out states: random

| skill | n=5 | n=20 | n=50 | n=200 |
|---|---|---|---|---|
| get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_workbench | 0.85 ± 0.19 | 0.82 ± 0.19 | 0.89 ± 0.18 | 0.93 ± 0.15 |
| walk_to_base | 0.98 ± 0.06 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_pickaxe | 0.63 ± 0.20 | 0.73 ± 0.23 | 0.73 ± 0.23 | 0.79 ± 0.23 |
| make_wood_sword | 0.95 ± 0.15 | 0.95 ± 0.15 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_stone | 0.95 ± 0.16 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_furnace | 0.79 ± 0.22 | 0.75 ± 0.21 | 0.83 ± 0.21 | 0.96 ± 0.13 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_pickaxe | 0.76 ± 0.26 | 0.77 ± 0.25 | 0.77 ± 0.24 | 0.77 ± 0.24 |
| make_stone_sword | 0.85 ± 0.24 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron | 0.94 ± 0.20 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_iron_pickaxe | 0.76 ± 0.25 | 0.76 ± 0.26 | 0.81 ± 0.25 | 0.95 ± 0.16 |
| make_iron_sword | 0.80 ± 0.25 | 0.90 ± 0.20 | 0.90 ± 0.22 | 1.00 ± 0.00 |

