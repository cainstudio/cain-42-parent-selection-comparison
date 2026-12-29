# Plan: Run 6 again on new random numbers, and a test of its weakest point
Fixed on 29 December 2026 before any row of the new run exists. Made by the same project as the original: **this run is an internal repeat, not an independent replication. Independent external replications: 0.**

## The claim under test
Run 6 (`original/RESULT6.md`): in a search for bin-packing formulas, CAIN-42's way to choose the parent (the best of a random kind, "archive") gave less waste than five other systems' rules, in seven of seven planned tests, on four families of packing problems.

## Known weak points, found by reading before this run
1. **More than the parent differs.** The original plan says "only the parent choice differs". In the code CAIN also takes the second parent (the mate for crossover) from the best of the kinds, while HGM, DGM and RRSI take it from all candidates so far. The wins could come from either.
2. **One family carries much of it.** Without "weibull, larger bins" the published differences shrink from about 0.22-0.38 to 0.08-0.14 points.
3. **The simplest searches were never a planned test** in run 6: greedy, and fresh random formulas.

## Design
- Programs: `original/bench6`, unchanged. The seven additional arms are in `run.py` and use the original loop.
- 40 tasks x 4 families x 17 arms = 2,720 searches, 1,000 measured candidates each. Seeds 310,000,000 to 310,000,039, hidden streams 320,000,000 to 320,000,039; never used before. 40 instead of 20 tasks, because the comparison with random formulas was close (p 0.048).
- Per task the mean over the families; exact signed-rank test, two-sided, 0.05; Holm within each block; `verify.py`.

| Block | CAIN's archive against | Tests |
|---|---|---|
| A | openevolve, openevolve cells, dgm, dgm rescaled, hgm, hgm faithful, rrsi | 7 |
| B | greedy; random | 2 |
| C | as A, without "weibull, larger bins" | 7 |
| D | dgm, dgm rescaled, hgm, hgm faithful, rrsi, **each with CAIN's rule for the mate**; and CAIN's parent rule with the mate from all candidates | 6 |

"cain rule, cell mate" is CAIN's rule in the other systems' loop. It should do about as well as the archive arm; it has no verdict.

## How it will be read
- **A:** 7 of 7 CAIN BETTER: AGREES. 1 to 6: PARTLY AGREES. None: DOES NOT CONFIRM. Any CAIN WORSE: CONTRADICTS.
- **B:** a test that is not CAIN BETTER means: no advantage shown over that simple search.
- **C:** fewer than 7 CAIN BETTER means: the general claim depends on one family for the other rules.
- **D:** the wording "CAIN's parent rule is better" stays for a rule only if CAIN is still BETTER when that rule gets the same mate. Otherwise: "CAIN's parent and mate rules together".
- INCONCLUSIVE never means "equal".

## Predictions of the AI agent that wrote this, before the run
A 7 of 7: 65%. B greedy better: 70%, random better: 55%. C 7 of 7: 35%. D all five rules still beaten: 40%. CAIN with mates from all candidates worse than the archive arm: 30%.

## Stopping
No look at scores before all 2,720 rows exist. If a defect stops the run, the rows are kept and named "not a result".
**Not shown by any outcome:** recursive self-improvement, AGI, anything outside bin packing, anything about the other systems as a whole (only their parent rules, written again here, are compared; OpenEvolve's is the real one).
