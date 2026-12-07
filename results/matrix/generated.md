# Experiment 1, composition matrix: generated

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
| make_wood_pickaxe |  |  |  | · |  | 1.00 ± 0.00 | 1.00 ± 0.00 |  | 1.00 ± 0.00 |  |  |  |  |  |  |
| make_wood_sword |  |  |  |  | · |  |  |  |  |  |  |  |  |  |  |
| mine_coal |  |  |  |  |  | · | 0.95 ± 0.02 | 0.78 ± 0.03 |  | 1.00 ± 0.00 | 0.01 ± 0.01 |  | 0.28 ± 0.03 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| mine_stone |  |  |  |  |  | 1.00 ± 0.00 | · | 1.00 ± 0.00 |  | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |  |  |  |
| place_furnace |  |  |  |  |  | 1.00 ± 0.00 |  | · | 1.00 ± 0.00 |  | 0.08 ± 0.07 |  | 0.65 ± 0.06 | 0.53 ± 0.04 | 0.53 ± 0.04 |
| walk_to_mine |  |  |  |  |  |  | 1.00 ± 0.00 |  | · |  |  |  | 0.18 ± 0.03 |  |  |
| walk_to_workbench |  |  |  |  |  |  |  | 1.00 ± 0.00 |  | · | 1.00 ± 0.00 | 1.00 ± 0.00 |  | 0.03 ± 0.01 |  |
| make_stone_pickaxe |  |  |  |  |  | 1.00 ± 0.00 |  | 1.00 ± 0.00 |  |  | · |  | 1.00 ± 0.00 |  |  |
| make_stone_sword |  |  |  |  |  |  |  |  |  |  |  | · |  |  |  |
| mine_iron |  |  |  |  |  | 1.00 ± 0.00 |  | 1.00 ± 0.00 |  | 1.00 ± 0.00 |  |  | · | 0.00 ± 0.00 | 0.00 ± 0.00 |
| make_iron_pickaxe |  |  |  |  |  |  |  |  |  |  |  |  |  | · |  |
| make_iron_sword |  |  |  |  |  |  |  |  |  |  |  |  |  |  | · |

### n=5

| A \ B | get_wood | place_workbench | walk_to_base | make_wood_pickaxe | make_wood_sword | mine_coal | mine_stone | place_furnace | walk_to_mine | walk_to_workbench | make_stone_pickaxe | make_stone_sword | mine_iron | make_iron_pickaxe | make_iron_sword |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| get_wood | · | 1.00 ± 0.00 | 1.00 ± 0.00 |  |  |  |  |  |  |  |  |  |  |  |  |
| place_workbench |  | · |  | 0.82 ± 0.31 | 0.78 ± 0.35 |  |  |  |  |  |  |  |  |  |  |
| walk_to_base |  | 1.00 ± 0.00 | · |  |  |  |  |  |  |  |  |  |  |  |  |
| make_wood_pickaxe |  |  |  | · |  | 1.00 ± 0.00 | 1.00 ± 0.00 |  | 1.00 ± 0.00 |  |  |  |  |  |  |
| make_wood_sword |  |  |  |  | · |  |  |  |  |  |  |  |  |  |  |
| mine_coal |  |  |  |  |  | · | 0.91 ± 0.12 | 0.77 ± 0.07 |  | 1.00 ± 0.00 | 0.00 ± 0.01 |  | 0.25 ± 0.10 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| mine_stone |  |  |  |  |  | 0.96 ± 0.18 | · | 1.00 ± 0.00 |  | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |  |  |  |
| place_furnace |  |  |  |  |  | 0.98 ± 0.13 |  | · | 1.00 ± 0.00 |  | 0.07 ± 0.07 |  | 0.64 ± 0.06 | 0.51 ± 0.07 | 0.50 ± 0.08 |
| walk_to_mine |  |  |  |  |  |  | 0.99 ± 0.03 |  | · |  |  |  | 0.18 ± 0.02 |  |  |
| walk_to_workbench |  |  |  |  |  |  |  | 1.00 ± 0.00 |  | · | 0.89 ± 0.22 | 0.82 ± 0.24 |  | 0.03 ± 0.01 |  |
| make_stone_pickaxe |  |  |  |  |  | 1.00 ± 0.00 |  | 1.00 ± 0.01 |  |  | · |  | 1.00 ± 0.00 |  |  |
| make_stone_sword |  |  |  |  |  |  |  |  |  |  |  | · |  |  |  |
| mine_iron |  |  |  |  |  | 0.97 ± 0.18 |  | 1.00 ± 0.00 |  | 1.00 ± 0.00 |  |  | · | 0.00 ± 0.00 | 0.00 ± 0.00 |
| make_iron_pickaxe |  |  |  |  |  |  |  |  |  |  |  |  |  | · |  |
| make_iron_sword |  |  |  |  |  |  |  |  |  |  |  |  |  |  | · |

