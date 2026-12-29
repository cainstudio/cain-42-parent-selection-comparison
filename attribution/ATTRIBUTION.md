# Who did what. CAIN-42 intelligence attribution, 28 December 2026
Written against the measured code, not against the architecture documents.

## Rule 3: the honest inventory, stated as absence
Directive 16 asked for an inventory of CAIN's reasoning engines, planning systems, working memory, metacognition and agent coordination. **Measured against the code that produced every result published today:**

| Component | Status |
|---|---|
| Reasoning engine | **NOT_IMPLEMENTED** |
| Planning system | **NOT_IMPLEMENTED** |
| Working memory | **NOT_IMPLEMENTED** |
| Episodic / semantic / procedural memory | **NOT_IMPLEMENTED** |
| Metacognition, uncertainty estimation | **NOT_IMPLEMENTED** |
| Cognitive routing | **NOT_IMPLEMENTED** |
| Agent coordination | **NOT_IMPLEMENTED** |
| Problem decomposition | **NOT_IMPLEMENTED** |
| Formula search by mutation | **IMPLEMENTED**, `search.py`, 97 lines |
| Quality-diversity archive, hash-chained | **IMPLEMENTED**, `archive.py`, 51 lines |
| Bin-packing evaluator | **IMPLEMENTED**, `pack.c`, 11 lines |
| Scheduling evaluator | **IMPLEMENTED**, `schedule.py`, 64 lines, built today |

**The whole of CAIN software measured today is 277 lines.** An empty inventory is a valid finding, and most of this inventory is empty.

## Rule 2 and 4: CAIN software runs with no language model at all
Checked, not assumed: **none of `search.py`, `archive.py`, `pack.c`, `schedule.py` or `anyfamily.py` references a model, an API, a key, or the network.** Grep for `openai|anthropic|claude|gpt|llm|requests|urllib|http|api_key|model`: no matches.

This gives the clean separation Rule 4 asks for, and it is unusually clean:

- **Runs 1, 2, 4, 5 and 6 are CAIN software with no external agent in the loop.** Once a run starts, the agent contributes nothing. Every score published today is CAIN software alone.
- **Everything around the runs is the external agent.**

## Rule 2: the attribution matrix for today's work

| Activity | Attributed to |
|---|---|
| Searching formulas, measuring candidates, maintaining the archive | **CAIN_SOFTWARE** |
| Evaluating bin packing and scheduling | **CAIN_SOFTWARE** |
| Choosing which questions to ask (does the advantage generalise? does the output travel?) | **EXTERNAL_LLM_AGENT** |
| Designing runs 2, 4, 5, 6 and writing their frozen plans | **EXTERNAL_LLM_AGENT** |
| Reimplementing the five competitor rules from their papers and source | **EXTERNAL_LLM_AGENT** |
| Building the scheduling family and its correctness check | **EXTERNAL_LLM_AGENT** |
| Finding the four defects below | **EXTERNAL_LLM_AGENT** |
| Statistical analysis, Holm correction, bootstrap intervals | **EXTERNAL_LLM_AGENT** (using scipy and numpy) |
| Deciding what is published and how it is worded | **EXTERNAL_LLM_AGENT**, on the human's authorisation |
| Authorising each publication, setting the research direction, supplying the directives | **HUMAN_RESEARCHER** |
| Checking any of it from outside | **INDEPENDENT_VERIFIER: none. 0 to date.** |

**No reasoning, hypothesis generation, experiment design, interpretation or research decision today came from CAIN software.** All of it came from the external agent or the human. CAIN software contributed search and measurement, which it did without assistance and reproducibly.

## Rule 5: the prediction ledger
Predictions recorded in frozen plans **before** the data existed. Timestamps are the plan freezes.

| Plan | Frozen | Prediction | Outcome | Correct |
|---|---|---|---|---|
| PLAN4.md | 22:53:07Z | The seven wins will **not** fully survive a second domain | One of seven; CAIN sixth of ten | **yes** |
| PLAN5.md | 22:58:42Z | T2 will show no difference -- nothing transferred | Worse than its own starting formula, 0 of 20 | **yes, and stronger than predicted** |
| PLAN6.md | 23:32:34Z | The wins **will** survive four new distributions of the same problem | **pending** | pending |
| (run 2, pre-run) | -- | HGM's lineage rule looked like the better idea | HGM finished fourth of six | **no** |

**Four predictions, two confirmed, one wrong, one open.** That is a qualitative record on four items. It is **not** statistically established calibration -- four predictions cannot establish that -- and Rule 5 requires that distinction.

**This calibration belongs to the external agent, not to CAIN software.** CAIN software makes no predictions.

## Rule 6: the negative results register
| Finding | Status | Where |
|---|---|---|
| Cross-domain transfer of discovered formulas | **FAIL**, preregistered | `transfer/RESULT5.md`, published |
| Generalisation of the parent-rule advantage | **FAIL on 6 of 7 tests**, preregistered | `family2/RESULT4.md`, published |
| Generational compounding | **FAIL**, CAIN's own earlier record | five generations, 3,584 generations, twelve-line study |
| Crossover operator | useless | earlier record |
| Run 3 | **stopped, invalid arm** | `run3-stopped/`, published with the reason |
| Packing formulas cannot even be expressed in the scheduling domain | structural limit | `transfer/RESULT5.md` |

## Rule 1: four defects found today, all mine, all in the agent's work
None of these were found by a test passing. All were found by reading code or reference values.

1. **Run 3's CAIN arm was not CAIN** -- parents drawn from the whole pool instead of the archive cells. Run stopped at 337 of 800.
2. **The first scheduling scorer divided per instance**, so an instance where the baseline already reaches zero would have swamped the mean.
3. **The first run-5 plan selected the champion on the test scores** -- a selection effect, not transfer.
4. **Run 4 as first published could not be run by anyone else** -- it imported from a directory I had not published.

Plus two published errors corrected in public: RSI4S recorded as "no repository found" when only two catalogs had been checked, and a `p_corrected` of `0.0`.

## What this means for the programme
**The directives since 04 ask CAIN-42 to become a research system. Today it was the instrument, not the researcher.** That is not a criticism of the work -- the instrument is sound, reproducible and produced five real results. But a 277-line formula search operated by a language model is not an autonomous research system, and the gap is not closed by building more architecture documents on top of it.

AGI: **NOT_ESTABLISHED.** RSI: **EXPERIMENTAL.** Independent external replications: **0.**

## Update, 29 December 2026
- The PLAN6 prediction, listed above as pending, was correct: the wins held on the four new packing families.
- PLAN7 (frozen 2026-12-29T00:16:40Z) predicted a mid-field finish on online knapsack. Also correct: fifth of ten, no test won.
- The ledger now has five predictions, four correct and one wrong. That is still too few to show calibration, and the predictions are the agent's, not the software's.
- With the knapsack evaluator the CAIN software is 384 lines, not 277.
