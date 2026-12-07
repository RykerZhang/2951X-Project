# Handbook, part 1: can the agent tell its break at runtime? (generated+fail0.2)

These are Experiment 2's runs, 30 seeds x 200 runs x 18 main chains = 108000 runs per model. The one difference is that the agent keeps going in places where only the ground truth would have stopped it. We checked that every seed, model and chain has the same true labels as in results/predict/generated+fail0.2.json, so these really are the same runs.

For every skill, the agent sees its start and end features f(s) (inventory, durability, region, nearby stations), whether its own I' let it start, whether its own T' fired, and whether some action had no effect. It also knows its goal and which skills mine with a pickaxe. It never sees the true I, T, D or the labels.

From this it reports one symptom per run, the first one along the chain (diagnostics/label.py, label_runtime):

| symptom | what the agent sees | labels it can come from (by the rules) |
|---|---|---|
| ok | every T' fired, goal in the inventory | ok, L3_early, L4 |
| refused_first | I' refused the first skill | L1, L2 |
| refused_pickaxe_broken | I' refused a mining skill, durability 0 | L4, L1, L2, L3_late, L3_early |
| refused | I' refused any other start | L1, L2, L3_late, L4, L3_early |
| stalled_pickaxe_broken | T' never fired in a mining skill, durability 0 at the end | L2, L4, L3_late, other, L3_early |
| stalled | T' never fired (out of steps) | L2, L3_late, L4, other, L3_early |
| goal_missing | every T' fired, goal not in the inventory | L3_early, L4 |

The true labels: L1 means I' refused a start that would have worked. L2 means the start was fine but the run failed; L2_detected means I' refused a start inside I that would have failed. L3_early and L3_late mean T' fired too early or too late. L4 means the previous skill ended well, but its end state is outside the next skill's I; L4_detected means I' refused, plain L4 means I' let it start.

## true

Each row is a symptom, with its share of all runs. The cells give how that symptom's runs split over the true labels, in %. "one label" is the largest cell; 100 means the symptom alone tells the label. "same skill" is the % of the symptom's failed runs in which the label is charged to the skill where the symptom showed up.

| symptom | % of runs | ok | L2 | L4_detected | one label | same skill |
|---|---|---|---|---|---|---|
| ok | 91.20 | 100.0 | · | · | 100.0 | - |
| refused_pickaxe_broken | 0.59 | · | · | 100.0 | 100.0 | 100.0 |
| refused | 1.69 | · | · | 100.0 | 100.0 | 100.0 |
| stalled_pickaxe_broken | 6.53 | · | 100.0 | · | 100.0 | 100.0 |

The same runs the other way round: for each true label, the % of its runs that showed each symptom.

| true label | % of runs | ok | refused_first | refused_pickaxe_broken | refused | stalled_pickaxe_broken | stalled | goal_missing |
|---|---|---|---|---|---|---|---|---|
| ok | 91.20 | 100.0 | · | · | · | · | · | · |
| L2 | 6.53 | · | · | · | · | 100.0 | · | · |
| L4_detected | 2.27 | · | · | 25.8 | 74.2 | · | · | · |

## n=5

Each row is a symptom, with its share of all runs. The cells give how that symptom's runs split over the true labels, in %. "one label" is the largest cell; 100 means the symptom alone tells the label. "same skill" is the % of the symptom's failed runs in which the label is charged to the skill where the symptom showed up.

| symptom | % of runs | ok | L1 | L2 | L2_detected | L4 | L4_detected | one label | same skill |
|---|---|---|---|---|---|---|---|---|---|
| ok | 69.54 | 100.0 | · | · | · | · | · | 100.0 | - |
| refused_pickaxe_broken | 0.20 | · | · | · | · | · | 100.0 | 100.0 | 100.0 |
| refused | 24.44 | · | 93.9 | · | 4.0 | · | 2.1 | 93.9 | 100.0 |
| stalled_pickaxe_broken | 5.76 | · | · | 80.7 | · | 19.3 | · | 80.7 | 100.0 |
| stalled | 0.06 | · | · | · | · | 100.0 | · | 100.0 | 100.0 |

