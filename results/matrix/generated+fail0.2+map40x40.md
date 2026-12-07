# Experiment 1, composition matrix: generated+fail0.2+map40x40

The matrix measures each handoff on its own: run skill A, and if it ends well, run skill B from where A stopped. We used 10 seeds. Per seed, A starts from up to 200 states inside its true I (per A in the full matrix, per pair in the chain version), and every model gets the same states. Cells are the mean ± standard deviation over the seeds.

P(B ok | A ok) leaves out runs where B's subgoal already held when A ended, because B had nothing to do there. A '-' means this was always the case. A label marked @B is charged to B, for example L4@B when A's end state is outside B's true I. A label marked @A is charged to A even though A reported success, for example L3_late@A when A stopped too late.

## Full matrix: P(B ok | A ok)

Rows are A, columns are B. A starts from play states, heading to any place where it is used. Only pairs that appear next to each other in some plan of the tech tree are filled in (40 pairs); an empty cell means no plan has B right after A.

These start states include random detours, and a detour can use up a resource that the tech tree needs only once. That is why a rare L2 can show up here even without the randomness knobs. In a chain without those knobs, L2 never happens.

A low cell whose runs end in L4@B usually does not mean the handoff breaks in a chain. A random start inside I_A often lacks something B also needs, which a chain would have made or reached earlier. Two examples: the stone pickaxe for mine_coal -> mine_iron, and the nearby workbench or the iron for place_furnace -> make_iron_pickaxe. The chain version further down starts A where chains really call it.

### true

| A \ B | get_wood | place_workbench | walk_to_base | make_wood_pickaxe | make_wood_sword | mine_coal | mine_stone | place_furnace | walk_to_mine | walk_to_workbench | make_stone_pickaxe | make_stone_sword | mine_iron | make_iron_pickaxe | make_iron_sword |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| get_wood | · | 1.00 ± 0.00 | 1.00 ± 0.00 |  |  |  |  |  |  |  |  |  |  |  |  |
| place_workbench |  | · |  | 0.98 ± 0.01 | 0.98 ± 0.01 |  |  |  |  |  |  |  |  |  |  |
| walk_to_base |  | 1.00 ± 0.00 | · |  |  |  |  |  |  |  |  |  |  |  |  |
| make_wood_pickaxe |  |  |  | · |  | 1.00 ± 0.00 | 0.97 ± 0.01 |  | 1.00 ± 0.00 |  |  |  |  |  |  |
| make_wood_sword |  |  |  |  | · |  |  |  |  |  |  |  |  |  |  |
| mine_coal |  |  |  |  |  | · | 0.84 ± 0.04 | 0.76 ± 0.04 |  | 1.00 ± 0.00 | 0.00 ± 0.00 |  | 0.33 ± 0.03 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| mine_stone |  |  |  |  |  | 0.68 ± 0.04 | · | 1.00 ± 0.00 |  | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |  |  |  |
| place_furnace |  |  |  |  |  | 0.90 ± 0.05 |  | · | 1.00 ± 0.00 |  | 0.08 ± 0.06 |  | 0.66 ± 0.04 | 0.47 ± 0.03 | 0.47 ± 0.03 |
| walk_to_mine |  |  |  |  |  |  | 0.94 ± 0.02 |  | · |  |  |  | 0.17 ± 0.02 |  |  |
| walk_to_workbench |  |  |  |  |  |  |  | 0.98 ± 0.01 |  | · | 1.00 ± 0.00 | 1.00 ± 0.00 |  | 0.03 ± 0.01 |  |
| make_stone_pickaxe |  |  |  |  |  | 1.00 ± 0.00 |  | 0.97 ± 0.02 |  |  | · |  | 1.00 ± 0.00 |  |  |
| make_stone_sword |  |  |  |  |  |  |  |  |  |  |  | · |  |  |  |
| mine_iron |  |  |  |  |  | 1.00 ± 0.01 |  | 0.96 ± 0.03 |  | 1.00 ± 0.00 |  |  | · | 0.00 ± 0.00 | 0.00 ± 0.00 |
| make_iron_pickaxe |  |  |  |  |  |  |  |  |  |  |  |  |  | · |  |
| make_iron_sword |  |  |  |  |  |  |  |  |  |  |  |  |  |  | · |

