# Experiment 1, composition matrix: generated+fail0.2+dur8

10 seeds; up to 200 start states inside the true I of A per seed (per A in the full matrix, per pair in the chain version), the same states for every model. Cells: mean ± standard deviation over the seeds. P(B ok | A ok) leaves out the runs in which B's subgoal already held when A ended (B had nothing to do; '-' = always so). Labels @B are charged to B (e.g. L4: A's end state is outside B's true I), @A to A although it reported success (L3_late: A stopped too late).

## Full matrix: P(B ok | A ok)

Rows A, columns B. A starts from play states toward any place where it is used.

### true

| A \ B | get_wood | walk_to_base | place_workbench | make_wood_pickaxe | walk_to_mine | mine_stone | mine_coal | walk_to_workbench | make_stone_pickaxe | place_furnace | mine_iron | make_iron_pickaxe |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| get_wood | · | 1.00 ± 0.00 | 0.01 ± 0.01 | 0.00 ± 0.00 | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| walk_to_base | 0.00 ± 0.00 | · | 1.00 ± 0.00 | 0.01 ± 0.00 | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| place_workbench | 0.09 ± 0.02 | 1.00 ± 0.00 | · | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| make_wood_pickaxe | 0.09 ± 0.01 | 1.00 ± 0.00 | - | · | 1.00 ± 0.00 | 0.01 ± 0.00 | 0.01 ± 0.01 | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| walk_to_mine | 0.00 ± 0.00 | 1.00 ± 0.00 | - | - | · | 0.95 ± 0.02 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.18 ± 0.02 | 0.00 ± 0.00 |
| mine_stone | 0.01 ± 0.01 | 1.00 ± 0.00 | - | - | 1.00 ± 0.00 | · | 0.83 ± 0.02 | 1.00 ± 0.00 | 0.01 ± 0.01 | 0.02 ± 0.01 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| mine_coal | 0.00 ± 0.01 | 1.00 ± 0.00 | - | - | 1.00 ± 0.00 | 0.50 ± 0.71 | · | 1.00 ± 0.00 | 0.01 ± 0.01 | 0.01 ± 0.01 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| walk_to_workbench | 0.04 ± 0.02 | 1.00 ± 0.00 | - | - | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | · | 1.00 ± 0.00 | 0.97 ± 0.02 | 0.00 ± 0.00 | 0.15 ± 0.02 |
| make_stone_pickaxe | 0.10 ± 0.03 | 1.00 ± 0.00 | - | - | 1.00 ± 0.00 | 0.01 ± 0.00 | 0.01 ± 0.01 | 1.00 ± 0.00 | · | 0.93 ± 0.02 | 0.01 ± 0.00 | 0.00 ± 0.00 |
| place_furnace | 0.08 ± 0.03 | 1.00 ± 0.00 | - | - | 1.00 ± 0.00 | 0.06 ± 0.01 | 0.06 ± 0.02 | 1.00 ± 0.00 | - | · | 0.07 ± 0.01 | 0.00 ± 0.00 |
| mine_iron | 0.00 ± 0.00 | 1.00 ± 0.00 | - | - | 1.00 ± 0.00 | 0.79 ± 0.03 | 0.95 ± 0.03 | 1.00 ± 0.00 | - | 0.01 ± 0.02 | · | 0.00 ± 0.00 |
| make_iron_pickaxe | 0.07 ± 0.01 | 1.00 ± 0.00 | - | - | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.01 ± 0.00 | 1.00 ± 0.00 | - | - | 0.00 ± 0.00 | · |

### n=5

| A \ B | get_wood | walk_to_base | place_workbench | make_wood_pickaxe | walk_to_mine | mine_stone | mine_coal | walk_to_workbench | make_stone_pickaxe | place_furnace | mine_iron | make_iron_pickaxe |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| get_wood | · | 1.00 ± 0.00 | 0.01 ± 0.01 | 0.00 ± 0.00 | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| walk_to_base | 0.00 ± 0.00 | · | 1.00 ± 0.00 | 0.00 ± 0.01 | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| place_workbench | 0.09 ± 0.02 | 0.66 ± 0.24 | · | 0.99 ± 0.03 | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| make_wood_pickaxe | 0.09 ± 0.01 | 0.96 ± 0.06 | - | · | 1.00 ± 0.00 | 0.01 ± 0.01 | 0.01 ± 0.01 | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| walk_to_mine | 0.00 ± 0.00 | 0.30 ± 0.48 | - | - | · | 0.88 ± 0.18 | 0.90 ± 0.31 | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.17 ± 0.03 | 0.00 ± 0.00 |
| mine_stone | 0.01 ± 0.01 | 0.30 ± 0.48 | - | - | 1.00 ± 0.00 | · | 0.77 ± 0.10 | 1.00 ± 0.00 | 0.01 ± 0.01 | 0.02 ± 0.01 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| mine_coal | 0.00 ± 0.01 | 0.30 ± 0.48 | - | - | 1.00 ± 0.00 | 0.00 ± 0.00 | · | 1.00 ± 0.00 | 0.01 ± 0.01 | 0.01 ± 0.01 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| walk_to_workbench | 0.04 ± 0.02 | 1.00 ± 0.00 | - | - | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | · | 0.96 ± 0.11 | 0.97 ± 0.02 | 0.00 ± 0.00 | 0.14 ± 0.04 |
| make_stone_pickaxe | 0.10 ± 0.03 | 0.95 ± 0.04 | - | - | 1.00 ± 0.00 | 0.01 ± 0.00 | 0.01 ± 0.01 | 1.00 ± 0.00 | · | 0.94 ± 0.02 | 0.01 ± 0.00 | 0.00 ± 0.00 |
| place_furnace | 0.08 ± 0.03 | 0.67 ± 0.24 | - | - | 1.00 ± 0.00 | 0.06 ± 0.02 | 0.05 ± 0.02 | 1.00 ± 0.00 | - | · | 0.06 ± 0.03 | 0.00 ± 0.00 |
| mine_iron | 0.00 ± 0.00 | 0.30 ± 0.48 | - | - | 1.00 ± 0.00 | 0.67 ± 0.30 | 0.87 ± 0.26 | 1.00 ± 0.00 | - | 0.01 ± 0.04 | · | 0.00 ± 0.00 |
| make_iron_pickaxe | 0.07 ± 0.01 | 0.96 ± 0.06 | - | - | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 1.00 ± 0.00 | - | - | 0.00 ± 0.00 | · |

