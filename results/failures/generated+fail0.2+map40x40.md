# Experiment 3, failure distribution: generated+fail0.2+map40x40

This report counts how the chains of Experiment 2 broke; no new runs were made. We used 10 seeds and 200 runs of every chain per seed and model. The 18 main chains fall into 9 groups: one per goal for the planner's chains, and one group, v1, for the hand-written chains. Each failed run gets one label: the first failure along the chain. A group's value is the mean over its chains. Cells are the mean ± standard deviation over the seeds, in %.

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
| v1/iron_pickaxe | ok | no |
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
| moves (14) | true | 11.0 ± 1.0 | 0.0 ± 0.0 | 83.1 ± 6.0 | 0.0 ± 0.0 | 16.9 ± 6.0 | 16.9 ± 6.0 |
| moves (14) | n=5 | 23.8 ± 16.2 | 24.1 ± 19.4 | 62.7 ± 17.2 | 1.8 ± 2.8 | 11.4 ± 4.1 | 5.8 ± 5.3 |
| moves (14) | n=20 | 14.5 ± 3.8 | 7.4 ± 8.4 | 75.1 ± 10.9 | 2.3 ± 2.5 | 15.2 ± 6.7 | 12.0 ± 5.3 |
| moves (14) | n=200 | 11.6 ± 1.2 | 1.6 ± 2.1 | 79.3 ± 8.1 | 2.4 ± 1.6 | 16.7 ± 5.8 | 18.9 ± 6.7 |
| v1 (4) | true | 2.4 ± 0.8 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| v1 (4) | n=5 | 12.2 ± 20.3 | 13.0 ± 27.3 | 87.0 ± 27.3 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| v1 (4) | n=20 | 2.4 ± 0.8 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| v1 (4) | n=200 | 2.4 ± 0.8 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

"failed runs" is a % of all runs. The label columns and "detected" are % of the failed runs; chains and seeds with no failed run are left out.

The large sd at small n is not noise. The seeds split into trees that learned a rule wrong and trees that did not (see "in how many seeds" below).

## H1: share of failed runs per label, pooled

The table above averages shares over chains and seeds, so a chain and seed with one failed run weighs as much as one with many. H1 asks what share of the failures are L4, so this table pools every failed run of the group's chains and seeds and counts each once. "failed runs" is a % of all runs; the label columns are % of the failed runs.

| chains | model | failed runs | L1 | L2 | L2_detected | L4 |
|---|---|---|---|---|---|---|
| moves (14) | true | 11.03 | 0.0 | 72.5 | 0.0 | 27.5 |
| moves (14) | n=5 | 23.82 | 53.8 | 30.5 | 3.0 | 12.7 |
| moves (14) | n=20 | 14.54 | 24.2 | 46.7 | 8.3 | 20.8 |
| moves (14) | n=200 | 11.57 | 4.8 | 62.9 | 6.2 | 26.1 |
| v1 (4) | true | 2.44 | 0.0 | 100.0 | 0.0 | 0.0 |
| v1 (4) | n=5 | 12.16 | 80.0 | 20.0 | 0.0 | 0.0 |
| v1 (4) | n=20 | 2.44 | 0.0 | 100.0 | 0.0 | 0.0 |
| v1 (4) | n=200 | 2.44 | 0.0 | 100.0 | 0.0 | 0.0 |
| main (18) | true | 9.12 | 0.0 | 74.1 | 0.0 | 25.9 |
| main (18) | n=5 | 21.23 | 57.1 | 29.2 | 2.6 | 11.1 |
| main (18) | n=20 | 11.85 | 23.1 | 49.1 | 7.9 | 19.9 |
| main (18) | n=200 | 9.54 | 4.5 | 65.0 | 5.9 | 24.6 |

## H1: distinct break points

A break point is one handoff (previous skill -> skill) with one label that broke at least 1% of the runs of some chain. Each one counts once, however many chains contain it, so different orderings of the same skills do not inflate the count. Break points with different previous skills can still share a cause, for example a skill that is called away from the workbench after several different collecting skills.