### n=5

| A \ B | get_wood | place_workbench | walk_to_base | make_wood_pickaxe | make_wood_sword | mine_coal | mine_stone | place_furnace | walk_to_mine | walk_to_workbench | make_stone_pickaxe | make_stone_sword | mine_iron | make_iron_pickaxe | make_iron_sword |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| get_wood | · | 1.00 ± 0.00 | 1.00 ± 0.00 |  |  |  |  |  |  |  |  |  |  |  |  |
| place_workbench |  | · |  | 0.93 ± 0.11 | 0.78 ± 0.41 |  |  |  |  |  |  |  |  |  |  |
| walk_to_base |  | 1.00 ± 0.00 | · |  |  |  |  |  |  |  |  |  |  |  |  |
| make_wood_pickaxe |  |  |  | · |  | 1.00 ± 0.00 | 0.97 ± 0.01 |  | 1.00 ± 0.00 |  |  |  |  |  |  |
| make_wood_sword |  |  |  |  | · |  |  |  |  |  |  |  |  |  |  |
| mine_coal |  |  |  |  |  | · | 0.74 ± 0.20 | 0.76 ± 0.04 |  | 1.00 ± 0.00 | 0.00 ± 0.00 |  | 0.33 ± 0.03 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| mine_stone |  |  |  |  |  | 0.65 ± 0.09 | · | 1.00 ± 0.00 |  | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |  |  |  |
| place_furnace |  |  |  |  |  | 0.89 ± 0.05 |  | · | 1.00 ± 0.00 |  | 0.07 ± 0.07 |  | 0.66 ± 0.04 | 0.41 ± 0.09 | 0.41 ± 0.10 |
| walk_to_mine |  |  |  |  |  |  | 0.94 ± 0.02 |  | · |  |  |  | 0.17 ± 0.02 |  |  |
| walk_to_workbench |  |  |  |  |  |  |  | 0.98 ± 0.01 |  | · | 0.83 ± 0.31 | 0.77 ± 0.24 |  | 0.02 ± 0.01 |  |
| make_stone_pickaxe |  |  |  |  |  | 1.00 ± 0.00 |  | 0.97 ± 0.04 |  |  | · |  | 1.00 ± 0.00 |  |  |
| make_stone_sword |  |  |  |  |  |  |  |  |  |  |  | · |  |  |  |
| mine_iron |  |  |  |  |  | 1.00 ± 0.01 |  | 0.95 ± 0.04 |  | 1.00 ± 0.00 |  |  | · | 0.00 ± 0.00 | 0.00 ± 0.00 |
| make_iron_pickaxe |  |  |  |  |  |  |  |  |  |  |  |  |  | · |  |
| make_iron_sword |  |  |  |  |  |  |  |  |  |  |  |  |  |  | · |

### n=20

| A \ B | get_wood | place_workbench | walk_to_base | make_wood_pickaxe | make_wood_sword | mine_coal | mine_stone | place_furnace | walk_to_mine | walk_to_workbench | make_stone_pickaxe | make_stone_sword | mine_iron | make_iron_pickaxe | make_iron_sword |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| get_wood | · | 1.00 ± 0.00 | 1.00 ± 0.00 |  |  |  |  |  |  |  |  |  |  |  |  |
| place_workbench |  | · |  | 0.98 ± 0.02 | 0.91 ± 0.16 |  |  |  |  |  |  |  |  |  |  |
| walk_to_base |  | 1.00 ± 0.00 | · |  |  |  |  |  |  |  |  |  |  |  |  |
| make_wood_pickaxe |  |  |  | · |  | 1.00 ± 0.00 | 0.97 ± 0.01 |  | 1.00 ± 0.00 |  |  |  |  |  |  |
| make_wood_sword |  |  |  |  | · |  |  |  |  |  |  |  |  |  |  |
| mine_coal |  |  |  |  |  | · | 0.54 ± 0.31 | 0.76 ± 0.04 |  | 1.00 ± 0.00 | 0.00 ± 0.00 |  | 0.33 ± 0.03 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| mine_stone |  |  |  |  |  | 0.63 ± 0.14 | · | 1.00 ± 0.00 |  | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |  |  |  |
| place_furnace |  |  |  |  |  | 0.88 ± 0.06 |  | · | 1.00 ± 0.00 |  | 0.08 ± 0.06 |  | 0.66 ± 0.04 | 0.46 ± 0.04 | 0.47 ± 0.05 |
| walk_to_mine |  |  |  |  |  |  | 0.92 ± 0.06 |  | · |  |  |  | 0.17 ± 0.02 |  |  |
| walk_to_workbench |  |  |  |  |  |  |  | 0.98 ± 0.02 |  | · | 1.00 ± 0.00 | 1.00 ± 0.00 |  | 0.03 ± 0.01 |  |
| make_stone_pickaxe |  |  |  |  |  | 1.00 ± 0.00 |  | 0.96 ± 0.05 |  |  | · |  | 1.00 ± 0.00 |  |  |
| make_stone_sword |  |  |  |  |  |  |  |  |  |  |  | · |  |  |  |
| mine_iron |  |  |  |  |  | 0.99 ± 0.01 |  | 0.95 ± 0.04 |  | 1.00 ± 0.00 |  |  | · | 0.00 ± 0.00 | 0.00 ± 0.00 |
| make_iron_pickaxe |  |  |  |  |  |  |  |  |  |  |  |  |  | · |  |
| make_iron_sword |  |  |  |  |  |  |  |  |  |  |  |  |  |  | · |

