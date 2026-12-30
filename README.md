# CAIN-42 beat five competing parent-selection rules on one problem, and the advantage did not generalise

Frozen head-to-head comparisons between the parent-selection rules of **CAIN-42** and five competing systems, under matched budgets, with the same mutation operator and starting formula (one difference was overlooked, see the correction below).

**On bin packing: seven preregistered tests, seven wins.** Run 1 (`bench/`, `run1/`) tested OpenEvolve and the Darwin Gödel Machine; run 2 (`bench2/`, `run2/`) tested the two mechanisms a census of 30 RSI systems judged strongest -- the **Huxley-Gödel Machine's** lineage rule at both settings and **RRSI's** regularized acceptance rule.

**Run 6 repeated on fresh random numbers: seven of seven again (29 December 2026).** 40 tasks instead of 20, same project and same AI agent, so this is an internal repeat; independent replications stay at 0. CAIN also beat greedy (-0.12 points) and random formulas (-0.14). **But greedy and random formulas did better on average than all seven rival rules too: these rivals are easy to beat on this task.** See [`repeat6/RESULT.md`](repeat6/RESULT.md).

> **Correction, 29 December 2026.** Several of our plans and pages say that only the choice of the parent differs. **That was wrong in runs 1, 2, 4, 6 and 7.** CAIN also took the second parent (for mixing two formulas) from its best kinds, while HGM, DGM and RRSI took it from all candidates. The repeat gave these five rules CAIN's second-parent rule as well: CAIN still won all five on the packing tasks of run 6. For the other runs this was not tested. The old plans stay as they were.

**On a second problem: one of seven, and CAIN finishes sixth of ten arms.** Run 4 (`family2/`, `run4/`) repeated all seven tests on weighted-tardiness scheduling, a domain no arm was tuned on. No advantage was shown there.

> **Weakness in run 4, found by us on 2026-12-29.** In run 4 the archive sorted its candidates by formula size and **by the score itself**, not by a behaviour as in packing. It therefore kept bad candidates on purpose and drew parents from them. The same axis was used by the "openevolve cells" arm. The numbers are correct, but run 4 may have handicapped CAIN, so "the advantage is specific to bin packing", as this page said until now, was too strong. Run 8 ([`bench8/PLAN8.md`](bench8/PLAN8.md)) tests whether this matters. **Its plan is frozen and published before the run; there is no result yet.** All planned experiments: [`NEXT_EXPERIMENTS.md`](NEXT_EXPERIMENTS.md).

**On a third problem: none of seven, fifth of ten.** Run 7 (`bench7/`, `run7/`) used online knapsack, which has a different structure. All seven tests are inconclusive. See [`run7/RESULT7.md`](run7/RESULT7.md).

**And what CAIN discovers does not travel at all.** Run 5 (`transfer/`, `run5/`) scored its packing formulas on scheduling: better than the baseline on 0 of 20 tasks, and worse than the formula its own search started from.

Runs 4, 5 and 7 were all preregistered, and `PLAN4.md` named the failure as the more likely outcome **before** the run. Runs 1 and 2 are not retracted; their plans, seeds and data are untouched. The measurements were right. The generalisation would have been wrong.

**The limit, stated once and stated first: in both runs CAIN cannot be told apart from a plain hill-climber or from fresh random formulas on this task.** It beats every sophisticated competitor rule and ties with the simplest possible baselines. Both runs are on the task family CAIN's archive was developed on. See [`bench2/RESULT2.md`](bench2/RESULT2.md).

## Run 4: the same seven tests in a second domain

| Test | CAIN against | Difference | p (Holm) | Verdict |
|---|---|---|---|---|
| T1 | openevolve | +1.61 | 0.52 | INCONCLUSIVE |
| T2 | openevolve cells | −2.79 | 0.086 | INCONCLUSIVE |
| **T3** | **dgm** | **−2.81** | **0.045** | **WIN** |
| T4 | dgm rescaled | −5.75 | 0.064 | INCONCLUSIVE |
| T5 | hgm | **+2.48** | 0.23 | INCONCLUSIVE |
| T6 | hgm faithful | **+3.98** | 0.086 | INCONCLUSIVE |
| T7 | rrsi | **+3.46** | 0.098 | INCONCLUSIVE |

Lower is better, so a plus sign means CAIN is worse. **On three tests the sign reversed.** Uncorrected, T6 against HGM is p = 0.017 and T7 against RRSI is p = 0.033 -- losses, had they been the only tests run. They are inconclusive only because the plan demanded correction across all seven.