| model | break points | L1 | L2 | L2_detected | L4 |
|---|---|---|---|---|---|
| true | 6 | 0 | 4 | 0 | 2 |
| n=5 | 14 | 6 | 4 | 2 | 2 |
| n=20 | 11 | 3 | 4 | 2 | 2 |
| n=200 | 8 | 1 | 4 | 1 | 2 |

| previous -> skill | label | families | chains | true: max % of a chain's runs | n=5: max % of a chain's runs | n=20: max % of a chain's runs | n=200: max % of a chain's runs |
|---|---|---|---|---|---|---|---|
| place_workbench -> make_wood_sword | L1 | moves | 1 | - | 20.0 | - | - |
| walk_to_workbench -> make_stone_pickaxe | L1 | moves, v1 | 11 | - | 19.4 | - | - |
| mine_coal -> mine_stone | L1 | moves | 2 | - | 4.0 | 16.4 | 3.9 |
| place_furnace -> make_iron_pickaxe | L1 | moves | 4 | - | 10.9 | 1.4 | - |
| place_furnace -> make_iron_sword | L1 | moves | 4 | - | 10.4 | - | - |
| mine_stone -> mine_coal | L1 | moves | 2 | - | 4.0 | 5.9 | - |
| mine_coal -> mine_stone | L2 | moves | 2 | 29.1 | 26.2 | 22.1 | 24.1 |
| mine_stone -> mine_coal | L2 | moves | 2 | 11.8 | 9.8 | 10.4 | 11.8 |
| make_wood_pickaxe -> mine_stone | L2 | moves | 9 | 3.2 | 3.2 | 3.2 | 3.2 |
| walk_to_mine -> mine_stone | L2 | v1 | 3 | 3.2 | 3.2 | 3.2 | 3.2 |
| mine_coal -> mine_stone | L2_detected | moves | 2 | - | 2.9 | 7.0 | 5.1 |
| mine_stone -> mine_coal | L2_detected | moves | 2 | - | 2.0 | 1.5 | - |
| mine_stone -> mine_coal | L4 | moves | 2 | 16.8 | 16.8 | 16.8 | 16.8 |
| mine_coal -> mine_stone | L4 | moves | 2 | 2.8 | 2.8 | 2.8 | 2.8 |

## H1: share of failed runs per label, by goal