### n=200

| A \ B | get_wood | place_workbench | walk_to_base | make_wood_pickaxe | make_wood_sword | mine_coal | mine_stone | place_furnace | walk_to_mine | walk_to_workbench | make_stone_pickaxe | make_stone_sword | mine_iron | make_iron_pickaxe | make_iron_sword |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| get_wood | · | 1.00 ± 0.00 | 1.00 ± 0.00 |  |  |  |  |  |  |  |  |  |  |  |  |
| place_workbench |  | · |  | 0.98 ± 0.01 | 0.98 ± 0.01 |  |  |  |  |  |  |  |  |  |  |
| walk_to_base |  | 1.00 ± 0.00 | · |  |  |  |  |  |  |  |  |  |  |  |  |
| make_wood_pickaxe |  |  |  | · |  | 1.00 ± 0.00 | 0.94 ± 0.09 |  | 1.00 ± 0.00 |  |  |  |  |  |  |
| make_wood_sword |  |  |  |  | · |  |  |  |  |  |  |  |  |  |  |
| mine_coal |  |  |  |  |  | · | 0.53 ± 0.12 | 0.76 ± 0.04 |  | 1.00 ± 0.00 | 0.00 ± 0.00 |  | 0.33 ± 0.03 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| mine_stone |  |  |  |  |  | 0.67 ± 0.04 | · | 1.00 ± 0.00 |  | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |  |  |  |
| place_furnace |  |  |  |  |  | 0.88 ± 0.06 |  | · | 1.00 ± 0.00 |  | 0.08 ± 0.06 |  | 0.66 ± 0.04 | 0.47 ± 0.03 | 0.47 ± 0.03 |
| walk_to_mine |  |  |  |  |  |  | 0.92 ± 0.05 |  | · |  |  |  | 0.17 ± 0.02 |  |  |
| walk_to_workbench |  |  |  |  |  |  |  | 0.98 ± 0.01 |  | · | 1.00 ± 0.00 | 1.00 ± 0.00 |  | 0.03 ± 0.01 |  |
| make_stone_pickaxe |  |  |  |  |  | 1.00 ± 0.00 |  | 0.97 ± 0.02 |  |  | · |  | 1.00 ± 0.00 |  |  |
| make_stone_sword |  |  |  |  |  |  |  |  |  |  |  | · |  |  |  |
| mine_iron |  |  |  |  |  | 1.00 ± 0.01 |  | 0.96 ± 0.03 |  | 1.00 ± 0.00 |  |  | · | 0.00 ± 0.00 | 0.00 ± 0.00 |
| make_iron_pickaxe |  |  |  |  |  |  |  |  |  |  |  |  |  | · |  |
| make_iron_sword |  |  |  |  |  |  |  |  |  |  |  |  |  |  | · |

## Full matrix: P(A ok), A started inside its true I

