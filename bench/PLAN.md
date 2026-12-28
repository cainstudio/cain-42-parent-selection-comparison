# Plan: whose way of choosing parents finds better programs?
Written after a pilot of 3 tasks (seeds 120,000,000 and up, not used again) and before the first real run. Nothing below changes afterwards.

**Compared:** the parent and population rules of three open systems, on one task. **Not compared:** the whole systems. DGM and OpenEvolve use a language model to write changes; we have no access to one here. Every arm therefore uses the same random changes.

| Arm | What it is |
|---|---|
| cain archive | the search of our open studies |
| openevolve | the real ProgramDatabase of openevolve e01390d5, default settings |
| openevolve cells | the same database, one island, with the two features CAIN's archive uses |
| dgm | parent rule score_child_prop with keep_all of jennyzzt/dgm a565fd2d, formula written again |
| dgm rescaled | the same, scores spread over 0 to 1, because raw scores hardly differ on this task |
| greedy, random | simple baselines |

**Task:** formulas for online bin packing, two worlds (weibull, uniform). 40 new tasks each, seeds from 130,000,000. 1,000 measured candidates per search in every arm. Score: waste above the lower bound on 20 hidden instances of 2,000 items. Lower is better.

**Main tests, two-sided, on the mean of both worlds per task (40 pairs):** cain archive against T1 openevolve, T2 openevolve cells, T3 dgm, T4 dgm rescaled. Wilcoxon signed-rank, Holm over the four, alpha 0.05. Means with 95% bootstrap intervals (10,000 draws, seed 1).
Verdicts: WIN if corrected p < 0.05 and CAIN is lower, LOSS if corrected p < 0.05 and CAIN is higher, otherwise INCONCLUSIVE.
**Side results, no verdict:** each world alone, greedy, random, run time.

**Home advantage of CAIN, stated in advance:** we chose the task, wrote the changes and developed the archive on this task. A win here is a win at home. It would say nothing about DGM or OpenEvolve with a language model, about recursive self-improvement, or about the CAIN-42 engine. All results are published, losses too.
