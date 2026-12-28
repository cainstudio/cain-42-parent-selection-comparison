# Why run 3 is published even though it was never completed
`compare3.py` is here for two reasons, and **its CAIN arm is wrong**. Read this before using it.

## It is needed to reproduce run 4
`family2/compare4.py` imports the five competitor parent rules from this file rather than retyping them, so run 4's arms are literally the same code that ran on bin packing. **Without this directory the published `compare4.py` cannot run.** That omission was a defect in the first publication of run 4 and this directory is the fix.

## Its CAIN arm is not CAIN, and the run was stopped
Run 3's archive arm drew each parent uniformly from the whole candidate pool instead of from the archive cells. That is a different and weaker rule, so run 3 compared a weakened CAIN against five full-strength competitors. It was **stopped at 337 of 800 rows**; the partial rows are kept in [`../run3-stopped/`](../run3-stopped) with the full explanation.

**Nothing in this directory should be read as a result.** The competitor rule classes are sound and are reused; the CAIN arm is not. The corrected version is `anyfamily.search_on`, in `family2/engines/`, checked to reproduce `search.search()` exactly on the home family.