| goal (chains) | model | failed runs | L1 | L2 | L2_detected | L4 | detected |
|---|---|---|---|---|---|---|---|
| moves/workbench (1) | true | 0.0 ± 0.0 | - | - | - | - | - |
| moves/workbench (1) | n=5 | 0.0 ± 0.0 | - | - | - | - | - |
| moves/workbench (1) | n=20 | 0.0 ± 0.0 | - | - | - | - | - |
| moves/workbench (1) | n=200 | 0.0 ± 0.0 | - | - | - | - | - |
| moves/wood_pickaxe (1) | true | 0.0 ± 0.0 | - | - | - | - | - |
| moves/wood_pickaxe (1) | n=5 | 0.0 ± 0.0 | - | - | - | - | - |
| moves/wood_pickaxe (1) | n=20 | 0.0 ± 0.0 | - | - | - | - | - |
| moves/wood_pickaxe (1) | n=200 | 0.0 ± 0.0 | - | - | - | - | - |
| moves/stone_pickaxe (1) | true | 3.2 ± 1.1 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/stone_pickaxe (1) | n=5 | 14.0 ± 30.4 | 17.8 ± 37.7 | 82.2 ± 37.7 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/stone_pickaxe (1) | n=20 | 3.2 ± 1.1 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/stone_pickaxe (1) | n=200 | 3.2 ± 1.1 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/iron_pickaxe (4) | true | 18.1 ± 1.6 | 0.0 ± 0.0 | 76.8 ± 8.2 | 0.0 ± 0.0 | 23.2 ± 8.2 | 23.2 ± 8.2 |
| moves/iron_pickaxe (4) | n=5 | 37.9 ± 28.6 | 30.9 ± 29.4 | 51.7 ± 25.1 | 2.4 ± 3.7 | 15.1 ± 6.2 | 7.5 ± 7.3 |
| moves/iron_pickaxe (4) | n=20 | 24.8 ± 6.9 | 12.4 ± 17.2 | 64.0 ± 18.6 | 3.1 ± 3.4 | 20.4 ± 9.5 | 16.3 ± 7.6 |
| moves/iron_pickaxe (4) | n=200 | 19.0 ± 2.0 | 2.3 ± 2.9 | 71.6 ± 11.1 | 3.3 ± 2.3 | 22.9 ± 7.9 | 25.9 ± 9.3 |
| moves/furnace (1) | true | 3.2 ± 1.1 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/furnace (1) | n=5 | 3.2 ± 1.1 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/furnace (1) | n=20 | 3.2 ± 1.1 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/furnace (1) | n=200 | 3.2 ± 1.1 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/wood_sword (1) | true | 0.0 ± 0.0 | - | - | - | - | - |
| moves/wood_sword (1) | n=5 | 20.0 ± 42.2 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/wood_sword (1) | n=20 | 0.0 ± 0.0 | - | - | - | - | - |
| moves/wood_sword (1) | n=200 | 0.0 ± 0.0 | - | - | - | - | - |
| moves/stone_sword (1) | true | 3.2 ± 1.1 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/stone_sword (1) | n=5 | 3.2 ± 1.1 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/stone_sword (1) | n=20 | 3.2 ± 1.1 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/stone_sword (1) | n=200 | 3.2 ± 1.1 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/iron_sword (4) | true | 18.1 ± 1.6 | 0.0 ± 0.0 | 76.8 ± 8.2 | 0.0 ± 0.0 | 23.2 ± 8.2 | 23.2 ± 8.2 |
| moves/iron_sword (4) | n=5 | 35.3 ± 28.9 | 27.5 ± 30.2 | 53.1 ± 24.5 | 2.5 ± 4.0 | 16.9 ± 8.6 | 8.5 ± 7.7 |
| moves/iron_sword (4) | n=20 | 23.7 ± 6.4 | 7.8 ± 8.5 | 67.6 ± 13.1 | 3.2 ± 3.5 | 21.3 ± 9.1 | 16.8 ± 8.8 |
| moves/iron_sword (4) | n=200 | 19.0 ± 2.0 | 2.3 ± 2.9 | 71.6 ± 11.1 | 3.3 ± 2.3 | 22.9 ± 7.9 | 25.9 ± 9.3 |
| v1 (4) | true | 2.4 ± 0.8 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| v1 (4) | n=5 | 12.2 ± 20.3 | 13.0 ± 27.3 | 87.0 ± 27.3 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| v1 (4) | n=20 | 2.4 ± 0.8 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| v1 (4) | n=200 | 2.4 ± 0.8 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

## H2: % of runs broken by each label (compare true with the n's)

L4 is split in two. Detected means I' refused to start, so the agent knew. Undetected means I' let the next skill start outside its true I. L4_worn_out counts the L4 runs in which only a worn-out pickaxe kept the next skill from starting, which is bad luck with the knobs.

L1_proposal = L1 + undetected L4. In the proposal, L1 also covers an I' that is too optimistic and starts the next skill outside its true I. Our labels charge that case to the handoff (L4). Both readings can be taken from this table.

