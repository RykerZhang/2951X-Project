# Experiment 3, failure distribution: generated+fail0.2

This report counts how the chains of Experiment 2 broke; no new runs were made. We used 30 seeds and 200 runs of every chain per seed and model. The 18 main chains fall into 9 groups: one per goal for the planner's chains, and one group, v1, for the hand-written chains. Each failed run gets one label: the first failure along the chain. A group's value is the mean over its chains. Cells are the mean ± standard deviation over the seeds, in %.

The labels: L1 means I' refused a start that would have worked. L2 means the start was fine but the run itself failed. L2_detected means I' refused a start inside I that would have failed; the skill never ran, so it is counted apart from L2 as an avoided risk, although the chain still stops there. L3_early and L3_late mean T' stopped too early or too late. L4 means the previous skill ended well, but its end state is outside the next skill's I. Detected means I' refused to start, so the agent knew it could not go on.

World B: each world has its own layout, and the randomness knobs are on (collect failures and/or a shorter pickaxe durability; Crafter has neither). Every L2 here comes from the knobs, and so does every L4 marked "worn-out pickaxe".

A failed collect only costs a retry, but every mining action, failed or not, uses up pickaxe durability. With the true rules, a run breaks when the pickaxe wears out. If that happens during a mining skill, it is L2: the skill started inside its I and did not finish. If it happens between two skills, it is L4: the next skill cannot start. So here L2 and the worn-out L4 have the same cause and differ only in when it hits.

When I' refuses a start inside I, the labels try the skill once on a copy of the world, with the same random numbers the real run would have used. So whether such a refusal counts as L1 (it would have worked) or L2_detected (it would have failed) depends on one random draw here.

## Validation condition (proposal)

With the true rules and no randomness at all (fixed layout, no knobs), every main chain should succeed. Chains that do not are reported separately and never enter the main results. Which chains those are is decided on the main map (20x20), so that every map runs the same chains. On another map such a chain may pass.

| chain | label | main |
|---|---|---|
| v1/wood_pickaxe | ok | yes |
| v1/stone | ok | yes |
| v1/stone_pickaxe | ok | yes |
| v1/furnace | ok | yes |
| v1/iron_pickaxe | L4 | no |
| moves/workbench#00 | ok | yes |
| moves/wood_pickaxe#00 | ok | yes |
| moves/stone_pickaxe#00 | ok | yes |
| moves/iron_pickaxe#00 | ok | yes |
| moves/iron_pickaxe#01 | ok | yes |
| moves/iron_pickaxe#02 | ok | yes |
| moves/iron_pickaxe#03 | ok | yes |
| moves/furnace#00 | ok | yes |
| moves/wood_sword#00 | ok | yes |
| moves/stone_sword#00 | ok | yes |
| moves/iron_sword#00 | ok | yes |
| moves/iron_sword#01 | ok | yes |
| moves/iron_sword#02 | ok | yes |
| moves/iron_sword#03 | ok | yes |

## H1: share of failed runs per label, by chain family

Each chain family counts the same, however many chains it has. Only the first failure of a run is labeled, so a chain that breaks early hides any learning error that comes after it.

| family (chains) | model | failed runs | L1 | L2 | L2_detected | L4 | detected |
|---|---|---|---|---|---|---|---|
| moves (14) | true | 10.7 ± 1.3 | 0.0 ± 0.0 | 85.4 ± 4.6 | 0.0 ± 0.0 | 14.6 ± 4.6 | 14.6 ± 4.6 |
| moves (14) | n=5 | 32.2 ± 24.1 | 34.4 ± 31.5 | 55.0 ± 26.7 | 2.0 ± 2.7 | 8.6 ± 6.4 | 4.0 ± 4.6 |
| moves (14) | n=20 | 13.5 ± 3.4 | 6.4 ± 6.4 | 77.6 ± 8.2 | 3.0 ± 3.1 | 12.9 ± 4.6 | 12.7 ± 4.8 |
| moves (14) | n=200 | 11.8 ± 1.5 | 4.0 ± 3.6 | 79.0 ± 6.6 | 3.1 ± 2.3 | 13.9 ± 4.7 | 16.8 ± 4.9 |
| v1 (4) | true | 2.3 ± 0.9 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| v1 (4) | n=5 | 24.5 ± 36.4 | 31.2 ± 40.7 | 68.8 ± 40.7 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| v1 (4) | n=20 | 5.6 ± 11.1 | 9.5 ± 29.1 | 90.3 ± 29.6 | 0.2 ± 0.7 | 0.0 ± 0.0 | 0.2 ± 0.7 |
| v1 (4) | n=200 | 2.3 ± 0.9 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