| A | true | n=5 | n=20 | n=200 |
|---|---|---|---|---|
| get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_base | 1.00 ± 0.00 | 0.97 ± 0.09 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_pickaxe | 1.00 ± 0.00 | 0.98 ± 0.03 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_coal | 0.95 ± 0.02 | 0.95 ± 0.02 | 0.95 ± 0.02 | 0.95 ± 0.02 |
| mine_stone | 0.92 ± 0.02 | 0.92 ± 0.02 | 0.92 ± 0.02 | 0.92 ± 0.02 |
| place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_pickaxe | 1.00 ± 0.00 | 0.94 ± 0.10 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |

## Chain pairs: chain version vs full matrix, P(B ok | A ok)

The same pair under two start distributions for A: the states A meets inside a chain (chain), and any use of A (full).

| A -> B | true chain | true full | n=5 chain | n=5 full | n=20 chain | n=20 full | n=200 chain | n=200 full |
|---|---|---|---|---|---|---|---|---|
| v1:get_wood->walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:walk_to_base->place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:place_workbench->make_wood_pickaxe | 1.00 ± 0.00 | 0.98 ± 0.01 | 1.00 ± 0.00 | 0.93 ± 0.11 | 1.00 ± 0.00 | 0.98 ± 0.02 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| v1:make_wood_pickaxe->walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:walk_to_mine->mine_stone | 0.97 ± 0.01 | 0.94 ± 0.02 | 0.97 ± 0.01 | 0.94 ± 0.02 | 0.97 ± 0.01 | 0.92 ± 0.06 | 0.97 ± 0.01 | 0.92 ± 0.05 |
| v1:mine_stone->walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:walk_to_workbench->make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.80 ± 0.42 | 0.83 ± 0.31 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:make_stone_pickaxe->place_furnace | 1.00 ± 0.00 | 0.97 ± 0.02 | 1.00 ± 0.00 | 0.97 ± 0.04 | 1.00 ± 0.00 | 0.96 ± 0.05 | 1.00 ± 0.00 | 0.97 ± 0.02 |
| v1:mine_stone->mine_coal | 0.71 ± 0.03 | 0.68 ± 0.04 | 0.66 ± 0.07 | 0.65 ± 0.09 | 0.64 ± 0.14 | 0.63 ± 0.14 | 0.71 ± 0.03 | 0.67 ± 0.04 |
| v1:mine_coal->walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:place_furnace->walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:walk_to_mine->mine_iron | 1.00 ± 0.00 | 0.17 ± 0.02 | 1.00 ± 0.00 | 0.17 ± 0.02 | 1.00 ± 0.00 | 0.17 ± 0.02 | 1.00 ± 0.00 | 0.17 ± 0.02 |
| v1:mine_iron->walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:walk_to_workbench->make_iron_pickaxe | 0.81 ± 0.03 | 0.03 ± 0.01 | 0.65 ± 0.29 | 0.02 ± 0.01 | 0.72 ± 0.25 | 0.03 ± 0.01 | 0.81 ± 0.03 | 0.03 ± 0.01 |
| moves:get_wood->place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:place_workbench->make_wood_pickaxe | 1.00 ± 0.00 | 0.98 ± 0.01 | 1.00 ± 0.00 | 0.93 ± 0.11 | 1.00 ± 0.00 | 0.98 ± 0.02 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves:make_wood_pickaxe->mine_stone | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.94 ± 0.09 |
| moves:mine_stone->walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:walk_to_workbench->make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.89 ± 0.31 | 0.83 ± 0.31 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:make_stone_pickaxe->mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_coal->mine_iron | 1.00 ± 0.00 | 0.33 ± 0.03 | 1.00 ± 0.00 | 0.33 ± 0.03 | 1.00 ± 0.00 | 0.33 ± 0.03 | 1.00 ± 0.00 | 0.33 ± 0.03 |
| moves:mine_iron->walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:walk_to_workbench->place_furnace | 1.00 ± 0.00 | 0.98 ± 0.01 | 1.00 ± 0.00 | 0.98 ± 0.01 | 1.00 ± 0.00 | 0.98 ± 0.02 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves:place_furnace->make_iron_pickaxe | 0.99 ± 0.01 | 0.47 ± 0.03 | 0.85 ± 0.23 | 0.41 ± 0.09 | 0.98 ± 0.04 | 0.46 ± 0.04 | 0.99 ± 0.01 | 0.47 ± 0.03 |
| moves:make_stone_pickaxe->mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_iron->mine_coal | 1.00 ± 0.00 | 1.00 ± 0.01 | 1.00 ± 0.00 | 1.00 ± 0.01 | 1.00 ± 0.00 | 0.99 ± 0.01 | 1.00 ± 0.00 | 1.00 ± 0.01 |
| moves:mine_coal->walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_stone->mine_coal | 0.71 ± 0.03 | 0.68 ± 0.04 | 0.66 ± 0.07 | 0.65 ± 0.09 | 0.64 ± 0.14 | 0.63 ± 0.14 | 0.71 ± 0.03 | 0.67 ± 0.04 |
| moves:make_wood_pickaxe->mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_coal->mine_stone | 0.68 ± 0.03 | 0.84 ± 0.04 | 0.66 ± 0.06 | 0.74 ± 0.20 | 0.53 ± 0.25 | 0.54 ± 0.31 | 0.66 ± 0.07 | 0.53 ± 0.12 |
| moves:mine_stone->place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:place_workbench->make_wood_sword | 1.00 ± 0.00 | 0.98 ± 0.01 | 0.80 ± 0.42 | 0.78 ± 0.41 | 1.00 ± 0.00 | 0.91 ± 0.16 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves:walk_to_workbench->make_stone_sword | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.77 ± 0.24 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:place_furnace->make_iron_sword | 0.99 ± 0.00 | 0.47 ± 0.03 | 0.91 ± 0.21 | 0.41 ± 0.10 | 0.99 ± 0.00 | 0.47 ± 0.05 | 0.99 ± 0.00 | 0.47 ± 0.03 |

