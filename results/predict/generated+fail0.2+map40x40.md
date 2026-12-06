# Experiment 2, matrix vs full chains: generated+fail0.2+map40x40

10 seeds, 200 runs of every chain per seed and model, 19 chains. real = fraction of runs whose skills up to this one all ended well; chain / full = real success of the first skill times the cells of that matrix version. Cells: mean ± standard deviation over the seeds. Summaries cover the 18 main chains; v1/iron_pickaxe (fails the validation condition) is only in the per-chain tables.

Reading the two versions: the full matrix is the proposal's (A from random states inside its I). The chain version starts A in exactly the states a chain of the same family meets, so where nothing is random it reproduces the real chain almost by construction; it is a control. The gap between the two shows how much of the full matrix's error comes from the start states; what the chain version still misses comes from longer dependencies (or, for learned models, from the true termination used to reach its start states). The full matrix underestimates mostly because of this: a random start inside I_A often lacks what B also needs and a chain would have made or reached earlier (a tool, an item, the workbench nearby), so B cannot start (L4@B in the matrix) although in the chain it would.

## How well does the matrix predict whole chains?

Error = predicted - real success of the whole chain, per chain (mean over the seeds), then summarised over all chains.

| model | version | mean abs. error | mean error | chains within ±0.10 |
|---|---|---|---|---|
| true | chain | 0.002 | -0.002 | 18 / 18 |
| true | full | 0.239 | -0.239 | 10 / 18 |
| n=5 | chain | 0.006 | -0.001 | 18 / 18 |
| n=5 | full | 0.239 | -0.239 | 8 / 18 |
| n=20 | chain | 0.003 | +0.000 | 18 / 18 |
| n=20 | full | 0.240 | -0.240 | 9 / 18 |
| n=200 | chain | 0.003 | -0.001 | 18 / 18 |
| n=200 | full | 0.263 | -0.263 | 10 / 18 |

## Whole chain by goal: real vs predicted (mean over the goal's chains)

| goal (chains) | true real | true chain | true full | n=5 real | n=5 chain | n=5 full | n=20 real | n=20 chain | n=20 full | n=200 real | n=200 chain | n=200 full |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| moves/workbench (1) | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves/wood_pickaxe (1) | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.93 ± 0.11 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves/stone_pickaxe (1) | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.95 ± 0.02 | 0.86 ± 0.30 | 0.86 ± 0.30 | 0.74 ± 0.29 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.95 ± 0.02 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.92 ± 0.09 |
| moves/iron_pickaxe (4) | 0.82 ± 0.02 | 0.82 ± 0.02 | 0.32 ± 0.02 | 0.62 ± 0.29 | 0.62 ± 0.28 | 0.20 ± 0.09 | 0.75 ± 0.07 | 0.75 ± 0.07 | 0.27 ± 0.05 | 0.81 ± 0.02 | 0.81 ± 0.02 | 0.27 ± 0.03 |
| moves/furnace (1) | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.95 ± 0.02 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.90 ± 0.10 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.95 ± 0.02 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.92 ± 0.09 |
| moves/wood_sword (1) | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 | 0.80 ± 0.42 | 0.80 ± 0.42 | 0.78 ± 0.41 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.91 ± 0.16 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves/stone_sword (1) | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.95 ± 0.02 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.69 ± 0.23 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.95 ± 0.02 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.92 ± 0.09 |
| moves/iron_sword (4) | 0.82 ± 0.02 | 0.82 ± 0.02 | 0.32 ± 0.02 | 0.65 ± 0.29 | 0.65 ± 0.29 | 0.20 ± 0.09 | 0.76 ± 0.06 | 0.76 ± 0.07 | 0.27 ± 0.04 | 0.81 ± 0.02 | 0.81 ± 0.02 | 0.27 ± 0.03 |
| v1 (4) | 0.98 ± 0.01 | 0.98 ± 0.01 | 0.93 ± 0.02 | 0.88 ± 0.20 | 0.88 ± 0.20 | 0.81 ± 0.16 | 0.98 ± 0.01 | 0.98 ± 0.01 | 0.91 ± 0.05 | 0.98 ± 0.01 | 0.98 ± 0.01 | 0.91 ± 0.04 |