### n=20

| A \ B | get_wood | place_workbench | walk_to_base | make_wood_pickaxe | make_wood_sword | mine_coal | mine_stone | place_furnace | walk_to_mine | walk_to_workbench | make_stone_pickaxe | make_stone_sword | mine_iron | make_iron_pickaxe | make_iron_sword |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| get_wood | · | 1.00 ± 0.00 | 1.00 ± 0.00 |  |  |  |  |  |  |  |  |  |  |  |  |
| place_workbench |  | · |  | 0.97 ± 0.05 | 0.96 ± 0.10 |  |  |  |  |  |  |  |  |  |  |
| walk_to_base |  | 1.00 ± 0.00 | · |  |  |  |  |  |  |  |  |  |  |  |  |
| make_wood_pickaxe |  |  |  | · |  | 1.00 ± 0.00 | 1.00 ± 0.00 |  | 1.00 ± 0.00 |  |  |  |  |  |  |
| make_wood_sword |  |  |  |  | · |  |  |  |  |  |  |  |  |  |  |
| mine_coal |  |  |  |  |  | · | 0.95 ± 0.02 | 0.78 ± 0.03 |  | 1.00 ± 0.00 | 0.01 ± 0.01 |  | 0.28 ± 0.03 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| mine_stone |  |  |  |  |  | 1.00 ± 0.00 | · | 1.00 ± 0.00 |  | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |  |  |  |
| place_furnace |  |  |  |  |  | 1.00 ± 0.00 |  | · | 1.00 ± 0.00 |  | 0.07 ± 0.07 |  | 0.65 ± 0.06 | 0.53 ± 0.04 | 0.53 ± 0.04 |
| walk_to_mine |  |  |  |  |  |  | 1.00 ± 0.00 |  | · |  |  |  | 0.18 ± 0.03 |  |  |
| walk_to_workbench |  |  |  |  |  |  |  | 1.00 ± 0.00 |  | · | 1.00 ± 0.02 | 0.96 ± 0.12 |  | 0.03 ± 0.01 |  |
| make_stone_pickaxe |  |  |  |  |  | 1.00 ± 0.00 |  | 1.00 ± 0.00 |  |  | · |  | 1.00 ± 0.00 |  |  |
| make_stone_sword |  |  |  |  |  |  |  |  |  |  |  | · |  |  |  |
| mine_iron |  |  |  |  |  | 1.00 ± 0.00 |  | 1.00 ± 0.00 |  | 1.00 ± 0.00 |  |  | · | 0.00 ± 0.00 | 0.00 ± 0.00 |
| make_iron_pickaxe |  |  |  |  |  |  |  |  |  |  |  |  |  | · |  |
| make_iron_sword |  |  |  |  |  |  |  |  |  |  |  |  |  |  | · |

### n=200