## Chain version: P(A ok), A started inside its true I

| A -> B | true | n=5 | n=20 | n=200 |
|---|---|---|---|---|
| v1:get_wood->walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:walk_to_base->place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:place_workbench->make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:make_wood_pickaxe->walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:walk_to_mine->mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:mine_stone->walk_to_workbench | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.97 ± 0.01 |
| v1:walk_to_workbench->make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:make_stone_pickaxe->place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:mine_stone->mine_coal | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.97 ± 0.01 |
| v1:mine_coal->walk_to_workbench | 0.86 ± 0.02 | 0.86 ± 0.02 | 0.86 ± 0.02 | 0.86 ± 0.02 |
| v1:place_furnace->walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:walk_to_mine->mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:mine_iron->walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:walk_to_workbench->make_iron_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:get_wood->place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:place_workbench->make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:make_wood_pickaxe->mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_stone->walk_to_workbench | 0.91 ± 0.01 | 0.91 ± 0.01 | 0.91 ± 0.01 | 0.91 ± 0.01 |
| moves:walk_to_workbench->make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:make_stone_pickaxe->mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_coal->mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_iron->walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:walk_to_workbench->place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:place_furnace->make_iron_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:make_stone_pickaxe->mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_iron->mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_coal->walk_to_workbench | 0.94 ± 0.01 | 0.94 ± 0.01 | 0.94 ± 0.01 | 0.94 ± 0.01 |
| moves:mine_stone->mine_coal | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.97 ± 0.01 |
| moves:make_wood_pickaxe->mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_coal->mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_stone->place_furnace | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.97 ± 0.01 |
| moves:place_workbench->make_wood_sword | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:walk_to_workbench->make_stone_sword | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:place_furnace->make_iron_sword | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |

## Chain version: why the pair failed although A ended well

Share of the runs in which B was tried, summed over the seeds.