"failed runs" is a % of all runs. The label columns and "detected" are % of the failed runs; chains and seeds with no failed run are left out.

The large sd at small n is not noise. The seeds split into trees that learned a rule wrong and trees that did not (see "in how many seeds" below).

## H1: share of failed runs per label, pooled

The table above averages shares over chains and seeds, so a chain and seed with one failed run weighs as much as one with many. H1 asks what share of the failures are L4, so this table pools every failed run of the group's chains and seeds and counts each once. "failed runs" is a % of all runs; the label columns are % of the failed runs.

| chains | model | failed runs | L1 | L2 | L2_detected | L4 |
|---|---|---|---|---|---|---|
| moves (14) | true | 10.67 | 0.0 | 72.6 | 0.0 | 27.4 |
| moves (14) | n=5 | 32.16 | 71.7 | 16.8 | 3.9 | 7.6 |
| moves (14) | n=20 | 13.45 | 20.7 | 48.1 | 9.5 | 21.7 |
| moves (14) | n=200 | 11.78 | 9.4 | 57.3 | 8.5 | 24.8 |
| v1 (4) | true | 2.26 | 0.0 | 100.0 | 0.0 | 0.0 |
| v1 (4) | n=5 | 24.54 | 92.0 | 8.0 | 0.0 | 0.0 |
| v1 (4) | n=20 | 5.60 | 59.6 | 39.1 | 1.3 | 0.0 |
| v1 (4) | n=200 | 2.26 | 0.0 | 100.0 | 0.0 | 0.0 |
| main (18) | true | 8.80 | 0.0 | 74.2 | 0.0 | 25.8 |
| main (18) | n=5 | 30.46 | 75.3 | 15.3 | 3.2 | 6.2 |
| main (18) | n=20 | 11.71 | 24.9 | 47.1 | 8.7 | 19.4 |
| main (18) | n=200 | 9.66 | 8.9 | 59.5 | 8.1 | 23.5 |

## H1: distinct break points

A break point is one handoff (previous skill -> skill) with one label that broke at least 1% of the runs of some chain. Each one counts once, however many chains contain it, so different orderings of the same skills do not inflate the count. Break points with different previous skills can still share a cause, for example a skill that is called away from the workbench after several different collecting skills.

| model | break points | L1 | L2 | L2_detected | L4 |
|---|---|---|---|---|---|
| true | 6 | 0 | 4 | 0 | 2 |
| n=5 | 20 | 12 | 4 | 2 | 2 |
| n=20 | 11 | 3 | 4 | 2 | 2 |
| n=200 | 10 | 2 | 4 | 2 | 2 |