| A \ B | get_wood | place_workbench | walk_to_base | make_wood_pickaxe | make_wood_sword | mine_coal | mine_stone | place_furnace | walk_to_mine | walk_to_workbench | make_stone_pickaxe | make_stone_sword | mine_iron | make_iron_pickaxe | make_iron_sword |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| get_wood | · | 1.00 ± 0.00 | 1.00 ± 0.00 |  |  |  |  |  |  |  |  |  |  |  |  |
| place_workbench |  | · |  | 0.99 ± 0.01 | 0.98 ± 0.01 |  |  |  |  |  |  |  |  |  |  |
| walk_to_base |  | 1.00 ± 0.00 | · |  |  |  |  |  |  |  |  |  |  |  |  |
| make_wood_pickaxe |  |  |  | · |  | 1.00 ± 0.00 | 1.00 ± 0.00 |  | 1.00 ± 0.00 |  |  |  |  |  |  |
| make_wood_sword |  |  |  |  | · |  |  |  |  |  |  |  |  |  |  |
| mine_coal |  |  |  |  |  | · | 0.95 ± 0.02 | 0.78 ± 0.03 |  | 1.00 ± 0.00 | 0.01 ± 0.01 |  | 0.28 ± 0.03 | 0.00 ± 0.00 | 0.00 ± 0.00 |
| mine_stone |  |  |  |  |  | 1.00 ± 0.00 | · | 1.00 ± 0.00 |  | 1.00 ± 0.00 | 0.00 ± 0.00 | 0.00 ± 0.00 |  |  |  |
| place_furnace |  |  |  |  |  | 1.00 ± 0.00 |  | · | 1.00 ± 0.00 |  | 0.08 ± 0.07 |  | 0.65 ± 0.06 | 0.53 ± 0.04 | 0.53 ± 0.04 |
| walk_to_mine |  |  |  |  |  |  | 1.00 ± 0.00 |  | · |  |  |  | 0.18 ± 0.03 |  |  |
| walk_to_workbench |  |  |  |  |  |  |  | 1.00 ± 0.00 |  | · | 1.00 ± 0.00 | 1.00 ± 0.00 |  | 0.03 ± 0.01 |  |
| make_stone_pickaxe |  |  |  |  |  | 1.00 ± 0.00 |  | 1.00 ± 0.00 |  |  | · |  | 1.00 ± 0.00 |  |  |
| make_stone_sword |  |  |  |  |  |  |  |  |  |  |  | · |  |  |  |
| mine_iron |  |  |  |  |  | 1.00 ± 0.00 |  | 1.00 ± 0.00 |  | 1.00 ± 0.00 |  |  | · | 0.00 ± 0.00 | 0.00 ± 0.00 |
| make_iron_pickaxe |  |  |  |  |  |  |  |  |  |  |  |  |  | · |  |
| make_iron_sword |  |  |  |  |  |  |  |  |  |  |  |  |  |  | · |

## Full matrix: P(A ok), A started inside its true I

| A | true | n=5 | n=20 | n=200 |
|---|---|---|---|---|
| get_wood | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_base | 1.00 ± 0.00 | 0.96 ± 0.10 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_wood_pickaxe | 1.00 ± 0.00 | 0.91 ± 0.25 | 0.99 ± 0.02 | 1.00 ± 0.00 |
| mine_coal | 1.00 ± 0.00 | 0.98 ± 0.09 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| mine_stone | 1.00 ± 0.00 | 0.98 ± 0.06 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| make_stone_pickaxe | 1.00 ± 0.00 | 0.96 ± 0.07 | 0.99 ± 0.04 | 1.00 ± 0.00 |
| mine_iron | 1.00 ± 0.00 | 0.97 ± 0.09 | 1.00 ± 0.00 | 1.00 ± 0.00 |

## Chain pairs: chain version vs full matrix, P(B ok | A ok)

The same pair under two start distributions for A: the states A meets inside a chain (chain), and any use of A (full).