## Whole chain, every chain: true

| chain | length | real | chain | full |
|---|---|---|---|---|
| v1/wood_pickaxe | 4 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| v1/stone | 6 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.92 ± 0.02 |
| v1/stone_pickaxe | 8 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.92 ± 0.02 |
| v1/furnace | 9 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.90 ± 0.03 |
| v1/iron_pickaxe (apart) | 14 | 0.55 ± 0.03 | 0.55 ± 0.04 | 0.00 ± 0.00 |
| moves/workbench#00 | 2 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves/wood_pickaxe#00 | 3 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves/stone_pickaxe#00 | 6 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.95 ± 0.02 |
| moves/iron_pickaxe#00 | 11 | 0.96 ± 0.01 | 0.95 ± 0.01 | 0.15 ± 0.01 |
| moves/iron_pickaxe#01 | 11 | 0.96 ± 0.01 | 0.95 ± 0.01 | 0.44 ± 0.04 |
| moves/iron_pickaxe#02 | 11 | 0.68 ± 0.03 | 0.68 ± 0.03 | 0.30 ± 0.02 |
| moves/iron_pickaxe#03 | 11 | 0.68 ± 0.03 | 0.68 ± 0.03 | 0.38 ± 0.03 |
| moves/furnace#00 | 5 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.95 ± 0.02 |
| moves/wood_sword#00 | 3 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves/stone_sword#00 | 6 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.95 ± 0.02 |
| moves/iron_sword#00 | 11 | 0.96 ± 0.01 | 0.95 ± 0.01 | 0.15 ± 0.01 |
| moves/iron_sword#01 | 11 | 0.96 ± 0.01 | 0.95 ± 0.01 | 0.44 ± 0.04 |
| moves/iron_sword#02 | 11 | 0.68 ± 0.03 | 0.68 ± 0.03 | 0.30 ± 0.02 |
| moves/iron_sword#03 | 11 | 0.68 ± 0.03 | 0.68 ± 0.03 | 0.38 ± 0.03 |

## Whole chain, every chain: n=5

| chain | length | real | chain | full |
|---|---|---|---|---|
| v1/wood_pickaxe | 4 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.93 ± 0.11 |
| v1/stone | 6 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.88 ± 0.10 |
| v1/stone_pickaxe | 8 | 0.77 ± 0.41 | 0.77 ± 0.41 | 0.72 ± 0.29 |
| v1/furnace | 9 | 0.77 ± 0.41 | 0.77 ± 0.41 | 0.70 ± 0.28 |
| v1/iron_pickaxe (apart) | 14 | 0.30 ± 0.22 | 0.30 ± 0.23 | 0.00 ± 0.00 |
| moves/workbench#00 | 2 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves/wood_pickaxe#00 | 3 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.93 ± 0.11 |
| moves/stone_pickaxe#00 | 6 | 0.86 ± 0.30 | 0.86 ± 0.30 | 0.74 ± 0.29 |
| moves/iron_pickaxe#00 | 11 | 0.74 ± 0.40 | 0.74 ± 0.34 | 0.10 ± 0.04 |
| moves/iron_pickaxe#01 | 11 | 0.74 ± 0.40 | 0.74 ± 0.34 | 0.30 ± 0.13 |
| moves/iron_pickaxe#02 | 11 | 0.49 ± 0.21 | 0.48 ± 0.22 | 0.19 ± 0.07 |
| moves/iron_pickaxe#03 | 11 | 0.51 ± 0.23 | 0.50 ± 0.24 | 0.22 ± 0.12 |
| moves/furnace#00 | 5 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.90 ± 0.10 |
| moves/wood_sword#00 | 3 | 0.80 ± 0.42 | 0.80 ± 0.42 | 0.78 ± 0.41 |
| moves/stone_sword#00 | 6 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.69 ± 0.23 |
| moves/iron_sword#00 | 11 | 0.75 ± 0.40 | 0.77 ± 0.34 | 0.10 ± 0.05 |
| moves/iron_sword#01 | 11 | 0.75 ± 0.40 | 0.77 ± 0.34 | 0.29 ± 0.13 |
| moves/iron_sword#02 | 11 | 0.55 ± 0.22 | 0.52 ± 0.24 | 0.19 ± 0.09 |
| moves/iron_sword#03 | 11 | 0.54 ± 0.21 | 0.52 ± 0.23 | 0.21 ± 0.10 |

