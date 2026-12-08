# Experiment 2, matrix vs full chains: generated

Here we run whole chains and compare their real success with what the matrix of Experiment 1 predicts. We used 30 seeds and 200 runs of every chain per seed and model, 19 chains in all. Cells are the mean ± standard deviation over the seeds.

In the step tables, real is the share of runs in which every skill up to this one ended well. chain and full are predictions: the real success of the first skill multiplied by the matrix cells of that version.

The summaries cover the 18 main chains. v1/iron_pickaxe fails the validation condition, so it appears only in the per-chain tables.

The full matrix is the one from the proposal: A starts from random states inside its I. The chain version starts A in states close to those a chain of the same family reaches: pooled over the family's chains, the earlier part run with the true termination, only starts inside A's true I, in a different set of worlds. It is designed to come close to the real chain, so we use it as a control, but how close it comes is measured. The gap between the two versions shows how much of the full matrix's error comes from the start states. What the chain version still misses comes from dependencies longer than one handoff, or, for learned models, from using the true termination to reach the start states.

The full matrix mostly predicts too low. A random start inside I_A often lacks something B also needs, such as a tool, an item or a nearby workbench, which a chain would have made or reached earlier. In the matrix B then cannot start (L4@B), while in the chain it would.

## How well does the matrix predict whole chains?

Error is predicted minus real success of the whole chain. It is computed per chain as a mean over the seeds, then summarised over all chains.

| model | version | mean abs. error | mean error | chains within ±0.10 |
|---|---|---|---|---|
| true | chain | 0.000 | -0.000 | 18 / 18 |
| true | full | 0.265 | -0.265 | 10 / 18 |
| n=5 | chain | 0.029 | -0.005 | 18 / 18 |
| n=5 | full | 0.241 | -0.241 | 8 / 18 |
| n=20 | chain | 0.000 | -0.000 | 18 / 18 |
| n=20 | full | 0.276 | -0.276 | 10 / 18 |
| n=200 | chain | 0.000 | -0.000 | 18 / 18 |
| n=200 | full | 0.265 | -0.265 | 10 / 18 |

## Whole chain by goal: real vs predicted (mean over the goal's chains)

| goal (chains) | true real | true chain | true full | n=5 real | n=5 chain | n=5 full | n=20 real | n=20 chain | n=20 full | n=200 real | n=200 chain | n=200 full |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| moves/workbench (1) | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves/wood_pickaxe (1) | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 | 0.90 ± 0.31 | 0.90 ± 0.31 | 0.82 ± 0.31 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.05 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.99 ± 0.01 |
| moves/stone_pickaxe (1) | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 | 0.87 ± 0.35 | 0.82 ± 0.35 | 0.73 ± 0.34 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.06 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.99 ± 0.01 |
| moves/iron_pickaxe (4) | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.42 ± 0.03 | 0.74 ± 0.36 | 0.75 ± 0.35 | 0.29 ± 0.13 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.41 ± 0.04 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.42 ± 0.03 |
| moves/furnace (1) | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 | 0.90 ± 0.31 | 0.90 ± 0.31 | 0.82 ± 0.31 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.05 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.99 ± 0.01 |
| moves/wood_sword (1) | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 | 0.87 ± 0.35 | 0.87 ± 0.35 | 0.78 ± 0.35 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.96 ± 0.10 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves/stone_sword (1) | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 | 0.90 ± 0.31 | 0.90 ± 0.31 | 0.66 ± 0.34 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.93 ± 0.13 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.99 ± 0.01 |
| moves/iron_sword (4) | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.42 ± 0.03 | 0.73 ± 0.36 | 0.73 ± 0.36 | 0.29 ± 0.14 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.41 ± 0.04 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.42 ± 0.03 |
| v1 (4) | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 | 0.80 ± 0.38 | 0.78 ± 0.37 | 0.77 ± 0.31 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.06 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |

## Whole chain, every chain: true