### n=20

| A \ B | get_wood | walk_to_base | place_workbench | make_wood_pickaxe | walk_to_mine | mine_stone | mine_coal | walk_to_workbench | make_stone_pickaxe | place_furnace | mine_iron | make_iron_pickaxe |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| get_wood | · | 1.00 ± 0.00 | 0.01 ± 0.01 | 0.00 ± 0.00 | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| walk_to_base | 0.00 ± 0.00 | · | 1.00 ± 0.00 | 0.00 ± 0.00 | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| place_workbench | 0.09 ± 0.02 | 0.91 ± 0.19 | · | 0.98 ± 0.03 | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| make_wood_pickaxe | 0.09 ± 0.01 | 0.98 ± 0.05 | - | · | 1.00 ± 0.00 | 0.01 ± 0.00 | 0.01 ± 0.01 | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| walk_to_mine | 0.00 ± 0.00 | 0.80 ± 0.42 | - | - | · | 0.94 ± 0.02 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.18 ± 0.02 | 0.00 ± 0.00 |
| mine_stone | 0.01 ± 0.01 | 0.80 ± 0.41 | - | - | 1.00 ± 0.00 | · | 0.77 ± 0.09 | 1.00 ± 0.00 | 0.01 ± 0.01 | 0.02 ± 0.01 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| mine_coal | 0.00 ± 0.01 | 0.80 ± 0.42 | - | - | 1.00 ± 0.00 | 0.50 ± 0.71 | · | 1.00 ± 0.00 | 0.01 ± 0.01 | 0.01 ± 0.01 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| walk_to_workbench | 0.04 ± 0.02 | 1.00 ± 0.00 | - | - | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | · | 1.00 ± 0.00 | 0.97 ± 0.01 | 0.00 ± 0.00 | 0.15 ± 0.02 |
| make_stone_pickaxe | 0.10 ± 0.03 | 0.98 ± 0.04 | - | - | 1.00 ± 0.00 | 0.01 ± 0.00 | 0.01 ± 0.01 | 1.00 ± 0.00 | · | 0.93 ± 0.02 | 0.01 ± 0.00 | 0.00 ± 0.00 |
| place_furnace | 0.08 ± 0.03 | 0.89 ± 0.24 | - | - | 1.00 ± 0.00 | 0.06 ± 0.01 | 0.06 ± 0.02 | 1.00 ± 0.00 | - | · | 0.07 ± 0.01 | 0.00 ± 0.00 |
| mine_iron | 0.00 ± 0.00 | 0.80 ± 0.42 | - | - | 1.00 ± 0.00 | 0.68 ± 0.25 | 0.95 ± 0.04 | 1.00 ± 0.00 | - | 0.01 ± 0.02 | · | 0.00 ± 0.00 |
| make_iron_pickaxe | 0.07 ± 0.01 | 0.98 ± 0.05 | - | - | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 1.00 ± 0.00 | - | - | 0.00 ± 0.00 | · |

### n=200

