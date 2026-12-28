# Conditions during run 2
Not part of the frozen plan. An observation log, written while the run was in progress, so the conditions are on record before the results are.

- **Started** 2026-12-28 21:52 UTC, 6 arms x 40 tasks x 2 worlds = 480 searches, 2 worker processes, `nice -n 15`.
- **The machine was heavily loaded by other work.** Load average at 21:53 UTC was 14.5 on 6 processors, from other sessions on the same server.
- **Consequence: the `seconds` column of this run is not a fair measure of any arm's speed**, and no comparison of run time should be drawn from it. The plan already lists run time only as a side result with no verdict; this makes it unusable rather than merely weak.
- **The scores are unaffected.** Every arm is deterministic given its seed except the Thompson sampling in the HGM arms, which draws from its own seeded generator. Load changes how long a search takes, not what it finds.
- Each arm still gets exactly 1,000 measured candidates, checked by the analysis script, which asserts that every row reports 1,000.

## The first attempt was aborted: my HGM arm was too slow to finish
At 21:52 UTC the run started and produced 4 rows in 6 minutes. **The cause was a defect in my own HGM implementation, not the machine load.**

`_descendant_evals` built a Python list for every candidate node on every parent choice: `n_pseudo` copies of the node's utility plus one entry per descendant. At their default `n_pseudo = 10000` and 1,000 candidates that is on the order of 10^7 list elements per choice. Measured at 300 nodes: **231 ms per choice at n_pseudo 10000 and 25 ms at n_pseudo 10, which is 64 hours and 7 hours per search.** It would never have finished.

**What changed, and what did not.** Only the sum and the count of a node's pooled evaluations reach the Beta posterior, so the lists are no longer built: the pseudo part contributes `u * n_pseudo` to the sum and `n_pseudo` to the count, and every node carries a running sum and count over its strict descendants, updated along the parent chain as each child arrives. **The rule is unchanged. The plan is unchanged. No parameter moved.**

**Checked, not assumed.** The old and new classes were run side by side on 40 random trees of 60 nodes, with `n_pseudo` drawn from 1, 2, 10 and 10000, comparing both the posterior inputs and 30 consecutive parent choices per trial: **40 trials, 0 mismatches.** After the fix: 1.82 ms per choice at 1,000 nodes, about 126 times faster.

**The aborted output is kept** at `run2-aborted-slow-hgm/` (4 rows) rather than deleted, so the record shows the attempt. `FROZEN2.sha256` was regenerated for the corrected `compare2.py`; the previous hash covered a program that could not complete, and the original is kept at `compare2_slow_aborted.py` for comparison.
