# Plan 8: why does CAIN's archive help in bin packing and not elsewhere?
Written 29 December 2026, before any row of this run exists. The questions come from looking at runs 4, 6 and 7, so those runs cannot count as evidence for the answers. All seeds here are new.

## What we know
CAIN's way of choosing parents beat its competitors in packing (runs 1, 2, 6). No advantage was shown in scheduling (run 4) or knapsack (run 7).

## Two possible causes
The archive sorts candidates into cells by two coordinates, formula size and a second one, keeps the best of each cell, and draws parents evenly from the cells.

**Cause A, the axis.** The second coordinate was not the same kind of thing in the three problems:

| Problem | Second coordinate | Says something about behaviour? |
|---|---|---|
| Packing | how often a new bin is opened although an old one has room | yes |
| Scheduling | **the score itself** | no: cells for bad scores are kept, and parents are drawn from them |
| Knapsack | how full the knapsack is at the end | hardly: the reference rule fills 0.95 to 0.99 in every world |

If this is the cause, the problem was the setup in runs 4 and 7, not the idea of an archive.

**Cause B, noise.** In knapsack a formula is scored on 4 streams of 40 to 200 items, in packing on 4,000 items. In run 7 the archive's formulas missed 9.9 percent in training and 15.8 on new tasks ("lumpy"). If scores are mostly luck, no way of choosing parents can help much.

Both, one or neither may be true.

## The changes, one at a time

| Condition | Changed | Arms |
|---|---|---|
| packing | nothing (as run 6) | archive, dgm, hgm, rrsi |
| packing, axis shuffled | second coordinate taken from a random earlier candidate of the same size class | archive |
| packing, little data | 4 x 60 items in place of 4 x 1,000 | archive, dgm, hgm, rrsi |
| scheduling | nothing (as run 4) | archive |
| scheduling, real axis | second coordinate: share of decisions that differ from the textbook rule WSPT | archive |
| knapsack | nothing (as run 7) | archive, dgm, hgm, rrsi |
| knapsack, real axis | second coordinate: share of capacity used after half of the arrivals | archive |
| knapsack, much data | 32 streams in place of 4 | archive, dgm, hgm, rrsi |

Shuffling keeps the number of filled cells about the same but removes their meaning, so it is a fairer control than removing the axis. The two new axes were chosen by reasoning, one each, before any result; no others were tried.

40 tasks, the worlds of runs 6, 4 and 7 (4, 2 and 4), 1,000 measured candidates per search, 3,040 rows. Training seeds from 330,000,000, held-out seeds from 340,000,000. Every final score is on held-out instances of unchanged size. dgm, hgm and rrsi were chosen as comparison because they give the same result on every rerun; OpenEvolve does not.

## The five tests
"Lead" is the archive's score minus the mean of dgm, hgm and rrsi. Every difference is written so that negative is what the cause predicts. Mean over worlds per task, 40 pairs, two-sided Wilcoxon signed-rank test, Holm correction over all five, 95% bootstrap interval (10,000 draws, seed 1).

| Test | Cause | Difference |
|---|---|---|
| T1 | A | packing: archive with the real axis minus archive with the shuffled axis |
| T2 | A | scheduling: archive with the real axis minus archive with the score as axis |
| T3 | A | knapsack: archive with the half-time axis minus archive with the final-fill axis |
| T4 | B | knapsack: lead with much data minus lead with normal data |
| T5 | B | packing: lead with normal data minus lead with little data |

**SUPPORTED** if the corrected p is below 0.05 and the difference is negative, **CONTRADICTED** if below 0.05 and positive, otherwise **NOT SHOWN**. The interval alone decides nothing.

Control for T1: filled cells, shuffled over real, should be between 0.75 and 1.33. Outside that, T1 is reported as confounded, whatever its verdict.

## How the results will be read
- **T1 supported:** a meaningful axis is part of why the archive works in packing. T1 not shown: we have no evidence that the axis matters even there.
- **T2 or T3 supported as well:** run 4 or run 7 used a poor axis, and "does not work outside packing" was partly our setup. **This still would not show that the archive beats the competitors there.** That needs a new run with new seeds.
- **T4 and T5 supported:** noise hides or removes the advantage. Only one of them: partial support, named as such.
- **Nothing supported:** neither cause is shown and the question stays open.
- No other reading will be added afterwards without the label "exploratory".

## What we expect
T1 55 percent, T2 50, T3 35, T4 45, T5 50 to be supported. These are guesses by the agent that wrote the plan.

## Can 40 tasks show it?
With 80 percent power at the strictest Holm step, a difference of about 0.55 standard deviations. Using the spreads between arms in runs 4, 6 and 7 as a rough guide: about 0.1 to 0.15 points in packing, 2.3 in scheduling, 1.0 to 1.5 in knapsack. **Smaller effects can be missed, above all in scheduling and knapsack.**

## Known weaknesses
- The archive also draws its crossover partner from its cells, while dgm, hgm and rrsi draw it from all candidates. T1 to T3 compare the archive with itself, so they are not touched by the comparison, but they change parent and partner together. In T4 and T5 the difference between arms is present in both conditions. Another session is testing it separately.
- With little data, scores also become coarser, not only noisier.
- More training data costs more computing time; the number of candidates is equal, the time is not.
- dgm, hgm and rrsi are our reimplementations.
- One new axis per problem. If it fails, a better one may exist.

## Trials before the freeze
One full task on seed 900,200 for timing and eight short ones on seed 900,100 to see that the analysis runs. Their scores were not looked at. About 5.3 processor hours are needed; with 3 workers that is about 2 hours on a free machine, more on a busy one.

## Rules
All 3,040 rows, no look at scores before the end, no exclusions. If the program stops, the rows stay as data and the whole run starts again in a new folder with the same seeds. The analysis refuses incomplete data. Every result is reported, also if nothing is supported.

This run says nothing about recursive or second-order self-improvement, or AGI. Independent external replications: 0.
