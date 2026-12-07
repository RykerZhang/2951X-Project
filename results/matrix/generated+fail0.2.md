# Experiment 1, composition matrix: generated+fail0.2

The matrix measures each handoff on its own: run skill A, and if it ends well, run skill B from where A stopped. We used 30 seeds. Per seed, A starts from up to 200 states inside its true I (per A in the full matrix, per pair in the chain version), and every model gets the same states. Cells are the mean ± standard deviation over the seeds.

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
| make_wood_pickaxe |  |  |  | · |  | 1.00 ± 0.00 | 0.96 ± 0.01 |  | 1.00 ± 0.00 |  |  |  |  |  |  |
| make_wood_sword |  |  |  |  | · |  |  |  |  |  |  |  |  |  |  |
| mine_coal |  |  |  |  |  | · | 0.83 ± 0.03 | 0.75 ± 0.03 |  | 1.00 ± 0.00 | 0.00 ± 0.01 |  | 0.32 ± 0.03 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| mine_stone |  |  |  |  |  | 0.71 ± 0.04 | · | 1.00 ± 0.00 |  | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |  |  |  |
| place_furnace |  |  |  |  |  | 0.89 ± 0.04 |  | · | 1.00 ± 0.00 |  | 0.08 ± 0.07 |  | 0.64 ± 0.05 | 0.50 ± 0.04 | 0.50 ± 0.04 |
| walk_to_mine |  |  |  |  |  |  | 0.94 ± 0.02 |  | · |  |  |  | 0.18 ± 0.03 |  |  |
| walk_to_workbench |  |  |  |  |  |  |  | 0.98 ± 0.01 |  | · | 1.00 ± 0.00 | 1.00 ± 0.01 |  | 0.03 ± 0.01 |  |
| make_stone_pickaxe |  |  |  |  |  | 1.00 ± 0.00 |  | 0.97 ± 0.01 |  |  | · |  | 1.00 ± 0.00 |  |  |
| make_stone_sword |  |  |  |  |  |  |  |  |  |  |  | · |  |  |  |
| mine_iron |  |  |  |  |  | 1.00 ± 0.01 |  | 0.96 ± 0.02 |  | 1.00 ± 0.00 |  |  | · | 0.00 ± 0.00 | 0.00 ± 0.00 |
| make_iron_pickaxe |  |  |  |  |  |  |  |  |  |  |  |  |  | · |  |
| make_iron_sword |  |  |  |  |  |  |  |  |  |  |  |  |  |  | · |

### n=5

| A \ B | get_wood | place_workbench | walk_to_base | make_wood_pickaxe | make_wood_sword | mine_coal | mine_stone | place_furnace | walk_to_mine | walk_to_workbench | make_stone_pickaxe | make_stone_sword | mine_iron | make_iron_pickaxe | make_iron_sword |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| get_wood | · | 1.00 ± 0.00 | 1.00 ± 0.00 |  |  |  |  |  |  |  |  |  |  |  |  |
| place_workbench |  | · |  | 0.82 ± 0.31 | 0.78 ± 0.35 |  |  |  |  |  |  |  |  |  |  |
| walk_to_base |  | 1.00 ± 0.00 | · |  |  |  |  |  |  |  |  |  |  |  |  |
| make_wood_pickaxe |  |  |  | · |  | 0.94 ± 0.22 | 0.93 ± 0.18 |  | 1.00 ± 0.00 |  |  |  |  |  |  |
| make_wood_sword |  |  |  |  | · |  |  |  |  |  |  |  |  |  |  |
| mine_coal |  |  |  |  |  | · | 0.68 ± 0.32 | 0.75 ± 0.03 |  | 1.00 ± 0.00 | 0.00 ± 0.01 |  | 0.32 ± 0.03 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| mine_stone |  |  |  |  |  | 0.54 ± 0.26 | · | 1.00 ± 0.00 |  | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |  |  |  |
| place_furnace |  |  |  |  |  | 0.78 ± 0.19 |  | · | 1.00 ± 0.00 |  | 0.07 ± 0.07 |  | 0.64 ± 0.05 | 0.46 ± 0.10 | 0.48 ± 0.06 |
| walk_to_mine |  |  |  |  |  |  | 0.92 ± 0.06 |  | · |  |  |  | 0.18 ± 0.03 |  |  |
| walk_to_workbench |  |  |  |  |  |  |  | 0.98 ± 0.02 |  | · | 0.88 ± 0.24 | 0.73 ± 0.27 |  | 0.02 ± 0.01 |  |
| make_stone_pickaxe |  |  |  |  |  | 0.98 ± 0.09 |  | 0.95 ± 0.05 |  |  | · |  | 1.00 ± 0.00 |  |  |
| make_stone_sword |  |  |  |  |  |  |  |  |  |  |  | · |  |  |  |
| mine_iron |  |  |  |  |  | 0.96 ± 0.18 |  | 0.94 ± 0.04 |  | 1.00 ± 0.00 |  |  | · | 0.00 ± 0.00 | 0.00 ± 0.00 |
| make_iron_pickaxe |  |  |  |  |  |  |  |  |  |  |  |  |  | · |  |
| make_iron_sword |  |  |  |  |  |  |  |  |  |  |  |  |  |  | · |