| previous -> skill | label | families | chains | true: max % of a chain's runs | n=5: max % of a chain's runs | n=20: max % of a chain's runs | n=200: max % of a chain's runs |
|---|---|---|---|---|---|---|---|
| place_workbench -> make_wood_pickaxe | L1 | moves, v1 | 16 | - | 16.7 | - | - |
| mine_stone -> mine_coal | L1 | moves | 2 | - | 13.8 | 6.3 | 2.3 |
| place_workbench -> make_wood_sword | L1 | moves | 1 | - | 13.3 | - | - |
| mine_coal -> mine_stone | L1 | moves | 2 | - | 11.9 | 11.6 | 5.3 |
| walk_to_workbench -> make_stone_pickaxe | L1 | moves, v1 | 11 | - | 11.8 | - | - |
| make_wood_pickaxe -> mine_coal | L1 | moves | 2 | - | 6.7 | - | - |
| place_furnace -> make_iron_pickaxe | L1 | moves | 4 | - | 6.0 | - | - |
| walk_to_mine -> mine_stone | L1 | v1 | 3 | - | - | 4.5 | - |
| mine_iron -> mine_coal | L1 | moves | 2 | - | 3.6 | - | - |
| make_wood_pickaxe -> mine_stone | L1 | moves | 9 | - | 3.3 | - | - |
| place_furnace -> make_iron_sword | L1 | moves | 1 | - | 2.5 | - | - |
| walk_to_workbench -> make_stone_sword | L1 | moves | 1 | - | 2.5 | - | - |
| make_stone_pickaxe -> mine_coal | L1 | moves | 2 | - | 2.4 | - | - |
| mine_coal -> mine_stone | L2 | moves | 2 | 29.0 | 18.8 | 22.7 | 23.1 |
| mine_stone -> mine_coal | L2 | moves | 2 | 11.5 | 6.9 | 8.8 | 10.3 |
| make_wood_pickaxe -> mine_stone | L2 | moves | 9 | 3.0 | 2.7 | 3.0 | 3.0 |
| walk_to_mine -> mine_stone | L2 | v1 | 3 | 3.0 | 2.6 | 2.9 | 3.0 |
| mine_coal -> mine_stone | L2_detected | moves | 2 | - | 5.3 | 6.3 | 5.9 |
| mine_stone -> mine_coal | L2_detected | moves | 2 | - | 3.2 | 2.6 | 1.1 |
| mine_stone -> mine_coal | L4 | moves | 2 | 17.0 | 14.5 | 17.0 | 17.0 |
| mine_coal -> mine_stone | L4 | moves | 2 | 2.5 | 1.9 | 2.5 | 2.5 |

## H1: share of failed runs per label, by goal