| chain | length | real | chain | full |
|---|---|---|---|---|
| v1/wood_pickaxe | 4 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| v1/stone | 6 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| v1/stone_pickaxe | 8 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| v1/furnace | 9 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| v1/iron_pickaxe (apart) | 14 | 0.76 ± 0.03 | 0.75 ± 0.02 | 0.01 ± 0.00 |
| moves/workbench#00 | 2 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves/wood_pickaxe#00 | 3 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves/stone_pickaxe#00 | 6 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves/iron_pickaxe#00 | 11 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.14 ± 0.02 |
| moves/iron_pickaxe#01 | 11 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.52 ± 0.04 |
| moves/iron_pickaxe#02 | 11 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.52 ± 0.04 |
| moves/iron_pickaxe#03 | 11 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.49 ± 0.04 |
| moves/furnace#00 | 5 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves/wood_sword#00 | 3 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves/stone_sword#00 | 6 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves/iron_sword#00 | 11 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.14 ± 0.02 |
| moves/iron_sword#01 | 11 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.52 ± 0.04 |
| moves/iron_sword#02 | 11 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.52 ± 0.04 |
| moves/iron_sword#03 | 11 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.49 ± 0.04 |

## Whole chain, every chain: n=5

| chain | length | real | chain | full |
|---|---|---|---|---|
| v1/wood_pickaxe | 4 | 0.83 ± 0.38 | 0.83 ± 0.38 | 0.82 ± 0.31 |
| v1/stone | 6 | 0.83 ± 0.38 | 0.83 ± 0.38 | 0.81 ± 0.31 |
| v1/stone_pickaxe | 8 | 0.76 ± 0.40 | 0.73 ± 0.40 | 0.72 ± 0.33 |
| v1/furnace | 9 | 0.76 ± 0.40 | 0.73 ± 0.40 | 0.72 ± 0.33 |
| v1/iron_pickaxe (apart) | 14 | 0.48 ± 0.35 | 0.52 ± 0.31 | 0.00 ± 0.00 |
| moves/workbench#00 | 2 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves/wood_pickaxe#00 | 3 | 0.90 ± 0.31 | 0.90 ± 0.31 | 0.82 ± 0.31 |
| moves/stone_pickaxe#00 | 6 | 0.87 ± 0.35 | 0.82 ± 0.35 | 0.73 ± 0.34 |
| moves/iron_pickaxe#00 | 11 | 0.73 ± 0.45 | 0.67 ± 0.44 | 0.08 ± 0.06 |
| moves/iron_pickaxe#01 | 11 | 0.86 ± 0.34 | 0.80 ± 0.36 | 0.37 ± 0.17 |
| moves/iron_pickaxe#02 | 11 | 0.73 ± 0.45 | 0.80 ± 0.36 | 0.37 ± 0.17 |
| moves/iron_pickaxe#03 | 11 | 0.63 ± 0.49 | 0.70 ± 0.42 | 0.34 ± 0.16 |
| moves/furnace#00 | 5 | 0.90 ± 0.31 | 0.90 ± 0.31 | 0.82 ± 0.31 |
| moves/wood_sword#00 | 3 | 0.87 ± 0.35 | 0.87 ± 0.35 | 0.78 ± 0.35 |
| moves/stone_sword#00 | 6 | 0.90 ± 0.31 | 0.90 ± 0.31 | 0.66 ± 0.34 |
| moves/iron_sword#00 | 11 | 0.71 ± 0.44 | 0.67 ± 0.43 | 0.08 ± 0.06 |
| moves/iron_sword#01 | 11 | 0.82 ± 0.38 | 0.79 ± 0.35 | 0.36 ± 0.18 |
| moves/iron_sword#02 | 11 | 0.75 ± 0.42 | 0.79 ± 0.35 | 0.36 ± 0.18 |
| moves/iron_sword#03 | 11 | 0.66 ± 0.47 | 0.69 ± 0.42 | 0.33 ± 0.17 |

## Whole chain, every chain: n=20