| A -> B | true | n=5 | n=20 | n=200 |
|---|---|---|---|---|
| v1:get_wood->walk_to_base | - | - | - | - |
| v1:walk_to_base->place_workbench | - | - | - | - |
| v1:place_workbench->make_wood_pickaxe | - | - | - | - |
| v1:make_wood_pickaxe->walk_to_mine | - | - | - | - |
| v1:walk_to_mine->mine_stone | L2@B 3.3% | L2@B 3.3% | L2@B 3.3% | L2@B 3.3% |
| v1:mine_stone->walk_to_workbench | - | - | - | - |
| v1:walk_to_workbench->make_stone_pickaxe | - | L1@B 20.0% | - | - |
| v1:make_stone_pickaxe->place_furnace | - | - | - | - |
| v1:mine_stone->mine_coal | L4_detected@B 17.5%, L2@B 11.7% | L2@B 9.6%, L4@B 9.2%, L4_detected@B 8.4%, L1@B 5.0%, L2_detected@B 2.1% | L4_detected@B 14.5%, L2@B 9.6%, L1@B 6.3%, L4@B 3.0%, L2_detected@B 2.1% | L4_detected@B 17.5%, L2@B 11.7% |
| v1:mine_coal->walk_to_workbench | - | - | - | - |
| v1:place_furnace->walk_to_mine | - | - | - | - |
| v1:walk_to_mine->mine_iron | - | - | - | - |
| v1:mine_iron->walk_to_workbench | - | - | - | - |
| v1:walk_to_workbench->make_iron_pickaxe | L4_detected@B 19.4% | L1@B 16.1%, L4@B 11.3%, L4_detected@B 8.2% | L4@B 11.5%, L1@B 8.5%, L4_detected@B 8.0% | L4_detected@B 19.4% |
| moves:get_wood->place_workbench | - | - | - | - |
| moves:place_workbench->make_wood_pickaxe | - | - | - | - |
| moves:make_wood_pickaxe->mine_stone | L2@B 3.3% | L2@B 3.3% | L2@B 3.3% | L2@B 3.3% |
| moves:mine_stone->walk_to_workbench | - | - | - | - |
| moves:walk_to_workbench->make_stone_pickaxe | - | L1@B 11.1% | - | - |
| moves:make_stone_pickaxe->mine_coal | - | - | - | - |
| moves:mine_coal->mine_iron | L2@B 0.1%, L4_detected@B 0.1% | L2@B 0.1%, L4@B 0.1% | L2@B 0.1%, L4@B 0.1% | L2@B 0.1%, L1@B 0.1%, L4_detected@B 0.1% |
| moves:mine_iron->walk_to_workbench | - | - | - | - |
| moves:walk_to_workbench->place_furnace | - | - | - | - |
| moves:place_furnace->make_iron_pickaxe | L4_detected@B 1.1% | L1@B 14.1%, L4@B 0.9%, L4_detected@B 0.2% | L1@B 1.1%, L4_detected@B 1.0%, L4@B 0.1% | L4_detected@B 1.1% |
| moves:make_stone_pickaxe->mine_iron | - | - | - | - |
| moves:mine_iron->mine_coal | L2@B 0.1%, L4_detected@B 0.1% | L2@B 0.1%, L1@B 0.1%, L4@B 0.1% | L2@B 0.1%, L4_detected@B 0.1% | L2@B 0.1%, L4_detected@B 0.1% |
| moves:mine_coal->walk_to_workbench | - | - | - | - |
| moves:mine_stone->mine_coal | L4_detected@B 17.5%, L2@B 11.7% | L2@B 9.6%, L4@B 9.2%, L4_detected@B 8.4%, L1@B 5.0%, L2_detected@B 2.1% | L4_detected@B 14.5%, L2@B 9.6%, L1@B 6.3%, L4@B 3.0%, L2_detected@B 2.1% | L4_detected@B 17.5%, L2@B 11.7% |
| moves:make_wood_pickaxe->mine_coal | - | - | - | - |
| moves:mine_coal->mine_stone | L2@B 28.6%, L4_detected@B 2.9% | L2@B 25.2%, L2_detected@B 3.4%, L1@B 2.7%, L4@B 2.1%, L4_detected@B 0.8% | L2@B 21.1%, L1@B 15.3%, L2_detected@B 7.4%, L4@B 1.8%, L4_detected@B 1.2% | L2@B 23.1%, L2_detected@B 5.5%, L1@B 2.8%, L4_detected@B 2.8%, L4@B 0.2% |
| moves:mine_stone->place_furnace | - | - | - | - |
| moves:place_workbench->make_wood_sword | - | L1@B 20.0% | - | - |
| moves:walk_to_workbench->make_stone_sword | - | - | - | - |
| moves:place_furnace->make_iron_sword | L4_detected@B 1.1% | L1@B 8.1%, L4@B 1.1%, L4_detected@B 0.1% | L4_detected@B 0.6%, L4@B 0.5% | L4_detected@B 1.1% |

## Full matrix: why the pair failed although A ended well

