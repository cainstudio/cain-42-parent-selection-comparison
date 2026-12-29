# Run 7 preregistration: the ten arms on the third task family

**Frozen before any row of run 7 exists.** The family itself was built, checked and its worlds
chosen earlier the same day, also before any arm comparison — see `family3/FAMILY3.md`.

## The question

Runs 1, 2 and 6 found CAIN's archive-based parent selection ahead of five reimplemented
competitors on bin packing, including four packing families never searched (run 6: seven of
seven preregistered tests WIN). Run 4 found the wins absent on scheduling, where CAIN placed
6th of 10. Published reading: generalizes across packing worlds, not beyond.

**That reading may flatter itself.** Packing and scheduling are the same shape of problem: both
score every available candidate and take the argmax, so a formula and any increasing transform
of it make identical decisions. Two families of one shape may be one family tested twice.

Online knapsack has no argmax. The formula is a threshold against an arriving item's value
density; the absolute magnitude decides and monotone transforms change the answer.

**So: does the parent-selection advantage appear on a structurally different family?**

## Prediction, recorded now

Run 4 already showed the advantage is not universal, so the honest prior is weak. I expect
**CAIN to land mid-field, nearer run 4's result than run 6's**, because the quantity the search
must get right here — where to put a threshold — is not the quantity its archive's behaviour
cells describe. I would put this at perhaps 2 in 3. If CAIN instead wins here, that is evidence
the advantage is about quality-diversity search over small formulas in general rather than
about ranking functions, which would be a stronger and more interesting result than run 6's.

**Both outcomes are publishable and neither is a failure of the run.** This is recorded so that
whichever happens cannot be narrated afterwards as the expected one.

## Design

- **Arms (10)**: `cain archive`, `greedy`, `random` (CAIN's own, via `anyfamily.search_on`);
  `hgm` (n_pseudo 10), `hgm faithful` (n_pseudo 10000), `rrsi`, `dgm`, `dgm rescaled`,
  `openevolve`, `openevolve cells` — the identical classes from `bench3/compare3.py` used in
  runs 2, 4 and 6, imported rather than retyped.
- **Worlds (4)**: narrow, wide, lumpy, crowded. All four passed the room scan; none excluded.
- **Tasks**: 20 per world. Seeds from 170,000,000, disjoint from every earlier run.
- **Budget**: 1000 measured candidates per arm per task. Matched. Size cap 32, dedup, and the
  same mutation operator in every arm. **Only the parent choice differs.**
- **Start**: the published ZCL threshold policy for that world's density bounds.
- **Training**: 4 instances. **Scored on 20 fresh instances** at seed `HOLD + seed`, never seen
  during search.
- **Rows**: 20 x 4 x 10 = 800.

## Analysis, fixed now

`analyse7.py`, byte-identical in method to run 6's `analyse6.py`. Wilcoxon signed-rank paired by
task, aggregated over worlds, **Holm-corrected over the seven tests**. Bootstrap 95% interval,
10,000 draws, seed 1. Negative difference = lower score = CAIN better.

**The seven preregistered tests**, CAIN's archive arm against each competitor:

| Test | Against |
|---|---|
| T1 | openevolve |
| T2 | openevolve cells |
| T3 | dgm |
| T4 | dgm rescaled |
| T5 | hgm |
| T6 | hgm faithful |
| T7 | rrsi |

Verdict per test: **WIN** if Holm p < 0.05 and the difference favours CAIN, **LOSS** if Holm
p < 0.05 against, otherwise **INCONCLUSIVE**.

`greedy` and `random` are **not** among the tests. They are CAIN's own ablations, reported with
no verdict, exactly as in run 6 — and in run 6 the random comparison sat at p=0.048, close
enough to the boundary that treating it as a result would have been wrong.

## Stopping and exclusions

The run goes to all 800 rows. No interim analysis, no early stop on a favourable look. If it is
stopped for a defect, the partial rows are preserved and published as data, labelled not a
result — as `run3-stopped/` was.

## What this run cannot show

Not recursive self-improvement, not second-order improvement, not AGI. It compares parent
selection rules inside one fixed search, on one more task family. Independent scientific
replications of anything in this repository: 0.
