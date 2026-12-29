"""python3 compare7.py OUT      Plan: PLAN7.md. The ten arms on the third task family.

Online knapsack with irrevocable accept/reject. Structurally unlike packing and scheduling:
the formula is a THRESHOLD, not a ranking, so its absolute magnitude decides and monotone
transforms change the answer. See family3/FAMILY3.md for the family and its checks.

The competitor rules are imported from bench3/compare3.py unchanged -- the identical classes
used in runs 2, 4 and 6. The CAIN arms use anyfamily.search_on, verified to reproduce
search.search exactly on the home family.

Every arm: same task, same start (the published ZCL policy), same mutation (CAIN's `change`,
first improver), same budget of measured candidates. Only the parent choice differs.
"""
import json, os, random, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE / "engines"), str(HERE.parent / "bench3"),
                str(HERE.parent / "competitors/algorithmicsuperintelligence_openevolve")]
from anyfamily import search_on
import search as S
import knapsack as K
from archive import sha
from compare3 import DGM, OpenEvolve, HGM, RRSI          # the identical competitor rules

K.install()
assert S.LEAF == K.LEAF, "mutation is still using another family's leaves"

E = lambda k, d: int(os.environ.get(k, d))   # other values are for trying the program out, never for the study
TASKS, WORKERS, BASE, BUDGET = E("TASKS", 20), E("WORKERS", 3), E("BASE", 170_000_000), E("BUDGET", 1000)
WORLDS = sorted(K.WORLDS)                    # all four: every one passed the room scan
TRAIN, HELD = 4, 20                          # instances per stream; held-out instances are fresh seeds

RULES = {"hgm": lambda s: HGM(s, 10), "hgm faithful": lambda s: HGM(s, 10000), "rrsi": RRSI,
         "dgm": lambda s: DGM(s, False), "dgm rescaled": lambda s: DGM(s, True),
         "openevolve": lambda s: OpenEvolve(s, False), "openevolve cells": lambda s: OpenEvolve(s, True)}
CAIN = {"cain archive": "archive", "greedy": "greedy", "random": "random"}
ARMS = (*CAIN, *RULES)

def start_for(world):
    L, U, _, _ = K.WORLDS[world]
    return K.zcl(L, U)

def outside(arm, world, seed):
    start = start_for(world)
    r, m, rule = random.Random(f"{seed}/{arm}"), K.Stream(world, seed, TRAIN), RULES[arm](seed)
    seen = {sha(start)}
    q, cell, _ = m(start); rule.add(start, q, cell, None); best = (q, 0, start)
    while m.calls < BUDGET:
        at, parent, mate = rule.pick(); p, _ = S.change(parent, r, S.IMPROVER, mate)
        if S.size(p) > 32 or sha(p) in seen: continue        # the same rule as in CAIN's search
        seen.add(sha(p)); q, cell, _ = m(p); rule.add(p, q, cell, at); best = min(best, (q, m.calls, p))
    return best[2], best[0], m.calls

def one(job):
    n, world, arm = job; seed = BASE + n; t = time.time()
    if arm in CAIN:
        a = search_on(CAIN[arm], K.Stream(world, seed, TRAIN), start_for(world), seed, BUDGET)
        p, q, calls = a.entries[a.best]["program"], a.entries[a.best]["train"], a.calls
    else:
        p, q, calls = outside(arm, world, seed)
    held = K.Stream(world, S.HOLD + seed, HELD)
    return {"task": n, "world": world, "arm": arm, "hidden": held(p)[0], "train": q,
            "measured": calls, "program": p, "seconds": round(time.time() - t, 2)}

if __name__ == "__main__":
    o = Path(sys.argv[1]); o.mkdir(parents=True, exist_ok=False); t = time.time()
    jobs = [(n, w, a) for n in range(TASKS) for w in WORLDS for a in ARMS]
    with ProcessPoolExecutor(WORKERS) as pool, open(o / "rows.jsonl", "w") as f:
        for k, x in enumerate(pool.map(one, jobs), 1): f.write(json.dumps(x) + "\n"); f.flush()
    print("rows", k, "seconds", round(time.time() - t), "complete")