Share of the runs in which B was tried, summed over the seeds. Pairs that never failed are left out.

| A -> B | true | n=5 | n=20 | n=200 |
|---|---|---|---|---|
| place_workbench->make_wood_pickaxe | L4_detected@B 2.2% | L1@B 5.0%, L4_detected@B 1.7%, L4@B 0.2% | L4_detected@B 1.9% | L4_detected@B 2.1% |
| place_workbench->make_wood_sword | L4_detected@B 2.3% | L1@B 19.4%, L4_detected@B 2.0%, L4@B 0.1%, L3_early@B 0.1% | L1@B 6.6%, L4_detected@B 1.9%, L4@B 0.1%, L3_early@B 0.1% | L4_detected@B 2.2% |
| make_wood_pickaxe->mine_coal | L4_detected@B 0.2%, L2@B 0.1% | L4@B 0.1% | L4_detected@B 0.1% | L2@B 0.1%, L4_detected@B 0.1% |
| make_wood_pickaxe->mine_stone | L2@B 3.0% | L2@B 3.0%, L1@B 0.1% | L2@B 2.9%, L1@B 0.2%, L2_detected@B 0.1% | L1@B 3.2%, L2@B 2.8%, L2_detected@B 0.2% |
| mine_coal->mine_stone | L2@B 11.1%, L4_detected@B 5.1% | L1@B 10.4%, L2@B 9.5%, L4@B 3.0%, L4_detected@B 2.1%, L2_detected@B 1.6% | L1@B 29.7%, L2@B 7.4%, L2_detected@B 3.8%, L4@B 3.3%, L4_detected@B 1.8% | L1@B 30.3%, L2@B 8.9%, L4_detected@B 4.5%, L2_detected@B 2.2%, L4@B 0.6% |
| mine_coal->place_furnace | L4_detected@B 23.5% | L4@B 15.7%, L4_detected@B 7.8%, L1@B 0.1% | L4@B 14.0%, L4_detected@B 9.5%, L1@B 0.3% | L4_detected@B 23.5% |
| mine_coal->make_stone_pickaxe | L4_detected@B 99.9% | L4_detected@B 80.0%, L4@B 19.8% | L4_detected@B 99.7%, L4@B 0.2% | L4_detected@B 99.7%, L4@B 0.2% |
| mine_coal->mine_iron | L4_detected@B 66.8%, L2@B 0.1% | L4@B 66.8%, L2@B 0.1% | L4@B 66.8%, L2@B 0.1% | L4@B 49.1%, L4_detected@B 17.7%, L2@B 0.1% |
| mine_coal->make_iron_pickaxe | L4_detected@B 100.0% | L4_detected@B 71.3%, L4@B 28.7% | L4_detected@B 99.8%, L4@B 0.2% | L4_detected@B 100.0% |
| mine_coal->make_iron_sword | L4_detected@B 100.0% | L4_detected@B 88.8%, L4@B 11.2% | L4_detected@B 99.5%, L4@B 0.5% | L4_detected@B 100.0% |
| mine_stone->mine_coal | L4_detected@B 18.5%, L2@B 13.2% | L2@B 10.4%, L4_detected@B 9.7%, L4@B 8.7%, L1@B 3.7%, L2_detected@B 2.7% | L4_detected@B 14.7%, L2@B 11.1%, L1@B 5.4%, L4@B 3.8%, L2_detected@B 2.1% | L4_detected@B 18.5%, L2@B 12.8%, L1@B 1.1%, L2_detected@B 0.4% |
| mine_stone->make_stone_pickaxe | L4_detected@B 99.6% | L4_detected@B 80.1%, L4@B 19.5%, L1@B 0.1% | L4_detected@B 99.6% | L4_detected@B 99.6% |
| mine_stone->make_stone_sword | L4_detected@B 99.6% | L4_detected@B 89.5%, L4@B 10.1% | L4_detected@B 99.6% | L4_detected@B 99.6% |
| place_furnace->mine_coal | L4_detected@B 6.8%, L2@B 3.5% | L4@B 3.9%, L4_detected@B 3.0%, L2@B 2.0%, L2_detected@B 1.3%, L1@B 0.6% | L4_detected@B 5.9%, L2@B 2.2%, L1@B 1.8%, L2_detected@B 1.1%, L4@B 0.9% | L4_detected@B 6.8%, L2@B 3.3%, L1@B 1.5%, L2_detected@B 0.2% |
| place_furnace->make_stone_pickaxe | L4_detected@B 91.4% | L4_detected@B 71.7%, L4@B 19.6%, L3_early@B 0.5%, L1@B 0.5% | L4_detected@B 91.3% | L4_detected@B 91.4% |
| place_furnace->mine_iron | L4_detected@B 34.1% | L4@B 33.9% | L4@B 33.9% | L4@B 24.5%, L4_detected@B 9.5% |
| place_furnace->make_iron_pickaxe | L4_detected@B 52.8% | L4@B 35.2%, L4_detected@B 17.4%, L1@B 5.9%, L3_early@B 0.1% | L4_detected@B 38.4%, L4@B 14.4%, L1@B 1.4% | L4_detected@B 47.0%, L4@B 5.8% |
| place_furnace->make_iron_sword | L4_detected@B 52.6% | L4@B 36.3%, L4_detected@B 16.2%, L1@B 5.0%, L3_early@B 0.9%, L3_late@B 0.3% | L4_detected@B 29.8%, L4@B 22.7%, L1@B 0.7%, L3_early@B 0.1% | L4_detected@B 46.8%, L4@B 5.8% |
| walk_to_mine->mine_stone | L2@B 5.0%, L4_detected@B 0.8% | L2@B 4.7%, L4@B 0.6%, L2_detected@B 0.3%, L4_detected@B 0.2%, L1@B 0.2% | L2@B 4.2%, L1@B 2.6%, L2_detected@B 0.8%, L4@B 0.6%, L4_detected@B 0.2% | L2@B 4.6%, L1@B 2.6%, L4_detected@B 0.8%, L2_detected@B 0.4% |
| walk_to_mine->mine_iron | L4_detected@B 82.4%, L2@B 0.1% | L4@B 82.4%, L2@B 0.1% | L4@B 82.4%, L2@B 0.1% | L4@B 80.3%, L4_detected@B 2.1%, L1@B 0.1%, L2@B 0.1% |
| walk_to_workbench->place_furnace | L4_detected@B 1.9% | L4@B 1.5%, L4_detected@B 0.3%, L1@B 0.2% | L4_detected@B 1.1%, L4@B 0.8%, L1@B 0.5% | L4_detected@B 1.9% |
| walk_to_workbench->make_stone_pickaxe | - | L1@B 14.7%, L3_early@B 3.4% | - | - |
| walk_to_workbench->make_stone_sword | L4_detected@B 0.3% | L3_early@B 22.5%, L4@B 0.3%, L3_late@B 0.2% | L4@B 0.3% | L4@B 0.3% |
| walk_to_workbench->make_iron_pickaxe | L4_detected@B 97.0% | L4_detected@B 54.2%, L4@B 42.8%, L1@B 1.1% | L4_detected@B 54.4%, L4@B 42.6%, L1@B 0.3% | L4_detected@B 96.9%, L4@B 0.2% |
| make_stone_pickaxe->place_furnace | L4_detected@B 2.8% | L4@B 1.4%, L1@B 1.3%, L4_detected@B 0.3% | L4@B 1.4%, L4_detected@B 1.4%, L1@B 1.3% | L4_detected@B 2.8% |
| mine_iron->mine_coal | L4_detected@B 0.2% | L1@B 0.2%, L4_detected@B 0.2% | L1@B 0.3%, L4_detected@B 0.2% | L4_detected@B 0.2% |
| mine_iron->place_furnace | L4_detected@B 4.2% | L4@B 3.0%, L4_detected@B 1.2%, L1@B 1.1% | L4@B 2.8%, L4_detected@B 1.4%, L1@B 1.0% | L4_detected@B 4.2% |
| mine_iron->make_iron_pickaxe | L4_detected@B 100.0% | L4_detected@B 70.1%, L4@B 29.9% | L4_detected@B 99.7%, L4@B 0.3% | L4_detected@B 100.0% |
| mine_iron->make_iron_sword | L4_detected@B 100.0% | L4_detected@B 83.4%, L4@B 16.6% | L4_detected@B 99.6%, L4@B 0.4% | L4_detected@B 100.0% |