### n=20

| A \ B | get_wood | place_workbench | walk_to_base | make_wood_pickaxe | make_wood_sword | mine_coal | mine_stone | place_furnace | walk_to_mine | walk_to_workbench | make_stone_pickaxe | make_stone_sword | mine_iron | make_iron_pickaxe | make_iron_sword |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| get_wood | · | 1.00 ± 0.00 | 1.00 ± 0.00 |  |  |  |  |  |  |  |  |  |  |  |  |
| place_workbench |  | · |  | 0.97 ± 0.05 | 0.96 ± 0.10 |  |  |  |  |  |  |  |  |  |  |
| walk_to_base |  | 1.00 ± 0.00 | · |  |  |  |  |  |  |  |  |  |  |  |  |
| make_wood_pickaxe |  |  |  | · |  | 1.00 ± 0.00 | 0.94 ± 0.08 |  | 1.00 ± 0.00 |  |  |  |  |  |  |
| make_wood_sword |  |  |  |  | · |  |  |  |  |  |  |  |  |  |  |
| mine_coal |  |  |  |  |  | · | 0.59 ± 0.26 | 0.75 ± 0.03 |  | 1.00 ± 0.00 | 0.00 ± 0.01 |  | 0.32 ± 0.03 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| mine_stone |  |  |  |  |  | 0.64 ± 0.11 | · | 1.00 ± 0.01 |  | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |  |  |  |
| place_furnace |  |  |  |  |  | 0.84 ± 0.13 |  | · | 1.00 ± 0.00 |  | 0.07 ± 0.07 |  | 0.65 ± 0.05 | 0.50 ± 0.04 | 0.49 ± 0.05 |
| walk_to_mine |  |  |  |  |  |  | 0.88 ± 0.14 |  | · |  |  |  | 0.18 ± 0.03 |  |  |
| walk_to_workbench |  |  |  |  |  |  |  | 0.98 ± 0.01 |  | · | 0.99 ± 0.02 | 1.00 ± 0.01 |  | 0.03 ± 0.01 |  |
| make_stone_pickaxe |  |  |  |  |  | 1.00 ± 0.02 |  | 0.96 ± 0.05 |  |  | · |  | 1.00 ± 0.00 |  |  |
| make_stone_sword |  |  |  |  |  |  |  |  |  |  |  | · |  |  |  |
| mine_iron |  |  |  |  |  | 1.00 ± 0.01 |  | 0.95 ± 0.04 |  | 1.00 ± 0.00 |  |  | · | 0.00 ± 0.00 | 0.00 ± 0.00 |
| make_iron_pickaxe |  |  |  |  |  |  |  |  |  |  |  |  |  | · |  |
| make_iron_sword |  |  |  |  |  |  |  |  |  |  |  |  |  |  | · |

### n=200

