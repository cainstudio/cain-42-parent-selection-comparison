# Result of run 2, 28 December 2026
480 rows, 1,000 measured candidates per arm per task, frozen files unchanged (`sha256sum -c FROZEN2.sha256`), 723 seconds.

## The three preregistered tests: CAIN won all three

| Test | Against | Difference | 95% interval | better:worse | p (Holm) | Verdict |
|---|---|---|---|---|---|---|
| T1 | hgm (n_pseudo 10) | **−0.815** | [−1.09, −0.54] | 31:9 | 0.0000091 | **WIN** |
| T2 | hgm faithful (n_pseudo 10000) | **−0.682** | [−1.02, −0.35] | 31:9 | 0.00030 | **WIN** |
| T3 | rrsi | **−1.210** | [−1.43, −0.99] | 38:2 | 0.000000000038 | **WIN** |

Lower is better. Both HGM settings lose, so the win does not depend on which one we picked. **Recounted independently with separate code: identical to the frozen analysis.**

## Every arm

| Arm | Both worlds | uniform | weibull |
|---|---|---|---|
| **cain archive** | **3.188** | 3.185 | 3.191 |
| random | 3.318 | 3.284 | 3.352 |
| greedy | 3.426 | 3.405 | 3.446 |
| hgm faithful | 3.871 | 3.899 | 3.842 |
| hgm | 4.004 | 4.232 | 3.775 |
| rrsi | 4.398 | 4.551 | 4.245 |

## The side results, which still do not separate
No verdict, not preregistered, tested after the fact:

| Comparison | Difference | 95% interval | p (uncorrected) | Reading |
|---|---|---|---|---|
| cain vs greedy | −0.238 | [−0.51, +0.04] | 0.075 | **no difference found** |
| cain vs random | −0.130 | [−0.48, +0.22] | 0.493 | **no difference found** |

**CAIN is numerically the best arm but still cannot be told apart from a hill-climber or from fresh random formulas on this task.** That was true in run 1 and it is true here. The task separates CAIN from all five competitor rules; it does not separate CAIN from doing something simple.

## What this means, and what it does not
**Means:** on this task, with the same mutations and the same budget, CAIN's archive beats the parent rules of OpenEvolve, DGM, the Huxley-Godel Machine at both settings, and RRSI's acceptance rule. That is five mechanisms across two runs, four of them the strongest ideas the census found.

**Does not mean:** these are our reimplementations of their rules, not their systems, and none of them was run with the language model they are built for. RRSI's rule in particular is a harness-improvement rule bent into a formula search, and it finishes last — that is evidence about the adaptation as much as about the method.

**Does not touch:** recursive or second-order self-improvement, generational transfer, compounding, or AGI. Independent external replications: 0.

**The warning still stands.** Both runs are on the task family CAIN's archive was developed on. RRSI's own finding is that optimising against fixed tasks overfits, and the fact that CAIN beats everything here while being indistinguishable from a hill-climber is exactly what a home-field result looks like. **The held-out task family is the next experiment, and it is the one that can take this away.**
