# Plan 4: does CAIN's parent rule still win in a second domain?
Written 28 December 2026, **before the run**. Runs 1, 2 and the scheduling family's room scan are not touched.

## The question
Runs 1 and 2 gave CAIN's archive seven wins out of seven against five competitor parent rules -- on online bin packing, the only domain CAIN has ever had. **This run asks the same seven questions in a different domain.** If the wins are a property of CAIN's way of choosing parents, they should appear here too. If they were a property of bin packing, they should not.

## The domain
Single-machine scheduling to minimise total weighted tardiness, built and checked in `FAMILY2.md`: different decision, variables, objective and evaluator from packing. **Worlds: medium and tight**, chosen in FAMILY2.md on a room scan **before any arm was compared**, with the two excluded worlds and their numbers recorded there.

Score: total weighted tardiness as a percentage of what WSPT achieves on the same instances. **100 means no better than WSPT**, every arm's starting formula. Lower is better. Training instances 8 x 20 jobs; the reported score is on **40 x 20 held-out instances** drawn with a different seed.

## The arms
The same ten as runs 1 to 3. The five competitor rules are **imported from `bench3/compare3.py`**, not retyped, so they are the same code that ran on packing. CAIN's three arms use `anyfamily.search_on`, which is `search.py`'s own `search()` with the family's measure supplied; it is checked to reproduce `search.search()` **exactly** on the home family (12 comparisons, 0 mismatches). Same mutation operators, same size limit of 32, **1,000 measured candidates each**.

## Tasks and seeds
20 tasks in each of the two worlds, **seeds from 160,000,000** -- new, never used in any earlier run or in the room scan (which used 900,001 to 900,003).

## Main tests
Two-sided, on the mean over the two worlds per task, 20 pairs, Wilcoxon signed-rank, **Holm over all seven**, alpha 0.05, 95% bootstrap intervals (10,000 draws, seed 1).

T1 openevolve · T2 openevolve cells · T3 dgm · T4 dgm rescaled · T5 hgm · T6 hgm faithful · T7 rrsi

Verdicts: WIN if corrected p < 0.05 and CAIN is lower, **LOSS if corrected p < 0.05 and CAIN is higher**, otherwise INCONCLUSIVE.

**Side results, no verdict:** each world alone, greedy, random, formula size.

## Stated before the run
- **If all seven are WIN again, CAIN's parent rule is better in two different domains** -- a far stronger claim than runs 1 and 2 support on their own, and still not a claim about recursive self-improvement.
- **If the wins do not reappear, runs 1 and 2 measured bin packing, not CAIN's rule.** That is the more likely outcome in our judgement and it will be published as the headline.
- **If CAIN loses here, that is the result.** A loss in a second domain is more informative than seven wins in one.

## What this still cannot show
Two domains, both greedy construction heuristics over small formulas, both scored by deterministic evaluators with no language model. The competitor rules are our reimplementations, not their systems. Nothing here touches recursive or second-order self-improvement. Independent external replications: 0.