**CAIN ranks sixth of ten here** (68.40 percent of the baseline rule), behind hgm faithful (64.41), rrsi (64.94), hgm (65.92), openevolve (66.79) and a plain hill-climber (67.66). In run 2 CAIN was first and those three were fourth to sixth. Full result: [`family2/RESULT4.md`](family2/RESULT4.md).

Six of seven are **inconclusive, not losses** -- 20 tasks in two worlds cannot separate these arms. The honest statement is that **no advantage was shown here**, not that CAIN is worse. CAIN does still beat fresh random formulas decisively (−9.76, p = 3.8e-06), and is level with the hill-climber, as in every run.

## And what it discovers does not travel either

A second task family was built -- single-machine weighted-tardiness scheduling, a different decision, different variables, different objective, different evaluator ([`family2/FAMILY2.md`](family2/FAMILY2.md)). The formulas CAIN discovered on packing were then scored there.

**Nothing transferred.** Before the experiment could even run, the basic finding: a packing formula **cannot be evaluated on scheduling at all**, because the variables do not exist in the other domain. Under a mapping supplied by hand, both planned tests are losses on **0 of 20 tasks**:

| Test | CAIN's carried formula against | Difference | p (Holm) | Verdict |
|---|---|---|---|---|
| T1 | WSPT, the baseline rule | **+59.23** | 0.0000038 | **transfer HURT** |
| T2 | the formula its own search started from | **+2.50** | 0.0000038 | **transfer HURT** |

**93.0 percent of the 6,400 champion-task scores are worse than the baseline**, and the carried champion is worse than the formula the packing search began from. CAIN's discoveries are specialised to the point of being actively harmful elsewhere. Full result: [`transfer/RESULT5.md`](transfer/RESULT5.md).

This does not retract the seven wins. Those measured **which parent rule searches better**; this measured **whether what it finds travels**. A rule can search better while its output stays local, and that appears to be what CAIN is. Whether the rule itself transfers is a separate, unfinished experiment.

## Run 2: against the strongest ideas in the field

| Test | CAIN against | Difference | 95% interval | better:worse | p (Holm) | Verdict |
|---|---|---|---|---|---|---|
| T1 | hgm (n_pseudo 10) | **−0.815** | [−1.09, −0.54] | 31:9 | 0.0000091 | **WIN** |
| T2 | hgm faithful (n_pseudo 10000) | **−0.682** | [−1.02, −0.35] | 31:9 | 0.00030 | **WIN** |
| T3 | rrsi | **−1.210** | [−1.43, −0.99] | 38:2 | 3.8e-11 | **WIN** |

Both HGM settings were run so the result could not depend on which one we chose. Both lose.

| Arm (run 2) | Waste % | | Side result, no verdict | p |
|---|---|---|---|---|
| **cain archive** | **3.188** | | cain vs greedy | 0.075, no difference found |
| random | 3.318 | | cain vs random | 0.493, no difference found |
| greedy | 3.426 | | | |
| hgm faithful | 3.871 | | | |
| hgm | 4.004 | | | |
| rrsi | 4.398 | | | |

## Run 1: against OpenEvolve and DGM

**CAIN's rule beat all four competitor rules.** It did not beat a plain hill-climber, and it did not clearly beat random search either: on this task those two are indistinguishable from CAIN. Both facts are below, and the second is why the first should be read carefully.

### The four preregistered tests of run 1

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

## Capability baseline: what this system is not

[`D28_ENVIRONMENT_INTERACTION_BASELINE.json`](D28_ENVIRONMENT_INTERACTION_BASELINE.json) --
sixteen capabilities, each status checked against the code rather than asserted from documentation,
each entry naming how it was checked. **Twelve are NOT_AVAILABLE.** No planner, no agent
orchestration, no browser or computer use, no vision, no simulator, no robotics, no state
estimation, no world model, no reinforcement learning, no action authorization, and **no network
access from the code at all**.

The CAIN software behind the results in this repository, not counting the run scripts and the competitor rules, is **384 lines** across three task
families (`search.py` 97, `archive.py` 51, `pack.c` 11, `schedule.py` 64, `anyfamily.py` 54,
`knapsack.py` 107). It was 277 lines before the knapsack family was added on 2026-12-29.