| A \ B | get_wood | place_workbench | walk_to_base | make_wood_pickaxe | make_wood_sword | mine_coal | mine_stone | place_furnace | walk_to_mine | walk_to_workbench | make_stone_pickaxe | make_stone_sword | mine_iron | make_iron_pickaxe | make_iron_sword |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| get_wood | · | 1.00 ± 0.00 | 1.00 ± 0.00 |  |  |  |  |  |  |  |  |  |  |  |  |
| place_workbench |  | · |  | 0.99 ± 0.01 | 0.98 ± 0.01 |  |  |  |  |  |  |  |  |  |  |
| walk_to_base |  | 1.00 ± 0.00 | · |  |  |  |  |  |  |  |  |  |  |  |  |
| make_wood_pickaxe |  |  |  | · |  | 1.00 ± 0.00 | 0.96 ± 0.01 |  | 1.00 ± 0.00 |  |  |  |  |  |  |
| make_wood_sword |  |  |  |  | · |  |  |  |  |  |  |  |  |  |  |
| mine_coal |  |  |  |  |  | · | 0.46 ± 0.12 | 0.75 ± 0.03 |  | 1.00 ± 0.00 | 0.00 ± 0.01 |  | 0.32 ± 0.03 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| mine_stone |  |  |  |  |  | 0.68 ± 0.07 | · | 1.00 ± 0.00 |  | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |  |  |  |
| place_furnace |  |  |  |  |  | 0.87 ± 0.05 |  | · | 1.00 ± 0.00 |  | 0.08 ± 0.07 |  | 0.64 ± 0.05 | 0.50 ± 0.04 | 0.50 ± 0.04 |
| walk_to_mine |  |  |  |  |  |  | 0.92 ± 0.04 |  | · |  |  |  | 0.18 ± 0.02 |  |  |
| walk_to_workbench |  |  |  |  |  |  |  | 0.98 ± 0.01 |  | · | 1.00 ± 0.00 | 0.99 ± 0.01 |  | 0.03 ± 0.01 |  |
| make_stone_pickaxe |  |  |  |  |  | 1.00 ± 0.00 |  | 0.97 ± 0.01 |  |  | · |  | 1.00 ± 0.00 |  |  |
| make_stone_sword |  |  |  |  |  |  |  |  |  |  |  | · |  |  |  |
| mine_iron |  |  |  |  |  | 0.99 ± 0.01 |  | 0.96 ± 0.02 |  | 1.00 ± 0.00 |  |  | · | 0.00 ± 0.00 | 0.00 ± 0.00 |
| make_iron_pickaxe |  |  |  |  |  |  |  |  |  |  |  |  |  | · |  |
| make_iron_sword |  |  |  |  |  |  |  |  |  |  |  |  |  |  | · |

## Full matrix: P(A ok), A started inside its true I

| A | true | n=5 | n=20 | n=200 |
|---|---|---|---|---|
| get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_base | 1.00 ± 0.00 | 0.95 ± 0.11 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_pickaxe | 1.00 ± 0.00 | 0.91 ± 0.25 | 0.99 ± 0.02 | 1.00 ± 0.00 |
| mine_coal | 0.96 ± 0.01 | 0.96 ± 0.01 | 0.96 ± 0.01 | 0.96 ± 0.01 |
| mine_stone | 0.92 ± 0.02 | 0.92 ± 0.02 | 0.92 ± 0.02 | 0.92 ± 0.02 |
| place_furnace | 1.00 ± 0.00 | 1.00 ± 0.01 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_pickaxe | 1.00 ± 0.00 | 0.96 ± 0.07 | 0.99 ± 0.03 | 1.00 ± 0.00 |
| mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |

## Chain pairs: chain version vs full matrix, P(B ok | A ok)

The same pair under two start distributions for A: the states A meets inside a chain (chain), and any use of A (full).

