# The third task family: online knapsack with irrevocable accept/reject

Built 2026-12-29. **No arm comparison has been run on it.** This document records the family,
the correctness checks, and the world selection — all of which were done before any arm
touched it, so the choice of worlds cannot have been made to favour a result.

## Why a third family, and why this one

Runs 1, 2 and 6 found CAIN's archive-based parent selection ahead of five reimplemented
competitors on bin packing, including four packing families the search never saw. Run 4 found
the wins absent on a second family (single-machine weighted tardiness scheduling), where CAIN
placed 6th of 10. The published reading is "generalizes across packing worlds, not beyond".

That reading may be too generous to itself, because **packing and scheduling are the same
shape of problem**. Both score every available candidate with the formula and take the argmax.
In both, a formula and any increasing transform of it — f, 2f, f+1, exp(f) — make exactly the
same decisions, because only the ranking matters. So "two families" may really be one family
tested twice, and the scheduling failure may say less about generalization than it appears to.

This family breaks that. The formula produces a **threshold**, compared against an arriving
item's value density. Accept if the density clears the threshold and the item fits; otherwise
the item is gone for good. There is no argmax. The formula's **absolute magnitude decides**,
and monotone transforms change the answer: doubling a threshold rule makes it stricter.

A rule that is good at ranking says nothing about where to put a threshold. If the parent
selection result is about search over ranking functions specifically, it should weaken here.
If it is about quality-diversity search over small formulas in general, it should hold.

## The problem

Items arrive one at a time in a fixed order. Capacity 1000. Each item has a weight and a value;
its density is value/weight. Decide irrevocably whether to take it. Maximise total value.

Score = `1 - value taken / fractional-LP-bound`. Lower is better, as in the other two families.
The LP bound (items by density until capacity runs out, last one split) is an upper bound on
the offline integral optimum, so the score cannot go below zero — **verified, lowest observed
exactly 0.00e+00**.

`density` is deliberately **not** a leaf. The five leaves are `value`, `weight`, `used`
(fraction of capacity consumed), `time` (fraction of the sequence elapsed) and a constant. A
formula that wants value/weight has to build it, so the family does not hand over the answer.

## The reference rule

The ZCL threshold policy — Zhou, Chakrabarty & Lukose, *Budget Constrained Bidding in Keyword
Auctions and Online Knapsack Problems*, WINE 2008 — ψ(z) = (U·e/L)^z · L/e, with z the fraction
of capacity used, L and U the density bounds. Reimplemented from the paper's definition, not
copied. It is a real published online algorithm with a stated competitive ratio, and it plays
the role best fit plays in packing and WSPT plays in scheduling: **it is expressible in this
family's formula language**, so every arm starts from a genuine published algorithm rather
than from something invented for the benchmark.

`zcl()` returns it as a formula tree. Verified to score identically to the paper's ψ evaluated
directly, on all four worlds.

## Correctness checks, run before anything else

| Check | Result |
|---|---|
| Fast lockstep simulator vs an independently written scalar one | **768 instance-formula pairs, 0 mismatches** |
| Formula-language ZCL vs the paper's ψ evaluated directly | **matches on all 4 worlds** |
| Score floor (is the LP bound really an upper bound?) | **lowest observed +0.00e+00, never negative** |
| Mutation reaches every leaf | **all 5: value, weight, used, time, c** |

The scalar checker in `check_family3.py` is a separate implementation with no broadcasting,
written to disagree with the fast one if the fast one is wrong.

## Room scan, and the worlds chosen

400 random candidates, best taken, 3 seeds per world. Random search is the weakest search
there is, so whatever it reaches a real search reaches too.

| World | Densities | Items | Max item | ZCL | Best of 400 | Room | Verdict |
|---|---|---:|---:|---:|---:|---:|---|
| narrow | 1–4 | 60 | 10% of capacity | 0.2411 | 0.0719 | 0.1691 | usable |
| wide | 1–20 | 60 | 10% | 0.3206 | 0.0799 | 0.2408 | usable |
| lumpy | 1–10 | 40 | 30% | 0.4485 | 0.1295 | 0.3190 | usable |
| crowded | 1–10 | 200 | 5% | 0.3843 | 0.0590 | 0.3253 | usable |

All four are usable: there is room above the reference, and the reachable floor is well clear
of zero, so the family can register both improvement and failure. This is a better starting
position than family 2, where two of four worlds had to be excluded — "loose" because WSPT
already reached zero tardiness and "very tight" because almost no room existed.

ZCL's measured utilisation is 0.95–0.99 of capacity on every world, so it is behaving as the
paper describes rather than failing silently.

## Status

**NOT_RUN.** The family exists and is verified. No arm has been compared on it, no
preregistration has been frozen, and no result exists. Nothing here is evidence about parent
selection, in either direction.

The experiment it enables, which needs its own frozen plan before execution: the same ten arms
and the same 1000-candidate budget as runs 4 and 6, on held-out knapsack worlds, with the
preregistered tests fixed in advance.

## Reproduce

```
cd family3
python3 check_family3.py     # 768-pair equivalence, ZCL identity, score floor, mutation reach
python3 room_scan.py         # the table above
```
