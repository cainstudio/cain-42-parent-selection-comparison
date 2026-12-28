# What CAIN can actually do next, ranked by cost
From the Phase 1 census, 28 December 2026. Only the first two need no money and no new credentials.

## 1. Add HGM and RRSI as arms to the existing frozen benchmark — free, about a day
Both decide the same thing CAIN's parent rule decides, and both are small enough to reimplement honestly from their papers and code.
- **HGM arm:** score a parent by its pooled subtree results, unevaluated nodes optimistic (`tree.py:45-61`).
- **RRSI arm:** admit a candidate on a noise floor plus a cost budget, else a shaped score with a novelty term (`selection.py:81`).
Our harness already supplies mutations and an equal candidate budget, so **no language model is needed.** This is the only way to find out whether CAIN's rule beats the two best ideas in the field, rather than the two we already beat.
**Risk, stated first: CAIN may lose.** HGM's lineage rule is a genuinely better idea than CAIN's archive on the face of it. If it wins, that is the finding and we publish it.

## 2. Repeat the four wins on a held-out task family — free, about a day
RRSI's warning applies directly to us. Pick a task family CAIN's archive was never developed on, freeze the plan, re-run the same four comparisons. **If the wins vanish, that is the most valuable result available to us**, because it tells us our own measurement was home-biased before anyone else tells us.

## 3. A first Tier 2 result on RSI-Compass — about USD 25, needs a key and a rented GPU
Costed separately in `research/competitive_intelligence/RSI_COMPASS_COST.md`. **No method on their leaderboard has a completed Tier 2 entry.** A first controlled result, positive or negative, would matter to the field. The owner approved USD 150 for it on 28 December 2026; it is blocked only on a Hugging Face token, a model API key and a rented graphics card.

## 4. Run FlashRSI as a comparison harness — needs model keys and containers
It already holds 17 algorithms and 34 benchmarks. Using someone else's harness is the fastest route to a comparison that is not on our home ground. It is class B here: it needs credentials we do not have.

## What is not worth doing
- **Reproducing ELITE, AgentDevel or RSI4S-Bench.** All three are papers with no located code. RSI4S-Bench needs eight graphics cards.
- **A 16-subsystem architecture.** Nothing in this census suggests that breadth of machinery helps, and our own benchmark shows a plain hill-climber matching CAIN on the task we chose. **Adding mechanisms is the one thing this field has shown does not reliably work.**

## Recommendation
Do 1 and 2 first, in that order, before building anything new. They cost nothing, they are the two experiments most likely to falsify our own claims, and both are prerequisites for any honest version of the larger programme.