| A -> B | true chain | true full | n=5 chain | n=5 full | n=20 chain | n=20 full | n=200 chain | n=200 full |
|---|---|---|---|---|---|---|---|---|
| v1:get_wood->walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:walk_to_base->place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:place_workbench->make_wood_pickaxe | 1.00 ± 0.00 | 0.98 ± 0.01 | 0.83 ± 0.38 | 0.82 ± 0.31 | 1.00 ± 0.00 | 0.97 ± 0.05 | 1.00 ± 0.00 | 0.99 ± 0.01 |
| v1:make_wood_pickaxe->walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:walk_to_mine->mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.99 ± 0.03 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:mine_stone->walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:walk_to_workbench->make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.89 ± 0.22 | 0.89 ± 0.22 | 1.00 ± 0.00 | 1.00 ± 0.02 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:make_stone_pickaxe->place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.01 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:mine_stone->mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.18 | 0.96 ± 0.18 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:mine_coal->walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:place_furnace->walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:walk_to_mine->mine_iron | 1.00 ± 0.00 | 0.18 ± 0.03 | 1.00 ± 0.00 | 0.18 ± 0.02 | 1.00 ± 0.00 | 0.18 ± 0.03 | 1.00 ± 0.00 | 0.18 ± 0.03 |
| v1:mine_iron->walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:walk_to_workbench->make_iron_pickaxe | 0.75 ± 0.02 | 0.03 ± 0.01 | 0.69 ± 0.20 | 0.03 ± 0.01 | 0.75 ± 0.02 | 0.03 ± 0.01 | 0.75 ± 0.02 | 0.03 ± 0.01 |
| moves:get_wood->place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:place_workbench->make_wood_pickaxe | 1.00 ± 0.00 | 0.98 ± 0.01 | 0.90 ± 0.31 | 0.82 ± 0.31 | 1.00 ± 0.00 | 0.97 ± 0.05 | 1.00 ± 0.00 | 0.99 ± 0.01 |
| moves:make_wood_pickaxe->mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_stone->walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:walk_to_workbench->make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.91 ± 0.23 | 0.89 ± 0.22 | 1.00 ± 0.00 | 1.00 ± 0.02 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:make_stone_pickaxe->mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_coal->mine_iron | 1.00 ± 0.00 | 0.28 ± 0.03 | 0.87 ± 0.35 | 0.25 ± 0.10 | 1.00 ± 0.00 | 0.28 ± 0.03 | 1.00 ± 0.00 | 0.28 ± 0.03 |
| moves:mine_iron->walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:walk_to_workbench->place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:place_furnace->make_iron_pickaxe | 1.00 ± 0.00 | 0.53 ± 0.04 | 0.97 ± 0.12 | 0.51 ± 0.07 | 1.00 ± 0.00 | 0.53 ± 0.04 | 1.00 ± 0.00 | 0.53 ± 0.04 |
| moves:make_stone_pickaxe->mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_iron->mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.18 | 0.97 ± 0.18 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_coal->walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_stone->mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.97 ± 0.18 | 0.96 ± 0.18 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:make_wood_pickaxe->mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_coal->mine_stone | 1.00 ± 0.00 | 0.95 ± 0.02 | 0.90 ± 0.31 | 0.91 ± 0.12 | 1.00 ± 0.00 | 0.95 ± 0.02 | 1.00 ± 0.00 | 0.95 ± 0.02 |
| moves:mine_stone->place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:place_workbench->make_wood_sword | 1.00 ± 0.00 | 0.98 ± 0.01 | 0.87 ± 0.35 | 0.78 ± 0.35 | 1.00 ± 0.00 | 0.96 ± 0.10 | 1.00 ± 0.00 | 0.98 ± 0.01 |
| moves:walk_to_workbench->make_stone_sword | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 0.82 ± 0.24 | 1.00 ± 0.00 | 0.96 ± 0.12 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:place_furnace->make_iron_sword | 1.00 ± 0.00 | 0.53 ± 0.04 | 0.95 ± 0.14 | 0.50 ± 0.08 | 1.00 ± 0.00 | 0.53 ± 0.04 | 1.00 ± 0.00 | 0.53 ± 0.04 |

## Chain version: P(A ok), A started inside its true I

