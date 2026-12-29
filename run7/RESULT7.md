# Run 7: online knapsack. No advantage shown: 0 of 7 tests won

Plan frozen 2026-12-29T00:16:40Z, before any row existed ([`PLAN7.md`](../bench7/PLAN7.md)). 800 of 800 rows, 6,260 seconds, frozen files unchanged at the end, nothing excluded.

**Question:** does CAIN's way of choosing parents also help on a problem with a different structure? Packing and scheduling pick the best of several candidates. Knapsack needs a threshold, so the size of the formula's value matters, not only the order.

**Answer: not shown.** All seven preregistered tests are inconclusive. CAIN finished fifth of ten, behind the plain hill-climber (greedy) and practically level with fresh random formulas.

## The seven preregistered tests
Negative means CAIN lost less value than the other rule. Wilcoxon signed-rank test on 20 paired tasks, Holm correction over seven tests.

| Test | CAIN against | Difference (points) | 95% interval | better:worse | p (Holm) | Verdict |
|---|---|---:|---|---:|---:|---|
| T1 | openevolve | +0.318 | [-0.574, +1.212] | 10:10 | 1 | INCONCLUSIVE |
| T2 | openevolve cells | -0.382 | [-1.382, +0.691] | 13:7 | 1 | INCONCLUSIVE |
| T3 | dgm | -1.249 | [-2.505, -0.124] | 14:6 | 0.372 | INCONCLUSIVE |
| T4 | dgm rescaled | -0.626 | [-2.137, +0.696] | 11:9 | 1 | INCONCLUSIVE |
| T5 | hgm | -0.171 | [-1.173, +0.899] | 11:9 | 1 | INCONCLUSIVE |
| T6 | hgm faithful | -0.487 | [-1.786, +0.702] | 12:8 | 1 | INCONCLUSIVE |
| T7 | rrsi | +0.093 | [-0.765, +0.952] | 10:10 | 1 | INCONCLUSIVE |

T3 against DGM has an interval below zero, but its corrected p-value is 0.37. The plan decides by the corrected p-value, so it is not a win.

## All ten arms
Percent of the upper bound on value that was missed; lower is better.

| Arm | All four | narrow | wide | lumpy | crowded | Seconds |
|---|---:|---:|---:|---:|---:|---:|
| greedy | 9.788 | 8.756 | 9.787 | 14.788 | 5.821 | 23.8 |
| openevolve | 9.985 | 8.854 | 10.262 | 14.902 | 5.922 | 25.1 |
| rrsi | 10.211 | 8.133 | 10.733 | 15.491 | 6.487 | 16.5 |
| random | 10.299 | 8.615 | 10.403 | 15.798 | 6.381 | 18.8 |
| **cain archive** | 10.303 | 7.869 | 10.972 | 15.820 | 6.552 | 20.7 |
| hgm | 10.474 | 8.750 | 10.528 | 15.599 | 7.020 | 25.0 |
| openevolve cells | 10.685 | 9.078 | 10.648 | 15.455 | 7.561 | 37.3 |
| hgm faithful | 10.790 | 9.425 | 11.269 | 16.225 | 6.242 | 25.9 |
| dgm rescaled | 10.930 | 8.500 | 11.487 | 17.117 | 6.615 | 21.7 |
| dgm | 11.553 | 9.534 | 11.877 | 17.331 | 7.469 | 19.5 |

CAIN is first of ten on "narrow", and 7th, 7th and 6th on wide, lumpy and crowded. "Narrow" was not a separate test, so its first place is an observation, not a result.

## Exploratory comparisons, no verdict
| CAIN against | Difference | 95% interval | better:worse | p (uncorrected) |
|---|---:|---|---:|---:|
| cain archive vs greedy | +0.516 | [-0.363, +1.416] | 7:13 | 0.349 |
| cain archive vs random | +0.004 | [-0.645, +0.743] | 11:9 | 0.729 |

## The prediction
The frozen plan expected CAIN "mid-field, nearer run 4's result than run 6's", at about 2 in 3. That is what happened. The agent running the study made this prediction; the CAIN software makes none.

## What it means
- CAIN's advantage was seen in bin packing (runs 1, 2 and 6). It was not shown in scheduling (run 4: one win in seven, sixth of ten) or in knapsack (run 7: no win in seven, fifth of ten).
- **Inconclusive does not mean equal.** The intervals are roughly one point wide on each side, so with 20 tasks a moderate difference either way could be missed.
- The plan named a possible reason: the archive's cells do not describe where a threshold should sit. This run did not test that reason.
- It says nothing about recursive or second-order self-improvement, or AGI. Independent scientific replications: 0.

## Check it
    ./REPLICATE.sh --check
    cd bench7 && sha256sum -c FROZEN7.sha256 && python3 analyse7.py ../run7