## Whole chain, every chain: n=20

| chain | length | real | chain | full |
|---|---|---|---|---|
| v1/wood_pickaxe | 4 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 |
| v1/stone | 6 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.90 ± 0.06 |
| v1/stone_pickaxe | 8 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.90 ± 0.06 |
| v1/furnace | 9 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.86 ± 0.08 |
| v1/iron_pickaxe (apart) | 14 | 0.45 ± 0.19 | 0.44 ± 0.19 | 0.00 ± 0.00 |
| moves/workbench#00 | 2 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves/wood_pickaxe#00 | 3 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 |
| moves/stone_pickaxe#00 | 6 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.95 ± 0.02 |
| moves/iron_pickaxe#00 | 11 | 0.95 ± 0.05 | 0.94 ± 0.03 | 0.14 ± 0.01 |
| moves/iron_pickaxe#01 | 11 | 0.95 ± 0.05 | 0.94 ± 0.03 | 0.42 ± 0.04 |
| moves/iron_pickaxe#02 | 11 | 0.61 ± 0.13 | 0.61 ± 0.13 | 0.27 ± 0.07 |
| moves/iron_pickaxe#03 | 11 | 0.51 ± 0.24 | 0.52 ± 0.25 | 0.24 ± 0.14 |
| moves/furnace#00 | 5 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.95 ± 0.02 |
| moves/wood_sword#00 | 3 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.91 ± 0.16 |
| moves/stone_sword#00 | 6 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.95 ± 0.02 |
| moves/iron_sword#00 | 11 | 0.96 ± 0.01 | 0.95 ± 0.01 | 0.14 ± 0.01 |
| moves/iron_sword#01 | 11 | 0.96 ± 0.01 | 0.95 ± 0.01 | 0.43 ± 0.04 |
| moves/iron_sword#02 | 11 | 0.62 ± 0.14 | 0.62 ± 0.14 | 0.27 ± 0.06 |
| moves/iron_sword#03 | 11 | 0.51 ± 0.24 | 0.52 ± 0.25 | 0.24 ± 0.14 |

## Whole chain, every chain: n=200

| chain | length | real | chain | full |
|---|---|---|---|---|
| v1/wood_pickaxe | 4 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| v1/stone | 6 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.90 ± 0.05 |
| v1/stone_pickaxe | 8 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.90 ± 0.05 |
| v1/furnace | 9 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.87 ± 0.05 |
| v1/iron_pickaxe (apart) | 14 | 0.55 ± 0.03 | 0.55 ± 0.04 | 0.00 ± 0.00 |
| moves/workbench#00 | 2 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves/wood_pickaxe#00 | 3 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves/stone_pickaxe#00 | 6 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.92 ± 0.09 |
| moves/iron_pickaxe#00 | 11 | 0.96 ± 0.01 | 0.95 ± 0.01 | 0.14 ± 0.02 |
| moves/iron_pickaxe#01 | 11 | 0.96 ± 0.01 | 0.95 ± 0.01 | 0.42 ± 0.05 |
| moves/iron_pickaxe#02 | 11 | 0.68 ± 0.03 | 0.68 ± 0.03 | 0.29 ± 0.03 |
| moves/iron_pickaxe#03 | 11 | 0.64 ± 0.06 | 0.65 ± 0.06 | 0.24 ± 0.04 |
| moves/furnace#00 | 5 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.92 ± 0.09 |
| moves/wood_sword#00 | 3 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves/stone_sword#00 | 6 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.92 ± 0.09 |
| moves/iron_sword#00 | 11 | 0.96 ± 0.01 | 0.95 ± 0.01 | 0.14 ± 0.02 |
| moves/iron_sword#01 | 11 | 0.96 ± 0.01 | 0.95 ± 0.01 | 0.43 ± 0.05 |
| moves/iron_sword#02 | 11 | 0.68 ± 0.03 | 0.68 ± 0.03 | 0.29 ± 0.04 |
| moves/iron_sword#03 | 11 | 0.64 ± 0.06 | 0.65 ± 0.06 | 0.24 ± 0.04 |