| A -> B | true | n=5 | n=20 | n=200 |
|---|---|---|---|---|
| v1:get_wood->walk_to_base | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:walk_to_base->place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:place_workbench->make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:make_wood_pickaxe->walk_to_mine | 1.00 ± 0.00 | 0.93 ± 0.25 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:walk_to_mine->mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:mine_stone->walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:walk_to_workbench->make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:make_stone_pickaxe->place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:mine_stone->mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:mine_coal->walk_to_workbench | 1.00 ± 0.00 | 0.97 ± 0.18 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:place_furnace->walk_to_mine | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:walk_to_mine->mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:mine_iron->walk_to_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| v1:walk_to_workbench->make_iron_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:get_wood->place_workbench | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:place_workbench->make_wood_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:make_wood_pickaxe->mine_stone | 1.00 ± 0.00 | 0.93 ± 0.25 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_stone->walk_to_workbench | 1.00 ± 0.00 | 0.98 ± 0.07 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:walk_to_workbench->make_stone_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:make_stone_pickaxe->mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_coal->mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_iron->walk_to_workbench | 1.00 ± 0.00 | 0.96 ± 0.11 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:walk_to_workbench->place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:place_furnace->make_iron_pickaxe | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:make_stone_pickaxe->mine_iron | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_iron->mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_coal->walk_to_workbench | 1.00 ± 0.00 | 0.97 ± 0.18 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_stone->mine_coal | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:make_wood_pickaxe->mine_coal | 1.00 ± 0.00 | 0.93 ± 0.25 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_coal->mine_stone | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
| moves:mine_stone->place_furnace | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 | 1.00 ± 0.00 |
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
| v1:walk_to_mine->mine_stone | - | - | - | - |
| v1:mine_stone->walk_to_workbench | - | - | - | - |
| v1:walk_to_workbench->make_stone_pickaxe | - | L1@B 11.3% | - | - |
| v1:make_stone_pickaxe->place_furnace | - | - | - | - |
| v1:mine_stone->mine_coal | - | L3_early@B 3.3% | - | - |
| v1:mine_coal->walk_to_workbench | - | - | - | - |
| v1:place_furnace->walk_to_mine | - | - | - | - |
| v1:walk_to_mine->mine_iron | - | - | - | - |
| v1:mine_iron->walk_to_workbench | - | - | - | - |
| v1:walk_to_workbench->make_iron_pickaxe | L4_detected@B 24.7% | L4@B 15.0%, L4_detected@B 9.7%, L1@B 6.1% | L4_detected@B 17.1%, L4@B 7.6% | L4_detected@B 24.7% |
| moves:get_wood->place_workbench | - | - | - | - |
| moves:place_workbench->make_wood_pickaxe | - | L1@B 10.0% | - | - |
| moves:make_wood_pickaxe->mine_stone | - | - | - | - |
| moves:mine_stone->walk_to_workbench | - | - | - | - |
| moves:walk_to_workbench->make_stone_pickaxe | - | L1@B 9.3% | - | - |
| moves:make_stone_pickaxe->mine_coal | - | - | - | - |
| moves:mine_coal->mine_iron | - | L3_early@B 13.3% | - | - |
| moves:mine_iron->walk_to_workbench | - | - | - | - |
| moves:walk_to_workbench->place_furnace | - | - | - | - |
| moves:place_furnace->make_iron_pickaxe | L4_detected@B 0.4% | L1@B 3.0%, L4@B 0.3%, L4_detected@B 0.1% | L4_detected@B 0.2%, L4@B 0.2% | L4_detected@B 0.4% |
| moves:make_stone_pickaxe->mine_iron | - | - | - | - |
| moves:mine_iron->mine_coal | - | L3_early@B 3.3% | - | - |
| moves:mine_coal->walk_to_workbench | - | - | - | - |
| moves:mine_stone->mine_coal | - | L3_early@B 3.3% | - | - |
| moves:make_wood_pickaxe->mine_coal | - | - | - | - |
| moves:mine_coal->mine_stone | - | L3_early@B 10.0% | - | - |
| moves:mine_stone->place_furnace | - | - | - | - |
| moves:place_workbench->make_wood_sword | - | L1@B 13.3% | - | - |
| moves:walk_to_workbench->make_stone_sword | - | - | - | - |
| moves:place_furnace->make_iron_sword | L4_detected@B 0.4% | L1@B 5.0%, L4@B 0.2%, L4_detected@B 0.1% | L4@B 0.2%, L4_detected@B 0.2% | L4_detected@B 0.4% |

## Full matrix: why the pair failed although A ended well

Share of the runs in which B was tried, summed over the seeds. Pairs that never failed are left out.