| goal (chains) | model | failed runs | L1 | L2 | L2_detected | L4 | detected |
|---|---|---|---|---|---|---|---|
| moves/workbench (1) | true | 0.0 ± 0.0 | - | - | - | - | - |
| moves/workbench (1) | n=5 | 0.0 ± 0.0 | - | - | - | - | - |
| moves/workbench (1) | n=20 | 0.0 ± 0.0 | - | - | - | - | - |
| moves/workbench (1) | n=200 | 0.0 ± 0.0 | - | - | - | - | - |
| moves/wood_pickaxe (1) | true | 0.0 ± 0.0 | - | - | - | - | - |
| moves/wood_pickaxe (1) | n=5 | 10.0 ± 30.5 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/wood_pickaxe (1) | n=20 | 0.0 ± 0.0 | - | - | - | - | - |
| moves/wood_pickaxe (1) | n=200 | 0.0 ± 0.0 | - | - | - | - | - |
| moves/stone_pickaxe (1) | true | 3.0 ± 1.2 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/stone_pickaxe (1) | n=5 | 24.3 ± 38.4 | 25.9 ± 43.6 | 74.1 ± 43.7 | 0.1 ± 0.4 | 0.0 ± 0.0 | 0.1 ± 0.4 |
| moves/stone_pickaxe (1) | n=20 | 3.0 ± 1.2 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/stone_pickaxe (1) | n=200 | 3.0 ± 1.2 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/iron_pickaxe (4) | true | 17.5 ± 2.1 | 0.0 ± 0.0 | 79.9 ± 6.4 | 0.0 ± 0.0 | 20.1 ± 6.4 | 20.1 ± 6.4 |
| moves/iron_pickaxe (4) | n=5 | 47.6 ± 29.6 | 41.6 ± 36.0 | 43.9 ± 29.8 | 2.7 ± 3.8 | 11.8 ± 9.0 | 5.2 ± 6.4 |
| moves/iron_pickaxe (4) | n=20 | 22.0 ± 5.8 | 7.9 ± 8.0 | 70.0 ± 10.8 | 4.2 ± 4.3 | 17.9 ± 6.4 | 17.0 ± 6.4 |
| moves/iron_pickaxe (4) | n=200 | 19.5 ± 2.4 | 5.2 ± 4.8 | 71.4 ± 9.0 | 4.3 ± 3.1 | 19.1 ± 6.4 | 23.0 ± 6.8 |
| moves/furnace (1) | true | 3.0 ± 1.2 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/furnace (1) | n=5 | 16.0 ± 33.5 | 13.3 ± 34.4 | 86.7 ± 34.6 | 0.1 ± 0.4 | 0.0 ± 0.0 | 0.1 ± 0.4 |
| moves/furnace (1) | n=20 | 3.0 ± 1.2 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/furnace (1) | n=200 | 3.0 ± 1.2 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/wood_sword (1) | true | 0.0 ± 0.0 | - | - | - | - | - |
| moves/wood_sword (1) | n=5 | 13.3 ± 34.6 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/wood_sword (1) | n=20 | 0.0 ± 0.0 | - | - | - | - | - |
| moves/wood_sword (1) | n=200 | 0.0 ± 0.0 | - | - | - | - | - |
| moves/stone_sword (1) | true | 3.0 ± 1.2 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/stone_sword (1) | n=5 | 18.5 ± 34.9 | 18.8 ± 38.6 | 81.1 ± 38.7 | 0.1 ± 0.4 | 0.0 ± 0.0 | 0.1 ± 0.4 |
| moves/stone_sword (1) | n=20 | 3.0 ± 1.2 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/stone_sword (1) | n=200 | 3.0 ± 1.2 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/iron_sword (4) | true | 17.5 ± 2.1 | 0.0 ± 0.0 | 79.9 ± 6.4 | 0.0 ± 0.0 | 20.1 ± 6.4 | 20.1 ± 6.4 |
| moves/iron_sword (4) | n=5 | 44.4 ± 28.1 | 36.7 ± 33.4 | 48.4 ± 27.5 | 2.7 ± 3.8 | 12.1 ± 8.7 | 6.0 ± 6.7 |
| moves/iron_sword (4) | n=20 | 22.8 ± 6.6 | 9.7 ± 12.7 | 68.6 ± 13.4 | 4.2 ± 4.3 | 17.6 ± 6.5 | 17.8 ± 7.7 |
| moves/iron_sword (4) | n=200 | 19.5 ± 2.4 | 5.7 ± 5.6 | 70.9 ± 9.4 | 4.3 ± 3.1 | 19.1 ± 6.4 | 23.0 ± 6.8 |
| v1 (4) | true | 2.3 ± 0.9 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| v1 (4) | n=5 | 24.5 ± 36.4 | 31.2 ± 40.7 | 68.8 ± 40.7 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| v1 (4) | n=20 | 5.6 ± 11.1 | 9.5 ± 29.1 | 90.3 ± 29.6 | 0.2 ± 0.7 | 0.0 ± 0.0 | 0.2 ± 0.7 |
| v1 (4) | n=200 | 2.3 ± 0.9 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

## H2: % of runs broken by each label (compare true with the n's)

L4 is split in two. Detected means I' refused to start, so the agent knew. Undetected means I' let the next skill start outside its true I. L4_worn_out counts the L4 runs in which only a worn-out pickaxe kept the next skill from starting, which is bad luck with the knobs.

L1_proposal = L1 + undetected L4. In the proposal, L1 also covers an I' that is too optimistic and starts the next skill outside its true I. Our labels charge that case to the handoff (L4). Both readings can be taken from this table.

