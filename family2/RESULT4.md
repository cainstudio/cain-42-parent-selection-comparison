# The seven wins did not survive a change of domain. Run 4, 28 December 2026

> **Weakness, found by us on 2026-12-29, after publication.** In run 4 the archive sorted its candidates by formula size and **by the score itself**, not by a behaviour as in packing. It therefore kept bad candidates on purpose and drew parents from them. The same axis was used by the "openevolve cells" arm. Nothing below has been changed. The statements that the advantage is a property of bin packing are too strong until run 8 ([`PLAN8.md`](../bench8/PLAN8.md)) has tested this.

400 rows, 1,000 measured candidates per arm per task, frozen files unchanged, 1,438 seconds. Plan frozen at 22:53:07Z, before the run. Score: weighted tardiness as a percent of WSPT. Lower is better.

## The seven planned tests: one win, six inconclusive

| Test | Against | Difference | 95% interval | better:worse | p (Holm) | Verdict |
|---|---|---|---|---|---|---|
| T1 | openevolve | +1.61 | [−1.47, +4.77] | 9:11 | 0.52 | INCONCLUSIVE |
| T2 | openevolve cells | −2.79 | [−5.12, −0.06] | 17:3 | 0.086 | INCONCLUSIVE |
| **T3** | **dgm** | **−2.81** | [−4.92, −0.89] | 15:5 | **0.045** | **WIN** |
| T4 | dgm rescaled | −5.75 | [−9.51, −2.06] | 14:6 | 0.064 | INCONCLUSIVE |
| T5 | hgm | **+2.48** | [+0.24, +4.90] | 8:12 | 0.23 | INCONCLUSIVE |
| T6 | hgm faithful | **+3.98** | [+1.05, +6.94] | 4:16 | 0.086 | INCONCLUSIVE |
| T7 | rrsi | **+3.46** | [+0.70, +6.30] | 6:14 | 0.098 | INCONCLUSIVE |

**Seven of seven on packing became one of seven here.** The one win is marginal: Holm p = 0.045, just inside the line. Recounted with separate code: identical.

On three tests the sign has **reversed** -- CAIN is worse than HGM at both settings and worse than RRSI. Before Holm correction, T6 against HGM's faithful setting has p = 0.017 and T7 against RRSI p = 0.033; **those would be losses if they were the only tests run.** They are inconclusive only because the plan correctly demanded correction over all seven. CAIN was closer to losing to HGM than to beating it.

## Every arm, and CAIN is sixth of ten

| Arm | Both worlds | medium | tight |
|---|---|---|---|
| hgm faithful | **64.41** | 43.53 | 85.30 |
| rrsi | 64.94 | 44.68 | 85.21 |
| hgm | 65.92 | 46.20 | 85.63 |
| openevolve | 66.79 | 47.58 | 86.00 |
| greedy | 67.66 | 48.41 | 86.91 |
| **cain archive** | **68.40** | 50.35 | 86.45 |
| openevolve cells | 71.19 | 53.31 | 89.07 |
| dgm | 71.21 | 52.87 | 89.56 |
| dgm rescaled | 74.14 | 55.17 | 93.12 |
| random | 78.16 | 60.42 | 95.90 |

In run 2 CAIN was **first** and HGM and RRSI were **fourth, fifth and sixth**. Here that order is inverted. HGM's lineage rule, which finished behind CAIN on packing, is the best arm on scheduling.

## Side results, no verdict
| Comparison | Difference | 95% interval | p (uncorrected) |
|---|---|---|---|
| cain vs greedy | +0.74 | [−2.05, +3.58] | 0.70 -- **dead even** |
| cain vs random | **−9.76** | [−12.25, −7.34] | 0.0000038 -- CAIN clearly better |

CAIN still beats fresh random formulas decisively, so its archive is doing something. It is level with a plain hill-climber, as in both earlier runs, and now behind four competitor rules.

## What this means
**The seven wins in runs 1 and 2 were a property of bin packing, not a general property of CAIN's way of choosing parents.** That is the outcome `PLAN4.md` named in advance as the more likely one, and it is what the data show.

The measured advantage of CAIN's quality-diversity archive is **domain-specific**. It is not a better search rule in general; it is a better search rule on the family it was developed on. Combined with run 5 -- where what CAIN discovers is actively harmful outside its home domain -- the picture is consistent and unflattering: **both the rule and its output are local to bin packing.**

## What this does not mean
Runs 1 and 2 are not retracted and their data are untouched. CAIN really did beat five competitor rules on packing, decisively and reproducibly. The error would have been in the generalisation, not the measurement -- and the generalisation is exactly what this run was built to test.

Nor is this a loss. Six of seven are **inconclusive**, not losses; 20 tasks in two worlds cannot separate these arms. The honest statement is **no advantage was shown here**, not **CAIN is worse**.

## Limits
Two domains, both greedy construction heuristics over small formulas, deterministic evaluators, no language model. Competitor rules are our reimplementations, imported unchanged from `bench3/compare3.py`. The machine was at load 18 on 6 cores, so the timing column is unusable; scores are unaffected because every arm is seeded and every row reports exactly 1,000 measured candidates. Independent external replications: 0.
