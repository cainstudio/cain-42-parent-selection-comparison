# Nothing transferred. Run 5, 28 December 2026
Plan frozen at 22:58:42Z in `PLAN5.md`, before any score existed. 40 task-worlds, 160 champion formulas, 6,400 scores. Lower is better; **100 = WSPT**, scheduling's starting rule.

## The result that came before the experiment
**A bin-packing formula cannot be evaluated on scheduling at all.** Packing formulas are built from `item`, `room`, `left`, `cap`; scheduling has `p`, `d`, `w`, `t`. The variables do not exist in the other domain. Direct transfer of a discovered formula between CAIN's two domains is **impossible, not merely untested** -- a limit of how CAIN represents what it discovers. Everything below required a mapping supplied by hand.

## The two planned tests: transfer did not merely fail, it hurt

| Test | Against | Difference | 95% interval | better:worse | p (Holm) | Verdict |
|---|---|---|---|---|---|---|
| T1 | WSPT | **+59.23** | [+55.65, +62.71] | **0:20** | 0.0000038 | **transfer HURT** |
| T2 | best fit, mapped over | **+2.50** | [+2.20, +2.80] | **0:20** | 0.0000038 | **transfer HURT** |

T2 was named in the plan as the one that matters, and it is the damning one. **The formula CAIN carried forward is worse than the formula its own search started from**, on every one of 20 tasks. Whatever gain the mapping provides comes from the mapping; CAIN's 1,000 candidates of packing search made it worse than where it began.

## Every arm

| | Percent of WSPT |
|---|---|
| WSPT, the starting rule | **100.00** |
| best fit, mapped over (packing's *starting* formula) | 156.73 |
| **CAIN's carried champion** (best of 160 *on packing*) | **159.23** |
| median of all 160 champions | 245.02 |
| best of 160 *on scheduling* -- selection-biased, no verdict | 98.30 |

**Of the 6,400 champion-task scores, 5,953 -- 93.0 percent -- are worse than WSPT.** Even cherry-picking the best of 160 formulas against the test instances themselves scrapes only 98.30, a 1.7 percent gain bought with 160 attempts.

## What this means
CAIN's packing discoveries are **specialised to the point of being actively harmful elsewhere**. They are not general search heuristics that happen to have been found on packing; they are artefacts of packing.

This is direct evidence for the overfitting warning RRSI published and that we have attached to every result in runs 1 and 2. **It is the strongest negative result in this line of work**, and it was produced by the cheapest experiment: 29 seconds, no new search.

## What it does not mean
It does not touch runs 1 and 2. Those measured **which parent rule searches better**, and CAIN won seven of seven. This measured **whether a discovered formula carries to another domain**, and it does not. A rule can be better at searching while what it finds stays local -- and that now appears to be exactly what CAIN is.

Whether the *rule* transfers, rather than its output, is a separate question, measured by run 4, which is still running.

## Limits
One mapping, written by hand. A mapping supplied from outside is **not** the system transferring a capability by itself. One `cap` assignment in that mapping is a judgement call, recorded in the plan. Two domains, both greedy construction heuristics, no language model. Independent external replications: 0.
