# Experiment 3, failure distribution: generated+fail0.2+dur8

10 seeds, 200 runs of every chain per seed and model (the runs of experiments.predict). Every failed run has one label, the first failure along the chain. Cells: mean ± standard deviation over the seeds, in %.

L1 = I' refused a start that would have worked; L2 = good start, the run itself failed; L3_early / L3_late = T' stopped too early / too late; L4 = the previous skill ended well but its end state is outside the next skill's I; detected = I' refused to start, so the agent knew it could not go on.

## Share of failed runs per label (H1)

The chains are prefixes of each other and run run-for-run in the same worlds, so a failure in an early skill shows up in every chain that contains it; chains are therefore not pooled. Chains with no failure for any model are left out.

| chain | model | failed runs | L1 | L2 | L3_early | L4 | detected |
|---|---|---|---|---|---|---|---|
| stone | true | 5.9 ± 1.5 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| stone | n=5 | 12.2 ± 19.7 | 0.0 ± 0.0 | 90.0 ± 31.6 | 10.0 ± 31.6 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| stone | n=20 | 5.9 ± 1.5 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| stone | n=200 | 5.9 ± 1.5 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| stone_pickaxe | true | 5.9 ± 1.5 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| stone_pickaxe | n=5 | 12.2 ± 19.7 | 0.0 ± 0.0 | 90.0 ± 31.6 | 10.0 ± 31.6 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| stone_pickaxe | n=20 | 5.9 ± 1.5 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| stone_pickaxe | n=200 | 5.9 ± 1.5 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| furnace | true | 5.9 ± 1.5 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| furnace | n=5 | 12.2 ± 19.7 | 0.0 ± 0.0 | 90.0 ± 31.6 | 10.0 ± 31.6 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| furnace | n=20 | 5.9 ± 1.5 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| furnace | n=200 | 5.9 ± 1.5 | 0.0 ± 0.0 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| iron_pickaxe | true | 43.3 ± 4.2 | 0.0 ± 0.0 | 27.5 ± 4.6 | 0.0 ± 0.0 | 72.5 ± 4.6 | 72.5 ± 4.6 |
| iron_pickaxe | n=5 | 57.3 ± 19.4 | 17.0 ± 23.3 | 20.9 ± 9.5 | 11.7 ± 27.1 | 50.3 ± 24.2 | 33.4 ± 21.7 |
| iron_pickaxe | n=20 | 48.1 ± 9.5 | 12.0 ± 15.7 | 25.2 ± 5.5 | 0.0 ± 0.0 | 62.8 ± 13.4 | 60.7 ± 14.6 |
| iron_pickaxe | n=200 | 43.3 ± 4.2 | 0.0 ± 0.0 | 27.5 ± 4.6 | 0.0 ± 0.0 | 72.5 ± 4.6 | 72.5 ± 4.6 |

failed runs = % of all runs; the label columns and detected = % of the failed runs (seeds with no failed run left out).

## % of runs broken by each label, per chain (H2: compare true with the n's)

### wood_pickaxe (4 skills)

| model | ok | L1 | L2 | L3_early | L4 | of which detected |
|---|---|---|---|---|---|---|
| true | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| n=5 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| n=20 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| n=200 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

### stone (6 skills)

| model | ok | L1 | L2 | L3_early | L4 | of which detected |
|---|---|---|---|---|---|---|
| true | 94.0 ± 1.5 | 0.0 ± 0.0 | 5.9 ± 1.5 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| n=5 | 87.8 ± 19.7 | 0.0 ± 0.0 | 5.3 ± 2.4 | 6.8 ± 21.5 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| n=20 | 94.0 ± 1.5 | 0.0 ± 0.0 | 5.9 ± 1.5 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| n=200 | 94.0 ± 1.5 | 0.0 ± 0.0 | 5.9 ± 1.5 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

### stone_pickaxe (8 skills)

| model | ok | L1 | L2 | L3_early | L4 | of which detected |
|---|---|---|---|---|---|---|
| true | 94.0 ± 1.5 | 0.0 ± 0.0 | 5.9 ± 1.5 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| n=5 | 87.8 ± 19.7 | 0.0 ± 0.0 | 5.3 ± 2.4 | 6.8 ± 21.5 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| n=20 | 94.0 ± 1.5 | 0.0 ± 0.0 | 5.9 ± 1.5 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| n=200 | 94.0 ± 1.5 | 0.0 ± 0.0 | 5.9 ± 1.5 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

