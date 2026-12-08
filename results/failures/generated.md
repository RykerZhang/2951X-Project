# Experiment 3, failure distribution: generated

This report counts how the chains of Experiment 2 broke; no new runs were made. We used 30 seeds and 200 runs of every chain per seed and model. The 18 main chains fall into 9 groups: one per goal for the planner's chains, and one group, v1, for the hand-written chains. Each failed run gets one label: the first failure along the chain. A group's value is the mean over its chains. Cells are the mean ± standard deviation over the seeds, in %.

The labels: L1 means I' refused a start that would have worked. L2 means the start was fine but the run itself failed. L2_detected means I' refused a start inside I that would have failed; the skill never ran, so it is counted apart from L2 as an avoided risk, although the chain still stops there. L3_early and L3_late mean T' stopped too early or too late. L4 means the previous skill ended well, but its end state is outside the next skill's I. Detected means I' refused to start, so the agent knew it could not go on.

World A: each world has its own layout, with no collect failures and no wear knob. Nothing in the world can make a run fail, so L2 cannot occur here (an L2 would mean a bug). That is why the plot has no L2 bars.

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

| family (chains) | model | failed runs | L1 | L3_early | L4 | detected |
|---|---|---|---|---|---|---|
| moves (14) | true | 0.2 ± 0.2 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 |
| moves (14) | n=5 | 19.1 ± 27.7 | 39.2 ± 46.4 | 10.7 ± 25.5 | 50.1 ± 48.5 | 9.8 ± 19.7 |
| moves (14) | n=20 | 0.2 ± 0.2 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 65.6 ± 35.2 |
| moves (14) | n=200 | 0.2 ± 0.2 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 |
| v1 (4) | true | 0.0 ± 0.0 | - | - | - | - |
| v1 (4) | n=5 | 20.1 ± 37.7 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| v1 (4) | n=20 | 0.0 ± 0.0 | - | - | - | - |
| v1 (4) | n=200 | 0.0 ± 0.0 | - | - | - | - |

"failed runs" is a % of all runs. The label columns and "detected" are % of the failed runs; chains and seeds with no failed run are left out.

The large sd at small n is not noise. The seeds split into trees that learned a rule wrong and trees that did not (see "in how many seeds" below).

## H1: share of failed runs per label, pooled

The table above averages shares over chains and seeds, so a chain and seed with one failed run weighs as much as one with many. H1 asks what share of the failures are L4, so this table pools every failed run of the group's chains and seeds and counts each once. "failed runs" is a % of all runs; the label columns are % of the failed runs.

| chains | model | failed runs | L1 | L3_early | L4 |
|---|---|---|---|---|---|
| moves (14) | true | 0.17 | 0.0 | 0.0 | 100.0 |
| moves (14) | n=5 | 19.11 | 81.9 | 17.4 | 0.7 |
| moves (14) | n=20 | 0.17 | 0.0 | 0.0 | 100.0 |
| moves (14) | n=200 | 0.17 | 0.0 | 0.0 | 100.0 |
| v1 (4) | true | 0.00 | - | - | - |
| v1 (4) | n=5 | 20.12 | 100.0 | 0.0 | 0.0 |
| v1 (4) | n=20 | 0.00 | - | - | - |
| v1 (4) | n=200 | 0.00 | - | - | - |
| main (18) | true | 0.13 | 0.0 | 0.0 | 100.0 |
| main (18) | n=5 | 19.34 | 86.1 | 13.4 | 0.5 |
| main (18) | n=20 | 0.13 | 0.0 | 0.0 | 100.0 |
| main (18) | n=200 | 0.13 | 0.0 | 0.0 | 100.0 |

## H1: distinct break points

A break point is one handoff (previous skill -> skill) with one label that broke at least 1% of the runs of some chain. Each one counts once, however many chains contain it, so different orderings of the same skills do not inflate the count. Break points with different previous skills can still share a cause, for example a skill that is called away from the workbench after several different collecting skills.

| model | break points | L1 | L3_early | L4 |
|---|---|---|---|---|
| true | 0 | 0 | 0 | 0 |
| n=5 | 7 | 5 | 2 | 0 |
| n=20 | 0 | 0 | 0 | 0 |
| n=200 | 0 | 0 | 0 | 0 |