| A -> B | true chain | true full | n=5 chain | n=5 full | n=20 chain | n=20 full | n=200 chain | n=200 full |
|---|---|---|---|---|---|---|---|---|
| v1:get_wood->walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:walk_to_base->place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:place_workbench->make_wood_pickaxe | 1.00 ± 0.00 | 0.98 ± 0.01 | 0.83 ± 0.38 | 0.82 ± 0.31 | 1.00 ± 0.00 | 0.97 ± 0.05 | 1.00 ± 0.00 | 0.99 ± 0.01 |
| v1:make_wood_pickaxe->walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:walk_to_mine->mine_stone | 0.97 ± 0.01 | 0.94 ± 0.02 | 0.97 ± 0.01 | 0.92 ± 0.06 | 0.93 ± 0.14 | 0.88 ± 0.14 | 0.97 ± 0.01 | 0.92 ± 0.04 |
| v1:mine_stone->walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:walk_to_workbench->make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.88 ± 0.24 | 0.88 ± 0.24 | 1.00 ± 0.00 | 0.99 ± 0.02 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:make_stone_pickaxe->place_furnace | 1.00 ± 0.00 | 0.97 ± 0.01 | 1.00 ± 0.00 | 0.95 ± 0.05 | 1.00 ± 0.00 | 0.96 ± 0.05 | 1.00 ± 0.00 | 0.97 ± 0.01 |
| v1:mine_stone->mine_coal | 0.69 ± 0.03 | 0.71 ± 0.04 | 0.52 ± 0.25 | 0.54 ± 0.26 | 0.63 ± 0.11 | 0.64 ± 0.11 | 0.66 ± 0.06 | 0.68 ± 0.07 |
| v1:mine_coal->walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:place_furnace->walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:walk_to_mine->mine_iron | 1.00 ± 0.00 | 0.18 ± 0.03 | 1.00 ± 0.00 | 0.18 ± 0.03 | 1.00 ± 0.00 | 0.18 ± 0.03 | 1.00 ± 0.00 | 0.18 ± 0.02 |
| v1:mine_iron->walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:walk_to_workbench->make_iron_pickaxe | 0.75 ± 0.03 | 0.03 ± 0.01 | 0.62 ± 0.25 | 0.02 ± 0.01 | 0.75 ± 0.03 | 0.03 ± 0.01 | 0.75 ± 0.03 | 0.03 ± 0.01 |
| moves:get_wood->place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:place_workbench->make_wood_pickaxe | 1.00 ± 0.00 | 0.98 ± 0.01 | 0.90 ± 0.31 | 0.82 ± 0.31 | 1.00 ± 0.00 | 0.97 ± 0.05 | 1.00 ± 0.00 | 0.99 ± 0.01 |
| moves:make_wood_pickaxe->mine_stone | 0.97 ± 0.01 | 0.96 ± 0.01 | 0.93 ± 0.18 | 0.93 ± 0.18 | 0.97 ± 0.01 | 0.94 ± 0.08 | 0.97 ± 0.01 | 0.96 ± 0.01 |
| moves:mine_stone->walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:walk_to_workbench->make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.91 ± 0.24 | 0.88 ± 0.24 | 1.00 ± 0.00 | 0.99 ± 0.02 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:make_stone_pickaxe->mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.14 | 0.98 ± 0.09 | 1.00 ± 0.00 | 1.00 ± 0.02 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_coal->mine_iron | 1.00 ± 0.00 | 0.32 ± 0.03 | 1.00 ± 0.00 | 0.32 ± 0.03 | 1.00 ± 0.00 | 0.32 ± 0.03 | 1.00 ± 0.00 | 0.32 ± 0.03 |
| moves:mine_iron->walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:walk_to_workbench->place_furnace | 1.00 ± 0.00 | 0.98 ± 0.01 | 1.00 ± 0.00 | 0.98 ± 0.02 | 1.00 ± 0.00 | 0.98 ± 0.01 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves:place_furnace->make_iron_pickaxe | 1.00 ± 0.01 | 0.50 ± 0.04 | 0.93 ± 0.19 | 0.46 ± 0.10 | 1.00 ± 0.01 | 0.50 ± 0.04 | 1.00 ± 0.01 | 0.50 ± 0.04 |
| moves:make_stone_pickaxe->mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_iron->mine_coal | 1.00 ± 0.00 | 1.00 ± 0.01 | 0.96 ± 0.18 | 0.96 ± 0.18 | 1.00 ± 0.00 | 1.00 ± 0.01 | 1.00 ± 0.01 | 0.99 ± 0.01 |
| moves:mine_coal->walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_stone->mine_coal | 0.69 ± 0.03 | 0.71 ± 0.04 | 0.52 ± 0.25 | 0.54 ± 0.26 | 0.63 ± 0.11 | 0.64 ± 0.11 | 0.66 ± 0.06 | 0.68 ± 0.07 |
| moves:make_wood_pickaxe->mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.93 ± 0.26 | 0.94 ± 0.22 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_coal->mine_stone | 0.66 ± 0.03 | 0.83 ± 0.03 | 0.55 ± 0.25 | 0.68 ± 0.32 | 0.55 ± 0.20 | 0.59 ± 0.26 | 0.61 ± 0.07 | 0.46 ± 0.12 |
| moves:mine_stone->place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.01 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:place_workbench->make_wood_sword | 1.00 ± 0.00 | 0.98 ± 0.01 | 0.87 ± 0.35 | 0.78 ± 0.35 | 1.00 ± 0.00 | 0.96 ± 0.10 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves:walk_to_workbench->make_stone_sword | 1.00 ± 0.00 | 1.00 ± 0.01 | 0.97 ± 0.13 | 0.73 ± 0.27 | 1.00 ± 0.00 | 1.00 ± 0.01 | 1.00 ± 0.00 | 0.99 ± 0.01 |
| moves:place_furnace->make_iron_sword | 1.00 ± 0.01 | 0.50 ± 0.04 | 0.98 ± 0.07 | 0.48 ± 0.06 | 0.99 ± 0.05 | 0.49 ± 0.05 | 1.00 ± 0.01 | 0.50 ± 0.04 |

