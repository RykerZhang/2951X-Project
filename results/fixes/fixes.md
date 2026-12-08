# Handbook, part 2: do the fixes work?

Each fix is triggered by a symptom the agent can see at runtime, never by the true label. probe answers a refused start (L1): start anyway, once, and learn from what happens. renew answers pickaxe wear (L2 and the worn-out L4): craft a new pickaxe before a mining skill that cannot start or would fail with probability above EPS = 0.05, or after a stall with a broken pickaxe. backtrack answers a stall (L3_early): go back to an earlier collecting skill, collect up to MAX_EXTRA = 2 more items, and replay the chain from there. bridge answers a refused start (L4 from a wrong plan; with probe on, only once probe has failed): try the walking skills in a fixed order until I' accepts the skill.

The fixes were developed on these same seeds and worlds. backtrack's learning rule was changed after the first runs, when wrong examples were found (see the docstring of experiments/fixes.py), and no confirmation on new seeds was run, so the success numbers below may be optimistic. The fixes also use knowledge of the skills: renew knows the true collect failure probability, backtrack knows which skills collect, and bridge tries a fixed list of walking skills.

We used 10 seeds x 50 runs of every chain, for each world, chain set, model and configuration, on the 20x20 map. World A has generated layouts and no randomness knobs; world B adds collect failures with probability 0.2. Every configuration runs in the same worlds and starts from the same freshly trained model of the seed. "none" means no fix; it is the baseline, as in Experiment 2. "all" means all four fixes together. A run succeeds if the goal is in the inventory at the end.

There are two chain sets. main has the 18 main chains. declared has 36 chains from a planner model that believes collecting leaves the agent where it was. Those chains break even with the true rules, so they are not in the main results.

The labels are those of the baseline run. L1 means I' refused a start that would have worked. L2 means the start was fine but the run failed; _detected means I' refused a start that would have failed. L3_early means T' fired before the subgoal held. L4 means the previous skill ended well, but its end state is outside the next skill's I; _detected means I' refused.

## World A, main chains

### Success (% of runs, mean ± sd over the seeds)

| model | none | probe | renew | backtrack | bridge | all |
|---|---|---|---|---|---|---|
| true | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 |
| n=5 | 79.0 ± 26.1 | 85.0 ± 28.0 | 79.0 ± 26.1 | 84.0 ± 27.0 | 79.0 ± 26.1 | 90.6 ± 28.0 |
| n=20 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 |
| n=200 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 | 100.0 ± 0.0 |

### Which breaks each fix repairs

Each row is a label of the baseline run, with its share of all runs. Each cell is the % of those runs that reach the goal under that configuration, summed over the seeds. The ok row shows harm: if a fix breaks runs that worked without it, the value drops below 100.

true:

| baseline label | % of runs | none | probe | renew | backtrack | bridge | all |
|---|---|---|---|---|---|---|---|
| ok | 100.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |

n=5:

| baseline label | % of runs | none | probe | renew | backtrack | bridge | all |
|---|---|---|---|---|---|---|---|
| ok | 78.96 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| L1 | 15.49 | 0.0 | 39.0 | 0.0 | 0.0 | 0.0 | 39.0 |
| L3_early | 5.56 | 0.0 | 0.0 | 0.0 | 90.0 | 0.0 | 100.0 |

n=20:

| baseline label | % of runs | none | probe | renew | backtrack | bridge | all |
|---|---|---|---|---|---|---|---|
| ok | 100.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |

n=200:

| baseline label | % of runs | none | probe | renew | backtrack | bridge | all |
|---|---|---|---|---|---|---|---|
| ok | 100.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |

### Learning over the runs and fix usage

Success in the first and the second half of a seed's runs, and how often each fix acted per run. The runs with fixes keep learning from one run to the next; the baseline does not.

