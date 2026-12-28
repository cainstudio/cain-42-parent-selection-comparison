# Global RSI census, 28 December 2026
Phase 1 of Singularity-2027. **30 systems recorded, 27 cloned and inspected, 1,750,070 lines of Python read statically. None was executed.** Every number here was measured from the cloned tree, not copied from a README.

## What was done and what was not
- **Done:** shallow clone of the default branch, licence, size, test count, and for the systems that matter most to CAIN, the actual selection or acceptance code, cited by file and line.
- **Not done:** no system was run. No benchmark was executed. No competitor claim about its own performance was reproduced. **Every "independent replication status" in the registry reads "not established by CAIN", because none is.**

## Availability

| Class | Meaning | Count |
|---|---|---|
| A | executable and reproducible on this machine | 3 |
| B | executable, but needs model keys, GPUs or containers we do not have | 15 |
| C | partially available | 3 |
| D | paper or documentation only | 9 |

**Only 3 of 30 can be run here as they are.** The constraint is not code quality; it is that most of this field needs a language model and a graphics card, and this server has neither.

## Claims we checked against the code

| Claim | Source | What the tree shows | Verdict |
|---|---|---|---|
| FlashRSI: 16 RSI algorithms | the brief given to us | 17 algorithm directories on disk. The README says both "12 algorithms" and "17 RSI algorithms" in different places | **corrected: 17 on disk, and the README contradicts itself** |
| FlashRSI: 33 benchmarks | the brief, and the README | **34** benchmark directories on disk | **corrected: 34** |
| FlashRSI: 8 harness integrations | the brief, and the README | an `integrations/` directory with 61 files covering far more than 8 targets | **plausible but not countable as stated** |
| OpenRSI: RSI-RewardBench, 576 experiment pairs from 31 benchmarks | the brief | both figures appear in the README; the tree holds EDL, OpenMLE-ERL, OpenMLE-Evo and OpenMLE-Gym | **consistent with its own README; not reproduced** |
| HGM: judges by clade metaproductivity | the brief | real, under other names: `get_decendant_evals` pools a node's whole subtree, `mean_utility` returns infinity for an unevaluated node, and `hgm.py:377` takes an argmax | **confirmed in code** |
| RRSI: regularization against overfitting | the brief | real: `cost_rule` in `rrsi/selection.py:81` | **confirmed in code** |
| RRSI: accepted at ICLR 2027 | the brief | the README does say "ICLR 2027" and "accepted" | **repeats the repository's own claim; we did not verify it with ICLR** |
| RSI4S-Bench, AgentDevel, ELITE have repositories | the brief | **AgentDevel and ELITE: no repository found.** Searched both catalogs and GitHub search; arXiv papers only | **corrected: paper only** |
| ~~RSI4S-Bench is a paper only~~ | **our own census, 28 Dec, wrong** | **RSI4S does have a repository: `PKU-YuanGroup/RSI4S`, commit `8f188e47`, 25,097 lines of Python in 426 files, MIT, pushed 2026-12-23.** We wrote "no repository found" when what we had checked was that it was not in either awesome-list catalog. The repository was never searched for directly. | **our error, corrected 28 Dec** |
| Dream-RSI is `google-research/dream-rsi` | the brief | correct. A second repository, `zhengkid/Dream-RSI`, also exists and holds **no Python at all** | **confirmed, with a near-duplicate to avoid** |

**Three systems in the brief have no code, and two more have a repository with an empty tree** (`live-swe-agent`: 8 files, 0 lines of Python; `Alita`: 9 files, 0 lines). Building a comparison against those is not possible today.

## The two mechanisms worth copying
Both are small, readable, and directly comparable to CAIN's own parent rule, because both decide the same thing CAIN's rule decides.

**Huxley-Gödel Machine** (`tree.py:45-61`). A parent's score is not its own result but the pooled results of its entire subtree, with unevaluated nodes given infinite utility so they get tried. This is exactly the lineage-productivity idea, in about twenty lines.

**RRSI** (`selection.py:81`). A candidate is admitted if its gain clears a noise floor and its cost increase stays inside a budget that grows with the gain; otherwise a shaped score `w_s*dS - w_c*dC + w_n*novelty` must be positive. The novelty term is the anti-overfitting regularizer.

**Both can be added to our existing frozen benchmark as new arms without a language model**, because our harness supplies the mutations and the budget. That is the cheapest real experiment available to CAIN right now.

## The warning this census found
RRSI's central finding is that **optimising against a fixed set of tasks produces overfitting.** Our own four wins were measured on one task family that CAIN's archive was developed on. That is the shape of problem RRSI describes. Before building anything on top of those wins, we should repeat them with the RRSI arm present and with held-out task families.

## A licence finding that constrains use
`PKU-YuanGroup/RSI4S` is MIT, but it also ships `HYPERAGENTS-LICENSE.md`: **Creative Commons Attribution-NonCommercial-ShareAlike 4.0**. Part of what that repository carries is **NonCommercial**, and FIRME AI Corporation is a company. **Its benchmark tasks cannot simply be adopted**, and the NC-covered parts must be identified file by file before any of them are used, not after.

## Limits of this census
One pass, by one reader, on one day. Static reading can miss what a system does at runtime, and a README claim repeated here is still a README claim. Nothing was executed, so **no competitive claim of any kind follows from this document.**