| previous -> skill | label | families | chains | true: max % of a chain's runs | n=5: max % of a chain's runs | n=20: max % of a chain's runs | n=200: max % of a chain's runs |
|---|---|---|---|---|---|---|---|
| place_workbench -> make_wood_pickaxe | L1 | moves, v1 | 16 | - | 16.7 | - | - |
| place_workbench -> make_wood_sword | L1 | moves | 1 | - | 13.3 | - | - |
| walk_to_workbench -> make_stone_pickaxe | L1 | moves, v1 | 11 | - | 13.3 | - | - |
| place_furnace -> make_iron_sword | L1 | moves | 3 | - | 5.0 | - | - |
| place_furnace -> make_iron_pickaxe | L1 | moves | 2 | - | 3.3 | - | - |
| mine_coal -> mine_iron | L3_early | moves | 2 | - | 13.3 | - | - |
| mine_coal -> mine_stone | L3_early | moves | 2 | - | 10.0 | - | - |

## H1: share of failed runs per label, by goal

| goal (chains) | model | failed runs | L1 | L3_early | L4 | detected |
|---|---|---|---|---|---|---|
| moves/workbench (1) | true | 0.0 ± 0.0 | - | - | - | - |
| moves/workbench (1) | n=5 | 0.0 ± 0.0 | - | - | - | - |
| moves/workbench (1) | n=20 | 0.0 ± 0.0 | - | - | - | - |
| moves/workbench (1) | n=200 | 0.0 ± 0.0 | - | - | - | - |
| moves/wood_pickaxe (1) | true | 0.0 ± 0.0 | - | - | - | - |
| moves/wood_pickaxe (1) | n=5 | 10.0 ± 30.5 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/wood_pickaxe (1) | n=20 | 0.0 ± 0.0 | - | - | - | - |
| moves/wood_pickaxe (1) | n=200 | 0.0 ± 0.0 | - | - | - | - |
| moves/stone_pickaxe (1) | true | 0.0 ± 0.0 | - | - | - | - |
| moves/stone_pickaxe (1) | n=5 | 13.3 ± 34.6 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/stone_pickaxe (1) | n=20 | 0.0 ± 0.0 | - | - | - | - |
| moves/stone_pickaxe (1) | n=200 | 0.0 ± 0.0 | - | - | - | - |
| moves/iron_pickaxe (4) | true | 0.3 ± 0.4 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 |
| moves/iron_pickaxe (4) | n=5 | 26.1 ± 35.5 | 30.0 ± 45.6 | 15.7 ± 34.7 | 54.3 ± 48.1 | 8.0 ± 27.7 |
| moves/iron_pickaxe (4) | n=20 | 0.3 ± 0.4 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 56.2 ± 51.2 |
| moves/iron_pickaxe (4) | n=200 | 0.3 ± 0.4 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 |
| moves/furnace (1) | true | 0.0 ± 0.0 | - | - | - | - |
| moves/furnace (1) | n=5 | 10.0 ± 30.5 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/furnace (1) | n=20 | 0.0 ± 0.0 | - | - | - | - |
| moves/furnace (1) | n=200 | 0.0 ± 0.0 | - | - | - | - |
| moves/wood_sword (1) | true | 0.0 ± 0.0 | - | - | - | - |
| moves/wood_sword (1) | n=5 | 13.3 ± 34.6 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/wood_sword (1) | n=20 | 0.0 ± 0.0 | - | - | - | - |
| moves/wood_sword (1) | n=200 | 0.0 ± 0.0 | - | - | - | - |
| moves/stone_sword (1) | true | 0.0 ± 0.0 | - | - | - | - |
| moves/stone_sword (1) | n=5 | 10.0 ± 30.5 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/stone_sword (1) | n=20 | 0.0 ± 0.0 | - | - | - | - |
| moves/stone_sword (1) | n=200 | 0.0 ± 0.0 | - | - | - | - |
| moves/iron_sword (4) | true | 0.3 ± 0.4 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 |
| moves/iron_sword (4) | n=5 | 26.7 ± 35.6 | 35.0 ± 45.6 | 10.7 ± 25.3 | 54.3 ± 48.1 | 13.3 ± 33.3 |
| moves/iron_sword (4) | n=20 | 0.3 ± 0.4 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 75.0 ± 44.7 |
| moves/iron_sword (4) | n=200 | 0.3 ± 0.4 | 0.0 ± 0.0 | 0.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 |
| v1 (4) | true | 0.0 ± 0.0 | - | - | - | - |
| v1 (4) | n=5 | 20.1 ± 37.7 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| v1 (4) | n=20 | 0.0 ± 0.0 | - | - | - | - |
| v1 (4) | n=200 | 0.0 ± 0.0 | - | - | - | - |