| model | config | first half | second half | probe | renew | backtrack | (not learned: replay not clean) | bridge |
|---|---|---|---|---|---|---|---|---|
| true | none | 100.0 | 100.0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| true | probe | 100.0 | 100.0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| true | renew | 100.0 | 100.0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| true | backtrack | 100.0 | 100.0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| true | bridge | 100.0 | 100.0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| true | all | 100.0 | 100.0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=5 | none | 79.0 | 78.9 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=5 | probe | 85.0 | 85.0 | 0.095 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=5 | renew | 79.0 | 78.9 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=5 | backtrack | 84.0 | 83.9 | 0.000 | 0.000 | 0.001 | 0.000 | 0.000 |
| n=5 | bridge | 79.0 | 78.9 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=5 | all | 90.6 | 90.6 | 0.095 | 0.000 | 0.001 | 0.000 | 0.000 |
| n=20 | none | 100.0 | 100.0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=20 | probe | 100.0 | 100.0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=20 | renew | 100.0 | 100.0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=20 | backtrack | 100.0 | 100.0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=20 | bridge | 100.0 | 100.0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=20 | all | 100.0 | 100.0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=200 | none | 100.0 | 100.0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=200 | probe | 100.0 | 100.0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=200 | renew | 100.0 | 100.0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=200 | backtrack | 100.0 | 100.0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=200 | bridge | 100.0 | 100.0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=200 | all | 100.0 | 100.0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |

## World A, declared chains

### Success (% of runs, mean ± sd over the seeds)

| model | none | probe | renew | backtrack | bridge | all |
|---|---|---|---|---|---|---|
| true | 11.1 ± 0.0 | 11.1 ± 0.0 | 11.1 ± 0.0 | 11.1 ± 0.0 | 38.6 ± 0.4 | 38.6 ± 0.4 |
| n=5 | 10.0 ± 1.9 | 10.3 ± 1.9 | 10.0 ± 1.9 | 10.1 ± 2.1 | 20.9 ± 8.5 | 23.2 ± 9.3 |
| n=20 | 11.1 ± 0.0 | 11.1 ± 0.0 | 11.1 ± 0.0 | 11.4 ± 0.9 | 33.1 ± 1.1 | 33.4 ± 0.5 |
| n=200 | 11.1 ± 0.0 | 11.1 ± 0.0 | 11.1 ± 0.0 | 11.1 ± 0.0 | 33.4 ± 0.5 | 33.4 ± 0.5 |

### Which breaks each fix repairs

Each row is a label of the baseline run, with its share of all runs. Each cell is the % of those runs that reach the goal under that configuration, summed over the seeds. The ok row shows harm: if a fix breaks runs that worked without it, the value drops below 100.

true:

| baseline label | % of runs | none | probe | renew | backtrack | bridge | all |
|---|---|---|---|---|---|---|---|
| ok | 11.11 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| L4_detected | 88.89 | 0.0 | 0.0 | 0.0 | 0.0 | 30.9 | 30.9 |

n=5:

| baseline label | % of runs | none | probe | renew | backtrack | bridge | all |
|---|---|---|---|---|---|---|---|
| ok | 10.00 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| L4_detected | 66.94 | 0.0 | 0.0 | 0.0 | 0.0 | 16.2 | 18.5 |
| L1 | 10.00 | 0.0 | 2.8 | 0.0 | 0.0 | 0.0 | 2.8 |
| L4 | 9.72 | 0.0 | 0.0 | 0.0 | 1.5 | 0.0 | 3.7 |
| L3_early | 3.33 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 4.3 |

n=20:

| baseline label | % of runs | none | probe | renew | backtrack | bridge | all |
|---|---|---|---|---|---|---|---|
| ok | 11.11 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| L4_detected | 88.61 | 0.0 | 0.0 | 0.0 | 0.0 | 24.8 | 24.8 |
| L4 | 0.28 | 0.0 | 0.0 | 0.0 | 100.0 | 0.0 | 100.0 |

n=200:

| baseline label | % of runs | none | probe | renew | backtrack | bridge | all |
|---|---|---|---|---|---|---|---|
| ok | 11.11 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| L4_detected | 88.89 | 0.0 | 0.0 | 0.0 | 0.0 | 25.0 | 25.0 |

### Learning over the runs and fix usage

Success in the first and the second half of a seed's runs, and how often each fix acted per run. The runs with fixes keep learning from one run to the next; the baseline does not.

| model | config | first half | second half | probe | renew | backtrack | (not learned: replay not clean) | bridge |
|---|---|---|---|---|---|---|---|---|
| true | none | 11.1 | 11.1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| true | probe | 11.1 | 11.1 | 0.889 | 0.000 | 0.000 | 0.000 | 0.000 |
| true | renew | 11.1 | 11.1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| true | backtrack | 11.1 | 11.1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| true | bridge | 38.7 | 38.4 | 0.000 | 0.000 | 0.000 | 0.000 | 1.108 |
| true | all | 38.7 | 38.4 | 1.722 | 0.000 | 0.000 | 0.000 | 1.108 |
| n=5 | none | 10.0 | 10.0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=5 | probe | 10.3 | 10.3 | 0.728 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=5 | renew | 10.0 | 10.0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=5 | backtrack | 10.1 | 10.2 | 0.000 | 0.000 | 0.419 | 0.013 | 0.000 |
| n=5 | bridge | 20.9 | 20.8 | 0.000 | 0.000 | 0.000 | 0.000 | 0.936 |
| n=5 | all | 22.4 | 23.9 | 1.089 | 0.000 | 1.933 | 0.029 | 0.891 |
| n=20 | none | 11.1 | 11.1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=20 | probe | 11.1 | 11.1 | 0.886 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=20 | renew | 11.1 | 11.1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=20 | backtrack | 11.4 | 11.4 | 0.000 | 0.000 | 0.008 | 0.003 | 0.000 |
| n=20 | bridge | 33.4 | 32.8 | 0.000 | 0.000 | 0.000 | 0.000 | 1.324 |
| n=20 | all | 33.7 | 33.1 | 1.592 | 0.000 | 0.946 | 0.003 | 1.324 |
| n=200 | none | 11.1 | 11.1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=200 | probe | 11.1 | 11.1 | 0.889 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=200 | renew | 11.1 | 11.1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=200 | backtrack | 11.1 | 11.1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=200 | bridge | 33.7 | 33.0 | 0.000 | 0.000 | 0.000 | 0.000 | 1.056 |
| n=200 | all | 33.7 | 33.0 | 1.722 | 0.000 | 0.000 | 0.000 | 1.056 |

## World B, main chains

### Success (% of runs, mean ± sd over the seeds)

| model | none | probe | renew | backtrack | bridge | all |
|---|---|---|---|---|---|---|
| true | 91.8 ± 1.2 | 91.8 ± 1.2 | 100.0 ± 0.0 | 91.8 ± 1.2 | 91.8 ± 1.2 | 100.0 ± 0.0 |
| n=5 | 69.6 ± 23.4 | 83.1 ± 25.4 | 71.2 ± 25.3 | 69.6 ± 23.4 | 69.9 ± 23.5 | 86.8 ± 27.7 |
| n=20 | 89.5 ± 4.0 | 91.8 ± 1.2 | 95.5 ± 3.5 | 89.5 ± 4.0 | 90.3 ± 3.2 | 99.6 ± 0.8 |
| n=200 | 90.7 ± 1.3 | 91.8 ± 1.2 | 96.5 ± 3.9 | 90.7 ± 1.3 | 91.6 ± 1.2 | 99.4 ± 1.4 |

### Which breaks each fix repairs

Each row is a label of the baseline run, with its share of all runs. Each cell is the % of those runs that reach the goal under that configuration, summed over the seeds. The ok row shows harm: if a fix breaks runs that worked without it, the value drops below 100.

true:

| baseline label | % of runs | none | probe | renew | backtrack | bridge | all |
|---|---|---|---|---|---|---|---|
| ok | 91.78 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| L2 | 5.80 | 0.0 | 0.0 | 100.0 | 0.0 | 0.0 | 100.0 |
| L4_detected | 2.42 | 0.0 | 0.0 | 100.0 | 0.0 | 0.0 | 100.0 |

n=5:

| baseline label | % of runs | none | probe | renew | backtrack | bridge | all |
|---|---|---|---|---|---|---|---|
| ok | 69.60 | 100.0 | 100.0 | 95.5 | 100.0 | 100.0 | 98.4 |
| L1 | 23.33 | 0.0 | 57.9 | 7.1 | 0.0 | 1.2 | 55.0 |
| L2 | 3.96 | 0.0 | 0.0 | 54.5 | 0.0 | 0.0 | 83.7 |
| L4 | 1.29 | 0.0 | 0.0 | 44.8 | 0.0 | 0.0 | 81.0 |
| L2_detected | 1.00 | 0.0 | 0.0 | 31.1 | 0.0 | 0.0 | 48.9 |
| L4_detected | 0.82 | 0.0 | 0.0 | 2.7 | 0.0 | 0.0 | 73.0 |

n=20:

| baseline label | % of runs | none | probe | renew | backtrack | bridge | all |
|---|---|---|---|---|---|---|---|
| ok | 89.47 | 100.0 | 100.0 | 97.9 | 100.0 | 100.0 | 100.0 |
| L2 | 5.13 | 0.0 | 0.0 | 85.3 | 0.0 | 0.0 | 93.1 |
| L1 | 2.31 | 0.0 | 100.0 | 58.7 | 0.0 | 35.6 | 100.0 |
| L4_detected | 2.00 | 0.0 | 0.0 | 58.9 | 0.0 | 0.0 | 100.0 |
| L2_detected | 0.67 | 0.0 | 0.0 | 96.7 | 0.0 | 0.0 | 100.0 |
| L4 | 0.42 | 0.0 | 0.0 | 100.0 | 0.0 | 0.0 | 100.0 |

n=200:

| baseline label | % of runs | none | probe | renew | backtrack | bridge | all |
|---|---|---|---|---|---|---|---|
| ok | 90.67 | 100.0 | 100.0 | 98.7 | 100.0 | 100.0 | 100.0 |
| L2 | 4.76 | 0.0 | 0.0 | 79.0 | 0.0 | 0.0 | 87.9 |
| L4_detected | 2.38 | 0.0 | 0.0 | 69.2 | 0.0 | 0.0 | 100.0 |
| L1 | 1.11 | 0.0 | 100.0 | 56.0 | 0.0 | 84.0 | 100.0 |
| L2_detected | 1.04 | 0.0 | 0.0 | 93.6 | 0.0 | 0.0 | 97.9 |
| L4 | 0.04 | 0.0 | 0.0 | 100.0 | 0.0 | 0.0 | 100.0 |

### Learning over the runs and fix usage

Success in the first and the second half of a seed's runs, and how often each fix acted per run. The runs with fixes keep learning from one run to the next; the baseline does not.