| chain | length | real | chain | full |
|---|---|---|---|---|
| v1/wood_pickaxe | 4 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.05 |
| v1/stone | 6 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.06 |
| v1/stone_pickaxe | 8 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.06 |
| v1/furnace | 9 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.06 |
| v1/iron_pickaxe (apart) | 14 | 0.76 ± 0.03 | 0.75 ± 0.02 | 0.01 ± 0.00 |
| moves/workbench#00 | 2 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves/wood_pickaxe#00 | 3 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.05 |
| moves/stone_pickaxe#00 | 6 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.06 |
| moves/iron_pickaxe#00 | 11 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.14 ± 0.02 |
| moves/iron_pickaxe#01 | 11 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.51 ± 0.05 |
| moves/iron_pickaxe#02 | 11 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.51 ± 0.05 |
| moves/iron_pickaxe#03 | 11 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.49 ± 0.05 |
| moves/furnace#00 | 5 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.05 |
| moves/wood_sword#00 | 3 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.96 ± 0.10 |
| moves/stone_sword#00 | 6 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.93 ± 0.13 |
| moves/iron_sword#00 | 11 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.14 ± 0.02 |
| moves/iron_sword#01 | 11 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.51 ± 0.05 |
| moves/iron_sword#02 | 11 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.51 ± 0.05 |
| moves/iron_sword#03 | 11 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.49 ± 0.05 |

## Whole chain, every chain: n=200

| chain | length | real | chain | full |
|---|---|---|---|---|
| v1/wood_pickaxe | 4 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.99 ± 0.01 |
| v1/stone | 6 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| v1/stone_pickaxe | 8 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| v1/furnace | 9 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| v1/iron_pickaxe (apart) | 14 | 0.76 ± 0.03 | 0.75 ± 0.02 | 0.01 ± 0.00 |
| moves/workbench#00 | 2 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves/wood_pickaxe#00 | 3 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.99 ± 0.01 |
| moves/stone_pickaxe#00 | 6 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.99 ± 0.01 |
| moves/iron_pickaxe#00 | 11 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.14 ± 0.02 |
| moves/iron_pickaxe#01 | 11 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.52 ± 0.04 |
| moves/iron_pickaxe#02 | 11 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.52 ± 0.04 |
| moves/iron_pickaxe#03 | 11 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.49 ± 0.04 |
| moves/furnace#00 | 5 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.99 ± 0.01 |
| moves/wood_sword#00 | 3 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves/stone_sword#00 | 6 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.99 ± 0.01 |
| moves/iron_sword#00 | 11 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.14 ± 0.02 |
| moves/iron_sword#01 | 11 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.52 ± 0.04 |
| moves/iron_sword#02 | 11 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.52 ± 0.04 |
| moves/iron_sword#03 | 11 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.49 ± 0.04 |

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
| 6 | mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |

### v1/stone_pickaxe

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 6 | mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 7 | walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 8 | make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |

### v1/furnace

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 6 | mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 7 | walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 8 | make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 9 | place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |

### v1/iron_pickaxe

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 6 | mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 7 | mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 8 | walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 9 | make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 10 | place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 11 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 12 | mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.18 ± 0.02 |
| 13 | walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.18 ± 0.02 |
| 14 | make_iron_pickaxe | 0.76 ± 0.03 | 0.75 ± 0.02 | 0.01 ± 0.00 |


## Step by step, the v1 chains: n=5

### v1/wood_pickaxe

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 0.83 ± 0.38 | 0.83 ± 0.38 | 0.82 ± 0.31 |

### v1/stone

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 0.83 ± 0.38 | 0.83 ± 0.38 | 0.82 ± 0.31 |
| 5 | walk_to_mine | 0.83 ± 0.38 | 0.83 ± 0.38 | 0.82 ± 0.31 |
| 6 | mine_stone | 0.83 ± 0.38 | 0.83 ± 0.38 | 0.81 ± 0.31 |

### v1/stone_pickaxe

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 0.83 ± 0.38 | 0.83 ± 0.38 | 0.82 ± 0.31 |
| 5 | walk_to_mine | 0.83 ± 0.38 | 0.83 ± 0.38 | 0.82 ± 0.31 |
| 6 | mine_stone | 0.83 ± 0.38 | 0.83 ± 0.38 | 0.81 ± 0.31 |
| 7 | walk_to_workbench | 0.83 ± 0.38 | 0.83 ± 0.38 | 0.81 ± 0.31 |
| 8 | make_stone_pickaxe | 0.76 ± 0.40 | 0.73 ± 0.40 | 0.72 ± 0.33 |