## H2: % of runs broken by each label (compare true with the n's)

L4 is split in two. Detected means I' refused to start, so the agent knew. Undetected means I' let the next skill start outside its true I.

L1_proposal = L1 + undetected L4. In the proposal, L1 also covers an I' that is too optimistic and starts the next skill outside its true I. Our labels charge that case to the handoff (L4). Both readings can be taken from this table.

| family / goal | model | ok | L1 | L3_early | L4 | L4_detected | L4_undetected | L1_proposal |
|---|---|---|---|---|---|---|---|---|
| moves | true | 99.8 ± 0.2 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.2 ± 0.2 | 0.2 ± 0.2 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves | n=5 | 80.9 ± 27.7 | 15.6 ± 28.1 | 3.3 ± 8.1 | 0.1 ± 0.2 | 0.0 ± 0.1 | 0.1 ± 0.1 | 15.8 ± 28.0 |
| moves | n=20 | 99.8 ± 0.2 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.2 ± 0.2 | 0.1 ± 0.1 | 0.1 ± 0.1 | 0.1 ± 0.1 |
| moves | n=200 | 99.8 ± 0.2 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.2 ± 0.2 | 0.2 ± 0.2 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| v1 | true | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| v1 | n=5 | 79.9 ± 37.7 | 20.1 ± 37.7 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 20.1 ± 37.7 |
| v1 | n=20 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| v1 | n=200 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/workbench | true | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/workbench | n=5 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/workbench | n=20 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/workbench | n=200 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/wood_pickaxe | true | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/wood_pickaxe | n=5 | 90.0 ± 30.5 | 10.0 ± 30.5 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 10.0 ± 30.5 |
| moves/wood_pickaxe | n=20 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/wood_pickaxe | n=200 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/stone_pickaxe | true | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/stone_pickaxe | n=5 | 86.7 ± 34.6 | 13.3 ± 34.6 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 13.3 ± 34.6 |
| moves/stone_pickaxe | n=20 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/stone_pickaxe | n=200 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/iron_pickaxe | true | 99.7 ± 0.4 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.3 ± 0.4 | 0.3 ± 0.4 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/iron_pickaxe | n=5 | 73.9 ± 35.5 | 20.0 ± 36.2 | 5.8 ± 14.2 | 0.2 ± 0.3 | 0.0 ± 0.1 | 0.2 ± 0.3 | 20.2 ± 36.1 |
| moves/iron_pickaxe | n=20 | 99.7 ± 0.4 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.3 ± 0.4 | 0.1 ± 0.3 | 0.2 ± 0.3 | 0.2 ± 0.3 |
| moves/iron_pickaxe | n=200 | 99.7 ± 0.4 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.3 ± 0.4 | 0.3 ± 0.4 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/furnace | true | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/furnace | n=5 | 90.0 ± 30.5 | 10.0 ± 30.5 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 10.0 ± 30.5 |
| moves/furnace | n=20 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/furnace | n=200 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/wood_sword | true | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/wood_sword | n=5 | 86.7 ± 34.6 | 13.3 ± 34.6 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 13.3 ± 34.6 |
| moves/wood_sword | n=20 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/wood_sword | n=200 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/stone_sword | true | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/stone_sword | n=5 | 90.0 ± 30.5 | 10.0 ± 30.5 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 10.0 ± 30.5 |
| moves/stone_sword | n=20 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/stone_sword | n=200 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/iron_sword | true | 99.7 ± 0.4 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.3 ± 0.4 | 0.3 ± 0.4 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| moves/iron_sword | n=5 | 73.3 ± 35.6 | 20.6 ± 35.4 | 5.8 ± 14.2 | 0.2 ± 0.3 | 0.1 ± 0.3 | 0.2 ± 0.2 | 20.8 ± 35.3 |
| moves/iron_sword | n=20 | 99.7 ± 0.4 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.3 ± 0.4 | 0.2 ± 0.3 | 0.1 ± 0.3 | 0.1 ± 0.3 |
| moves/iron_sword | n=200 | 99.7 ± 0.4 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.3 ± 0.4 | 0.3 ± 0.4 | 0.0 ± 0.0 | 0.0 ± 0.0 |