| family / goal | model | ok | L1 | L2 | L2_detected | L4 | L4_detected | L4_undetected | L4_worn_out | L1_proposal |
|---|---|---|---|---|---|---|---|---|---|---|
| moves | true | 89.0 ± 1.0 | 0.0 ± 0.0 | 8.0 ± 1.1 | 0.0 ± 0.0 | 3.0 ± 0.5 | 3.0 ± 0.5 | 0.0 ± 0.0 | 2.8 ± 0.4 | 0.0 ± 0.0 |
| moves | n=5 | 76.2 ± 16.2 | 12.8 ± 15.9 | 7.3 ± 1.8 | 0.7 ± 1.1 | 3.0 ± 0.5 | 1.4 ± 1.3 | 1.6 ± 1.1 | 2.8 ± 0.4 | 14.4 ± 16.1 |
| moves | n=20 | 85.5 ± 3.8 | 3.5 ± 4.0 | 6.8 ± 2.0 | 1.2 ± 1.4 | 3.0 ± 0.5 | 2.2 ± 0.9 | 0.9 ± 1.2 | 2.8 ± 0.4 | 4.4 ± 3.6 |
| moves | n=200 | 88.4 ± 1.2 | 0.5 ± 0.9 | 7.3 ± 1.3 | 0.7 ± 0.6 | 3.0 ± 0.5 | 3.0 ± 0.4 | 0.1 ± 0.2 | 2.8 ± 0.4 | 0.6 ± 0.8 |
| v1 | true | 97.6 ± 0.8 | 0.0 ± 0.0 | 2.4 ± 0.8 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| v1 | n=5 | 87.8 ± 20.3 | 9.7 ± 20.5 | 2.4 ± 0.8 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 9.7 ± 20.5 |
| v1 | n=20 | 97.6 ± 0.8 | 0.0 ± 0.0 | 2.4 ± 0.8 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| v1 | n=200 | 97.6 ± 0.8 | 0.0 ± 0.0 | 2.4 ± 0.8 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/workbench | true | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/workbench | n=5 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/workbench | n=20 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/workbench | n=200 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/wood_pickaxe | true | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/wood_pickaxe | n=5 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/wood_pickaxe | n=20 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/wood_pickaxe | n=200 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/stone_pickaxe | true | 96.8 ± 1.1 | 0.0 ± 0.0 | 3.2 ± 1.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/stone_pickaxe | n=5 | 86.0 ± 30.4 | 10.8 ± 30.5 | 3.2 ± 1.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 10.8 ± 30.5 |
| moves/stone_pickaxe | n=20 | 96.8 ± 1.1 | 0.0 ± 0.0 | 3.2 ± 1.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/stone_pickaxe | n=200 | 96.8 ± 1.1 | 0.0 ± 0.0 | 3.2 ± 1.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/iron_pickaxe | true | 81.9 ± 1.6 | 0.0 ± 0.0 | 12.8 ± 1.7 | 0.0 ± 0.0 | 5.3 ± 0.8 | 5.3 ± 0.8 | 0.0 ± 0.0 | 4.9 ± 0.7 | 0.0 ± 0.0 |
| moves/iron_pickaxe | n=5 | 62.1 ± 28.6 | 19.9 ± 27.9 | 11.5 ± 2.9 | 1.2 ± 1.8 | 5.3 ± 0.8 | 2.4 ± 2.2 | 2.9 ± 2.0 | 4.9 ± 0.7 | 22.7 ± 28.2 |
| moves/iron_pickaxe | n=20 | 75.2 ± 6.9 | 6.7 ± 7.5 | 10.7 ± 3.4 | 2.1 ± 2.5 | 5.3 ± 0.8 | 3.8 ± 1.6 | 1.5 ± 2.1 | 4.9 ± 0.7 | 8.2 ± 6.7 |
| moves/iron_pickaxe | n=200 | 81.0 ± 2.0 | 1.0 ± 1.5 | 11.5 ± 2.0 | 1.3 ± 1.0 | 5.3 ± 0.8 | 5.2 ± 0.7 | 0.1 ± 0.3 | 4.9 ± 0.7 | 1.1 ± 1.5 |
| moves/furnace | true | 96.8 ± 1.1 | 0.0 ± 0.0 | 3.2 ± 1.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/furnace | n=5 | 96.8 ± 1.1 | 0.0 ± 0.0 | 3.2 ± 1.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/furnace | n=20 | 96.8 ± 1.1 | 0.0 ± 0.0 | 3.2 ± 1.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/furnace | n=200 | 96.8 ± 1.1 | 0.0 ± 0.0 | 3.2 ± 1.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/wood_sword | true | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/wood_sword | n=5 | 80.0 ± 42.2 | 20.0 ± 42.2 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 20.0 ± 42.2 |
| moves/wood_sword | n=20 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/wood_sword | n=200 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/stone_sword | true | 96.8 ± 1.1 | 0.0 ± 0.0 | 3.2 ± 1.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/stone_sword | n=5 | 96.8 ± 1.1 | 0.0 ± 0.0 | 3.2 ± 1.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/stone_sword | n=20 | 96.8 ± 1.1 | 0.0 ± 0.0 | 3.2 ± 1.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/stone_sword | n=200 | 96.8 ± 1.1 | 0.0 ± 0.0 | 3.2 ± 1.1 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/iron_sword | true | 81.9 ± 1.6 | 0.0 ± 0.0 | 12.8 ± 1.7 | 0.0 ± 0.0 | 5.3 ± 0.8 | 5.3 ± 0.8 | 0.0 ± 0.0 | 4.9 ± 0.7 | 0.0 ± 0.0 |
| moves/iron_sword | n=5 | 64.7 ± 28.9 | 17.3 ± 28.4 | 11.5 ± 2.9 | 1.2 ± 1.8 | 5.3 ± 0.8 | 2.5 ± 2.3 | 2.8 ± 2.0 | 4.9 ± 0.7 | 20.1 ± 28.6 |
| moves/iron_sword | n=20 | 76.3 ± 6.4 | 5.6 ± 6.9 | 10.7 ± 3.4 | 2.1 ± 2.5 | 5.3 ± 0.8 | 3.8 ± 1.6 | 1.6 ± 2.0 | 4.9 ± 0.7 | 7.1 ± 6.4 |
| moves/iron_sword | n=200 | 81.0 ± 2.0 | 1.0 ± 1.5 | 11.5 ± 2.0 | 1.3 ± 1.0 | 5.3 ± 0.8 | 5.2 ± 0.7 | 0.1 ± 0.3 | 4.9 ± 0.7 | 1.1 ± 1.5 |