| A -> B | true | n=5 | n=20 | n=200 |
|---|---|---|---|---|
| get_wood->walk_to_base | - | L3_early@B 0.2% | - | - |
| place_workbench->make_wood_pickaxe | L4_detected@B 1.5% | L1@B 17.2%, L4_detected@B 0.9%, L4@B 0.2%, L3_early@B 0.0% | L1@B 1.4%, L4_detected@B 1.2%, L4@B 0.0% | L4_detected@B 1.5% |
| place_workbench->make_wood_sword | L4_detected@B 1.6% | L1@B 21.1%, L4_detected@B 0.8%, L4@B 0.2%, L3_early@B 0.1% | L1@B 2.9%, L4_detected@B 1.1%, L4@B 0.0%, L3_early@B 0.0% | L4_detected@B 1.5% |
| make_wood_pickaxe->mine_stone | - | L3_early@B 0.0% | - | - |
| mine_coal->mine_stone | L4_detected@B 4.8% | L4@B 4.8%, L3_early@B 3.9% | L4@B 4.8% | L4@B 4.5%, L4_detected@B 0.3%, L1@B 0.0% |
| mine_coal->place_furnace | L4_detected@B 21.8% | L4@B 22.2% | L4@B 21.8% | L4@B 21.8% |
| mine_coal->make_stone_pickaxe | L4_detected@B 99.5% | L4_detected@B 79.5%, L4@B 20.0%, L1@B 0.1%, L3_early@B 0.0% | L4_detected@B 99.3%, L4@B 0.2% | L4_detected@B 99.3%, L4@B 0.2% |
| mine_coal->mine_iron | L4_detected@B 72.2% | L4@B 71.9%, L3_early@B 3.6% | L4@B 72.2% | L4@B 72.2% |
| mine_coal->make_iron_pickaxe | L4_detected@B 100.0% | L4_detected@B 65.5%, L4@B 34.5% | L4_detected@B 99.5%, L4@B 0.5% | L4_detected@B 100.0% |
| mine_coal->make_iron_sword | L4_detected@B 100.0% | L4_detected@B 69.1%, L4@B 30.9% | L4_detected@B 99.3%, L4@B 0.7% | L4_detected@B 100.0% |
| mine_stone->mine_coal | L4_detected@B 0.4% | L3_early@B 3.4%, L4@B 0.4% | L4@B 0.4% | L4@B 0.3%, L4_detected@B 0.1% |
| mine_stone->make_stone_pickaxe | L4_detected@B 99.6% | L4_detected@B 72.2%, L4@B 27.4%, L1@B 0.0% | L4_detected@B 99.6% | L4_detected@B 99.6% |
| mine_stone->make_stone_sword | L4_detected@B 99.6% | L4_detected@B 74.5%, L4@B 25.1%, L1@B 0.1% | L4_detected@B 97.0%, L4@B 2.6% | L4_detected@B 99.6% |
| place_furnace->mine_coal | - | L3_early@B 2.0% | - | - |
| place_furnace->make_stone_pickaxe | L4_detected@B 92.1% | L4_detected@B 65.2%, L4@B 26.9%, L3_early@B 0.6%, L1@B 0.2%, L3_late@B 0.2% | L4_detected@B 92.1%, L3_early@B 0.6% | L4_detected@B 92.1% |
| place_furnace->mine_iron | L4_detected@B 34.8%, L2@B 0.1% | L4@B 34.7%, L3_early@B 1.3%, L3_late@B 0.1%, L2@B 0.1% | L4@B 34.7%, L2@B 0.1% | L4@B 34.8%, L2@B 0.1% |
| place_furnace->make_iron_pickaxe | L4_detected@B 47.3% | L4@B 36.3%, L4_detected@B 10.9%, L1@B 1.8%, L3_early@B 0.0% | L4@B 28.1%, L4_detected@B 19.1%, L3_early@B 0.0% | L4_detected@B 34.5%, L4@B 12.9% |
| place_furnace->make_iron_sword | L4_detected@B 47.3% | L4@B 32.0%, L4_detected@B 15.2%, L1@B 2.8%, L3_early@B 0.3%, L3_late@B 0.1% | L4@B 26.7%, L4_detected@B 20.5%, L3_early@B 0.0% | L4_detected@B 34.5%, L4@B 12.9% |
| walk_to_mine->mine_stone | L4_detected@B 0.1% | L3_early@B 0.9%, L4@B 0.1% | L4@B 0.1% | L4@B 0.1% |
| walk_to_mine->mine_iron | L4_detected@B 81.6% | L4@B 81.6%, L3_early@B 0.2% | L4@B 81.6% | L4@B 81.6% |
| walk_to_workbench->make_stone_pickaxe | - | L1@B 9.1%, L3_early@B 1.5%, L3_late@B 0.2% | L3_early@B 0.5% | - |
| walk_to_workbench->make_stone_sword | - | L3_early@B 10.1%, L1@B 7.8%, L3_late@B 0.1% | L3_early@B 2.9%, L1@B 1.1% | - |
| walk_to_workbench->make_iron_pickaxe | L4_detected@B 97.1% | L4@B 59.5%, L4_detected@B 37.6%, L1@B 0.3%, L3_early@B 0.0% | L4_detected@B 67.6%, L4@B 29.5%, L1@B 0.0% | L4_detected@B 96.7%, L4@B 0.4% |
| make_stone_pickaxe->mine_coal | - | L3_early@B 0.1% | - | - |
| make_stone_pickaxe->place_furnace | - | L3_late@A 0.2%, L4@B 0.1% | - | - |
| make_stone_pickaxe->mine_iron | - | L3_early@B 0.1% | - | - |
| mine_iron->mine_coal | - | L3_early@B 3.4% | - | - |
| mine_iron->make_iron_pickaxe | L4_detected@B 100.0% | L4_detected@B 67.3%, L4@B 32.7% | L4_detected@B 99.7%, L4@B 0.3% | L4_detected@B 100.0% |
| mine_iron->make_iron_sword | L4_detected@B 100.0% | L4_detected@B 62.4%, L4@B 37.6% | L4_detected@B 99.6%, L4@B 0.4% | L4_detected@B 100.0% |
