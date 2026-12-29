# Run 6 repeated on fresh random numbers: all seven wins hold, against weak rivals (29 December 2026)
**Internal repeat by the same project and the same AI agent. Independent external replications: 0.**
Package, plan and forecasts were fixed in our private version control before the first row; you have only our word for that. The only later change to the package is the licence line of its README. 2,720 of 2,720 searches, no failures, no score looked at before the end. 40 tasks (the original had 20), four families of simulated packing, 1,000 candidates a search.

| Block | Outcome | Forecast |
|---|---|---|
| A. The seven published tests | **7 of 7 CAIN better: AGREES** | 65% |
| B. Against greedy and random search | **both CAIN better** (-0.117 and -0.141 points) | 70%, 55% |
| C. Without the family that carried most of it | **7 of 7 CAIN better**, about half as large | 35% |
| D. Rivals get CAIN's rule for the second parent as well | **all five still beaten** | 40% |

| CAIN's waste minus the rival's, points | repeat, 40 tasks | published, 20 tasks |
|---|---|---|
| openevolve | -0.272 (-0.347 to -0.193) | -0.229 |
| openevolve cells | -0.232 (-0.304 to -0.161) | -0.240 |
| dgm | -0.218 (-0.290 to -0.143) | -0.252 |
| dgm rescaled | -0.265 (-0.329 to -0.201) | -0.287 |
| hgm | -0.248 (-0.314 to -0.182) | -0.267 |
| hgm faithful | -0.233 (-0.299 to -0.166) | -0.216 |
| rrsi | -0.357 (-0.404 to -0.307) | -0.375 |

**The weak point we feared did not hold up as an objection.** The original plan said "only the parent choice differs", which was false: the second parent differed too. With the same second parent for all, CAIN's parent rule still wins against all five. So "CAIN's parent rule is better" may stay for these five rules, on these tasks. The false sentence in the plans still has to be corrected.

## What must stand beside the win
- **The rivals are easy to beat here.** Fresh random formulas without any parent also did better on average than all seven, by 0.08 to 0.22 points, and greedy search by 0.10 to 0.24 (counted afterwards, not planned; not all clear of chance after correction). Greedy and random are the harder opponents. CAIN beats them by less.
- **The gain is small:** 3.51% waste against 3.63% for greedy and 3.65% for random.
- **Not in every family.** CAIN is first in two of four, second and third in the others. On "two sizes" there is no visible difference from greedy or random.
- CAIN's rule for the second parent has no shown effect (block D last line -0.054, -0.131 to +0.025; inconclusive).
- Only parent rules are compared, rewritten by us (OpenEvolve's is the real one), not the other systems as a whole. No language model takes part.
- The programs, families and measure are those of the original. A common mistake in them would be repeated here.

## Checks
- Statistics by a program that shares no code with the original (`package/verify.py`), counted again with scipy (`after.py`): the same.
- Every score calculated again: 2,720 of 2,720 the same.
- One task, all 17 arms, searched again in a sealed container: 68 of 68 the same, the OpenEvolve arms included (they need PYTHONHASHSEED=0, set before the start).

**Not shown:** recursive self-improvement, AGI, anything outside bin packing. AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL.

## Check it
```
mkdir -p mine && tar xzf result/rows.tgz -C mine && cp result/run.json mine/
python3 package/verify.py mine --no-scores    # statistics, seconds (numpy)
python3 package/verify.py mine --workers 4    # every score again, some minutes
```
