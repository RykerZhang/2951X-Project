# Experiment 3, failure distribution: generated

10 seeds, 200 runs of every chain per seed and model (the runs of experiments.predict). Every failed run has one label, the first failure along the chain. Cells: mean ± standard deviation over the seeds, in %.

L1 = I' refused a start that would have worked; L2 = good start, the run itself failed; L3_early / L3_late = T' stopped too early / too late; L4 = the previous skill ended well but its end state is outside the next skill's I; detected = I' refused to start, so the agent knew it could not go on.

## Share of failed runs per label (H1)

The chains are prefixes of each other and run run-for-run in the same worlds, so a failure in an early skill shows up in every chain that contains it; chains are therefore not pooled. Chains with no failure for any model are left out.

| chain | model | failed runs | L1 | L4 | detected |
|---|---|---|---|---|---|
| iron_pickaxe | true | 27.3 ± 3.3 | 0.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 |
| iron_pickaxe | n=5 | 35.7 ± 22.9 | 16.7 ± 32.6 | 83.3 ± 32.6 | 67.4 ± 47.2 |
| iron_pickaxe | n=20 | 27.3 ± 3.3 | 0.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 |
| iron_pickaxe | n=200 | 27.3 ± 3.3 | 0.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 |

failed runs = % of all runs; the label columns and detected = % of the failed runs (seeds with no failed run left out).

## % of runs broken by each label, per chain (H2: compare true with the n's)

### wood_pickaxe (4 skills)

| model | ok | L1 | L4 | of which detected |
|---|---|---|---|---|
| true | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| n=5 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| n=20 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| n=200 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

### stone (6 skills)

| model | ok | L1 | L4 | of which detected |
|---|---|---|---|---|
| true | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| n=5 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| n=20 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| n=200 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

### stone_pickaxe (8 skills)

| model | ok | L1 | L4 | of which detected |
|---|---|---|---|---|
| true | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| n=5 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| n=20 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| n=200 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

### furnace (9 skills)

| model | ok | L1 | L4 | of which detected |
|---|---|---|---|---|
| true | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| n=5 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| n=20 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| n=200 | 100.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |

### iron_pickaxe (14 skills)

| model | ok | L1 | L4 | of which detected |
|---|---|---|---|---|
| true | 72.8 ± 3.3 | 0.0 ± 0.0 | 27.3 ± 3.3 | 27.3 ± 3.3 |
| n=5 | 64.3 ± 22.9 | 12.2 ± 31.2 | 23.5 ± 9.1 | 19.2 ± 13.5 |
| n=20 | 72.8 ± 3.3 | 0.0 ± 0.0 | 27.3 ± 3.3 | 27.3 ± 3.3 |
| n=200 | 72.8 ± 3.3 | 0.0 ± 0.0 | 27.3 ± 3.3 | 27.3 ± 3.3 |

## Where the chains break

Every (step, label) that breaks at least 0.5% of the runs of a chain for some model; % of the runs of that chain.

| chain | step | skill | label | true | n=5 | n=20 | n=200 |
|---|---|---|---|---|---|---|---|
| iron_pickaxe | 9 | make_stone_pickaxe | L1 | 0.0 ± 0.0 | 10.0 ± 31.6 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| iron_pickaxe | 12 | mine_iron | L1 | 0.0 ± 0.0 | 2.2 ± 5.0 | 0.0 ± 0.0 | 0.0 ± 0.0 |
| iron_pickaxe | 14 | make_iron_pickaxe | L4 | 27.3 ± 3.3 | 23.5 ± 9.1 | 27.3 ± 3.3 | 27.3 ± 3.3 |
