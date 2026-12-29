# Replicate this work

**We are asking for independent replication, and we have not had any.**

Independent scientific replications of anything in this repository: **0**. Three signed
verifications exist (a paid review, the owner's own signed run, and a commissioned AI audit)
and **none of them is an independent scientific replication** — each was requested and
arranged by us. That distinction is the single most important fact on this page.

If you rerun anything here and get different numbers, **that is the most valuable contribution
anyone can make to this repository**, and we will publish your result alongside ours whether it
agrees or not. The same goes for finding a defect in the method. Four defects in this work were
found and published by us; a fifth found by someone else would be worth more than all four.

## The fastest useful thing you can do

```
git clone https://github.com/cainstudio/cain-42-parent-selection-comparison
cd cain-42-parent-selection-comparison
./REPLICATE.sh --check         # verifies every published number against the published raw data, ~1 minute
```

This recomputes the statistics in every published analysis from the raw rows, with code you
can read, and tells you whether they match. It needs only Python, numpy and scipy. **It does
not rerun the experiments**, so it cannot catch a bug in the experiment itself — it catches
analysis errors, transcription errors and tampering. One published p-value was wrong once
(rounded to 0.0, corrected in `run5/analysis.json`), which is exactly the class of error this
catches.

## The thing that would actually matter

```
./REPLICATE.sh --rerun run6    # reruns the experiment from scratch, several hours
```

A rerun also needs gcc and the real `openevolve` package at the commit we used:

    pip install "git+https://github.com/algorithmicsuperintelligence/openevolve@e01390d5de247f74ad12d83c147a063e5819f632"

This regenerates the raw data rather than trusting ours. Run 6 is the strongest published
result — seven preregistered tests, all WINs — so it is the one most worth attacking. Run 4
and run 5 are the published negative results; reruns of those are equally welcome and are a
good check that we have not quietly tuned the failures.

Eight arms are deterministic for a given seed. The two OpenEvolve arms are not, so expect their
rows to move between reruns. If a row of another arm differs, your environment differs in a way we
failed to pin, or we are wrong. Either is a finding. Please open an issue.

## What to attack

These are the weakest points as we see them. We would rather you started here than wasted time.

1. **Most competitor rules are our reimplementations.** HGM, RRSI and DGM were
   reimplemented from their papers and source, with commits recorded. The OpenEvolve arms run its
   real `ProgramDatabase`, inside our search loop and without a language model. If we have reimplemented any of them unfairly, every win is
   suspect. This is the biggest single risk in the work and we cannot audit it ourselves.
2. **Effects are small.** Run 6's differences are roughly a quarter of a percentage point of
   waste. They are consistent and paired, not large.
3. **Two of our three task families are the same shape.** Packing and scheduling both score
   candidates and take an argmax, so a formula and any increasing transform of it decide
   identically in both. Our published "generalizes across packing, not beyond" may rest on one
   family tested twice. Family 3 (online knapsack, a threshold policy, no argmax) exists to
   test that and the run is in progress.
4. **The scoring could be wrong.** Each family's scorer was checked against an independently
   written slow implementation (768 pairs for scheduling, 768 for knapsack, 0 mismatches), but
   both implementations are ours.
5. **`bench3/` contains a defective CAIN arm** and is published only because `compare4.py`
   imports its competitor classes. Nothing in it is a result. If you find we have used it as
   one anywhere, say so.

## What is not here, and will not be

The CAIN-42 engine, approval gate, prompt firewall, containment and MCPGate are **private** and
are not auditable. External audits record this as a limit, and so do we. **Nothing in this
repository depends on them.** Everything published here is 277 lines of formula search,
archive, and task evaluators, with no model and no network in the loop — see
[`attribution/`](attribution). You can check every claim on this page without access to
anything we have withheld.

## Status, stated plainly

- Independent scientific replications: **0**
- Signed verifications: **3** (not independent, not scientific replications)
- Recursive self-improvement: **EXPERIMENTAL, not demonstrated**
- Second-order self-improvement: **not demonstrated**
- AGI: **NOT ESTABLISHED**
- Latest external audit: Grokbot Scan 16, verdict **QUALIFIED** — not a pass, not a certification

## Contact

Open an issue on this repository. Replications, failed replications, defects and
disagreements are all wanted. A failed replication will be linked from the README.