### furnace (9 skills)

| model | ok | L1 | L2 | L3_early | L4 | of which detected |
|---|---|---|---|---|---|---|
| true | 94.0 ± 1.5 | 0.0 ± 0.0 | 5.9 ± 1.5 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| n=5 | 87.8 ± 19.7 | 0.0 ± 0.0 | 5.3 ± 2.4 | 6.8 ± 21.5 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| n=20 | 94.0 ± 1.5 | 0.0 ± 0.0 | 5.9 ± 1.5 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| n=200 | 94.0 ± 1.5 | 0.0 ± 0.0 | 5.9 ± 1.5 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

### iron_pickaxe (14 skills)

| model | ok | L1 | L2 | L3_early | L4 | of which detected |
|---|---|---|---|---|---|---|
| true | 56.7 ± 4.2 | 0.0 ± 0.0 | 11.9 ± 2.6 | 0.0 ± 0.0 | 31.4 ± 3.1 | 31.4 ± 3.1 |
| n=5 | 42.7 ± 19.4 | 12.8 ± 22.2 | 10.9 ± 4.5 | 8.7 ± 21.3 | 24.9 ± 8.0 | 17.7 ± 9.6 |
| n=20 | 51.9 ± 9.5 | 7.0 ± 9.1 | 11.9 ± 2.6 | 0.0 ± 0.0 | 29.1 ± 2.5 | 28.7 ± 6.7 |
| n=200 | 56.7 ± 4.2 | 0.0 ± 0.0 | 11.9 ± 2.6 | 0.0 ± 0.0 | 31.4 ± 3.1 | 31.4 ± 3.1 |

## Where the chains break

Every (step, label) that breaks at least 0.5% of the runs of a chain for some model; % of the runs of that chain.

| chain | step | skill | label | true | n=5 | n=20 | n=200 |
|---|---|---|---|---|---|---|---|
| stone | 6 | mine_stone | L2 | 5.9 ± 1.5 | 5.3 ± 2.4 | 5.9 ± 1.5 | 5.9 ± 1.5 |
| stone | 6 | mine_stone | L3_early | 0.0 ± 0.0 | 6.8 ± 21.5 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| stone_pickaxe | 6 | mine_stone | L2 | 5.9 ± 1.5 | 5.3 ± 2.4 | 5.9 ± 1.5 | 5.9 ± 1.5 |
| stone_pickaxe | 6 | mine_stone | L3_early | 0.0 ± 0.0 | 6.8 ± 21.5 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| furnace | 6 | mine_stone | L2 | 5.9 ± 1.5 | 5.3 ± 2.4 | 5.9 ± 1.5 | 5.9 ± 1.5 |
| furnace | 6 | mine_stone | L3_early | 0.0 ± 0.0 | 6.8 ± 21.5 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| iron_pickaxe | 6 | mine_stone | L2 | 5.9 ± 1.5 | 5.3 ± 2.4 | 5.9 ± 1.5 | 5.9 ± 1.5 |
| iron_pickaxe | 6 | mine_stone | L3_early | 0.0 ± 0.0 | 6.8 ± 21.5 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| iron_pickaxe | 7 | mine_coal | L1 | 0.0 ± 0.0 | 6.5 ± 8.5 | 7.0 ± 9.1 | 0.0 ± 0.0 |
| iron_pickaxe | 7 | mine_coal | L2 | 6.0 ± 1.6 | 5.5 ± 2.4 | 6.0 ± 1.6 | 6.0 ± 1.6 |
| iron_pickaxe | 7 | mine_coal | L4 | 9.0 ± 2.4 | 8.0 ± 3.7 | 9.0 ± 2.4 | 9.0 ± 2.4 |
| iron_pickaxe | 9 | make_stone_pickaxe | L1 | 0.0 ± 0.0 | 5.7 ± 18.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| iron_pickaxe | 12 | mine_iron | L1 | 0.0 ± 0.0 | 0.7 ± 2.1 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| iron_pickaxe | 12 | mine_iron | L3_early | 0.0 ± 0.0 | 1.8 ± 4.3 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| iron_pickaxe | 14 | make_iron_pickaxe | L4 | 22.4 ± 2.2 | 16.9 ± 7.6 | 20.2 ± 2.0 | 22.4 ± 2.2 |