### v1/furnace

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 0.83 ± 0.38 | 0.83 ± 0.38 | 0.82 ± 0.31 |
| 5 | walk_to_mine | 0.83 ± 0.38 | 0.83 ± 0.38 | 0.82 ± 0.31 |
| 6 | mine_stone | 0.83 ± 0.38 | 0.83 ± 0.38 | 0.81 ± 0.31 |
| 7 | walk_to_workbench | 0.83 ± 0.38 | 0.83 ± 0.38 | 0.81 ± 0.31 |
| 8 | make_stone_pickaxe | 0.76 ± 0.40 | 0.73 ± 0.40 | 0.72 ± 0.33 |
| 9 | place_furnace | 0.76 ± 0.40 | 0.73 ± 0.40 | 0.72 ± 0.33 |

### v1/iron_pickaxe

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 0.83 ± 0.38 | 0.83 ± 0.38 | 0.82 ± 0.31 |
| 5 | walk_to_mine | 0.83 ± 0.38 | 0.83 ± 0.38 | 0.82 ± 0.31 |
| 6 | mine_stone | 0.83 ± 0.38 | 0.83 ± 0.38 | 0.81 ± 0.31 |
| 7 | mine_coal | 0.83 ± 0.38 | 0.83 ± 0.38 | 0.80 ± 0.31 |
| 8 | walk_to_workbench | 0.83 ± 0.38 | 0.83 ± 0.38 | 0.80 ± 0.31 |
| 9 | make_stone_pickaxe | 0.67 ± 0.45 | 0.73 ± 0.40 | 0.72 ± 0.33 |
| 10 | place_furnace | 0.67 ± 0.45 | 0.73 ± 0.40 | 0.72 ± 0.33 |
| 11 | walk_to_mine | 0.67 ± 0.45 | 0.73 ± 0.40 | 0.72 ± 0.33 |
| 12 | mine_iron | 0.67 ± 0.45 | 0.73 ± 0.40 | 0.13 ± 0.07 |
| 13 | walk_to_workbench | 0.67 ± 0.45 | 0.73 ± 0.40 | 0.13 ± 0.07 |
| 14 | make_iron_pickaxe | 0.48 ± 0.35 | 0.52 ± 0.31 | 0.00 ± 0.00 |


## Step by step, the v1 chains: n=20

### v1/wood_pickaxe

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.05 |

### v1/stone

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.05 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.05 |
| 6 | mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.06 |

### v1/stone_pickaxe

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.05 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.05 |
| 6 | mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.06 |
| 7 | walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.06 |
| 8 | make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.06 |

### v1/furnace

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.05 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.05 |
| 6 | mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.06 |
| 7 | walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.06 |
| 8 | make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.06 |
| 9 | place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.06 |

### v1/iron_pickaxe

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.05 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.05 |
| 6 | mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.06 |
| 7 | mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.06 |
| 8 | walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.06 |
| 9 | make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.06 |
| 10 | place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.06 |
| 11 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.06 |
| 12 | mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.18 ± 0.03 |
| 13 | walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.18 ± 0.03 |
| 14 | make_iron_pickaxe | 0.76 ± 0.03 | 0.75 ± 0.02 | 0.01 ± 0.00 |


## Step by step, the v1 chains: n=200

### v1/wood_pickaxe

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.99 ± 0.01 |

### v1/stone

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.99 ± 0.01 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.99 ± 0.01 |
| 6 | mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |

### v1/stone_pickaxe

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.99 ± 0.01 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.99 ± 0.01 |
| 6 | mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 7 | walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 8 | make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |

### v1/furnace

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.99 ± 0.01 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.99 ± 0.01 |
| 6 | mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 7 | walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 8 | make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 9 | place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |

### v1/iron_pickaxe

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.99 ± 0.01 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.99 ± 0.01 |
| 6 | mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 7 | mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 8 | walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 9 | make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 10 | place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 11 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 12 | mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.18 ± 0.03 |
| 13 | walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.18 ± 0.03 |
| 14 | make_iron_pickaxe | 0.76 ± 0.03 | 0.75 ± 0.02 | 0.01 ± 0.00 |