## H2: in how many seeds did the learned rules make a learning error?

One pair of trees is learned per seed. Without randomness, a tree is right or wrong the same way in every run, so for the learned models the bars mostly show the share of seeds whose tree learned a wrong rule.

Each cell is the number of seeds in which at least one run of the group's chains broke with L1 or L3, out of all seeds. Errors hidden behind an earlier break are not counted, since only the first failure is labeled.

| family / goal | true | n=5 | n=20 | n=200 |
|---|---|---|---|---|
| moves | 0/10 | 9/10 | 7/10 | 8/10 |
| v1 | 0/10 | 2/10 | 0/10 | 0/10 |
| moves/workbench | 0/10 | 0/10 | 0/10 | 0/10 |
| moves/wood_pickaxe | 0/10 | 0/10 | 0/10 | 0/10 |
| moves/stone_pickaxe | 0/10 | 2/10 | 0/10 | 0/10 |
| moves/iron_pickaxe | 0/10 | 8/10 | 7/10 | 8/10 |
| moves/furnace | 0/10 | 0/10 | 0/10 | 0/10 |
| moves/wood_sword | 0/10 | 2/10 | 0/10 | 0/10 |
| moves/stone_sword | 0/10 | 0/10 | 0/10 | 0/10 |
| moves/iron_sword | 0/10 | 7/10 | 7/10 | 8/10 |

## Where the chains break: handoffs

Failed runs of the 18 main chains, summed over chains and seeds and sorted by the skill the label is charged to and the skill before it. Each cell is a % of all failed runs of that model. Only handoffs with at least 1% for some model are shown. "chains" is the number of chains in which the handoff occurs.