## Chain version: P(A ok), A started inside its true I

| A -> B | true | n=5 | n=20 | n=200 |
|---|---|---|---|---|
| v1:get_wood->walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:walk_to_base->place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:place_workbench->make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:make_wood_pickaxe->walk_to_mine | 1.00 ± 0.00 | 0.93 ± 0.25 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:walk_to_mine->mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:mine_stone->walk_to_workbench | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.97 ± 0.01 |
| v1:walk_to_workbench->make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:make_stone_pickaxe->place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:mine_stone->mine_coal | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.97 ± 0.01 |
| v1:mine_coal->walk_to_workbench | 0.85 ± 0.03 | 0.85 ± 0.03 | 0.85 ± 0.03 | 0.85 ± 0.03 |
| v1:place_furnace->walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:walk_to_mine->mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:mine_iron->walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:walk_to_workbench->make_iron_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:get_wood->place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:place_workbench->make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:make_wood_pickaxe->mine_stone | 1.00 ± 0.00 | 0.93 ± 0.25 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_stone->walk_to_workbench | 0.90 ± 0.02 | 0.90 ± 0.02 | 0.90 ± 0.02 | 0.90 ± 0.02 |
| moves:walk_to_workbench->make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:make_stone_pickaxe->mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_coal->mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_iron->walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:walk_to_workbench->place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:place_furnace->make_iron_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:make_stone_pickaxe->mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_iron->mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_coal->walk_to_workbench | 0.93 ± 0.02 | 0.93 ± 0.02 | 0.93 ± 0.02 | 0.93 ± 0.02 |
| moves:mine_stone->mine_coal | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.97 ± 0.01 | 0.97 ± 0.01 |
| moves:make_wood_pickaxe->mine_coal | 1.00 ± 0.00 | 0.93 ± 0.25 | 1.00 ± 0.00 | 1.00 ± 0.00 |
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
| v1:place_workbench->make_wood_pickaxe | - | L1@B 16.7% | - | - |
| v1:make_wood_pickaxe->walk_to_mine | - | - | - | - |
| v1:walk_to_mine->mine_stone | L2@B 3.5% | L2@B 3.5% | L1@B 4.0%, L2@B 3.3%, L2_detected@B 0.2% | L2@B 3.5% |
| v1:mine_stone->walk_to_workbench | - | - | - | - |
| v1:walk_to_workbench->make_stone_pickaxe | - | L1@B 12.1% | - | - |
| v1:make_stone_pickaxe->place_furnace | - | - | - | - |
| v1:mine_stone->mine_coal | L4_detected@B 18.8%, L2@B 12.4% | L1@B 16.6%, L4@B 11.4%, L2@B 8.8%, L4_detected@B 7.4%, L2_detected@B 3.6% | L4_detected@B 16.7%, L2@B 9.0%, L1@B 6.2%, L2_detected@B 3.4%, L4@B 2.1% | L4_detected@B 18.8%, L2@B 10.9%, L1@B 2.4%, L2_detected@B 1.4% |
| v1:mine_coal->walk_to_workbench | - | - | - | - |
| v1:place_furnace->walk_to_mine | - | - | - | - |
| v1:walk_to_mine->mine_iron | - | - | - | - |
| v1:mine_iron->walk_to_workbench | - | - | - | - |
| v1:walk_to_workbench->make_iron_pickaxe | L4_detected@B 25.2% | L4@B 12.9%, L4_detected@B 12.4%, L1@B 12.3% | L4_detected@B 18.4%, L4@B 6.9% | L4_detected@B 25.2% |
| moves:get_wood->place_workbench | - | - | - | - |
| moves:place_workbench->make_wood_pickaxe | - | L1@B 10.0% | - | - |
| moves:make_wood_pickaxe->mine_stone | L2@B 3.5% | L1@B 3.4%, L2@B 3.4%, L2_detected@B 0.1% | L2@B 3.5% | L2@B 3.5% |
| moves:mine_stone->walk_to_workbench | - | - | - | - |
| moves:walk_to_workbench->make_stone_pickaxe | - | L1@B 9.3% | - | - |
| moves:make_stone_pickaxe->mine_coal | - | L1@B 2.6% | - | - |
| moves:mine_coal->mine_iron | L2@B 0.1% | L2@B 0.1% | L2@B 0.1% | L2@B 0.1% |
| moves:mine_iron->walk_to_workbench | - | - | - | - |
| moves:walk_to_workbench->place_furnace | - | - | - | - |
| moves:place_furnace->make_iron_pickaxe | L4_detected@B 0.4% | L1@B 7.0%, L4@B 0.3%, L4_detected@B 0.1% | L4_detected@B 0.2%, L4@B 0.1% | L4_detected@B 0.4% |
| moves:make_stone_pickaxe->mine_iron | - | - | - | - |
| moves:mine_iron->mine_coal | L2@B 0.1% | L1@B 3.7%, L2@B 0.1%, L2_detected@B 0.0% | L2@B 0.1% | L2@B 0.1%, L1@B 0.1% |
| moves:mine_coal->walk_to_workbench | - | - | - | - |
| moves:mine_stone->mine_coal | L4_detected@B 18.8%, L2@B 12.4% | L1@B 16.6%, L4@B 11.4%, L2@B 8.8%, L4_detected@B 7.4%, L2_detected@B 3.6% | L4_detected@B 16.7%, L2@B 9.0%, L1@B 6.2%, L2_detected@B 3.4%, L4@B 2.1% | L4_detected@B 18.8%, L2@B 10.9%, L1@B 2.4%, L2_detected@B 1.4% |
| moves:make_wood_pickaxe->mine_coal | - | L1@B 7.1% | - | - |
| moves:mine_coal->mine_stone | L2@B 30.5%, L4_detected@B 3.1% | L2@B 24.9%, L1@B 11.6%, L2_detected@B 5.7%, L4@B 2.5%, L4_detected@B 0.6% | L2@B 23.3%, L1@B 11.1%, L2_detected@B 7.2%, L4@B 1.6%, L4_detected@B 1.5% | L2@B 23.4%, L2_detected@B 7.1%, L1@B 5.1%, L4_detected@B 2.5%, L4@B 0.5% |
| moves:mine_stone->place_furnace | - | - | - | - |
| moves:place_workbench->make_wood_sword | - | L1@B 13.3% | - | - |
| moves:walk_to_workbench->make_stone_sword | - | L1@B 2.6% | - | - |
| moves:place_furnace->make_iron_sword | L4_detected@B 0.4% | L1@B 1.9%, L4@B 0.3%, L4_detected@B 0.1% | L1@B 1.0%, L4@B 0.3%, L4_detected@B 0.2% | L4_detected@B 0.4%, L1@B 0.0% |