| model | config | first half | second half | probe | renew | backtrack | (not learned: replay not clean) | bridge |
|---|---|---|---|---|---|---|---|---|
| true | none | 92.2 | 91.3 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| true | probe | 92.2 | 91.3 | 0.024 | 0.000 | 0.000 | 0.000 | 0.000 |
| true | renew | 100.0 | 100.0 | 0.000 | 0.208 | 0.000 | 0.000 | 0.000 |
| true | backtrack | 92.2 | 91.3 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| true | bridge | 92.2 | 91.3 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| true | all | 100.0 | 100.0 | 0.000 | 0.208 | 0.000 | 0.000 | 0.000 |
| n=5 | none | 70.1 | 69.1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=5 | probe | 83.5 | 82.7 | 0.105 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=5 | renew | 71.3 | 71.1 | 0.000 | 0.176 | 0.000 | 0.000 | 0.000 |
| n=5 | backtrack | 70.1 | 69.1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=5 | bridge | 70.4 | 69.4 | 0.000 | 0.000 | 0.000 | 0.000 | 0.011 |
| n=5 | all | 86.8 | 86.7 | 0.097 | 0.189 | 0.216 | 0.017 | 0.000 |
| n=20 | none | 89.8 | 89.1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=20 | probe | 92.2 | 91.3 | 0.020 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=20 | renew | 95.4 | 95.7 | 0.000 | 0.208 | 0.000 | 0.000 | 0.000 |
| n=20 | backtrack | 89.8 | 89.1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=20 | bridge | 90.7 | 89.8 | 0.000 | 0.000 | 0.000 | 0.000 | 0.011 |
| n=20 | all | 99.4 | 99.9 | 0.000 | 0.208 | 0.034 | 0.031 | 0.000 |
| n=200 | none | 91.2 | 90.1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=200 | probe | 92.2 | 91.3 | 0.035 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=200 | renew | 96.9 | 96.1 | 0.000 | 0.208 | 0.000 | 0.000 | 0.000 |
| n=200 | backtrack | 91.2 | 90.1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=200 | bridge | 92.0 | 91.2 | 0.000 | 0.000 | 0.000 | 0.000 | 0.015 |
| n=200 | all | 99.8 | 99.0 | 0.000 | 0.208 | 0.052 | 0.029 | 0.000 |

## World B, declared chains

### Success (% of runs, mean ± sd over the seeds)

| model | none | probe | renew | backtrack | bridge | all |
|---|---|---|---|---|---|---|
| true | 11.1 ± 0.1 | 11.1 ± 0.1 | 11.1 ± 0.0 | 11.1 ± 0.1 | 34.7 ± 0.7 | 38.6 ± 0.4 |
| n=5 | 9.9 ± 1.9 | 10.2 ± 1.9 | 10.0 ± 1.9 | 10.1 ± 2.0 | 18.1 ± 7.0 | 18.6 ± 7.5 |
| n=20 | 11.1 ± 0.1 | 11.1 ± 0.1 | 11.1 ± 0.0 | 11.1 ± 0.1 | 29.9 ± 1.0 | 31.5 ± 2.7 |
| n=200 | 11.1 ± 0.1 | 11.1 ± 0.1 | 11.1 ± 0.1 | 11.1 ± 0.1 | 30.1 ± 0.4 | 31.7 ± 2.1 |

### Which breaks each fix repairs

Each row is a label of the baseline run, with its share of all runs. Each cell is the % of those runs that reach the goal under that configuration, summed over the seeds. The ok row shows harm: if a fix breaks runs that worked without it, the value drops below 100.

true:

| baseline label | % of runs | none | probe | renew | backtrack | bridge | all |
|---|---|---|---|---|---|---|---|
| ok | 11.06 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| L4_detected | 80.14 | 0.0 | 0.0 | 0.0 | 0.0 | 29.5 | 31.0 |
| L2 | 8.80 | 0.0 | 0.0 | 0.6 | 0.0 | 0.0 | 30.4 |

n=5:

| baseline label | % of runs | none | probe | renew | backtrack | bridge | all |
|---|---|---|---|---|---|---|---|
| ok | 9.95 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| L4_detected | 50.21 | 0.0 | 0.0 | 0.0 | 0.0 | 15.9 | 14.2 |
| L1 | 16.61 | 0.0 | 1.7 | 0.0 | 0.0 | 0.7 | 3.8 |
| L4 | 15.71 | 0.0 | 0.0 | 0.0 | 0.7 | 0.0 | 3.3 |
| L2 | 5.84 | 0.0 | 0.0 | 0.9 | 0.0 | 0.0 | 6.1 |
| L2_detected | 1.69 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |

n=20:

| baseline label | % of runs | none | probe | renew | backtrack | bridge | all |
|---|---|---|---|---|---|---|---|
| ok | 11.06 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| L4_detected | 76.88 | 0.0 | 0.0 | 0.0 | 0.0 | 24.1 | 23.6 |
| L2 | 7.74 | 0.0 | 0.0 | 0.6 | 0.0 | 0.0 | 20.4 |
| L1 | 2.57 | 0.0 | 0.0 | 0.0 | 0.0 | 12.6 | 17.7 |
| L2_detected | 1.06 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 14.7 |
| L4 | 0.70 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 20.6 |

n=200:

| baseline label | % of runs | none | probe | renew | backtrack | bridge | all |
|---|---|---|---|---|---|---|---|
| ok | 11.06 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| L4_detected | 78.18 | 0.0 | 0.0 | 0.0 | 0.0 | 23.9 | 24.0 |
| L2 | 7.14 | 0.0 | 0.0 | 0.5 | 0.0 | 0.0 | 18.8 |
| L1 | 1.93 | 0.0 | 0.0 | 0.0 | 0.0 | 19.0 | 8.0 |
| L2_detected | 1.66 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 19.5 |
| L4 | 0.03 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 33.3 |

### Learning over the runs and fix usage

Success in the first and the second half of a seed's runs, and how often each fix acted per run. The runs with fixes keep learning from one run to the next; the baseline does not.

| model | config | first half | second half | probe | renew | backtrack | (not learned: replay not clean) | bridge |
|---|---|---|---|---|---|---|---|---|
| true | none | 11.1 | 11.1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| true | probe | 11.1 | 11.1 | 0.801 | 0.000 | 0.000 | 0.000 | 0.000 |
| true | renew | 11.1 | 11.1 | 0.000 | 0.345 | 0.000 | 0.000 | 0.000 |
| true | backtrack | 11.1 | 11.1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| true | bridge | 35.0 | 34.4 | 0.000 | 0.000 | 0.000 | 0.000 | 0.937 |
| true | all | 38.7 | 38.4 | 1.722 | 0.347 | 0.000 | 0.000 | 1.108 |
| n=5 | none | 10.0 | 9.9 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=5 | probe | 10.2 | 10.2 | 0.621 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=5 | renew | 10.0 | 10.0 | 0.000 | 0.294 | 0.000 | 0.000 | 0.000 |
| n=5 | backtrack | 10.1 | 10.1 | 0.000 | 0.000 | 0.451 | 0.010 | 0.000 |
| n=5 | bridge | 18.2 | 17.9 | 0.000 | 0.000 | 0.000 | 0.000 | 0.577 |
| n=5 | all | 18.6 | 18.6 | 0.808 | 0.325 | 2.147 | 0.020 | 0.525 |
| n=20 | none | 11.1 | 11.1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=20 | probe | 11.1 | 11.1 | 0.794 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=20 | renew | 11.1 | 11.1 | 0.000 | 0.345 | 0.000 | 0.000 | 0.000 |
| n=20 | backtrack | 11.1 | 11.1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=20 | bridge | 30.4 | 29.4 | 0.000 | 0.000 | 0.000 | 0.000 | 1.066 |
| n=20 | all | 31.8 | 31.3 | 1.428 | 0.347 | 1.247 | 0.004 | 1.206 |
| n=200 | none | 11.1 | 11.1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=200 | probe | 11.1 | 11.1 | 0.817 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=200 | renew | 11.1 | 11.1 | 0.000 | 0.345 | 0.000 | 0.000 | 0.000 |
| n=200 | backtrack | 11.1 | 11.1 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| n=200 | bridge | 30.7 | 29.6 | 0.000 | 0.000 | 0.000 | 0.000 | 0.915 |
| n=200 | all | 32.1 | 31.2 | 1.561 | 0.347 | 0.417 | 0.000 | 0.959 |