| A \ B | get_wood | walk_to_base | place_workbench | make_wood_pickaxe | walk_to_mine | mine_stone | mine_coal | walk_to_workbench | make_stone_pickaxe | place_furnace | mine_iron | make_iron_pickaxe |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| get_wood | · | 1.00 ± 0.00 | 0.01 ± 0.01 | 0.00 ± 0.00 | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| walk_to_base | 0.00 ± 0.00 | · | 1.00 ± 0.00 | 0.01 ± 0.00 | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| place_workbench | 0.09 ± 0.02 | 1.00 ± 0.00 | · | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| make_wood_pickaxe | 0.09 ± 0.01 | 1.00 ± 0.00 | - | · | 1.00 ± 0.00 | 0.01 ± 0.00 | 0.01 ± 0.01 | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| walk_to_mine | 0.00 ± 0.00 | 1.00 ± 0.00 | - | - | · | 0.94 ± 0.02 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.18 ± 0.02 | 0.00 ± 0.00 |
| mine_stone | 0.01 ± 0.01 | 1.00 ± 0.00 | - | - | 1.00 ± 0.00 | · | 0.83 ± 0.02 | 1.00 ± 0.00 | 0.01 ± 0.01 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| mine_coal | 0.00 ± 0.01 | 1.00 ± 0.00 | - | - | 1.00 ± 0.00 | 0.25 ± 0.35 | · | 1.00 ± 0.00 | 0.01 ± 0.01 | 0.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| walk_to_workbench | 0.04 ± 0.02 | 1.00 ± 0.00 | - | - | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | · | 1.00 ± 0.00 | 0.12 ± 0.30 | 0.00 ± 0.00 | 0.15 ± 0.02 |
| make_stone_pickaxe | 0.10 ± 0.03 | 1.00 ± 0.00 | - | - | 1.00 ± 0.00 | 0.01 ± 0.00 | 0.01 ± 0.01 | 1.00 ± 0.00 | · | 0.93 ± 0.02 | 0.01 ± 0.00 | 0.00 ± 0.00 |
| place_furnace | 0.08 ± 0.03 | 1.00 ± 0.00 | - | - | 1.00 ± 0.00 | 0.06 ± 0.01 | 0.06 ± 0.02 | 1.00 ± 0.00 | - | · | 0.07 ± 0.01 | 0.00 ± 0.00 |
| mine_iron | 0.00 ± 0.00 | 1.00 ± 0.00 | - | - | 1.00 ± 0.00 | 0.74 ± 0.06 | 0.95 ± 0.03 | 1.00 ± 0.00 | - | 0.00 ± 0.00 | · | 0.00 ± 0.00 |
| make_iron_pickaxe | 0.07 ± 0.01 | 1.00 ± 0.00 | - | - | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 | 1.00 ± 0.00 | - | - | 0.00 ± 0.00 | · |

## Full matrix: P(A ok), A started inside its true I

| A | true | n=5 | n=20 | n=200 |
|---|---|---|---|---|
| get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_base | 1.00 ± 0.00 | 0.93 ± 0.05 | 0.98 ± 0.04 | 1.00 ± 0.00 |
| place_workbench | 0.98 ± 0.01 | 0.98 ± 0.01 | 0.98 ± 0.01 | 0.97 ± 0.01 |
| make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_stone | 0.94 ± 0.02 | 0.89 ± 0.17 | 0.94 ± 0.02 | 0.94 ± 0.02 |
| mine_coal | 0.94 ± 0.02 | 0.94 ± 0.02 | 0.94 ± 0.02 | 0.94 ± 0.02 |
| walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_pickaxe | 1.00 ± 0.00 | 0.98 ± 0.05 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_furnace | 0.96 ± 0.01 | 0.96 ± 0.01 | 0.96 ± 0.01 | 0.96 ± 0.01 |
| mine_iron | 0.99 ± 0.00 | 0.93 ± 0.11 | 0.99 ± 0.00 | 0.99 ± 0.00 |
| make_iron_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |

## Chain pairs: chain version vs full matrix, P(B ok | A ok)

Same pair, two start distributions for A: like inside a chain / any use of A.

| A -> B | true chain | true full | n=5 chain | n=5 full | n=20 chain | n=20 full | n=200 chain | n=200 full |
|---|---|---|---|---|---|---|---|---|
| get_wood->walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_base->place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_workbench->make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.99 ± 0.02 | 0.99 ± 0.03 | 0.98 ± 0.03 | 0.98 ± 0.03 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_pickaxe->walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_mine->mine_stone | 0.95 ± 0.02 | 0.95 ± 0.02 | 0.88 ± 0.20 | 0.88 ± 0.18 | 0.95 ± 0.02 | 0.94 ± 0.02 | 0.95 ± 0.02 | 0.94 ± 0.02 |
| mine_stone->walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench->make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.96 ± 0.09 | 0.96 ± 0.11 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_pickaxe->place_furnace | 0.94 ± 0.02 | 0.93 ± 0.02 | 0.94 ± 0.03 | 0.94 ± 0.02 | 0.93 ± 0.02 | 0.93 ± 0.02 | 0.94 ± 0.02 | 0.93 ± 0.02 |
| mine_stone->mine_coal | 0.84 ± 0.02 | 0.83 ± 0.02 | 0.77 ± 0.09 | 0.77 ± 0.10 | 0.77 ± 0.09 | 0.77 ± 0.09 | 0.84 ± 0.02 | 0.83 ± 0.02 |
| mine_coal->walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_furnace->walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_mine->mine_iron | 1.00 ± 0.00 | 0.18 ± 0.02 | 0.92 ± 0.10 | 0.17 ± 0.03 | 1.00 ± 0.00 | 0.18 ± 0.02 | 1.00 ± 0.00 | 0.18 ± 0.02 |
| mine_iron->walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench->make_iron_pickaxe | 0.62 ± 0.02 | 0.15 ± 0.02 | 0.58 ± 0.15 | 0.14 ± 0.04 | 0.62 ± 0.02 | 0.15 ± 0.02 | 0.62 ± 0.02 | 0.15 ± 0.02 |

