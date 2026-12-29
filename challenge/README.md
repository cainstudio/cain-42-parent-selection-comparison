# Challenge this work

You do not need our permission, our agreement or a positive result. Publish what you find wherever you like.

## What to try first
1. `./REPLICATE.sh --check` (about two minutes): hash lists, 146 published statistics, and all 1,600 held-out scores of runs 6 and 7, recomputed from the stored formulas.
2. `./REPLICATE.sh --rerun run6`: the experiment itself. [`REPLICATE.md`](../REPLICATE.md) lists what it needs.
3. **Better than both: write your own evaluator or your own competitor rule** from the original papers, and see whether claim C2 survives. A rerun of our code repeats our mistakes.

The claims, each with its status and limits, are in [`CLAIMS.json`](CLAIMS.json).

**Suggested target: C2 (run 6).** It is our strongest positive result, takes about half an hour, needs nothing private, and can clearly fail. **Second choice: C4 (run 7),** a negative result, to check that we did not weaken our own test.

## How to read a rerun
- One of the eight deterministic arms gives a different row: a real discrepancy. Please report it.
- An OpenEvolve row differs: expected.
- Same rows, different statistics: an error in our analysis, or a different library version.
- Fresh seeds and a different verdict: a failed replication. That matters most.

## Reporting
Open an issue with the "Challenge or replication" form. We commit to this:
- Every report stays public, including failed replications. We do not close one because it is unfavourable.
- We link it from the main page and set the claim to CHALLENGED while a substantive objection is open.
- **We do not judge alone.** If we disagree, your report stays next to our answer, and the claim stays CHALLENGED until you or another person outside the project agrees it is settled.
- We never run code from a report on our own systems without isolation.

## Kinds of independence
Please say which apply. They are different, and a different computer alone is none of the last three.

| Kind | Question |
|---|---|
| Execution | Did you run it on your own machine, without our help? |
| Statistics | Did you use your own analysis code? |
| Method | Did you design or review the test yourself? |
| Institution | Are you free of payment, employment, family or other ties to FIRME AI Corporation? |

We count an **independent external replication** only when all but "statistics" are answered yes and the evidence can be inspected. So far: **0**.

## Does the check notice tampering?
[`tamper_test.py`](tamper_test.py) damages copies of this package in nine ways. `--check` catches seven. It misses two: reworded commentary and a changed freeze time, when the hash list is rebuilt to match. **The hash lists were made by us, so they show that files are unchanged, not that we were honest.** The git history is a second trace, and also ours.

## Not solved yet
- This repository has **no licence file**. Until the owner chooses one, you have no clear permission to reuse the code beyond what GitHub's terms allow.
- No outside party holds a copy of the plans from before the runs, so the freeze times rest on our word and our commits.