| family / goal | model | ok | L1 | L2 | L2_detected | L4 | L4_detected | L4_undetected | L4_worn_out | L1_proposal |
|---|---|---|---|---|---|---|---|---|---|---|
| moves | true | 89.3 ± 1.3 | 0.0 ± 0.0 | 7.7 ± 1.0 | 0.0 ± 0.0 | 2.9 ± 0.6 | 2.9 ± 0.6 | 0.0 ± 0.0 | 2.8 ± 0.6 | 0.0 ± 0.0 |
| moves | n=5 | 67.8 ± 24.1 | 23.0 ± 26.9 | 5.4 ± 2.7 | 1.3 ± 1.7 | 2.4 ± 1.1 | 0.9 ± 1.2 | 1.5 ± 1.4 | 2.3 ± 1.0 | 24.5 ± 26.3 |
| moves | n=20 | 86.5 ± 3.4 | 2.8 ± 3.2 | 6.5 ± 1.7 | 1.3 ± 1.4 | 2.9 ± 0.6 | 2.4 ± 0.9 | 0.5 ± 0.9 | 2.8 ± 0.6 | 3.3 ± 3.3 |
| moves | n=200 | 88.2 ± 1.5 | 1.1 ± 1.2 | 6.7 ± 1.4 | 1.0 ± 0.8 | 2.9 ± 0.6 | 2.9 ± 0.6 | 0.0 ± 0.1 | 2.8 ± 0.6 | 1.1 ± 1.2 |
| v1 | true | 97.7 ± 0.9 | 0.0 ± 0.0 | 2.3 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| v1 | n=5 | 75.5 ± 36.4 | 22.6 ± 37.3 | 2.0 ± 1.2 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 22.6 ± 37.3 |
| v1 | n=20 | 94.4 ± 11.1 | 3.3 ± 11.1 | 2.2 ± 0.9 | 0.1 ± 0.3 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 3.3 ± 11.1 |
| v1 | n=200 | 97.7 ± 0.9 | 0.0 ± 0.0 | 2.3 ± 0.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/workbench | true | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/workbench | n=5 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/workbench | n=20 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/workbench | n=200 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/wood_pickaxe | true | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/wood_pickaxe | n=5 | 90.0 ± 30.5 | 10.0 ± 30.5 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 10.0 ± 30.5 |
| moves/wood_pickaxe | n=20 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/wood_pickaxe | n=200 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/stone_pickaxe | true | 97.0 ± 1.2 | 0.0 ± 0.0 | 3.0 ± 1.2 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/stone_pickaxe | n=5 | 75.7 ± 38.4 | 21.5 ± 39.1 | 2.7 ± 1.6 | 0.1 ± 0.4 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 21.5 ± 39.1 |
| moves/stone_pickaxe | n=20 | 97.0 ± 1.2 | 0.0 ± 0.0 | 3.0 ± 1.2 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/stone_pickaxe | n=200 | 97.0 ± 1.2 | 0.0 ± 0.0 | 3.0 ± 1.2 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/iron_pickaxe | true | 82.5 ± 2.1 | 0.0 ± 0.0 | 12.4 ± 1.5 | 0.0 ± 0.0 | 5.1 ± 1.0 | 5.1 ± 1.0 | 0.0 ± 0.0 | 4.9 ± 1.0 | 0.0 ± 0.0 |
| moves/iron_pickaxe | n=5 | 52.4 ± 29.6 | 32.7 ± 33.5 | 8.5 ± 4.4 | 2.2 ± 3.0 | 4.3 ± 1.9 | 1.6 ± 2.1 | 2.7 ± 2.4 | 4.1 ± 1.8 | 35.4 ± 32.4 |
| moves/iron_pickaxe | n=20 | 78.0 ± 5.8 | 4.5 ± 5.5 | 10.2 ± 2.9 | 2.2 ± 2.5 | 5.1 ± 1.0 | 4.1 ± 1.6 | 1.0 ± 1.6 | 4.9 ± 1.0 | 5.5 ± 5.6 |
| moves/iron_pickaxe | n=200 | 80.5 ± 2.4 | 1.9 ± 2.1 | 10.7 ± 2.3 | 1.8 ± 1.4 | 5.1 ± 1.0 | 5.0 ± 1.1 | 0.1 ± 0.1 | 4.9 ± 1.0 | 2.0 ± 2.1 |
| moves/furnace | true | 97.0 ± 1.2 | 0.0 ± 0.0 | 3.0 ± 1.2 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/furnace | n=5 | 84.0 ± 33.5 | 13.3 ± 34.4 | 2.7 ± 1.6 | 0.1 ± 0.4 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 13.3 ± 34.4 |
| moves/furnace | n=20 | 97.0 ± 1.2 | 0.0 ± 0.0 | 3.0 ± 1.2 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/furnace | n=200 | 97.0 ± 1.2 | 0.0 ± 0.0 | 3.0 ± 1.2 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/wood_sword | true | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/wood_sword | n=5 | 86.7 ± 34.6 | 13.3 ± 34.6 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 13.3 ± 34.6 |
| moves/wood_sword | n=20 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/wood_sword | n=200 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/stone_sword | true | 97.0 ± 1.2 | 0.0 ± 0.0 | 3.0 ± 1.2 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/stone_sword | n=5 | 81.5 ± 34.9 | 15.7 ± 35.7 | 2.7 ± 1.6 | 0.1 ± 0.4 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 15.7 ± 35.7 |
| moves/stone_sword | n=20 | 97.0 ± 1.2 | 0.0 ± 0.0 | 3.0 ± 1.2 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/stone_sword | n=200 | 97.0 ± 1.2 | 0.0 ± 0.0 | 3.0 ± 1.2 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/iron_sword | true | 82.5 ± 2.1 | 0.0 ± 0.0 | 12.4 ± 1.5 | 0.0 ± 0.0 | 5.1 ± 1.0 | 5.1 ± 1.0 | 0.0 ± 0.0 | 4.9 ± 1.0 | 0.0 ± 0.0 |
| moves/iron_sword | n=5 | 55.6 ± 28.1 | 29.5 ± 32.4 | 8.5 ± 4.4 | 2.2 ± 3.0 | 4.3 ± 1.9 | 1.7 ± 2.1 | 2.6 ± 2.4 | 4.1 ± 1.8 | 32.1 ± 31.5 |
| moves/iron_sword | n=20 | 77.2 ± 6.6 | 5.2 ± 6.3 | 10.2 ± 2.9 | 2.2 ± 2.5 | 5.1 ± 1.0 | 4.2 ± 1.6 | 0.9 ± 1.6 | 4.9 ± 1.0 | 6.2 ± 6.5 |
| moves/iron_sword | n=200 | 80.5 ± 2.4 | 2.0 ± 2.1 | 10.7 ± 2.3 | 1.8 ± 1.4 | 5.1 ± 1.0 | 5.0 ± 1.1 | 0.1 ± 0.1 | 4.9 ± 1.0 | 2.0 ± 2.1 |