The same runs the other way round: for each true label, the % of its runs that showed each symptom.

| true label | % of runs | ok | refused_first | refused_pickaxe_broken | refused | stalled_pickaxe_broken | stalled | goal_missing |
|---|---|---|---|---|---|---|---|---|
| ok | 69.54 | 100.0 | · | · | · | · | · | · |
| L1 | 22.94 | · | · | · | 100.0 | · | · | · |
| L2 | 4.65 | · | · | · | · | 100.0 | · | · |
| L2_detected | 0.98 | · | · | · | 100.0 | · | · | · |
| L4 | 1.17 | · | · | · | · | 94.9 | 5.1 | · |
| L4_detected | 0.73 | · | · | 28.0 | 72.0 | · | · | · |

## n=20

Each row is a symptom, with its share of all runs. The cells give how that symptom's runs split over the true labels, in %. "one label" is the largest cell; 100 means the symptom alone tells the label. "same skill" is the % of the symptom's failed runs in which the label is charged to the skill where the symptom showed up.

| symptom | % of runs | ok | L1 | L2 | L2_detected | L4 | L4_detected | one label | same skill |
|---|---|---|---|---|---|---|---|---|---|
| ok | 88.29 | 100.0 | · | · | · | · | · | 100.0 | - |
| refused_pickaxe_broken | 0.51 | · | · | · | · | · | 100.0 | 100.0 | 100.0 |
| refused | 5.26 | · | 55.4 | · | 19.3 | · | 25.3 | 55.4 | 100.0 |
| stalled_pickaxe_broken | 5.90 | · | · | 93.5 | · | 6.5 | · | 93.5 | 100.0 |
| stalled | 0.04 | · | · | · | · | 100.0 | · | 100.0 | 100.0 |

The same runs the other way round: for each true label, the % of its runs that showed each symptom.

| true label | % of runs | ok | refused_first | refused_pickaxe_broken | refused | stalled_pickaxe_broken | stalled | goal_missing |
|---|---|---|---|---|---|---|---|---|
| ok | 88.29 | 100.0 | · | · | · | · | · | · |
| L1 | 2.91 | · | · | · | 100.0 | · | · | · |
| L2 | 5.51 | · | · | · | · | 100.0 | · | · |
| L2_detected | 1.01 | · | · | · | 100.0 | · | · | · |
| L4 | 0.42 | · | · | · | · | 90.0 | 10.0 | · |
| L4_detected | 1.84 | · | · | 27.7 | 72.3 | · | · | · |

## n=200

Each row is a symptom, with its share of all runs. The cells give how that symptom's runs split over the true labels, in %. "one label" is the largest cell; 100 means the symptom alone tells the label. "same skill" is the % of the symptom's failed runs in which the label is charged to the skill where the symptom showed up.

| symptom | % of runs | ok | L1 | L2 | L2_detected | L4 | L4_detected | one label | same skill |
|---|---|---|---|---|---|---|---|---|---|
| ok | 90.34 | 100.0 | · | · | · | · | · | 100.0 | - |
| refused_pickaxe_broken | 0.59 | · | · | · | · | · | 100.0 | 100.0 | 100.0 |
| refused | 3.30 | · | 26.2 | · | 23.7 | · | 50.2 | 50.2 | 100.0 |
| stalled_pickaxe_broken | 5.77 | · | · | 99.6 | · | 0.4 | · | 99.6 | 100.0 |

The same runs the other way round: for each true label, the % of its runs that showed each symptom.

| true label | % of runs | ok | refused_first | refused_pickaxe_broken | refused | stalled_pickaxe_broken | stalled | goal_missing |
|---|---|---|---|---|---|---|---|---|
| ok | 90.34 | 100.0 | · | · | · | · | · | · |
| L1 | 0.86 | · | · | · | 100.0 | · | · | · |
| L2 | 5.75 | · | · | · | · | 100.0 | · | · |
| L2_detected | 0.78 | · | · | · | 100.0 | · | · | · |
| L4 | 0.03 | · | · | · | · | 100.0 | · | · |
| L4_detected | 2.24 | · | · | 26.1 | 73.9 | · | · | · |

