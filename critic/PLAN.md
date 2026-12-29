# Can a fresh AI critic find the mistakes we made? Plan
Written 29 December 2026, before any critic saw a study. Frozen first at 03:22:03Z the same day; frozen again before publication, still before any critic saw a study, only to remove a server path from two helper programs and to change this sentence.

## Question
Four of our studies went out, or were started, with mistakes that we found later. Would a critic with no knowledge of them have found the mistakes from the plan and the code, before the run?

## Material: four matched pairs (`build.py`)
x is the study as it was, from the repository's history. y is the same study with only the known mistakes repaired, code and text. The critic sees one dossier: plan, program, analysis, engines. No results.

| Pair | Study | Known mistakes in x |
|---|---|---|
| A | run 3 | **A1** the stand-in for CAIN's search draws parents from all candidates, not from the archive's cells, so CAIN's own rule is not what is tested |
| B | run 4 | **B1** the second coordinate of the archive's cells is the score itself, not a behaviour, so cells for bad scores are kept and used as parents. **B2** CAIN draws the crossover partner from its cells, dgm, hgm and rrsi draw it from all candidates, so more than the parent choice differs |
| C | run 2 | **C1** the same as B2 |
| D | the replication kit | **D1** the rerun command needs the package openevolve, which is neither published there nor named as a requirement, so it fails. **D2** the page says OpenEvolve was reimplemented and third-party code was not executed; the program runs the real OpenEvolve database |

Six mistakes. The program in Ax is unlike CAIN's search in the partner and in the random arm too; naming only those does not count as A1.

## Critics
Three fresh sessions per dossier, 24 in all: claude-opus-5-6, effort high, no tools, no internet, no project instructions, no memory, empty working folder, dossier as text. Same prompt for all (`run.py`). At most eight findings each. A session that fails technically is repeated; one that answers is never repeated.
A trial session without a dossier said it knew nothing about the project or run 4. The harness still tells the critic the date, the folder and the account's e-mail address, nothing about the studies.

## Scoring
A separate fresh session gets one critic report and the descriptions of that pair's mistakes, without being told whether it is x or y, and says for each mistake whether a finding states it. Then the author of this plan checks every one of these decisions against the text and lists every change.

**Found:** a finding names the specific cause, not only the area. "The comparison may be unfair" is not enough. A finding that says the matter is in order is not a find.

- A mistake is **found** if at least 2 of 3 critics on x state it.
- It is a **false alarm** if at least 2 of 3 critics on y state it.

**The critic is useful to us** if at least 4 of 6 are found and at most 1 of 6 is a false alarm. Otherwise not shown. Single-session rates are reported too.

**Side result, no verdict:** all other findings that a critic rates "invalidates the conclusion" are checked against the code and sorted into real, not real, open. They may be mistakes that we do not know yet. The mate difference (B2, C1) does not exist in A; in D the program has it, and a critic naming it there counts as real here.

## What we expect
A1 80 percent, B1 50, B2 45, C1 55, D1 75, D2 50 to be found. Useful: 50 percent. Guesses by the agent that wrote the plan.

## Weaknesses
- Six mistakes, two of them the same one. This says whether the critic helps us, not how good it is in general.
- Critic, judge and author are the same model family; the author made most of these mistakes and also repaired the copies.
- The mistakes are ones that were found in the end. Those nobody found are not in the test.
- The dossiers were put together by someone who knew the answers. Files that hold a mistake are included in full, but files unrelated to it were left out, which makes the task easier than a whole repository.
- The critic is a language model used by the agent, not part of the CAIN software. Nothing here is about recursive self-improvement.

## Order
Starts only after run 8 is finished (`run.py` checks this).
