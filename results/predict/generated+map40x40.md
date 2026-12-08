# Experiment 2, matrix vs full chains: generated+map40x40

Here we run whole chains and compare their real success with what the matrix of Experiment 1 predicts. We used 10 seeds and 200 runs of every chain per seed and model, 19 chains in all. Cells are the mean ± standard deviation over the seeds.

In the step tables, real is the share of runs in which every skill up to this one ended well. chain and full are predictions: the real success of the first skill multiplied by the matrix cells of that version.

The summaries cover the 18 main chains. v1/iron_pickaxe fails the validation condition, so it appears only in the per-chain tables.

The full matrix is the one from the proposal: A starts from random states inside its I. The chain version starts A in states close to those a chain of the same family reaches: pooled over the family's chains, the earlier part run with the true termination, only starts inside A's true I, in a different set of worlds. It is designed to come close to the real chain, so we use it as a control, but how close it comes is measured. The gap between the two versions shows how much of the full matrix's error comes from the start states. What the chain version still misses comes from dependencies longer than one handoff, or, for learned models, from using the true termination to reach the start states.

The full matrix mostly predicts too low. A random start inside I_A often lacks something B also needs, such as a tool, an item or a nearby workbench, which a chain would have made or reached earlier. In the matrix B then cannot start (L4@B), while in the chain it would.

## How well does the matrix predict whole chains?

Error is predicted minus real success of the whole chain. It is computed per chain as a mean over the seeds, then summarised over all chains.

| model | version | mean abs. error | mean error | chains within ±0.10 |
|---|---|---|---|---|
| true | chain | 0.002 | -0.002 | 18 / 18 |
| true | full | 0.279 | -0.279 | 10 / 18 |
| n=5 | chain | 0.050 | -0.015 | 15 / 18 |
| n=5 | full | 0.283 | -0.283 | 6 / 18 |
| n=20 | chain | 0.002 | -0.002 | 18 / 18 |
| n=20 | full | 0.280 | -0.280 | 10 / 18 |
| n=200 | chain | 0.002 | -0.002 | 18 / 18 |
| n=200 | full | 0.278 | -0.278 | 10 / 18 |

## Whole chain by goal: real vs predicted (mean over the goal's chains)

| goal (chains) | true real | true chain | true full | n=5 real | n=5 chain | n=5 full | n=20 real | n=20 chain | n=20 full | n=200 real | n=200 chain | n=200 full |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| moves/workbench (1) | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves/wood_pickaxe (1) | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.93 ± 0.11 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves/stone_pickaxe (1) | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 | 0.99 ± 0.03 | 0.90 ± 0.19 | 0.80 ± 0.19 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves/iron_pickaxe (4) | 0.99 ± 0.01 | 0.99 ± 0.01 | 0.39 ± 0.02 | 0.84 ± 0.22 | 0.84 ± 0.20 | 0.31 ± 0.07 | 0.99 ± 0.01 | 0.99 ± 0.01 | 0.39 ± 0.02 | 0.99 ± 0.01 | 0.99 ± 0.01 | 0.39 ± 0.02 |
| moves/furnace (1) | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.93 ± 0.11 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves/wood_sword (1) | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 | 0.80 ± 0.42 | 0.80 ± 0.42 | 0.78 ± 0.41 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.91 ± 0.16 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves/stone_sword (1) | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.81 ± 0.23 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves/iron_sword (4) | 0.99 ± 0.01 | 0.99 ± 0.00 | 0.39 ± 0.02 | 0.80 ± 0.23 | 0.79 ± 0.24 | 0.28 ± 0.07 | 0.99 ± 0.01 | 0.99 ± 0.00 | 0.39 ± 0.02 | 0.99 ± 0.01 | 0.99 ± 0.00 | 0.39 ± 0.02 |
| v1 (4) | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 | 0.95 ± 0.16 | 0.91 ± 0.16 | 0.86 ± 0.13 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |

## Whole chain, every chain: true

| chain | length | real | chain | full |
|---|---|---|---|---|
| v1/wood_pickaxe | 4 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| v1/stone | 6 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| v1/stone_pickaxe | 8 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| v1/furnace | 9 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| v1/iron_pickaxe (apart) | 14 | 0.82 ± 0.02 | 0.80 ± 0.03 | 0.01 ± 0.00 |
| moves/workbench#00 | 2 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves/wood_pickaxe#00 | 3 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves/stone_pickaxe#00 | 6 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves/iron_pickaxe#00 | 11 | 0.99 ± 0.01 | 0.99 ± 0.01 | 0.13 ± 0.01 |
| moves/iron_pickaxe#01 | 11 | 0.99 ± 0.01 | 0.99 ± 0.01 | 0.49 ± 0.03 |
| moves/iron_pickaxe#02 | 11 | 0.99 ± 0.01 | 0.99 ± 0.01 | 0.48 ± 0.03 |
| moves/iron_pickaxe#03 | 11 | 0.99 ± 0.01 | 0.99 ± 0.01 | 0.46 ± 0.02 |
| moves/furnace#00 | 5 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves/wood_sword#00 | 3 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves/stone_sword#00 | 6 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves/iron_sword#00 | 11 | 0.99 ± 0.01 | 0.99 ± 0.00 | 0.13 ± 0.01 |
| moves/iron_sword#01 | 11 | 0.99 ± 0.01 | 0.99 ± 0.00 | 0.49 ± 0.03 |
| moves/iron_sword#02 | 11 | 0.99 ± 0.01 | 0.99 ± 0.00 | 0.49 ± 0.03 |
| moves/iron_sword#03 | 11 | 0.99 ± 0.01 | 0.99 ± 0.00 | 0.46 ± 0.02 |

