# Next experiments
As of 29 December 2026. **None of these has a result yet.** Listed so that outsiders can see later what was planned and what became of it. Each gets a frozen plan before it runs; those plans may differ in detail from this list. An experiment that is dropped stays on the list with the reason.

| Experiment | Question | Status |
|---|---|---|
| Run 8 | Why does the archive help in packing and not elsewhere? | plan frozen: [`bench8/`](bench8/PLAN8.md) |
| Critic test | Can a fresh AI critic find mistakes we made in earlier studies? | plan frozen: [`critic/`](critic/PLAN.md) |
| Two small proofs | Can a proof checker confirm that the knapsack score cannot fall below zero, and that a simple model of "no authorization, no execution" holds? | planned |
| Graph formulas | Does the formula search find true inequalities between properties of small graphs, better than random formulas and a hill-climber? | planned |
| Claim checker | Can a program find sentences on our pages that contradict our claim list, better than a word search? | planned |
| Test data | Does spending test data where it matters find better formulas at the same total cost? | only if run 8 shows that noise matters |
| Mutation testing | Do our checks notice small mistakes put into our programs on purpose? | planned |
| Team search | Do several cooperating searches beat one, at the same total cost? | planned |
| Formula discovery | Can the search find the rule of a simulated system from noisy measurements? | planned |
| Uncertainty | Are stated prediction ranges right as often as they claim? | planned, needs formula discovery to work |
| Model drift | Is a hidden change of the rule noticed? | planned, needs formula discovery to work |

"Test data" runs if at least one of run 8's tests T4 and T5 is SUPPORTED and neither is CONTRADICTED. This rule was set before run 8 produced any score.

[`predictions/run8.json`](predictions/run8.json) holds what the owner and the AI agent expect of run 8, written down before the run.

These experiments are designed and written by an AI agent working for the owner. They test methods; none of them can show AGI or recursive self-improvement. Independent external replications: 0.
