"""python3 compare4.py OUT      Plan: PLAN4.md. The ten arms on the scheduling family.

The five competitor rules are IMPORTED from bench3/compare3.py, not retyped, so they are the
same code that ran on bin packing. CAIN's three arms use anyfamily.search_on, which is
search.py's own search() with the family's measure supplied and is checked to reproduce it
exactly on the home family.
"""
import json, os, random, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE / "engines"), str(HERE.parent / "bench3"),
                str(HERE.parent / "competitors/algorithmicsuperintelligence_openevolve")]
import search as S
import schedule
from anyfamily import search_on
from archive import sha
from compare3 import DGM, OpenEvolve, HGM, RRSI          # the identical competitor rules

schedule.install()
assert S.LEAF == schedule.LEAF, "mutation is still using the packing leaves"

E = lambda k, d: int(os.environ.get(k, d))
TASKS, WORKERS, BASE, BUDGET = E("TASKS", 20), E("WORKERS", 2), E("BASE", 160_000_000), E("BUDGET", 1000)
FAMILIES = ["medium", "tight"]            # chosen in FAMILY2.md before any arm was compared
TRAIN, HELD = (8, 20), (40, 20)           # instances, jobs
START = schedule.WSPT

RULES = {"hgm": lambda s: HGM(s, 10), "hgm faithful": lambda s: HGM(s, 10000), "rrsi": RRSI,
         "dgm": lambda s: DGM(s, False), "dgm rescaled": lambda s: DGM(s, True),
         "openevolve": lambda s: OpenEvolve(s, False), "openevolve cells": lambda s: OpenEvolve(s, True)}
CAIN = {"cain archive": "archive", "greedy": "greedy", "random": "random"}
ARMS = (*CAIN, *RULES)


def outside(arm, world, seed):
    """A competitor rule choosing parents. Mutation, size limit and budget are CAIN's own."""
    r, m, rule = random.Random(f"{seed}/{arm}"), schedule.Jobs(world, seed, *TRAIN), RULES[arm](seed)
    seen = {sha(START)}
    q, cell, _ = m(START); rule.add(START, q, cell, None); best = (q, START)
    while m.calls < BUDGET:
        node, parent, mate = rule.pick()
        p, _ = S.change(parent, r, S.IMPROVER, mate)
        if S.size(p) > 32 or sha(p) in seen: continue
        seen.add(sha(p)); q, cell, _ = m(p); rule.add(p, q, cell, node)
        best = min(best, (q, p), key=lambda x: x[0])
    return best[1], best[0], m.calls


def one(job):
    n, world, arm = job
    seed = BASE + n
    if arm in CAIN:
        a = search_on(CAIN[arm], schedule.Jobs(world, seed, *TRAIN), START, seed, BUDGET)
        p, q, calls = a.entries[a.best]["program"], a.entries[a.best]["train"], a.calls
    else:
        p, q, calls = outside(arm, world, seed)
    return {"task": n, "world": world, "arm": arm,
            "hidden": schedule.Jobs(world, S.HOLD + seed, *HELD)(p)[0],
            "train": q, "measured": calls, "program": p, "size": S.size(p)}


if __name__ == "__main__":
    o = Path(sys.argv[1]); o.mkdir(parents=True, exist_ok=False); t = time.time()
    with ProcessPoolExecutor(WORKERS) as pool, open(o / "rows.jsonl", "w") as f:
        for k, x in enumerate(pool.map(one, [(n, w, a) for n in range(TASKS) for w in FAMILIES for a in ARMS]), 1):
            f.write(json.dumps(x) + "\n"); f.flush()
    print("rows", k, "seconds", round(time.time() - t), "complete")
