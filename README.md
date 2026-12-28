# Whose way of choosing parents finds better programs?

A frozen head-to-head between the parent-selection rules of **CAIN-42**, **OpenEvolve** and the **Darwin Gödel Machine**, on one optimisation task, with everything else held equal.

**CAIN's rule beat all four competitor rules.** It did not beat a plain hill-climber, and it did not clearly beat random search either: on this task those two are indistinguishable from CAIN. Both facts are below, and the second is why the first should be read carefully.

## The four preregistered tests

| Test | CAIN against | Difference | 95% interval | Tasks better:worse | p (Holm) | Verdict |
|---|---|---|---|---|---|---|
| T1 | openevolve | **−0.519** | [−0.77, −0.26] | 28:12 | 0.00054 | **WIN** |
| T2 | openevolve cells | **−0.613** | [−0.88, −0.33] | 30:10 | 0.00041 | **WIN** |
| T3 | dgm | **−0.674** | [−0.89, −0.45] | 32:8 | 0.00001 | **WIN** |
| T4 | dgm rescaled | **−0.578** | [−0.80, −0.34] | 31:9 | 0.00007 | **WIN** |

Lower is better: the score is percent waste above the lower bound. Negative difference means CAIN wasted less. Wilcoxon signed-rank on 40 paired tasks, Holm-corrected across the four tests, alpha 0.05.

## Every arm, including the ones that embarrass us

| Arm | Both worlds | uniform | weibull | Seconds |
|---|---|---|---|---|
| greedy (trivial hill-climber) | 3.262 | 3.422 | 3.101 | 2.1 |
| cain archive | 3.336 | 3.390 | 3.282 | 1.9 |
| random (fresh formulas, no search) | 3.553 | 3.432 | 3.673 | 1.7 |
| openevolve | 3.855 | 3.901 | 3.809 | 6.6 |
| dgm rescaled | 3.915 | 4.006 | 3.824 | 2.6 |
| openevolve cells | 3.949 | 3.957 | 3.941 | 15.1 |
| dgm | 4.010 | 4.096 | 3.925 | 2.4 |

Greedy and random were not among the four preregistered tests, so they get no verdict. Tested anyway, after the fact:

| Comparison | Difference | 95% interval | better:worse | p (uncorrected) | Reading |
|---|---|---|---|---|---|
| cain archive vs greedy | +0.075 | [−0.24, +0.40] | 17:23 | 0.685 | **no difference found** |
| cain archive vs random | −0.216 | [−0.49, +0.07] | 28:12 | 0.064 | **no difference found** |

**So CAIN did not lose to the hill-climber; the two cannot be told apart here, and neither can CAIN and random search.** What the task does separate is CAIN, greedy and random on one side from the four competitor rules on the other: all four scored worse on the mean than simply generating fresh formulas. On a task this small, the elaborate machinery — CAIN's included — does not earn its keep. **If you take one number from this page, take that one.**

## What this does not show
- **Not the systems, only the rules.** DGM and OpenEvolve use a language model to write changes. We have no access to one here, so every arm uses the same random changes and the same budget of 1,000 measured candidates. This is a comparison of parent and population rules, nothing more.
- **DGM's rule is our reimplementation** of `score_child_prop` from jennyzzt/dgm `a565fd2d`, not their code. OpenEvolve's arm uses their real `ProgramDatabase` from `e01390d5`.
- **We chose the task.** Online bin packing is the task CAIN's archive was developed on. This is a win at home, stated in the plan before the run.
- **It says nothing** about recursive or second-order self-improvement, about the CAIN-42 engine, or about either competitor used as intended.
- **One run.** 40 tasks x 2 worlds, seeds from 130,000,000. No repeat with fresh seeds yet.
- **The OpenEvolve arms do not reproduce exactly from the same seed**, found during review of this run. Their database draws on state we do not control from the seed, so those two columns move a little between runs. The CAIN, DGM, greedy and random arms are deterministic. This is a reason to repeat the run before leaning on the exact OpenEvolve margins.

## Reproduce it
    sha256sum -c bench/FROZEN.sha256     # the plan and code were fixed before the run
    python3 bench/compare.py out         # about 40 minutes on 2 cores
    python3 bench/analyse.py out         # the tables above

`run1/rows.jsonl` holds all 560 measured rows, one per arm per task per world. `RESULTS.json` is the analysis output.

**We would welcome a repeat by someone else, especially one that disagrees.** Open an issue with your numbers.

## Status
Independent external replications of CAIN-42: **0.** AGI: **not established.** RSI: **experimental.** This page is a first-order search comparison and changes none of those.