## H2: in how many seeds did the learned rules make a learning error?

One pair of trees is learned per seed. Without randomness, a tree is right or wrong the same way in every run, so for the learned models the bars mostly show the share of seeds whose tree learned a wrong rule.

Each cell is the number of seeds in which at least one run of the group's chains broke with L1 or L3, out of all seeds. Errors hidden behind an earlier break are not counted, since only the first failure is labeled.

| family / goal | true | n=5 | n=20 | n=200 |
|---|---|---|---|---|
| moves | 0/30 | 15/30 | 0/30 | 0/30 |
| v1 | 0/30 | 9/30 | 0/30 | 0/30 |
| moves/workbench | 0/30 | 0/30 | 0/30 | 0/30 |
| moves/wood_pickaxe | 0/30 | 3/30 | 0/30 | 0/30 |
| moves/stone_pickaxe | 0/30 | 4/30 | 0/30 | 0/30 |
| moves/iron_pickaxe | 0/30 | 13/30 | 0/30 | 0/30 |
| moves/furnace | 0/30 | 3/30 | 0/30 | 0/30 |
| moves/wood_sword | 0/30 | 4/30 | 0/30 | 0/30 |
| moves/stone_sword | 0/30 | 3/30 | 0/30 | 0/30 |
| moves/iron_sword | 0/30 | 13/30 | 0/30 | 0/30 |

## Where the chains break: handoffs

Failed runs of the 18 main chains, summed over chains and seeds and sorted by the skill the label is charged to and the skill before it. Each cell is a % of all failed runs of that model. Only handoffs with at least 1% for some model are shown. "chains" is the number of chains in which the handoff occurs.

| previous -> skill | label | chains | true | n=5 | n=20 | n=200 |
|---|---|---|---|---|---|---|
| place_workbench -> make_wood_pickaxe | L1 | 16 | 0.0 | 53.6 | 0.0 | 0.0 |
| place_furnace -> make_iron_pickaxe | L4 | 4 | 50.0 | 0.3 | 50.0 | 50.0 |
| place_furnace -> make_iron_sword | L4 | 4 | 50.0 | 0.3 | 50.0 | 50.0 |
| walk_to_workbench -> make_stone_pickaxe | L1 | 11 | 0.0 | 24.1 | 0.0 | 0.0 |
| mine_coal -> mine_iron | L3_early | 2 | 0.0 | 7.7 | 0.0 | 0.0 |
| mine_coal -> mine_stone | L3_early | 2 | 0.0 | 5.7 | 0.0 | 0.0 |
| place_workbench -> make_wood_sword | L1 | 1 | 0.0 | 3.8 | 0.0 | 0.0 |
| place_furnace -> make_iron_sword | L1 | 4 | 0.0 | 2.6 | 0.0 | 0.0 |
| place_furnace -> make_iron_pickaxe | L1 | 2 | 0.0 | 1.9 | 0.0 | 0.0 |

## Chains that fail the validation condition (reported apart)

These chains break even with the true rules and no randomness, so they are left out of every result above. Cells are % of runs per label, mean ± sd over the seeds.

| chain | model | ok | L1 | L3_early | L4 | L4_detected | L4_undetected | L1_proposal |
|---|---|---|---|---|---|---|---|---|
| v1/iron_pickaxe | true | 76.2 ± 2.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 23.8 ± 2.9 | 23.8 ± 2.9 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| v1/iron_pickaxe | n=5 | 48.0 ± 35.4 | 36.9 ± 45.3 | 0.0 ± 0.0 | 15.2 ± 10.8 | 5.8 ± 9.9 | 9.4 ± 11.3 | 46.3 ± 39.0 |
| v1/iron_pickaxe | n=20 | 76.2 ± 2.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 23.8 ± 2.9 | 16.5 ± 11.3 | 7.2 ± 11.3 | 7.2 ± 11.3 |
| v1/iron_pickaxe | n=200 | 76.2 ± 2.9 | 0.0 ± 0.0 | 0.0 ± 0.0 | 23.8 ± 2.9 | 23.8 ± 2.9 | 0.0 ± 0.0 | 0.0 ± 0.0 |