## Whole chain, every chain: n=5

| chain | length | real | chain | full |
|---|---|---|---|---|
| v1/wood_pickaxe | 4 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.93 ± 0.11 |
| v1/stone | 6 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.92 ± 0.11 |
| v1/stone_pickaxe | 8 | 0.90 ± 0.32 | 0.82 ± 0.33 | 0.79 ± 0.20 |
| v1/furnace | 9 | 0.90 ± 0.32 | 0.82 ± 0.33 | 0.79 ± 0.20 |
| v1/iron_pickaxe (apart) | 14 | 0.56 ± 0.39 | 0.67 ± 0.27 | 0.00 ± 0.00 |
| moves/workbench#00 | 2 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves/wood_pickaxe#00 | 3 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.93 ± 0.11 |
| moves/stone_pickaxe#00 | 6 | 0.99 ± 0.03 | 0.90 ± 0.19 | 0.80 ± 0.19 |
| moves/iron_pickaxe#00 | 11 | 0.88 ± 0.31 | 0.79 ± 0.33 | 0.10 ± 0.04 |
| moves/iron_pickaxe#01 | 11 | 0.98 ± 0.04 | 0.89 ± 0.19 | 0.39 ± 0.08 |
| moves/iron_pickaxe#02 | 11 | 0.78 ± 0.42 | 0.89 ± 0.19 | 0.39 ± 0.08 |
| moves/iron_pickaxe#03 | 11 | 0.70 ± 0.48 | 0.80 ± 0.34 | 0.36 ± 0.10 |
| moves/furnace#00 | 5 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.93 ± 0.11 |
| moves/wood_sword#00 | 3 | 0.80 ± 0.42 | 0.80 ± 0.42 | 0.78 ± 0.41 |
| moves/stone_sword#00 | 6 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.81 ± 0.23 |
| moves/iron_sword#00 | 11 | 0.87 ± 0.31 | 0.77 ± 0.33 | 0.09 ± 0.04 |
| moves/iron_sword#01 | 11 | 0.88 ± 0.31 | 0.83 ± 0.21 | 0.36 ± 0.08 |
| moves/iron_sword#02 | 11 | 0.78 ± 0.41 | 0.83 ± 0.21 | 0.35 ± 0.08 |
| moves/iron_sword#03 | 11 | 0.69 ± 0.47 | 0.74 ± 0.33 | 0.33 ± 0.09 |

## Whole chain, every chain: n=20

| chain | length | real | chain | full |
|---|---|---|---|---|
| v1/wood_pickaxe | 4 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 |
| v1/stone | 6 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| v1/stone_pickaxe | 8 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| v1/furnace | 9 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| v1/iron_pickaxe (apart) | 14 | 0.82 ± 0.02 | 0.80 ± 0.03 | 0.01 ± 0.00 |
| moves/workbench#00 | 2 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves/wood_pickaxe#00 | 3 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 |
| moves/stone_pickaxe#00 | 6 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 |
| moves/iron_pickaxe#00 | 11 | 0.99 ± 0.01 | 0.99 ± 0.01 | 0.13 ± 0.01 |
| moves/iron_pickaxe#01 | 11 | 0.99 ± 0.01 | 0.99 ± 0.01 | 0.49 ± 0.03 |
| moves/iron_pickaxe#02 | 11 | 0.99 ± 0.01 | 0.99 ± 0.01 | 0.49 ± 0.03 |
| moves/iron_pickaxe#03 | 11 | 0.99 ± 0.01 | 0.99 ± 0.01 | 0.46 ± 0.02 |
| moves/furnace#00 | 5 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 |
| moves/wood_sword#00 | 3 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.91 ± 0.16 |
| moves/stone_sword#00 | 6 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 |
| moves/iron_sword#00 | 11 | 0.99 ± 0.01 | 0.99 ± 0.00 | 0.13 ± 0.01 |
| moves/iron_sword#01 | 11 | 0.99 ± 0.01 | 0.99 ± 0.00 | 0.49 ± 0.03 |
| moves/iron_sword#02 | 11 | 0.99 ± 0.01 | 0.99 ± 0.00 | 0.49 ± 0.03 |
| moves/iron_sword#03 | 11 | 0.99 ± 0.01 | 0.99 ± 0.00 | 0.47 ± 0.02 |

## Whole chain, every chain: n=200