| previous -> skill | label | chains | true | n=5 | n=20 | n=200 |
|---|---|---|---|---|---|---|
| mine_coal -> mine_stone | L2 | 2 | 35.4 | 13.7 | 20.7 | 28.0 |
| walk_to_workbench -> make_stone_pickaxe | L1 | 11 | 0.0 | 31.6 | 0.0 | 0.0 |
| mine_stone -> mine_coal | L4 | 2 | 20.5 | 8.8 | 15.7 | 19.6 |
| make_wood_pickaxe -> mine_stone | L2 | 9 | 17.8 | 7.7 | 13.7 | 17.0 |
| mine_coal -> mine_stone | L1 | 2 | 0.0 | 2.1 | 15.4 | 4.5 |
| mine_stone -> mine_coal | L2 | 2 | 14.4 | 5.2 | 9.7 | 13.8 |
| place_furnace -> make_iron_pickaxe | L1 | 4 | 0.0 | 9.4 | 2.1 | 0.0 |
| place_furnace -> make_iron_sword | L1 | 4 | 0.0 | 6.7 | 0.0 | 0.0 |
| mine_coal -> mine_stone | L2_detected | 2 | 0.0 | 1.5 | 6.6 | 5.9 |
| walk_to_mine -> mine_stone | L2 | 3 | 5.9 | 2.6 | 4.6 | 5.7 |
| mine_stone -> mine_coal | L1 | 2 | 0.0 | 2.1 | 5.6 | 0.0 |
| place_workbench -> make_wood_sword | L1 | 1 | 0.0 | 5.2 | 0.0 | 0.0 |
| mine_coal -> mine_stone | L4 | 2 | 3.4 | 1.5 | 2.6 | 3.3 |
| mine_stone -> mine_coal | L2_detected | 2 | 0.0 | 1.0 | 1.4 | 0.0 |
| place_furnace -> make_iron_pickaxe | L4 | 4 | 1.0 | 0.4 | 0.7 | 0.9 |
| place_furnace -> make_iron_sword | L4 | 4 | 1.0 | 0.4 | 0.7 | 0.9 |

## Chains that fail the validation condition (reported apart)

These chains break even with the true rules and no randomness, so they are left out of every result above. Cells are % of runs per label, mean ± sd over the seeds.

| chain | model | ok | L1 | L2 | L2_detected | L4 | L4_detected | L4_undetected | L4_worn_out | L1_proposal |
|---|---|---|---|---|---|---|---|---|---|---|
| v1/iron_pickaxe | true | 55.4 ± 2.7 | 0.0 ± 0.0 | 15.1 ± 2.8 | 0.0 ± 0.0 | 29.5 ± 2.0 | 29.5 ± 2.0 | 0.0 ± 0.0 | 16.8 ± 2.1 | 0.0 ± 0.0 |
| v1/iron_pickaxe | n=5 | 29.6 ± 22.2 | 28.7 ± 25.7 | 13.1 ± 4.5 | 2.0 ± 3.3 | 26.6 ± 4.9 | 13.7 ± 11.9 | 12.8 ± 9.7 | 16.8 ± 2.1 | 41.5 ± 26.8 |
| v1/iron_pickaxe | n=20 | 44.6 ± 19.3 | 11.6 ± 21.5 | 13.7 ± 5.1 | 1.5 ± 3.1 | 28.7 ± 2.8 | 18.1 ± 9.2 | 10.6 ± 10.2 | 16.8 ± 2.1 | 22.2 ± 18.8 |
| v1/iron_pickaxe | n=200 | 55.4 ± 2.7 | 0.0 ± 0.0 | 15.1 ± 2.8 | 0.0 ± 0.0 | 29.5 ± 2.0 | 29.5 ± 2.0 | 0.0 ± 0.0 | 16.8 ± 2.1 | 0.0 ± 0.0 |