## Full matrix: why the pair failed although A ended well

Share of the runs in which B was tried, summed over the seeds. Pairs that never failed are left out.

| A -> B | true | n=5 | n=20 | n=200 |
|---|---|---|---|---|
| get_wood->walk_to_base | - | L3_early@B 0.2% | - | - |
| place_workbench->make_wood_pickaxe | L4_detected@B 1.5% | L1@B 17.2%, L4_detected@B 0.9%, L4@B 0.2%, L3_early@B 0.0% | L1@B 1.4%, L4_detected@B 1.2%, L4@B 0.0% | L4_detected@B 1.5% |
| place_workbench->make_wood_sword | L4_detected@B 1.6% | L1@B 21.1%, L4_detected@B 0.8%, L4@B 0.2%, L3_early@B 0.1% | L1@B 2.9%, L4_detected@B 1.1%, L4@B 0.0%, L3_early@B 0.0% | L4_detected@B 1.5% |
| make_wood_pickaxe->mine_coal | L4_detected@B 0.1%, L2@B 0.1% | L1@B 6.1%, L2@B 0.0%, L2_detected@B 0.0% | L2@B 0.1%, L4_detected@B 0.0% | L2@B 0.1%, L4_detected@B 0.0%, L1@B 0.0% |
| make_wood_pickaxe->mine_stone | L2@B 3.7%, L4_detected@B 0.0% | L2@B 3.5%, L1@B 3.2%, L2_detected@B 0.2% | L2@B 3.4%, L1@B 2.2%, L2_detected@B 0.2% | L2@B 3.6%, L1@B 0.2%, L2_detected@B 0.0% |
| mine_coal->mine_stone | L2@B 11.5%, L4_detected@B 5.3% | L1@B 15.0%, L2@B 8.9%, L4@B 4.3%, L2_detected@B 2.6%, L4_detected@B 1.0% | L1@B 24.7%, L2@B 8.7%, L4_detected@B 2.8%, L2_detected@B 2.8%, L4@B 2.5% | L1@B 37.2%, L2@B 8.1%, L4_detected@B 5.1%, L2_detected@B 3.4%, L4@B 0.2% |
| mine_coal->place_furnace | L4_detected@B 24.8% | L4@B 21.3%, L4_detected@B 3.5%, L1@B 0.3% | L4@B 12.7%, L4_detected@B 12.1%, L1@B 0.3% | L4_detected@B 24.8% |
| mine_coal->make_stone_pickaxe | L4_detected@B 99.5% | L4_detected@B 75.3%, L4@B 24.2%, L1@B 0.1% | L4_detected@B 99.3%, L4@B 0.2% | L4_detected@B 99.4%, L4@B 0.1% |
| mine_coal->mine_iron | L4_detected@B 67.7%, L2@B 0.1% | L4@B 67.5%, L4_detected@B 0.1%, L1@B 0.1%, L2@B 0.1% | L4@B 65.4%, L4_detected@B 2.3%, L2@B 0.1% | L4@B 54.4%, L4_detected@B 13.3%, L2@B 0.1%, L1@B 0.0% |
| mine_coal->make_iron_pickaxe | L4_detected@B 100.0% | L4_detected@B 66.2%, L4@B 33.8% | L4_detected@B 99.5%, L4@B 0.5% | L4_detected@B 100.0% |
| mine_coal->make_iron_sword | L4_detected@B 100.0% | L4_detected@B 76.0%, L4@B 24.0% | L4_detected@B 99.5%, L4@B 0.5% | L4_detected@B 100.0% |
| mine_stone->mine_coal | L4_detected@B 17.7%, L2@B 11.4% | L1@B 16.8%, L4@B 10.6%, L2@B 7.7%, L4_detected@B 7.2%, L2_detected@B 3.7% | L4_detected@B 15.8%, L2@B 8.4%, L1@B 6.9%, L2_detected@B 3.1%, L4@B 1.9% | L4_detected@B 17.7%, L2@B 10.2%, L1@B 2.9%, L2_detected@B 1.3% |
| mine_stone->place_furnace | - | - | L1@B 0.1% | - |
| mine_stone->make_stone_pickaxe | L4_detected@B 99.6% | L4_detected@B 73.1%, L4@B 26.6%, L1@B 0.0% | L4_detected@B 99.6% | L4_detected@B 99.6% |
| mine_stone->make_stone_sword | L4_detected@B 99.6% | L4_detected@B 70.7%, L4@B 29.0%, L1@B 0.1% | L4_detected@B 99.6% | L4_detected@B 99.6% |
| place_furnace->mine_coal | L4_detected@B 8.0%, L2@B 3.4% | L1@B 10.4%, L4@B 4.4%, L4_detected@B 3.6%, L2@B 2.1%, L2_detected@B 1.3% | L4_detected@B 7.4%, L1@B 4.0%, L2@B 2.4%, L2_detected@B 1.0%, L4@B 0.5% | L4_detected@B 8.0%, L2@B 2.9%, L1@B 1.9%, L2_detected@B 0.5% |
| place_furnace->make_stone_pickaxe | L4_detected@B 92.1% | L4_detected@B 66.1%, L4@B 26.0%, L1@B 0.4%, L3_early@B 0.2%, L3_late@B 0.2% | L4_detected@B 92.0%, L3_early@B 0.5% | L4_detected@B 92.1% |
| place_furnace->mine_iron | L4_detected@B 35.4%, L2@B 0.1% | L4@B 35.2%, L1@B 0.1%, L4_detected@B 0.1%, L2@B 0.1% | L4@B 33.5%, L4_detected@B 1.9%, L2@B 0.1% | L4@B 28.4%, L4_detected@B 7.0%, L1@B 0.2%, L2@B 0.1% |
| place_furnace->make_iron_pickaxe | L4_detected@B 49.7% | L4@B 36.7%, L4_detected@B 12.8%, L1@B 3.9%, L3_early@B 0.6% | L4_detected@B 26.0%, L4@B 23.6%, L3_early@B 0.0% | L4_detected@B 43.8%, L4@B 5.9% |
| place_furnace->make_iron_sword | L4_detected@B 49.7% | L4@B 34.5%, L4_detected@B 15.0%, L1@B 1.6%, L3_early@B 0.7%, L3_late@B 0.2% | L4_detected@B 24.8%, L4@B 24.7%, L1@B 1.3% | L4_detected@B 43.8%, L4@B 5.9%, L1@B 0.0% |
| walk_to_mine->mine_stone | L2@B 5.0%, L4_detected@B 0.8% | L2@B 4.5%, L1@B 2.5%, L4@B 0.7%, L2_detected@B 0.4%, L4_detected@B 0.1% | L1@B 5.8%, L2@B 4.3%, L2_detected@B 0.7%, L4@B 0.4%, L4_detected@B 0.4% | L2@B 4.4%, L1@B 2.6%, L4_detected@B 0.7%, L2_detected@B 0.5%, L4@B 0.1% |
| walk_to_mine->mine_iron | L4_detected@B 81.7%, L2@B 0.1% | L4@B 81.5%, L4_detected@B 0.2%, L2@B 0.1%, L1@B 0.0% | L4@B 81.5%, L4_detected@B 0.3%, L2@B 0.1%, L2_detected@B 0.0% | L4@B 80.2%, L4_detected@B 1.5%, L2@B 0.1%, L1@B 0.1% |
| walk_to_workbench->place_furnace | L4_detected@B 1.8% | L4@B 1.5%, L1@B 0.4%, L4_detected@B 0.2% | L4_detected@B 1.0%, L4@B 0.8%, L1@B 0.2% | L4_detected@B 1.8% |
| walk_to_workbench->make_stone_pickaxe | L4_detected@B 0.1% | L1@B 10.3%, L3_early@B 0.9%, L4@B 0.1%, L3_late@B 0.1% | L3_early@B 0.4%, L4@B 0.1% | L4@B 0.1%, L4_detected@B 0.1% |
| walk_to_workbench->make_stone_sword | L4_detected@B 0.5% | L3_early@B 16.0%, L1@B 10.0%, L4@B 0.5%, L3_late@B 0.2%, L4_detected@B 0.0% | L4@B 0.5% | L4@B 0.5%, L1@B 0.2%, L4_detected@B 0.0% |
| walk_to_workbench->make_iron_pickaxe | L4_detected@B 97.4% | L4@B 52.9%, L4_detected@B 44.5%, L1@B 0.5%, L3_early@B 0.1% | L4_detected@B 79.3%, L4@B 18.1%, L1@B 0.0% | L4_detected@B 97.2%, L4@B 0.2% |
| make_stone_pickaxe->mine_coal | - | L1@B 1.9% | L1@B 0.4% | - |
| make_stone_pickaxe->place_furnace | L4_detected@B 2.7% | L1@B 2.2%, L4@B 2.2%, L4_detected@B 0.3%, L3_late@A 0.3% | L1@B 1.6%, L4_detected@B 1.4%, L4@B 1.3% | L4_detected@B 2.7% |
| mine_iron->mine_coal | L4_detected@B 0.2%, L2@B 0.2% | L1@B 3.8%, L4@B 0.2%, L2_detected@B 0.1%, L2@B 0.1% | L4_detected@B 0.2%, L2_detected@B 0.1%, L1@B 0.1%, L2@B 0.1% | L1@B 0.3%, L4_detected@B 0.2%, L2_detected@B 0.1%, L2@B 0.1% |
| mine_iron->place_furnace | L4_detected@B 4.1% | L4@B 3.6%, L1@B 1.8%, L4_detected@B 0.5% | L4@B 2.3%, L4_detected@B 1.9%, L1@B 1.3% | L4_detected@B 4.1% |
| mine_iron->make_iron_pickaxe | L4_detected@B 100.0% | L4_detected@B 65.3%, L4@B 34.7% | L4_detected@B 99.8%, L4@B 0.2% | L4_detected@B 100.0% |
| mine_iron->make_iron_sword | L4_detected@B 100.0% | L4_detected@B 72.7%, L4@B 27.3% | L4_detected@B 99.7%, L4@B 0.3% | L4_detected@B 100.0% |
