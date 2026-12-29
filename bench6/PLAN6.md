# Plan 3: do the seven wins survive on task families CAIN never searched?
Written 28 December 2026, **before this run**. Runs 1, 2, 4 and 5 and their data are not touched.

## Why this run exists
Run 3 asked this question and was **stopped at 337 of 800 rows** because its CAIN arm was not CAIN. It drew each parent uniformly from the whole candidate pool instead of from the archive cells, so it compared a weakened CAIN against five full-strength competitor rules; neither a win nor a loss would have been interpretable. The partial rows are kept in `run3-stopped/`.

**The only change here is the CAIN arm.** It now uses `anyfamily.search_on`, which is `search.py`'s own `search()` with the measure supplied, checked to reproduce `search.search()` **exactly** on the home family (12 comparisons, 0 mismatches). The competitor rules, the four families, the seeds and the seven tests are unchanged from run 3.

## What run 4 already showed
Run 4 asked the same question in a genuinely different domain, scheduling, and the seven wins became **one of seven**, with CAIN sixth of ten arms. **This run is the easier test**: four new distributions of the *same* problem, bin packing, rather than a new problem. If the wins fail here too, the advantage is narrower than even run 4 suggested. **We expect them to survive here and the run is worth doing because run 4 makes that less certain than it was.**

## Why
Runs 1 and 2 gave CAIN's archive seven wins out of seven, on online bin packing with Weibull or uniform items — **the family CAIN's archive was developed on.** RRSI's published finding is that optimising against fixed tasks produces overfitting. This run is the test that can take the seven wins away.

## The held-out families
`engines/scale.py` already defines four families, carrying the comment *"None of these four is ever used in a search."* They come from an earlier CAIN study and no arm here, CAIN's included, was ever tuned on them.

| Family | Items | Bin |
|---|---|---|
| weibull, larger bins | Weibull(3)x45 | 150 |
| uniform, smaller bins | uniform 20..100 | 120 |
| two sizes | mixture of Normal(30,5) and Normal(70,8) | 120 |
| many small | Lognormal(3.2, 0.6) | 180 |

Each arm now **searches and is scored on the foreign family**, with a held-out test set of 20 instances of 2,000 items drawn with a different seed. This asks whether CAIN's way of choosing parents is better in general, or only at home.

## The arms
The same ten as runs 1 and 2, same mutation operator, same starting formula, **1,000 measured candidates each**. Only the parent choice differs.

## Tasks and seeds
20 tasks in each of the four families, **seeds from 150,000,000** — new, never used in run 1, run 2 or any pilot. Score: percent waste above the lower bound. Lower is better.

## Main tests
Two-sided, on the mean over the four families per task, 20 pairs, Wilcoxon signed-rank, **Holm over all seven**, alpha 0.05, 95% bootstrap intervals (10,000 draws, seed 1).

T1 openevolve · T2 openevolve cells · T3 dgm · T4 dgm rescaled · T5 hgm · T6 hgm faithful · T7 rrsi

Verdicts: WIN if corrected p < 0.05 and CAIN is lower, **LOSS if corrected p < 0.05 and CAIN is higher**, otherwise INCONCLUSIVE.

**Side results, no verdict:** each family alone, greedy, random, run time.

## What counts as the wins surviving
**Stated before the run so it cannot be chosen afterwards.** The seven wins survive only if all seven are WIN again. If some are INCONCLUSIVE, the advantage is weaker than runs 1 and 2 showed and must be reported that way. **Any LOSS means CAIN's rule was better only at home, and that is the headline we publish.**

## What this still cannot show
Four new families of the same problem, online bin packing. This is **near-domain transfer, not a different domain**, and it must not be described as one. Still no language model; still our reimplementations of the five competitor rules, not their systems. Nothing here touches recursive or second-order self-improvement. Independent external replications: 0.