| chain | length | real | chain | full |
|---|---|---|---|---|
| v1/wood_pickaxe | 4 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| v1/stone | 6 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| v1/stone_pickaxe | 8 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| v1/furnace | 9 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| v1/iron_pickaxe (apart) | 14 | 0.82 ± 0.02 | 0.80 ± 0.03 | 0.01 ± 0.00 |
| moves/workbench#00 | 2 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves/wood_pickaxe#00 | 3 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves/stone_pickaxe#00 | 6 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves/iron_pickaxe#00 | 11 | 0.99 ± 0.01 | 0.99 ± 0.01 | 0.13 ± 0.01 |
| moves/iron_pickaxe#01 | 11 | 0.99 ± 0.01 | 0.99 ± 0.01 | 0.49 ± 0.03 |
| moves/iron_pickaxe#02 | 11 | 0.99 ± 0.01 | 0.99 ± 0.01 | 0.49 ± 0.03 |
| moves/iron_pickaxe#03 | 11 | 0.99 ± 0.01 | 0.99 ± 0.01 | 0.46 ± 0.02 |
| moves/furnace#00 | 5 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves/wood_sword#00 | 3 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves/stone_sword#00 | 6 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves/iron_sword#00 | 11 | 0.99 ± 0.01 | 0.99 ± 0.00 | 0.13 ± 0.01 |
| moves/iron_sword#01 | 11 | 0.99 ± 0.01 | 0.99 ± 0.00 | 0.49 ± 0.03 |
| moves/iron_sword#02 | 11 | 0.99 ± 0.01 | 0.99 ± 0.00 | 0.49 ± 0.03 |
| moves/iron_sword#03 | 11 | 0.99 ± 0.01 | 0.99 ± 0.00 | 0.46 ± 0.02 |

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
| 7 | mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.01 |
| 8 | walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.01 |
| 9 | make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.01 |
| 10 | place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.01 |
| 11 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.01 |
| 12 | mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.17 ± 0.01 |
| 13 | walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.17 ± 0.01 |
| 14 | make_iron_pickaxe | 0.82 ± 0.02 | 0.80 ± 0.03 | 0.01 ± 0.00 |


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
| 6 | mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.92 ± 0.11 |

### v1/stone_pickaxe

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.93 ± 0.11 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.93 ± 0.11 |
| 6 | mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.92 ± 0.11 |
| 7 | walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.92 ± 0.11 |
| 8 | make_stone_pickaxe | 0.90 ± 0.32 | 0.82 ± 0.33 | 0.79 ± 0.20 |

### v1/furnace

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.93 ± 0.11 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.93 ± 0.11 |
| 6 | mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.92 ± 0.11 |
| 7 | walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.92 ± 0.11 |
| 8 | make_stone_pickaxe | 0.90 ± 0.32 | 0.82 ± 0.33 | 0.79 ± 0.20 |
| 9 | place_furnace | 0.90 ± 0.32 | 0.82 ± 0.33 | 0.79 ± 0.20 |

### v1/iron_pickaxe

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.93 ± 0.11 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.93 ± 0.11 |
| 6 | mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.92 ± 0.11 |
| 7 | mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.92 ± 0.10 |
| 8 | walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.92 ± 0.10 |
| 9 | make_stone_pickaxe | 0.70 ± 0.48 | 0.82 ± 0.33 | 0.78 ± 0.19 |
| 10 | place_furnace | 0.70 ± 0.48 | 0.82 ± 0.33 | 0.78 ± 0.19 |
| 11 | walk_to_mine | 0.70 ± 0.48 | 0.82 ± 0.33 | 0.78 ± 0.19 |
| 12 | mine_iron | 0.70 ± 0.48 | 0.82 ± 0.33 | 0.14 ± 0.04 |
| 13 | walk_to_workbench | 0.70 ± 0.48 | 0.82 ± 0.33 | 0.14 ± 0.04 |
| 14 | make_iron_pickaxe | 0.56 ± 0.39 | 0.67 ± 0.27 | 0.00 ± 0.00 |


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
| 6 | mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |

### v1/stone_pickaxe

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 |
| 6 | mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 7 | walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 8 | make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |

### v1/furnace

| step | skill | real | chain | full |
|---|---|---|---|---|
| 1 | get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 2 | walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 3 | place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 |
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
| 4 | make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 |
| 5 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 |
| 6 | mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| 7 | mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 |
| 8 | walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 |
| 9 | make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 |
| 10 | place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 |
| 11 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.98 ± 0.02 |
| 12 | mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.17 ± 0.01 |
| 13 | walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.17 ± 0.01 |
| 14 | make_iron_pickaxe | 0.82 ± 0.02 | 0.80 ± 0.03 | 0.01 ± 0.00 |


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
| 7 | mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.01 |
| 8 | walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.01 |
| 9 | make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.01 |
| 10 | place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.01 |
| 11 | walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.01 |
| 12 | mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.17 ± 0.01 |
| 13 | walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.17 ± 0.01 |
| 14 | make_iron_pickaxe | 0.82 ± 0.02 | 0.80 ± 0.03 | 0.01 ± 0.00 |