## Chain version: P(A ok), A started inside its true I

| A -> B | true | n=5 | n=20 | n=200 |
|---|---|---|---|---|
| get_wood->walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_base->place_workbench | 1.00 ± 0.00 | 0.93 ± 0.05 | 0.98 ± 0.04 | 1.00 ± 0.00 |
| place_workbench->make_wood_pickaxe | 0.98 ± 0.02 | 0.98 ± 0.02 | 0.98 ± 0.02 | 0.98 ± 0.02 |
| make_wood_pickaxe->walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_mine->mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_stone->walk_to_workbench | 0.94 ± 0.02 | 0.88 ± 0.17 | 0.94 ± 0.02 | 0.94 ± 0.02 |
| walk_to_workbench->make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_pickaxe->place_furnace | 1.00 ± 0.00 | 0.98 ± 0.06 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_stone->mine_coal | 0.93 ± 0.01 | 0.88 ± 0.16 | 0.93 ± 0.01 | 0.93 ± 0.01 |
| mine_coal->walk_to_workbench | 0.95 ± 0.02 | 0.95 ± 0.02 | 0.95 ± 0.02 | 0.95 ± 0.02 |
| place_furnace->walk_to_mine | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.97 ± 0.01 |
| walk_to_mine->mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron->walk_to_workbench | 1.00 ± 0.00 | 0.92 ± 0.12 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench->make_iron_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |

## Chain version: why the pair failed although A ended well

Share of the runs in which B was tried, summed over the seeds.

| A -> B | true | n=5 | n=20 | n=200 |
|---|---|---|---|---|
| get_wood->walk_to_base | - | L3_early@B 0.3% | - | - |
| walk_to_base->place_workbench | - | - | - | - |
| place_workbench->make_wood_pickaxe | L4_detected@B 0.4% | L1@B 0.6%, L4@B 0.2%, L4_detected@B 0.1%, L3_early@B 0.1% | L1@B 1.5%, L4_detected@B 0.2% | L4_detected@B 0.3% |
| make_wood_pickaxe->walk_to_mine | - | - | - | - |
| walk_to_mine->mine_stone | L2@B 5.5% | L3_early@B 6.9%, L2@B 4.8% | L2@B 5.5% | L2@B 5.5% |
| mine_stone->walk_to_workbench | - | - | - | - |
| walk_to_workbench->make_stone_pickaxe | L4_detected@B 0.1% | L1@B 2.7%, L3_early@B 0.9%, L4@B 0.1% | L4@B 0.1% | L4_detected@B 0.1%, L4@B 0.1% |
| make_stone_pickaxe->place_furnace | L4_detected@B 5.6%, L2@B 0.8% | L4_detected@B 2.7%, L4@B 2.2%, L2@B 0.8% | L4@B 3.2%, L4_detected@B 2.4%, L2@B 0.8%, L1@B 0.3% | L4_detected@B 5.6%, L2@B 0.8%, L2_detected@B 0.1% |
| mine_stone->mine_coal | L4_detected@B 10.5%, L2@B 5.5% | L1@B 7.4%, L4_detected@B 5.5%, L4@B 5.0%, L2@B 3.5%, L2_detected@B 1.8% | L4_detected@B 10.5%, L1@B 6.9%, L2@B 3.9%, L2_detected@B 1.6% | L4_detected@B 10.5%, L2@B 5.5% |
| mine_coal->walk_to_workbench | - | - | - | - |
| place_furnace->walk_to_mine | - | - | - | - |
| walk_to_mine->mine_iron | L4_detected@B 0.1% | L3_early@B 6.3%, L1@B 1.5%, L4@B 0.1% | L4@B 0.1% | L4_detected@B 0.1% |
| mine_iron->walk_to_workbench | - | - | - | - |
| walk_to_workbench->make_iron_pickaxe | L4_detected@B 37.7% | L4_detected@B 26.3%, L4@B 11.4%, L1@B 4.6%, L3_late@B 0.1% | L4_detected@B 33.4%, L4@B 4.3%, L3_late@B 0.1% | L4_detected@B 37.7%, L3_late@B 0.1% |

## Full matrix: why the pair failed although A ended well

Share of the runs in which B was tried, summed over the seeds (pairs that never failed are left out).

