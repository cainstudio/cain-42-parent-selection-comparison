# Plan 2: do the two best ideas in the field beat CAIN's archive?
Written on 28 December 2026, after the Phase 1 census and **before this run**. Nothing below changes afterwards. The first run (`bench/PLAN.md`, `run1/`) is historical evidence and is not touched, re-analysed or re-used as a target.

**Why this run.** Run 1 compared CAIN's parent rule against OpenEvolve's and DGM's and won four of four. The census found two mechanisms that run 1 did not test and that are, on the face of it, better ideas than CAIN's archive. This run tests those two. **CAIN may lose. If it does, that is the result and it gets published.**

## The arms
All arms share CAIN's task, starting formula, mutation operator (`change`, first improver) and a budget of exactly 1,000 measured candidates. Only the choice of parent differs.

| Arm | What it is |
|---|---|
| cain archive | the search of CAIN's open studies, unchanged |
| hgm | Huxley-Gödel Machine's rule, `n_pseudo = 10` |
| hgm faithful | the same rule at their own default, `n_pseudo = 10000` |
| rrsi | RRSI's acceptance rule at their own defaults |
| greedy, random | the same two baselines as run 1, for continuity |

**Why two HGM arms.** HGM scores a parent by pooling its whole subtree's evaluations, padding with `n_pseudo` copies of the node's mean when it has fewer than `n_pseudo` evaluations of its own (`tree.py:45`). Their default is 10000. In our setting every candidate gets exactly one evaluation, so at 10000 the Beta posteriors are so tight that Thompson sampling becomes a deterministic argmax over pooled subtree means. That may handicap them, so **both values are run and both get a verdict.** Choosing only one would let us pick the weaker.

**RRSI mapping, fixed now.** S is the score `1/(1+q)`. C is the formula's size, the only cost our harness has. dC is relative, `(C'-C)/C`, as in `relative_cost_change`. Novelty is the count of operators in the candidate that the incumbent's history has not seen, as in `novelty`. Their defaults are used unchanged: `beta0 0.10, beta1 40.0, w_s 100.0, w_c 15.0, w_n 0.5`. Our evaluation is deterministic, so the noise floor `delta` is 0; any strict gain takes the cost-budget branch and everything else takes the shaped-score branch. **This is an adaptation of a harness-improvement rule to a formula search, and it is not their published setting.**

## Tasks and seeds
40 tasks in each of two worlds (weibull, uniform), **seeds from 140,000,000** — new, never used in run 1 or in any pilot. Score: percent waste above the lower bound on 20 hidden instances of 2,000 items. Lower is better.

## Main tests
Two-sided, on the mean of both worlds per task, 40 pairs, Wilcoxon signed-rank, **Holm over the three**, alpha 0.05, with 95% bootstrap intervals (10,000 draws, seed 1).

- **T1** cain archive against hgm
- **T2** cain archive against hgm faithful
- **T3** cain archive against rrsi

Verdicts: WIN if corrected p < 0.05 and CAIN is lower, **LOSS if corrected p < 0.05 and CAIN is higher**, otherwise INCONCLUSIVE.

**Side results, no verdict:** each world alone, greedy, random, run time.

## What this cannot show
Still one task family, still chosen by us, still no language model, and both competitor rules are our reimplementations from their code and papers, not their systems. **A win here would not show that CAIN beats HGM or RRSI as systems, and it would not touch recursive or second-order self-improvement.** The overfitting warning that RRSI itself makes applies to this run exactly as it applied to run 1: these are tasks from the family CAIN's archive was developed on. A held-out family is a separate, later run.