## H2: in how many seeds did the learned rules make a learning error?

One pair of trees is learned per seed. Without randomness, a tree is right or wrong the same way in every run, so for the learned models the bars mostly show the share of seeds whose tree learned a wrong rule.

Each cell is the number of seeds in which at least one run of the group's chains broke with L1 or L3, out of all seeds. Errors hidden behind an earlier break are not counted, since only the first failure is labeled.

| family / goal | true | n=5 | n=20 | n=200 |
|---|---|---|---|---|
| moves | 0/30 | 26/30 | 19/30 | 25/30 |
| v1 | 0/30 | 12/30 | 3/30 | 0/30 |
| moves/workbench | 0/30 | 0/30 | 0/30 | 0/30 |
| moves/wood_pickaxe | 0/30 | 3/30 | 0/30 | 0/30 |
| moves/stone_pickaxe | 0/30 | 8/30 | 0/30 | 0/30 |
| moves/iron_pickaxe | 0/30 | 22/30 | 18/30 | 25/30 |
| moves/furnace | 0/30 | 4/30 | 0/30 | 0/30 |
| moves/wood_sword | 0/30 | 4/30 | 0/30 | 0/30 |
| moves/stone_sword | 0/30 | 6/30 | 0/30 | 0/30 |
| moves/iron_sword | 0/30 | 23/30 | 19/30 | 25/30 |

## Where the chains break: handoffs

Failed runs of the 18 main chains, summed over chains and seeds and sorted by the skill the label is charged to and the skill before it. Each cell is a % of all failed runs of that model. Only handoffs with at least 1% for some model are shown. "chains" is the number of chains in which the handoff occurs.

