# Run 6 — the held-out packing families, with the corrected CAIN arm

Preregistered in `bench6/PLAN6.md`, frozen 2026-12-28T23:32:34Z, before any row existed.
Executed 2026-12-29. 800 rows, 2054 seconds, 10 arms x 4 families x 20 tasks.
`bench6/FROZEN6.sha256` verified intact immediately before analysis.

## Why this run exists

Run 3 attempted this same question and its CAIN arm was defective: it drew parents
uniformly from every candidate ever generated instead of from the archive's cells, so it
compared a weakened CAIN against full-strength competitors. That run was stopped at 337 of
800 rows and its partial data is preserved at `run3-stopped/`, labelled as not a result.

Run 6 is the same question asked with `engines/anyfamily.py`, whose `search_on` was verified
equivalent to the original `search.search` across 12 comparisons with 0 mismatches.

## The question

Runs 1 and 2 found CAIN's archive-based parent selection ahead of five reimplemented
competitors on the packing families it searched. Run 4 then found those wins did not appear
on a second task family (scheduling), where CAIN placed 6th of 10. Run 5 found packing
formulas do not transfer to scheduling at all.

So: do the wins hold on packing families the search never saw?

The four held-out families are "many small", "two sizes", "uniform, smaller bins" and
"weibull, larger bins". None was searched in runs 1, 2 or 4. Seeds start from 150,000,000,
disjoint from every earlier run. Every arm gets the same 1000-candidate budget and the same
mutation operator; only parent selection differs.

**The frozen prediction, recorded in PLAN6.md before the run:** "We expect them to survive
here and the run is worth doing because run 4 makes that less certain than it was."

## Result: all seven preregistered tests are WINs

Wilcoxon signed-rank, paired by task, Holm-corrected over the seven tests.
Negative difference = less waste = CAIN better. Bootstrap CI, 10,000 draws, seed 1.

| Test | Against | Diff (points) | 95% CI | better:worse | p (Holm) | Verdict |
|---|---|---:|---|---:|---:|---|
| T1 | openevolve | -0.229 | [-0.340, -0.106] | 17:3 | 0.00596 | WIN |
| T2 | openevolve cells | -0.240 | [-0.355, -0.112] | 16:4 | 0.00731 | WIN |
| T3 | dgm | -0.252 | [-0.338, -0.163] | 17:3 | 0.00029 | WIN |
| T4 | dgm rescaled | -0.287 | [-0.381, -0.178] | 17:3 | 0.00105 | WIN |
| T5 | hgm | -0.267 | [-0.377, -0.147] | 17:3 | 0.00105 | WIN |
| T6 | hgm faithful | -0.216 | [-0.334, -0.080] | 16:4 | 0.00731 | WIN |
| T7 | rrsi | -0.375 | [-0.445, -0.294] | 19:1 | 0.00004 | WIN |

Every interval excludes zero. The prediction held.

## Arm means: percent waste above the lower bound

| Arm | All four | many small | two sizes | uniform, smaller bins | weibull, larger bins | Seconds |
|---|---:|---:|---:|---:|---:|---:|
| **cain archive** | **3.506** | 0.485 | 8.667 | 3.548 | 1.322 | 4.0 |
| random | 3.634 | 0.613 | 8.673 | 3.494 | 1.756 | 3.5 |
| greedy | 3.700 | 0.598 | 8.644 | 3.518 | 2.039 | 4.4 |
| hgm faithful | 3.721 | 0.719 | 8.653 | 3.557 | 1.956 | 6.5 |
| openevolve | 3.735 | 0.743 | 8.652 | 3.584 | 1.961 | 12.4 |
| openevolve cells | 3.745 | 0.645 | 8.757 | 3.569 | 2.010 | 26.6 |
| dgm | 3.757 | 0.761 | 8.661 | 3.556 | 2.051 | 5.1 |
| hgm | 3.772 | 0.799 | 8.691 | 3.570 | 2.030 | 6.0 |
| dgm rescaled | 3.793 | 0.751 | 8.673 | 3.574 | 2.173 | 5.5 |
| rrsi | 3.880 | 0.887 | 8.652 | 3.579 | 2.403 | 2.3 |

CAIN is first of ten overall and third-fastest. It has the lowest mean on two of the four families,
"many small" and "weibull, larger bins". It is **third on "uniform, smaller bins"** (3.548 against
random's 3.494) and **sixth on "two sizes"** (8.667 against greedy's 8.644).

> **Correction, 2026-12-29.** This paragraph said "second-fastest" and "best on three of the four
> families". Both were wrong; the table above was always right. The seven tests are not affected.

## Side comparisons: exploratory, NOT preregistered, no verdict

`side6.py`, written after the result was seen, and therefore carrying no verdict:

| Comparison | Diff | 95% CI | better:worse | p (uncorrected) |
|---|---:|---|---:|---:|
| cain archive vs greedy | -0.194 | [-0.300, -0.077] | 17:3 | 0.00315 |
| cain archive vs random | -0.128 | [-0.239, -0.008] | 14:6 | 0.0484 |

In run 2 both of these were indistinguishable from CAIN (p=0.075 and p=0.493). Here CAIN
edges ahead. **These are not claimed as results.** They were not in the frozen seven, the
earlier run read the other way, and the random comparison sits at the significance boundary
with an interval that nearly touches zero.

> **Later result:** run 7 tested a third problem, online knapsack, and showed no advantage there
> either ([`RESULT7.md`](../run7/RESULT7.md)).

## What this settles, and what it does not

**Settles:** on bin packing, against four families the search never saw, CAIN's archive-based
parent selection beats all five reimplemented competitors under matched compute. The wins in
runs 1 and 2 were not an artifact of the defective arm that spoiled run 3.

**Does not settle, and does not rescue:** runs 4 and 5 stand unchanged. On scheduling CAIN
placed 6th of 10 and six of the seven tests were inconclusive; packing formulas transferred to
scheduling at 0 wins against 20 losses. Three runs now agree on the same reading:

> This is a good parent-selection rule for bin-packing heuristic search. It generalizes across
> packing worlds. It does not generalize beyond packing.

The effects are also small in absolute terms: roughly a quarter of a percentage point of
waste. They are consistent and paired, not large.

**Not established by this or any run here:** recursive self-improvement, second-order
improvement, AGI. Independent scientific replications of anything in this repository: 0.

## Reproduce

```
cd bench6
sha256sum -c FROZEN6.sha256
WORKERS=3 python3 compare6.py ../out6      # about 34 minutes on 3 workers
python3 analyse6.py ../out6                # the seven preregistered tests
python3 side6.py ../out6                   # the exploratory side comparisons
```

`compare6.py` imports the competitor rule classes from `bench3/compare3.py`. That directory is
published for this reason and its own CAIN arm is wrong; nothing in it is a result.
