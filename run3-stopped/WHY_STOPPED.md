# Run 3 was stopped at 337 of 800 rows, and why
**Stopped deliberately on 28 December 2026. Not a crash. The partial rows are kept here rather than deleted.**

## The defect
Runs 1 and 2 ran CAIN's arm as `search.search("archive", ...)`, which draws each parent from **`archive.cells`** -- one entry per behaviour cell, the best in that cell. That quality-diversity archive **is** CAIN's mechanism, and it is what the seven published wins were won with.

Run 3 could not call that function, because `search.search` builds its own bin-packing measure internally and cannot be pointed at another family. So I wrote a stand-in, `cain_on_foreign`, and in it the archive arm chose its parent with `r.choice(pool)` -- **uniform over every candidate ever generated, not over the archive cells.**

That is a different and weaker rule. **Run 3 was therefore comparing a weakened CAIN against five full-strength competitor rules.** A loss would not have meant CAIN's rule fails to transfer; it could simply have meant I had crippled CAIN. A win would have been equally uninterpretable.

## The fix
`family2/engines/anyfamily.py` contains `search_on`, which is `search.search()`'s body with the measure and the starting formula supplied, and every decision that defines CAIN's search -- parent from the cells, mate from the cells, elite probability, dedup, size limit, how `random` and `greedy` differ -- copied verbatim.

**Checked, not assumed:** `equivalence_check()` compares `search_on` against `search.search` on the home family across 3 arms x 2 worlds x 2 seeds. It requires the same best formula, the same training score, the same call count and the same number of entries. **12 comparisons, 0 mismatches.**

## What this costs
The held-out packing run has to be done again with the corrected arm. Its plan and seeds are unchanged and are still frozen in `bench3/`; only the CAIN arm's implementation was wrong, and `compare3.py` will need the same correction before it is re-run.

## What it does not cost
**Runs 1 and 2 are unaffected.** They called `search.search` directly, the real archive, and their published numbers stand.
