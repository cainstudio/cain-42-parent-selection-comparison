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
./REPLICATE.sh --check         # recomputes statistics and held-out scores, ~2 minutes
```

This recomputes the statistics in every published analysis from the raw rows, with code you
can read, and tells you whether they match. It needs only Python, numpy and scipy. It also recomputes all 1,600 held-out
scores of runs 6 and 7 from the stored formulas (this step needs gcc). **It does
not rerun the searches**, so it cannot catch a bug in the experiment itself — it catches
analysis errors, transcription errors and tampering. One published p-value was wrong once
(rounded to 0.0, corrected in `run5/analysis.json`), which is exactly the class of error this
catches.

## The thing that would actually matter

```
./REPLICATE.sh --rerun run6    # reruns the experiment; took us 34 minutes with 3 workers
```

This regenerates the raw data rather than trusting ours. Run 6 is the strongest published
result — seven preregistered tests, all WINs — so it is the one most worth attacking. Run 4
and run 5 are the published negative results; reruns of those are equally welcome and are a
good check that we have not quietly tuned the failures.

**What should match exactly, and what will not.** Eight arms are deterministic for a given seed: on
2026-12-29 we recomputed 16 of run 6's rows in those arms, and all 16 were identical. **The two
OpenEvolve arms are not:** three of the four rows we recomputed came out different, so expect their
numbers to move between reruns. Setting `PYTHONHASHSEED=0` did not cure it; we do not know the cause. (This page used to say that every run is deterministic. That was wrong.)

If a row of another arm differs, then your environment matters in a way we failed to pin, or we are
wrong. Either is a finding. Please open an issue.

## The exact environment, so you need not trust ours

[`D30_PUBLIC_DATA_AND_DEPENDENCY_MANIFEST.json`](D30_PUBLIC_DATA_AND_DEPENDENCY_MANIFEST.json)
records what produced every published number: **Python 3.14.4, numpy 2.3.3, scipy 1.16.2, gcc 15.2.0,
x86_64 Linux, no GPU, 6 processors.**

`--check` needs python3, numpy and scipy, and gcc for its last step. A rerun also needs gcc, because `search.py` compiles
an 11-line C inner loop once, **and the real `openevolve` package** at the commit our runs used:

    pip install "git+https://github.com/algorithmicsuperintelligence/openevolve@e01390d5de247f74ad12d83c147a063e5819f632"

The PyPI release 0.4.2 has different code in the part we use. We have not tested whether it gives the
same numbers. (Until 2026-12-29 this page said plain `pip install openevolve`.)

> **Correction, 2026-12-29.** This file previously said that without openevolve "the other eight
> run without it". **That was false.** The worker pool aborts at the first openevolve job and the
> entire rerun fails with `ModuleNotFoundError`. Another AI session of this same project
> found it, on the same server, with an anonymous clone at `6f42dc0` in a sealed offline room.
> That is an internal check, not an outside one: **defects found by outsiders so far: 0.** `./REPLICATE.sh --rerun` now checks for
> openevolve up front and explains the options instead of failing deep inside the pool.
>
> For an offline machine, `rerun_without_openevolve.py` runs the remaining eight arms. That yields
> **five of the seven tests with Holm over five**, so its corrected p-values are **not comparable**
> with the published ones and it is **not a replication of the published result**. Both the script
> and its analyser say so in their own output.

**Other versions are only partly tested.** With numpy 2.6.0 + scipy 1.18.1, an internal check matched
the published statistics of runs 2, 4 and 6, and recomputed eight of run 6's 800 rows (one per arm
without OpenEvolve) identically. Same machine, same Python; everything else is untested.
`scipy.stats.wilcoxon` and numpy's PCG64 generator are where a version change could alter a result.
If your rerun differs, put your versions in the issue -- a version-dependent result is a finding,
and we would want to know.

Nothing in the replication requires a private repository of ours, an API key, a network connection,
or any contact with us.

## What to attack

These are the weakest points as we see them. We would rather you started here than wasted time.

1. **Most competitor rules are our reimplementations.** HGM, RRSI and DGM were rewritten from
   their papers and source, with commits recorded. OpenEvolve's arms run its real
   `ProgramDatabase`, but inside our search loop and without a language model. If we have reimplemented any of them unfairly, every win is
   suspect. This is the biggest single risk in the work and we cannot audit it ourselves.
2. **Effects are small.** Run 6's differences are roughly a quarter of a percentage point of
   waste. They are consistent and paired, not large.
3. **Two of our three task families are the same shape.** Packing and scheduling both score
   candidates and take an argmax, so a formula and any increasing transform of it decide
   identically in both. Our published "generalizes across packing, not beyond" may rest on one
   family tested twice. Family 3 (online knapsack, a threshold policy, no argmax) was built
   to test that. Run 7 showed no advantage there: 0 of 7 tests won.
4. **The scoring could be wrong.** Each family's scorer was checked against an independently
   written slow implementation (768 pairs for scheduling, 768 for knapsack, 0 mismatches), but
   both implementations are ours.
5. **`bench3/` contains a defective CAIN arm** and is published only because `compare4.py`
   imports its competitor classes. Nothing in it is a result. If you find we have used it as
   one anywhere, say so.

## What is not here, and will not be

The CAIN-42 engine, approval gate, prompt firewall, containment and MCPGate are **private** and
are not auditable. External audits record this as a limit, and so do we. **Nothing in this
repository depends on them.** The CAIN software published here is 384 lines of formula search,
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