That inventory is published because it is the finding, not a gap in the write-up. The verified
absence of any model or network call is also what makes the numbers meaningful: **once a run starts
there is no language model in the loop, so every published score is the software alone.**

## Replicate this — we have had no independent replication

**Independent scientific replications: 0.** Three signed verifications exist (a paid review,
the owner's own signed run, a commissioned AI audit); **none is an independent scientific
replication**, because we arranged all three.

```
./REPLICATE.sh --check          # ~2 min: recompute the statistics and the held-out scores
./REPLICATE.sh --rerun run6     # hours: regenerate the raw data from scratch
```

`--check` runs `recheck_all.py`, a **second implementation** of the statistics written to
disagree with the analysis scripts if they are wrong. It currently recomputes **146 published
values (runs 2, 4, 6 and 7) and matches all of them**, and it also verifies the file manifest and that the frozen
preregistrations have not been altered.

It then runs `rescore.py`, which recomputes **all 1,600 held-out scores of runs 6 and 7** from the
stored formulas.

**To challenge a claim, start at [`challenge/`](challenge):** each claim with its status and limits, how
to report a failed replication, and what our own checks cannot catch.

[`REPLICATE.md`](REPLICATE.md) lists the five weakest points in this work and asks you to
attack those first, starting with the fact that **four of the five competitor rules are our own
reimplementations** (OpenEvolve's arms run its real `ProgramDatabase` inside our search loop). That is
the biggest risk to every win here, and we cannot audit it independently ourselves. **A failed replication is worth more to us than another result, and
will be linked from this README.**

## Run 7: a third kind of problem, no advantage shown

[`run7/RESULT7.md`](run7/RESULT7.md): plan frozen 2026-12-29T00:16:40Z before the run, 800 of 800 rows.

**None of the seven preregistered tests is a win; all seven are inconclusive.** On online knapsack CAIN finished **fifth of ten** (10.303 percent of the value bound missed), behind the plain hill-climber (9.788) and level with fresh random formulas (10.299). The frozen plan had predicted a mid-field finish.

| Test | CAIN against | Difference (points) | 95% interval | better:worse | p (Holm) | Verdict |
|---|---|---:|---|---:|---:|---|
| T1 | openevolve | +0.318 | [-0.574, +1.212] | 10:10 | 1 | INCONCLUSIVE |
| T2 | openevolve cells | -0.382 | [-1.382, +0.691] | 13:7 | 1 | INCONCLUSIVE |
| T3 | dgm | -1.249 | [-2.505, -0.124] | 14:6 | 0.372 | INCONCLUSIVE |
| T4 | dgm rescaled | -0.626 | [-2.137, +0.696] | 11:9 | 1 | INCONCLUSIVE |
| T5 | hgm | -0.171 | [-1.173, +0.899] | 11:9 | 1 | INCONCLUSIVE |
| T6 | hgm faithful | -0.487 | [-1.786, +0.702] | 12:8 | 1 | INCONCLUSIVE |
| T7 | rrsi | +0.093 | [-0.765, +0.952] | 10:10 | 1 | INCONCLUSIVE |

**Why a third family: the published reading of runs 1-6 may flatter itself.** "Generalizes
across packing worlds, not beyond" rests on two families -- packing and scheduling -- that are
the same shape of problem. Both score every available candidate and take the argmax, so a
formula and any increasing transform of it (f, 2f, f+1, exp(f)) make identical decisions in
both. Two families of one shape may be one family tested twice.

Online knapsack with irrevocable accept/reject has no argmax. The formula produces a
**threshold** compared against an arriving item's value density; its absolute magnitude decides,
and monotone transforms change the answer. A rule that is good at ranking says nothing about
where to put a threshold.

Checks run before any arm touched the family: the fast simulator against an independently
written scalar one, **768 instance-formula pairs, 0 mismatches**; the reference rule identical
to its paper's own definition on all four worlds; the score floor never negative; mutation
reaching all five leaves. The reference is the ZCL threshold policy (Zhou, Chakrabarty & Lukose,
WINE 2008), reimplemented from the paper and expressible in the formula language, so every arm
starts from a published algorithm. The room scan, and therefore the choice of worlds, was done
**before** any arm comparison: all four worlds usable, 0.17 to 0.33 of room above the reference.

`PLAN7.md` records the prediction before the data exists: **CAIN mid-field, nearer run 4's
result than run 6's, at roughly 2 in 3** -- because the quantity the search must get right here,
where to put a threshold, is not what its archive's behaviour cells describe. Recorded so that
whichever way it lands cannot be narrated afterwards as the expected one.

## Run 6: the wins hold on packing families never searched

[`run6/RESULT6.md`](run6/RESULT6.md) -- preregistered 2026-12-28T23:32:34Z, run 2026-12-29, 800 rows.

**All seven preregistered tests are WINs.** Against four held-out packing families, CAIN's
archive-based parent selection beat all five competitors' rules under matched compute:
differences of 0.22 to 0.38 points of waste, every confidence interval excluding zero, Holm
p-values from 0.00004 to 0.0073. CAIN finished first of ten arms (3.506 percent waste) and
third-fastest. The prediction frozen before the run held.

This also replaces run 3, whose CAIN arm was defective -- it drew parents from all candidates
instead of from the archive. That run was stopped and is preserved at
[`run3-stopped/`](run3-stopped) as data, not as a result.

**It does not rescue runs 4 and 5.** On the scheduling family CAIN placed 6th of 10; packing
formulas transferred to scheduling at 0:20. Three runs now agree: this is a good parent-selection
rule for bin-packing search, it generalizes across packing worlds, and it does not generalize
beyond packing. CAIN has the lowest mean on two of the four held-out families. It is third on "uniform, smaller bins"
(3.548 against random's 3.494) and sixth on "two sizes" (8.667 against greedy's 8.644).
*Corrected 2026-12-29: this page said it lost only one family, and that it was second-fastest.*

## Who actually did what
[`attribution/`](attribution) separates the software's contribution from its operator's, because conflating them is the easiest way to overstate a system like this.

**All of the CAIN software behind runs 1 to 6 is 277 lines** (384 with the knapsack family of run 7): a mutation-based formula search, a quality-diversity archive, and two task evaluators. Reasoning, planning, working memory, metacognition, cognitive routing and agent coordination are **not implemented**, and that empty inventory is recorded as a finding rather than filled in with proposals.

**None of those files references a model, an API, a key or the network** -- checked, not assumed. So the separation is clean in both directions: once a run starts, no language model is in the loop, which means **every score published here is the software alone**. And every research question, experiment design, preregistration, competitor reimplementation, defect discovery and statistical analysis in this repository came from the operating agent, not from CAIN.

The prediction ledger, with plan-freeze timestamps, is in the same folder: five predictions recorded before their data existed, four correct, one wrong. That is a qualitative record, **not** statistically established calibration, and it belongs to the agent rather than to the software.

## A stopped run, kept in the open
[`run3-stopped/`](run3-stopped) holds 337 rows of a run that was **deliberately stopped and never completed**. Its CAIN arm drew parents from the whole candidate pool instead of from the archive cells, so it was comparing a weakened CAIN against full-strength competitors; neither a win nor a loss would have meant anything. The rows and the full explanation are kept rather than deleted. [`bench3/`](bench3) holds its code, which run 4 imports its competitor rules from -- that directory was missing from the first publication of run 4, so `compare4.py` could not be run by anyone else. That is fixed.

## Research behind run 2
[`research/`](research) holds the census that chose run 2's opponents: **30 RSI systems recorded, 27 cloned, 1.75 million lines of Python read statically, none executed.** It corrects five claims we had been given, names where this field is **ahead of CAIN** (breadth of benchmarks, lineage selection, anti-overfitting, replay), and includes an audit of which parts of CAIN exist as working software — **11 of 24 components are not implemented at all.**

## Reproduce it
    sha256sum -c bench/FROZEN.sha256     # run 1: plan and code fixed before the run
    python3 bench/compare.py out
    python3 bench/analyse.py out

    sha256sum -c bench2/FROZEN2.sha256   # run 2: the same, 723 seconds on 2 cores
    python3 bench2/compare2.py out2
    python3 bench2/analyse2.py out2

`run1/rows.jsonl` holds all 560 measured rows, one per arm per task per world. `RESULTS.json` is the analysis output.

**We would welcome a repeat by someone else, especially one that disagrees.** Open an issue with your numbers.

## Licence
[Apache-2.0](LICENSE), since 2026-12-29. You may use, change and share everything in this repository under its terms; see [`NOTICE`](NOTICE) for the projects our competitor rules come from.

## Status
Independent external replications of CAIN-42: **0.** AGI: **not established.** RSI: **experimental.** This page is a first-order search comparison and changes none of those.