| previous -> skill | label | chains | true | n=5 | n=20 | n=200 |
|---|---|---|---|---|---|---|
| mine_coal -> mine_stone | L2 | 2 | 36.6 | 6.9 | 21.5 | 26.6 |
| place_workbench -> make_wood_pickaxe | L1 | 16 | 0.0 | 34.0 | 0.0 | 0.0 |
| mine_stone -> mine_coal | L4 | 2 | 21.5 | 5.3 | 16.1 | 19.5 |
| make_wood_pickaxe -> mine_stone | L2 | 9 | 17.1 | 4.4 | 12.9 | 15.6 |
| walk_to_workbench -> make_stone_pickaxe | L1 | 11 | 0.0 | 14.8 | 0.0 | 0.0 |
| mine_stone -> mine_coal | L2 | 2 | 14.5 | 2.5 | 8.4 | 11.9 |
| mine_coal -> mine_stone | L1 | 2 | 0.0 | 4.3 | 11.0 | 6.1 |
| mine_coal -> mine_stone | L2_detected | 2 | 0.0 | 1.9 | 6.0 | 6.8 |
| walk_to_mine -> mine_stone | L1 | 3 | 0.0 | 0.0 | 6.3 | 0.0 |
| mine_stone -> mine_coal | L1 | 2 | 0.0 | 5.0 | 6.0 | 2.6 |
| walk_to_mine -> mine_stone | L2 | 3 | 5.7 | 1.4 | 4.2 | 5.2 |
| make_wood_pickaxe -> mine_stone | L1 | 9 | 0.0 | 5.4 | 0.0 | 0.0 |
| place_furnace -> make_iron_pickaxe | L1 | 4 | 0.0 | 3.3 | 0.0 | 0.0 |
| mine_coal -> mine_stone | L4 | 2 | 3.1 | 0.7 | 2.3 | 2.8 |
| mine_stone -> mine_coal | L2_detected | 2 | 0.0 | 1.2 | 2.5 | 1.3 |
| make_wood_pickaxe -> mine_coal | L1 | 2 | 0.0 | 2.4 | 0.0 | 0.0 |
| place_workbench -> make_wood_sword | L1 | 1 | 0.0 | 2.4 | 0.0 | 0.0 |
| place_furnace -> make_iron_sword | L1 | 4 | 0.0 | 0.9 | 1.4 | 0.1 |
| mine_iron -> mine_coal | L1 | 2 | 0.0 | 1.3 | 0.0 | 0.1 |

## Chains that fail the validation condition (reported apart)

These chains break even with the true rules and no randomness, so they are left out of every result above. Cells are % of runs per label, mean ± sd over the seeds.

| chain | model | ok | L1 | L2 | L2_detected | L4 | L4_detected | L4_undetected | L4_worn_out | L1_proposal |
|---|---|---|---|---|---|---|---|---|---|---|
| v1/iron_pickaxe | true | 52.5 ± 3.4 | 0.0 ± 0.0 | 14.5 ± 2.4 | 0.0 ± 0.0 | 33.0 ± 2.9 | 33.0 ± 2.9 | 0.0 ± 0.0 | 17.0 ± 3.2 | 0.0 ± 0.0 |
| v1/iron_pickaxe | n=5 | 26.2 ± 23.1 | 38.6 ± 37.0 | 9.4 ± 6.6 | 2.7 ± 4.5 | 23.1 ± 12.1 | 10.6 ± 9.7 | 12.5 ± 12.0 | 14.0 ± 7.1 | 51.1 ± 29.9 |
| v1/iron_pickaxe | n=20 | 45.6 ± 10.7 | 10.4 ± 16.8 | 11.4 ± 5.0 | 2.6 ± 3.7 | 29.9 ± 6.2 | 24.5 ± 10.4 | 5.5 ± 9.1 | 16.0 ± 4.4 | 15.9 ± 17.2 |
| v1/iron_pickaxe | n=200 | 50.8 ± 4.7 | 2.3 ± 5.4 | 13.4 ± 3.7 | 1.1 ± 2.6 | 32.4 ± 3.1 | 32.4 ± 3.1 | 0.0 ± 0.0 | 17.0 ± 3.2 | 2.3 ± 5.4 |
