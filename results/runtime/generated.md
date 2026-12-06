# Handbook, part 1: can the agent tell its break at runtime? (generated)

30 seeds x 200 runs x 18 main chains = 108000 runs per model: Experiment 2's runs, but the agent goes on where only the ground truth would stop it. The true labels equal Experiment 2's (results/predict/generated.json) for every seed, model and chain: these are the same runs.

The agent sees, for every skill: its start and end features f(s) (inventory, durability, region, stations nearby), whether its own I' let it start, whether its own T' fired, and whether some action had no effect; it knows its goal and which skills mine with a pickaxe. It never sees the true I, T, D or the labels. Its symptoms (diagnostics/label.py, label_runtime), first one along the chain:

| symptom | what the agent sees | labels it can come from (by the rules) |
|---|---|---|
| ok | every T' fired, goal in the inventory | ok, L3_early, L4 |
| refused_first | I' refused the first skill | L1, L2 |
| refused_pickaxe_broken | I' refused a mining skill, durability 0 | L4, L1, L2, L3_late, L3_early |
| refused | I' refused any other start | L1, L2, L3_late, L4, L3_early |
| stalled_pickaxe_broken | T' never fired in a mining skill, durability 0 at the end | L2, L4, L3_late, other, L3_early |
| stalled | T' never fired (out of steps) | L2, L3_late, L4, other, L3_early |
| goal_missing | every T' fired, goal not in the inventory | L3_early, L4 |

True labels: L1 = I' refused a start that would have worked; L2 = good start, the run failed (L2_detected: I' refused a start in I that would have failed); L3_early / L3_late = T' fired too early / too late; L4 = the previous skill ended well but its end state is outside the next skill's I (L4_detected: I' refused, L4: I' let it start).

## true

Rows: symptom (% of all runs); cells: % of that symptom's runs with each true label; 'one label' = the largest cell (100 = the symptom identifies its label); 'same skill' = % of the symptom's failed runs in which the label is charged to the skill where the symptom showed.

| symptom | % of runs | ok | L4_detected | one label | same skill |
|---|---|---|---|---|---|
| ok | 99.87 | 100.0 | · | 100.0 | - |
| refused | 0.13 | · | 100.0 | 100.0 | 100.0 |

Read the other way: where does each true label show up? (% of that label's runs per symptom)

| true label | % of runs | ok | refused_first | refused_pickaxe_broken | refused | stalled_pickaxe_broken | stalled | goal_missing |
|---|---|---|---|---|---|---|---|---|
| ok | 99.87 | 100.0 | · | · | · | · | · | · |
| L4_detected | 0.13 | · | · | · | 100.0 | · | · | · |

## n=5

Rows: symptom (% of all runs); cells: % of that symptom's runs with each true label; 'one label' = the largest cell (100 = the symptom identifies its label); 'same skill' = % of the symptom's failed runs in which the label is charged to the skill where the symptom showed.

| symptom | % of runs | ok | L1 | L3_early | L4 | L4_detected | one label | same skill |
|---|---|---|---|---|---|---|---|---|
| ok | 80.66 | 100.0 | · | · | · | · | 100.0 | - |
| refused | 16.66 | · | 99.8 | 0.0 | · | 0.1 | 99.8 | 100.0 |
| stalled | 2.67 | · | · | 97.0 | 3.0 | · | 97.0 | 3.0 |

Read the other way: where does each true label show up? (% of that label's runs per symptom)

| true label | % of runs | ok | refused_first | refused_pickaxe_broken | refused | stalled_pickaxe_broken | stalled | goal_missing |
|---|---|---|---|---|---|---|---|---|
| ok | 80.66 | 100.0 | · | · | · | · | · | · |
| L1 | 16.64 | · | · | · | 100.0 | · | · | · |
| L3_early | 2.59 | · | · | · | 0.1 | · | 99.9 | · |
| L4 | 0.08 | · | · | · | · | · | 100.0 | · |
| L4_detected | 0.02 | · | · | · | 100.0 | · | · | · |

## n=20

Rows: symptom (% of all runs); cells: % of that symptom's runs with each true label; 'one label' = the largest cell (100 = the symptom identifies its label); 'same skill' = % of the symptom's failed runs in which the label is charged to the skill where the symptom showed.

| symptom | % of runs | ok | L4 | L4_detected | one label | same skill |
|---|---|---|---|---|---|---|
| ok | 99.87 | 100.0 | · | · | 100.0 | - |
| refused | 0.07 | · | · | 100.0 | 100.0 | 100.0 |
| stalled | 0.05 | · | 100.0 | · | 100.0 | 100.0 |

Read the other way: where does each true label show up? (% of that label's runs per symptom)

| true label | % of runs | ok | refused_first | refused_pickaxe_broken | refused | stalled_pickaxe_broken | stalled | goal_missing |
|---|---|---|---|---|---|---|---|---|
| ok | 99.87 | 100.0 | · | · | · | · | · | · |
| L4 | 0.05 | · | · | · | · | · | 100.0 | · |
| L4_detected | 0.07 | · | · | · | 100.0 | · | · | · |

## n=200

Rows: symptom (% of all runs); cells: % of that symptom's runs with each true label; 'one label' = the largest cell (100 = the symptom identifies its label); 'same skill' = % of the symptom's failed runs in which the label is charged to the skill where the symptom showed.

| symptom | % of runs | ok | L4_detected | one label | same skill |
|---|---|---|---|---|---|
| ok | 99.87 | 100.0 | · | 100.0 | - |
| refused | 0.13 | · | 100.0 | 100.0 | 100.0 |

Read the other way: where does each true label show up? (% of that label's runs per symptom)

| true label | % of runs | ok | refused_first | refused_pickaxe_broken | refused | stalled_pickaxe_broken | stalled | goal_missing |
|---|---|---|---|---|---|---|---|---|
| ok | 99.87 | 100.0 | · | · | · | · | · | · |
| L4_detected | 0.13 | · | · | · | 100.0 | · | · | · |