## Step by step, the v1 chains: true

### v1/wood_pickaxe

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |

### v1/stone

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 6 | mine_stone | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.92 ± 0.02 |

### v1/stone_pickaxe

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 6 | mine_stone | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.92 ± 0.02 |
| 7 | walk_to_workbench | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.92 ± 0.02 |
| 8 | make_stone_pickaxe | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.92 ± 0.02 |

### v1/furnace

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 6 | mine_stone | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.92 ± 0.02 |
| 7 | walk_to_workbench | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.92 ± 0.02 |
| 8 | make_stone_pickaxe | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.92 ± 0.02 |
| 9 | place_furnace | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.90 ± 0.03 |

### v1/iron_pickaxe

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 6 | mine_stone | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.92 ± 0.02 |
| 7 | mine_coal | 0.68 ± 0.03 | 0.68 ± 0.03 | 0.63 ± 0.04 |
| 8 | walk_to_workbench | 0.68 ± 0.03 | 0.68 ± 0.03 | 0.63 ± 0.04 |
| 9 | make_stone_pickaxe | 0.68 ± 0.03 | 0.68 ± 0.03 | 0.63 ± 0.04 |
| 10 | place_furnace | 0.68 ± 0.03 | 0.68 ± 0.03 | 0.61 ± 0.03 |
| 11 | walk_to_mine | 0.68 ± 0.03 | 0.68 ± 0.03 | 0.61 ± 0.03 |
| 12 | mine_iron | 0.68 ± 0.03 | 0.68 ± 0.03 | 0.11 ± 0.01 |
| 13 | walk_to_workbench | 0.68 ± 0.03 | 0.68 ± 0.03 | 0.11 ± 0.01 |
| 14 | make_iron_pickaxe | 0.55 ± 0.03 | 0.55 ± 0.04 | 0.00 ± 0.00 |


## Step by step, the v1 chains: n=5

### v1/wood_pickaxe

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.93 ± 0.11 |

### v1/stone

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.93 ± 0.11 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.93 ± 0.11 |
| 6 | mine_stone | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.88 ± 0.10 |

### v1/stone_pickaxe

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.93 ± 0.11 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.93 ± 0.11 |
| 6 | mine_stone | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.88 ± 0.10 |
| 7 | walk_to_workbench | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.88 ± 0.10 |
| 8 | make_stone_pickaxe | 0.77 ± 0.41 | 0.77 ± 0.41 | 0.72 ± 0.29 |

### v1/furnace

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.93 ± 0.11 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.93 ± 0.11 |
| 6 | mine_stone | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.88 ± 0.10 |
| 7 | walk_to_workbench | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.88 ± 0.10 |
| 8 | make_stone_pickaxe | 0.77 ± 0.41 | 0.77 ± 0.41 | 0.72 ± 0.29 |
| 9 | place_furnace | 0.77 ± 0.41 | 0.77 ± 0.41 | 0.70 ± 0.28 |

### v1/iron_pickaxe

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.93 ± 0.11 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.93 ± 0.11 |
| 6 | mine_stone | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.88 ± 0.10 |
| 7 | mine_coal | 0.64 ± 0.07 | 0.64 ± 0.07 | 0.56 ± 0.09 |
| 8 | walk_to_workbench | 0.64 ± 0.07 | 0.64 ± 0.07 | 0.56 ± 0.09 |
| 9 | make_stone_pickaxe | 0.51 ± 0.28 | 0.50 ± 0.27 | 0.46 ± 0.19 |
| 10 | place_furnace | 0.51 ± 0.28 | 0.50 ± 0.27 | 0.45 ± 0.18 |
| 11 | walk_to_mine | 0.51 ± 0.28 | 0.50 ± 0.27 | 0.45 ± 0.18 |
| 12 | mine_iron | 0.51 ± 0.28 | 0.50 ± 0.27 | 0.08 ± 0.03 |
| 13 | walk_to_workbench | 0.51 ± 0.28 | 0.50 ± 0.27 | 0.08 ± 0.03 |
| 14 | make_iron_pickaxe | 0.30 ± 0.22 | 0.30 ± 0.23 | 0.00 ± 0.00 |


