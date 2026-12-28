# A second task family: weighted-tardiness scheduling
Built 28 December 2026. **No arm comparison has been run on it yet.** This document is written first, so the choices below cannot be made after seeing which arm wins.

## Why a second family was the blocker
Every CAIN result to date, runs 1 to 3 included, is on online bin packing. Cross-domain transfer, second-order improvement and generational inheritance cannot be measured badly with one domain -- they cannot be measured at all. This is the cheapest item on any current directive: no model access, no GPU, no credentials.

## What the family is
Single-machine scheduling to minimise **total weighted tardiness**. At each step the rule chooses which remaining job to run next; a job finished after its due date costs its weight times its lateness.

**It is deliberately not bin packing.** Different decision (which job next, not which bin), different variables (processing time, due date, weight, clock -- `p d w t`, against packing's `item room left cap`), different objective (weighted lateness, not wasted space), separate evaluator.

**What is shared on purpose:** `search.py`'s formula representation, its mutation operators and its size limit of 32, unchanged. If those differed, a comparison between arms would measure the domain rather than the parent rule.

Instances follow Potts and Van Wassenhove's standard generator: processing times uniform on 1..100, weights uniform on 1..10, due dates spread by a tardiness factor and a range.

**Score:** total weighted tardiness over the instances as a fraction of what **WSPT** (weight over processing time, the textbook rule) achieves on the same instances. WSPT scores exactly 1.0 and is every arm's starting formula. Lower is better.

## The scheduler was checked against a separately written one
`engines/test_schedule.py` compares the fast lockstep evaluator against a plain scalar scheduler written independently of it: 4 worlds x 2 seeds x 32 formulas x 3 instances = **768 instance-formula pairs, 0 mismatches.** Mutation was confirmed to reach all five leaves.

## A defect found and fixed before any result existed
The first scoring divided **per instance** and took the mean. On the loose world some instances have **zero** WSPT tardiness, so that instance's ratio was either 0 or astronomically large, and one such instance would have swamped the mean. Scoring now divides **totals by totals**, and a world that leaves WSPT nothing to improve fails an assertion rather than scoring silently. Caught by inspecting the reference values, not by a test.

## Which worlds are usable, decided before any arm comparison
Three seeds per world, 400 candidates each, CAIN's own search. **Exploratory, not a result.**

| World | Tardiness factor, range | Best found / WSPT | Verdict |
|---|---|---|---|
| loose | 0.2, 0.6 | **0.0000** | **excluded: reachable floor.** Zero tardiness is attainable, confirmed genuine. Every competent arm would tie at zero and the world would separate nothing. |
| medium | 0.4, 0.6 | **0.49** | **usable** |
| tight | 0.6, 0.4 | **0.93** | **usable** |
| very tight | 0.8, 0.4 | 0.995 | **excluded: almost no room.** 0.5 percent is within what the search finds by luck. |

**Any comparison on this family will use medium and tight**, two worlds, matching the two-world structure of runs 1 to 3. The two exclusions are recorded here with their reason and their numbers, before any arm has been compared, precisely so they cannot be presented afterwards as a discovery.

## What this family does and does not unlock
**Does:** a genuine second domain, so a formula or a parent rule developed on packing can be tested on something it was not developed on. That is the near-transfer measurement every directive since 04 has asked for.

**Does not:** this is still a greedy construction heuristic over a small formula, scored by a deterministic evaluator with no language model. Two domains is not "cross-domain" in general, and nothing here touches recursive or second-order self-improvement. Independent external replications: 0.