| A -> B | true | n=5 | n=20 | n=200 |
|---|---|---|---|---|
| get_wood->walk_to_base | - | L3_early@B 0.3% | - | - |
| get_wood->place_workbench | L2@B 98.9% | L2@B 98.9% | L2@B 98.9%, L1@B 0.1% | L2@B 98.9% |
| get_wood->make_wood_pickaxe | L4_detected@B 100.0% | L4@B 80.0%, L4_detected@B 20.0% | L4_detected@B 80.0%, L4@B 20.0% | L4_detected@B 100.0% |
| get_wood->mine_stone | L4_detected@B 100.0% | L4@B 60.2%, L4_detected@B 39.9% | L4_detected@B 79.7%, L4@B 20.3% | L4_detected@B 99.9%, L4@B 0.1% |
| get_wood->mine_coal | L4_detected@B 100.0% | L4_detected@B 99.9%, L4@B 0.1% | L4_detected@B 100.0% | L4_detected@B 100.0% |
| get_wood->walk_to_workbench | L4_detected@B 100.0% | L4@B 100.0% | L4@B 100.0% | L4@B 100.0% |
| get_wood->make_stone_pickaxe | L4_detected@B 100.0% | L4@B 100.0% | L4_detected@B 70.1%, L4@B 29.9% | L4_detected@B 90.0%, L4@B 10.0% |
| get_wood->place_furnace | L4_detected@B 100.0% | L4_detected@B 60.0%, L4@B 40.0% | L4_detected@B 90.0%, L4@B 10.0% | L4_detected@B 100.0% |
| get_wood->mine_iron | L4_detected@B 100.0% | L4_detected@B 69.8%, L4@B 30.2% | L4_detected@B 99.7%, L4@B 0.3% | L4_detected@B 100.0% |
| get_wood->make_iron_pickaxe | L4_detected@B 100.0% | L4_detected@B 80.0%, L4@B 20.0% | L4_detected@B 100.0% | L4_detected@B 100.0% |
| walk_to_base->get_wood | L4_detected@B 100.0% | L4_detected@B 55.6%, L4@B 44.4% | L4_detected@B 100.0% | L4_detected@B 100.0% |
| walk_to_base->make_wood_pickaxe | L4_detected@B 99.4% | L4@B 79.1%, L4_detected@B 20.4% | L4_detected@B 80.2%, L4@B 19.3% | L4_detected@B 99.4% |
| walk_to_base->mine_stone | L4_detected@B 100.0% | L4@B 59.4%, L4_detected@B 40.6% | L4_detected@B 79.7%, L4@B 20.3% | L4_detected@B 100.0% |
| walk_to_base->mine_coal | L4_detected@B 100.0% | L4_detected@B 100.0% | L4_detected@B 100.0% | L4_detected@B 100.0% |
| walk_to_base->walk_to_workbench | L4_detected@B 99.9% | L4@B 100.0% | L4@B 99.9% | L4@B 99.9% |
| walk_to_base->make_stone_pickaxe | L4_detected@B 100.0% | L4@B 100.0% | L4_detected@B 69.1%, L4@B 30.9% | L4_detected@B 89.7%, L4@B 10.3% |
| walk_to_base->place_furnace | L4_detected@B 100.0% | L4_detected@B 59.2%, L4@B 40.8% | L4_detected@B 90.6%, L4@B 9.4% | L4_detected@B 100.0% |
| walk_to_base->mine_iron | L4_detected@B 100.0% | L4_detected@B 68.8%, L4@B 31.2% | L4_detected@B 100.0% | L4_detected@B 100.0% |
| walk_to_base->make_iron_pickaxe | L4_detected@B 100.0% | L4_detected@B 81.2%, L4@B 18.8% | L4_detected@B 100.0% | L4_detected@B 100.0% |
| place_workbench->get_wood | L4_detected@B 91.3% | L4_detected@B 56.0%, L4@B 35.3% | L4_detected@B 91.3% | L4_detected@B 91.3% |
| place_workbench->walk_to_base | - | L3_early@B 33.3% | L3_early@B 8.5% | - |
| place_workbench->make_wood_pickaxe | L4_detected@B 0.4% | L1@B 0.8%, L4@B 0.3%, L4_detected@B 0.1% | L1@B 1.4%, L4_detected@B 0.4% | L4_detected@B 0.3% |
| place_workbench->mine_stone | L4_detected@B 100.0% | L4_detected@B 77.5%, L4@B 22.5% | L4_detected@B 95.1%, L4@B 4.9% | L4_detected@B 96.3%, L4@B 3.7% |
| place_workbench->mine_coal | L4_detected@B 100.0% | L4_detected@B 96.6%, L4@B 3.4% | L4_detected@B 100.0% | L4_detected@B 100.0% |
| place_workbench->make_stone_pickaxe | L4_detected@B 100.0% | L4@B 100.0% | L4@B 98.2%, L4_detected@B 1.8% | L4@B 59.2%, L4_detected@B 40.8% |
| place_workbench->place_furnace | L4_detected@B 100.0% | L4_detected@B 59.7%, L4@B 40.3% | L4_detected@B 50.0%, L4@B 50.0% | L4_detected@B 100.0% |
| place_workbench->mine_iron | L4_detected@B 100.0% | L4_detected@B 64.3%, L4@B 35.7% | L4_detected@B 93.5%, L4@B 6.5% | L4_detected@B 100.0% |
| place_workbench->make_iron_pickaxe | L4_detected@B 100.0% | L4_detected@B 80.0%, L4@B 20.0% | L4_detected@B 100.0% | L4_detected@B 100.0% |
| make_wood_pickaxe->get_wood | L4_detected@B 90.9% | L4_detected@B 54.8%, L4@B 36.1% | L4_detected@B 90.9% | L4_detected@B 90.9% |
| make_wood_pickaxe->walk_to_base | - | L3_early@B 4.6% | L3_early@B 2.6% | - |
| make_wood_pickaxe->mine_stone | L4_detected@B 99.4%, L2@B 0.1% | L4_detected@B 79.5%, L4@B 20.0%, L2@B 0.1%, L3_early@B 0.1% | L4_detected@B 99.4%, L2@B 0.1% | L4_detected@B 99.4%, L2@B 0.1% |
| make_wood_pickaxe->mine_coal | L4_detected@B 99.4% | L4_detected@B 79.5%, L4@B 20.0%, L1@B 0.1% | L4_detected@B 99.4% | L4_detected@B 99.4% |
| make_wood_pickaxe->make_stone_pickaxe | L4_detected@B 100.0% | L4@B 100.0% | L4@B 99.5%, L4_detected@B 0.5% | L4@B 59.6%, L4_detected@B 40.4% |
| make_wood_pickaxe->place_furnace | L4_detected@B 100.0% | L4_detected@B 60.0%, L4@B 40.0% | L4_detected@B 50.2%, L4@B 49.8% | L4_detected@B 100.0% |
| make_wood_pickaxe->mine_iron | L4_detected@B 100.0% | L4_detected@B 69.5%, L4@B 30.5% | L4_detected@B 99.4%, L4@B 0.6% | L4_detected@B 99.4%, L4@B 0.6% |
| make_wood_pickaxe->make_iron_pickaxe | L4_detected@B 100.0% | L4_detected@B 90.0%, L4@B 10.0% | L4_detected@B 100.0% | L4_detected@B 100.0% |
| walk_to_mine->get_wood | L4_detected@B 100.0% | L4_detected@B 80.0%, L4@B 20.0% | L4_detected@B 100.0% | L4_detected@B 100.0% |
| walk_to_mine->walk_to_base | - | L3_early@B 70.0% | L3_early@B 20.0% | - |
| walk_to_mine->mine_stone | L2@B 5.4%, L4_detected@B 0.1% | L3_early@B 6.3%, L2@B 4.6%, L1@B 1.1%, L2_detected@B 0.1%, L4@B 0.1% | L2@B 5.4%, L1@B 0.1%, L4_detected@B 0.1% | L2@B 5.4%, L1@B 0.4%, L4_detected@B 0.1% |
| walk_to_mine->mine_coal | - | L1@B 9.8% | L1@B 0.1% | - |
| walk_to_mine->make_stone_pickaxe | L4_detected@B 100.0% | L4@B 100.0% | L4_detected@B 90.4%, L4@B 9.6% | L4_detected@B 100.0% |
| walk_to_mine->place_furnace | L4_detected@B 99.6%, L2@B 0.4% | L4_detected@B 60.1%, L4@B 39.5%, L2@B 0.4% | L4_detected@B 89.6%, L4@B 10.0%, L2@B 0.2%, L2_detected@B 0.1% | L4_detected@B 99.6%, L2_detected@B 0.3%, L2@B 0.1% |
| walk_to_mine->mine_iron | L4_detected@B 82.0% | L4@B 82.0%, L3_early@B 1.0%, L1@B 0.2%, L4_detected@B 0.1% | L4@B 82.0%, L4_detected@B 0.1% | L4@B 81.9%, L4_detected@B 0.1% |
| walk_to_mine->make_iron_pickaxe | L4_detected@B 100.0% | L4_detected@B 87.6%, L4@B 12.3% | L4_detected@B 99.2%, L4@B 0.8% | L4_detected@B 99.6%, L4@B 0.4% |
| mine_stone->get_wood | L4_detected@B 99.3% | L4_detected@B 84.3%, L4@B 14.9% | L4_detected@B 99.3% | L4_detected@B 99.3% |
| mine_stone->walk_to_base | - | L3_early@B 74.1% | L3_early@B 19.7% | - |
| mine_stone->mine_coal | L4_detected@B 12.0%, L2@B 5.1% | L1@B 6.7%, L4_detected@B 6.5%, L4@B 5.0%, L2@B 3.2%, L2_detected@B 2.0% | L4_detected@B 12.0%, L1@B 5.8%, L2@B 3.8%, L2_detected@B 1.3% | L4_detected@B 12.0%, L2@B 5.1% |
| mine_stone->make_stone_pickaxe | L4_detected@B 98.9% | L4@B 97.9%, L4_detected@B 1.0% | L4_detected@B 88.8%, L4@B 10.1% | L4_detected@B 98.8%, L4@B 0.2% |
| mine_stone->place_furnace | L2@B 98.1% | L2@B 98.0% | L2@B 59.2%, L2_detected@B 39.0%, L1@B 0.2% | L2_detected@B 87.9%, L2@B 10.2%, L1@B 1.9% |
| mine_stone->mine_iron | L4_detected@B 100.0% | L4@B 87.7%, L4_detected@B 12.3% | L4@B 74.8%, L4_detected@B 25.2% | L4@B 83.0%, L4_detected@B 17.0% |
| mine_stone->make_iron_pickaxe | L4_detected@B 100.0% | L4_detected@B 77.3%, L4@B 22.7% | L4_detected@B 100.0% | L4_detected@B 100.0% |
| mine_coal->get_wood | L4_detected@B 99.5% | L4_detected@B 79.1%, L4@B 20.4% | L4_detected@B 99.5% | L4_detected@B 99.5% |
| mine_coal->walk_to_base | - | L3_early@B 69.5% | L3_early@B 20.0% | - |
| mine_coal->mine_stone | L4_detected@B 33.3% | L1@B 66.7%, L4@B 33.3% | L4@B 33.3% | L1@B 33.3%, L4@B 33.3% |
| mine_coal->make_stone_pickaxe | L4_detected@B 99.1% | L4@B 89.2%, L4_detected@B 9.9%, L1@B 0.2% | L4_detected@B 89.1%, L4@B 10.0% | L4_detected@B 99.1%, L4@B 0.1% |
| mine_coal->place_furnace | L2@B 98.5% | L2@B 98.5% | L2@B 59.5%, L2_detected@B 39.0%, L1@B 0.3% | L2_detected@B 88.5%, L2@B 10.0%, L1@B 1.3%, L3_late@B 0.2% |
| mine_coal->mine_iron | L4_detected@B 99.9% | L4@B 89.0%, L4_detected@B 10.9% | L4@B 69.1%, L4_detected@B 30.8% | L4@B 66.3%, L4_detected@B 33.6% |
| mine_coal->make_iron_pickaxe | L4_detected@B 100.0% | L4_detected@B 70.0%, L4@B 30.0% | L4_detected@B 99.9%, L4@B 0.1% | L4_detected@B 100.0% |
| walk_to_workbench->get_wood | L4_detected@B 96.1% | L4_detected@B 57.3%, L4@B 38.8% | L4_detected@B 96.1% | L4_detected@B 96.1% |
| walk_to_workbench->mine_stone | L4_detected@B 100.0% | L4_detected@B 80.2%, L4@B 19.8% | L4_detected@B 100.0% | L4_detected@B 100.0% |
| walk_to_workbench->mine_coal | L4_detected@B 100.0% | L4_detected@B 89.0%, L4@B 11.0% | L4_detected@B 100.0% | L4_detected@B 100.0% |
| walk_to_workbench->make_stone_pickaxe | L4_detected@B 0.1% | L1@B 3.5%, L3_early@B 0.7%, L3_late@B 0.1%, L4@B 0.1% | L3_late@B 0.1%, L4@B 0.1% | L3_late@B 0.1%, L4@B 0.1% |
| walk_to_workbench->place_furnace | L4_detected@B 2.4%, L2@B 0.6% | L4@B 1.3%, L4_detected@B 1.1%, L2@B 0.6% | L4@B 1.3%, L4_detected@B 1.1%, L2@B 0.6%, L1@B 0.1% | L1@B 77.1%, L3_late@B 8.9%, L4_detected@B 2.4%, L2_detected@B 0.3%, L2@B 0.3% |
| walk_to_workbench->mine_iron | L4_detected@B 100.0% | L4_detected@B 79.6%, L4@B 20.4% | L4_detected@B 100.0% | L4_detected@B 100.0% |
| walk_to_workbench->make_iron_pickaxe | L4_detected@B 85.2% | L4_detected@B 61.7%, L4@B 23.5%, L1@B 0.9%, L3_late@B 0.1% | L4_detected@B 81.1%, L4@B 4.2%, L3_late@B 0.1% | L4_detected@B 85.2%, L4@B 0.1%, L3_late@B 0.1% |
| make_stone_pickaxe->get_wood | L4_detected@B 90.0% | L4_detected@B 53.2%, L4@B 37.0% | L4_detected@B 90.0% | L4_detected@B 90.0% |
| make_stone_pickaxe->walk_to_base | - | L3_early@B 4.8% | L3_early@B 1.4% | - |
| make_stone_pickaxe->mine_stone | L4_detected@B 99.3% | L4_detected@B 79.1%, L4@B 20.2% | L4_detected@B 99.3%, L1@B 0.1% | L4_detected@B 99.3%, L1@B 0.1% |
| make_stone_pickaxe->mine_coal | L4_detected@B 99.3% | L4_detected@B 80.3%, L4@B 18.9%, L1@B 0.1% | L4_detected@B 99.3% | L4_detected@B 99.3% |
| make_stone_pickaxe->place_furnace | L4_detected@B 5.7%, L2@B 1.4% | L4@B 2.7%, L4_detected@B 2.3%, L2@B 1.3%, L3_late@A 0.1% | L4@B 3.3%, L4_detected@B 2.4%, L2@B 1.0%, L2_detected@B 0.2%, L1@B 0.1%, L3_late@A 0.1% | L4_detected@B 5.7%, L2@B 1.0%, L2_detected@B 0.2%, L3_late@A 0.2% |
| make_stone_pickaxe->mine_iron | L4_detected@B 99.3% | L4_detected@B 79.5%, L4@B 19.8%, L1@B 0.1%, L3_early@B 0.1% | L4_detected@B 99.3%, L1@B 0.1% | L4_detected@B 99.3% |
| make_stone_pickaxe->make_iron_pickaxe | L4_detected@B 100.0% | L4_detected@B 81.4%, L4@B 18.6% | L4_detected@B 94.2%, L4@B 5.8% | L4_detected@B 97.2%, L4@B 2.8% |
| place_furnace->get_wood | L4_detected@B 91.9% | L4_detected@B 56.4%, L4@B 35.6% | L4_detected@B 92.0% | L4_detected@B 91.9% |
| place_furnace->walk_to_base | - | L3_early@B 31.9% | L3_early@B 10.2% | - |
| place_furnace->mine_stone | L4_detected@B 93.3%, L2@B 0.5% | L4_detected@B 74.7%, L4@B 18.5%, L2@B 0.4%, L3_early@B 0.4%, L1@B 0.3%, L2_detected@B 0.1% | L4_detected@B 93.2%, L2@B 0.5%, L4@B 0.1% | L4_detected@B 93.3%, L2@B 0.5% |
| place_furnace->mine_coal | L4_detected@B 94.0% | L4_detected@B 75.3%, L4@B 18.8%, L1@B 0.6% | L4_detected@B 93.9%, L4@B 0.1% | L4_detected@B 94.0% |
| place_furnace->mine_iron | L4_detected@B 93.3% | L4_detected@B 74.5%, L4@B 18.8%, L1@B 0.6%, L3_early@B 0.3% | L4_detected@B 93.3% | L4_detected@B 93.3% |
| place_furnace->make_iron_pickaxe | L4_detected@B 100.0% | L4@B 66.7%, L4_detected@B 33.3% | L4@B 53.8%, L4_detected@B 46.2% | L4_detected@B 59.5%, L4@B 40.5% |
| mine_iron->get_wood | L4_detected@B 99.7% | L4_detected@B 77.8%, L4@B 21.9% | L4_detected@B 99.7% | L4_detected@B 99.7% |
| mine_iron->walk_to_base | - | L3_early@B 67.6% | L3_early@B 19.9% | - |
| mine_iron->mine_stone | L2@B 18.2%, L4_detected@B 3.2% | L2@B 13.1%, L3_early@B 9.5%, L1@B 6.5%, L4_detected@B 1.9%, L2_detected@B 1.8%, L4@B 1.2% | L2@B 15.9%, L1@B 10.8%, L2_detected@B 2.4%, L4_detected@B 2.1%, L4@B 1.1% | L2@B 16.2%, L1@B 4.4%, L4_detected@B 2.6%, L2_detected@B 2.0%, L4@B 0.6% |
| mine_iron->mine_coal | L4_detected@B 4.6%, L2@B 0.3% | L1@B 6.2%, L4_detected@B 2.6%, L4@B 1.8%, L2_detected@B 0.3% | L4_detected@B 4.3%, L1@B 0.8%, L2@B 0.3%, L4@B 0.3% | L4_detected@B 4.6%, L2@B 0.3% |
| mine_iron->place_furnace | L4_detected@B 92.4%, L2@B 6.7% | L4_detected@B 50.0%, L4@B 44.4%, L2@B 4.6% | L4_detected@B 84.0%, L4@B 8.4%, L2@B 5.0%, L2_detected@B 1.7% | L4_detected@B 92.4%, L2_detected@B 6.7%, L1@B 0.8% |
| mine_iron->make_iron_pickaxe | L4_detected@B 99.6% | L4_detected@B 83.5%, L4@B 16.0%, L1@B 0.1% | L4_detected@B 99.2%, L4@B 0.4% | L4_detected@B 99.2%, L4@B 0.4% |
| make_iron_pickaxe->get_wood | L4_detected@B 92.8% | L4_detected@B 55.8%, L4@B 37.1% | L4_detected@B 92.8% | L4_detected@B 92.8% |
| make_iron_pickaxe->walk_to_base | - | L3_early@B 3.8% | L3_early@B 1.9% | - |
| make_iron_pickaxe->mine_stone | L4_detected@B 99.5%, L2@B 0.1% | L4_detected@B 79.4%, L4@B 20.1%, L3_early@B 0.1%, L2@B 0.1% | L4_detected@B 99.5%, L4@B 0.1%, L2@B 0.1% | L4_detected@B 99.5%, L2@B 0.1% |
| make_iron_pickaxe->mine_coal | L4_detected@B 99.5%, L2@B 0.1% | L4_detected@B 79.7%, L4@B 19.8%, L1@B 0.1%, L2@B 0.1% | L4_detected@B 99.5%, L2@B 0.1% | L4_detected@B 99.5%, L2@B 0.1% |
| make_iron_pickaxe->mine_iron | L4_detected@B 99.5%, L2@B 0.1% | L4_detected@B 79.6%, L4@B 19.9%, L3_early@B 0.1%, L2@B 0.1% | L4_detected@B 99.5%, L2@B 0.1% | L4_detected@B 99.5%, L2@B 0.1% |