## Step by step, the v1 chains: n=20

### v1/wood_pickaxe

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 |

### v1/stone

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 |
| 6 | mine_stone | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.90 ± 0.06 |

### v1/stone_pickaxe

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 |
| 6 | mine_stone | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.90 ± 0.06 |
| 7 | walk_to_workbench | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.90 ± 0.06 |
| 8 | make_stone_pickaxe | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.90 ± 0.06 |

### v1/furnace

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 |
| 6 | mine_stone | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.90 ± 0.06 |
| 7 | walk_to_workbench | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.90 ± 0.06 |
| 8 | make_stone_pickaxe | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.90 ± 0.06 |
| 9 | place_furnace | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.86 ± 0.08 |

### v1/iron_pickaxe

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 |
| 6 | mine_stone | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.90 ± 0.06 |
| 7 | mine_coal | 0.62 ± 0.14 | 0.62 ± 0.14 | 0.56 ± 0.13 |
| 8 | walk_to_workbench | 0.62 ± 0.14 | 0.62 ± 0.14 | 0.56 ± 0.13 |
| 9 | make_stone_pickaxe | 0.62 ± 0.14 | 0.62 ± 0.14 | 0.56 ± 0.13 |
| 10 | place_furnace | 0.62 ± 0.14 | 0.62 ± 0.14 | 0.54 ± 0.12 |
| 11 | walk_to_mine | 0.62 ± 0.14 | 0.62 ± 0.14 | 0.54 ± 0.12 |
| 12 | mine_iron | 0.62 ± 0.14 | 0.62 ± 0.14 | 0.10 ± 0.02 |
| 13 | walk_to_workbench | 0.62 ± 0.14 | 0.62 ± 0.14 | 0.10 ± 0.02 |
| 14 | make_iron_pickaxe | 0.45 ± 0.19 | 0.44 ± 0.19 | 0.00 ± 0.00 |


## Step by step, the v1 chains: n=200

### v1/wood_pickaxe

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |

### v1/stone

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 6 | mine_stone | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.90 ± 0.05 |

### v1/stone_pickaxe

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 6 | mine_stone | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.90 ± 0.05 |
| 7 | walk_to_workbench | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.90 ± 0.05 |
| 8 | make_stone_pickaxe | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.90 ± 0.05 |

### v1/furnace

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 6 | mine_stone | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.90 ± 0.05 |
| 7 | walk_to_workbench | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.90 ± 0.05 |
| 8 | make_stone_pickaxe | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.90 ± 0.05 |
| 9 | place_furnace | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.87 ± 0.05 |

### v1/iron_pickaxe

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 6 | mine_stone | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.90 ± 0.05 |
| 7 | mine_coal | 0.68 ± 0.03 | 0.68 ± 0.03 | 0.60 ± 0.04 |
| 8 | walk_to_workbench | 0.68 ± 0.03 | 0.68 ± 0.03 | 0.60 ± 0.04 |
| 9 | make_stone_pickaxe | 0.68 ± 0.03 | 0.68 ± 0.03 | 0.60 ± 0.04 |
| 10 | place_furnace | 0.68 ± 0.03 | 0.68 ± 0.03 | 0.59 ± 0.03 |
| 11 | walk_to_mine | 0.68 ± 0.03 | 0.68 ± 0.03 | 0.59 ± 0.03 |
| 12 | mine_iron | 0.68 ± 0.03 | 0.68 ± 0.03 | 0.10 ± 0.01 |
| 13 | walk_to_workbench | 0.68 ± 0.03 | 0.68 ± 0.03 | 0.10 ± 0.01 |
| 14 | make_iron_pickaxe | 0.55 ± 0.03 | 0.55 ± 0.04 | 0.00 ± 0.00 |

