# Plan 5: does a formula CAIN found on packing carry anything into scheduling?
Written 28 December 2026, **before any transfer score was computed.** Runs 1 to 4 are not touched.

## The first finding, which comes before the experiment
**A bin-packing formula cannot be evaluated on scheduling at all.** Packing formulas are built from `item`, `room`, `left` and `cap`; scheduling has `p`, `d`, `w` and `t`. The variables do not exist in the other domain. **Direct transfer of a discovered formula between CAIN's two domains is impossible, not merely untested.** That is the honest answer to "run the packing formula on scheduling", and it is a limit of how CAIN represents discoveries, not of this run.

So the only testable question is transfer **under a declared mapping**, below.

## The mapping, fixed before any score was seen
Chosen by role, not by which choice scores better. Each packing variable goes to the scheduling quantity playing the same part in the decision.

| Packing | Means | Scheduling | Means |
|---|---|---|---|
| `item` | size of the thing being placed | `p` | size of the job |
| `room` | space available in the candidate bin | `d - t` | time available before this job is due |
| `left` | space left after placing, `room - item` | `d - t - p` | slack after running this job |
| `cap` | the fixed capacity, the domain's scale | total work `sum(p)` | the domain's scale |

**What makes this mapping principled rather than arbitrary:** in packing `left == room - item` exactly, and under the mapping `(d - t - p) == (d - t) - p` exactly. The algebraic relationship between the three variables is preserved. Both domains then read as "fit a thing of size X into a space of size Y, leaving Z", and both choose by taking the largest priority.

**What is arbitrary:** `cap`. A bin's capacity is a bound that `room` cannot exceed; total work is not a bound on `d - t`. This one mapping is a judgement call and is recorded as such.

## What is compared
All **160** formulas CAIN's archive arm discovered in runs 1 and 2 (80 each), scored on scheduling under the mapping, against:

- **WSPT**, which scores exactly 100 and is scheduling's starting formula.
- **"best fit" mapped over** -- packing's *starting* formula, not a discovered one. **This is the control that decides the experiment.** If the champions do no better than the formula every packing search began from, then nothing CAIN discovered transferred; only the mapping did.
- **CAIN searching on scheduling directly** (run 4's archive arm), for scale.

## Tasks and seeds
20 tasks in each of the two usable worlds, medium and tight, **seeds from 170,000,000** -- new, used by no earlier run and not by the room scan (900,001 to 900,003). Scored on 40 x 20 held-out instances per task.

## A flaw in the first version of this plan, corrected before freezing
The first version tested "the best of the 160 champions per task". **That selects the formula using the scheduling test scores**, which is a selection effect and not transfer: the best of 160 draws beats a baseline even when every draw is worthless. Found while smoke-testing, before any run. **Corrected: the formula is chosen on packing, where it was discovered.**

## Main tests
Two-sided Wilcoxon signed-rank on the per-task mean over the two worlds, 20 pairs, 95% bootstrap intervals (10,000 draws, seed 1), **Holm over the two tests**.

The transferred formula is **the champion with the best packing score** among the 160 -- the one CAIN would actually have carried forward, chosen with no reference to any scheduling score.

- **T1:** that formula vs **WSPT**.
- **T2:** that formula vs **best fit mapped over**. *This is the one that matters.*

Reported beside them, with no verdict: the **median** of all 160 champions, which involves no selection, and the best of the 160 **on scheduling**, labelled as a selection-biased upper bound and not evidence of anything.

## Stated before the run
- **If T2 shows no difference, nothing transferred.** The packing champions would be worth no more than the formula their searches started from, and any gain over WSPT would belong to the mapping, not to CAIN's discoveries.
- **We expect T2 to show no difference.** Writing that here so it cannot be claimed as foresight afterwards.
- A gain on T1 alone is **not** evidence of capability transfer and will not be reported as one.

## What this cannot show
One mapping, chosen by hand by a human-written rule, between two greedy construction heuristics. A mapping that has to be supplied from outside is **not** the system transferring a capability by itself. Nothing here touches recursive or second-order self-improvement. Independent external replications: 0.
