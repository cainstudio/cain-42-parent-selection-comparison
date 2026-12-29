"""python3 compare8.py OUT      Plan: PLAN8.md. Why does the archive help in packing and not elsewhere?

Two possible causes, each changed on purpose while everything else stays the same:
  axis   what the second coordinate of the archive's cells measures
  noise  how much training data a candidate's score rests on
The engines are byte-identical copies of those used in runs 4, 6 and 7. Nothing in them is edited: the
axis is changed by a wrapper around the measure, the noise by the size of the training set.
"""
import json, math, os, random, sys, time
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE / "engines")]
import search as S, schedule as J, knapsack as K
from scale import FOREIGN, Foreign
from anyfamily import search_on
from archive import sha
from rules3 import DGM, HGM, RRSI                       # the same classes as in runs 4, 6 and 7
E = lambda k, d: int(os.environ.get(k, d))              # other values are for trying the program out, never for the study
TASKS, WORKERS, BASE, BUDGET = E("TASKS", 40), E("WORKERS", 3), E("BASE", 330_000_000), E("BUDGET", 1000)
PACK_LEAF = ("item", "room", "left", "cap", "c")
RULES = {"dgm": lambda s: DGM(s, False), "hgm": lambda s: HGM(s, 10), "rrsi": RRSI}      # all deterministic

class JobsDeviation(J.Jobs):
    """Same score as Jobs. Second coordinate: share of decisions that differ from the textbook rule WSPT."""
    def __call__(self, prog):
        self.calls += 1
        p, d, w = self.p, self.d, self.w; rows = np.arange(self.count); wspt = w / p
        done = np.zeros(p.shape, bool); clock = np.zeros((self.count, 1)); twt = 0.0; differ = 0
        for _ in range(self.n):
            g = {"p": p, "d": d, "w": w, "t": np.broadcast_to(clock, p.shape), "item": p}
            with np.errstate(all="ignore"):
                v = np.nan_to_num(np.broadcast_to(S.value(prog, g), p.shape).astype(np.float64), nan=-1e300, posinf=1e300, neginf=-1e300)
            j = np.where(done, -np.inf, v).argmax(1)
            differ += int((wspt[rows, j] < np.where(done, -np.inf, wspt).max(1)).sum())
            clock = clock + p[rows, j][:, None]; twt += w[rows, j] * np.maximum(0.0, clock[:, 0] - d[rows, j]); done[rows, j] = True
        q = float(twt.sum()) / self.ref; a = differ / (self.n * self.count)
        return q, (min(7, int(S.size(prog) // 4)), min(9, int(a * 10))), [round(a, 9), S.size(prog) / 32]

class StreamHalf(K.Stream):
    """Same score as Stream. Second coordinate: share of the capacity used after half of the arrivals."""
    def _value(self, prog):
        used = np.zeros((self.count, 1)); got = np.zeros(self.count); self.half = 0.0
        for i in range(self.n):
            if i == self.n // 2: self.half = float(np.mean(used)) / K.CAP
            w = self.w[:, i:i + 1]; v = self.v[:, i:i + 1]
            g = {"value": v, "weight": w, "used": used / K.CAP, "time": np.full_like(w, i / self.n), "item": w}
            with np.errstate(all="ignore"):
                t = np.nan_to_num(np.broadcast_to(S.value(prog, g), w.shape).astype(np.float64), nan=1e300, posinf=1e300, neginf=-1e300)
            take = ((used + w) <= K.CAP) & (v / np.maximum(w, 1e-9) >= t)
            used = used + np.where(take, w, 0.0); got += np.where(take, v, 0.0)[:, 0]
        return got, used[:, 0] / K.CAP
    def __call__(self, prog):
        q, cell, _ = super().__call__(prog)
        return q, (cell[0], min(9, int(self.half * 10))), [round(self.half, 9), S.size(prog) / 32]

class Shuffled:
    """Same score. The second coordinate is that of a random earlier candidate of the same size class (or its own):
    the cells keep about the same occupancy, but no longer say anything about the candidate."""
    def __init__(self, measure, seed): self.m, self.r, self.seen = measure, random.Random(f"{seed}/shuffled axis"), {}
    calls = property(lambda self: self.m.calls)
    def __call__(self, prog):
        q, (a, b), h = self.m(prog); l = self.seen.setdefault(a, []); l.append(b)
        return q, (a, self.r.choice(l)), h

PACK, SCHED, KNAP = sorted(FOREIGN), ["medium", "tight"], sorted(K.WORLDS)      # the worlds of runs 6, 4 and 7
# condition: (worlds, arms, leaves, start, training measure, held-out measure)
def packing(count, n): return lambda w, s: Foreign(w, s, count, n)
C = {
 "packing":               (PACK, ("archive", *RULES), PACK_LEAF, lambda w: S.FIXED["best fit"], packing(4, 1000), packing(20, 2000)),
 "packing, axis shuffled": (PACK, ("archive",), PACK_LEAF, lambda w: S.FIXED["best fit"], lambda w, s: Shuffled(Foreign(w, s, 4, 1000), s), packing(20, 2000)),
 "packing, little data":  (PACK, ("archive", *RULES), PACK_LEAF, lambda w: S.FIXED["best fit"], packing(4, 60), packing(20, 2000)),
 "scheduling":            (SCHED, ("archive",), J.LEAF, lambda w: J.WSPT, lambda w, s: J.Jobs(w, s, 8, 20), lambda w, s: J.Jobs(w, s, 40, 20)),
 "scheduling, real axis": (SCHED, ("archive",), J.LEAF, lambda w: J.WSPT, lambda w, s: JobsDeviation(w, s, 8, 20), lambda w, s: J.Jobs(w, s, 40, 20)),
 "knapsack":              (KNAP, ("archive", *RULES), K.LEAF, lambda w: K.zcl(*K.WORLDS[w][:2]), lambda w, s: K.Stream(w, s, 4), lambda w, s: K.Stream(w, s, 20)),
 "knapsack, real axis":   (KNAP, ("archive",), K.LEAF, lambda w: K.zcl(*K.WORLDS[w][:2]), lambda w, s: StreamHalf(w, s, 4), lambda w, s: K.Stream(w, s, 20)),
 "knapsack, much data":   (KNAP, ("archive", *RULES), K.LEAF, lambda w: K.zcl(*K.WORLDS[w][:2]), lambda w, s: K.Stream(w, s, 32), lambda w, s: K.Stream(w, s, 20)),
}

def outside(arm, m, start, seed):
    r, rule = random.Random(f"{seed}/{arm}"), RULES[arm](seed); seen = {sha(start)}
    q, cell, _ = m(start); rule.add(start, q, cell, None); best = (q, 0, start)
    while m.calls < BUDGET:
        at, parent, mate = rule.pick(); p, _ = S.change(parent, r, S.IMPROVER, mate)
        if S.size(p) > 32 or sha(p) in seen: continue
        seen.add(sha(p)); q, cell, _ = m(p); rule.add(p, q, cell, at); best = min(best, (q, m.calls, p))
    return best[2], best[0], m.calls

def one(job):
    n, cond, world, arm = job; seed = BASE + n; t = time.process_time(); _, _, leaf, start, train, held = C[cond]
    S.LEAF = leaf; m = train(world, seed); cells = None
    if arm == "archive":
        a = search_on("archive", m, start(world), seed, BUDGET); p, q, calls, cells = a.entries[a.best]["program"], a.entries[a.best]["train"], a.calls, len(a.cells)
    else: p, q, calls = outside(arm, m, start(world), seed)
    return {"task": n, "condition": cond, "world": world, "arm": arm, "hidden": held(world, S.HOLD + seed)(p)[0], "train": q, "measured": calls, "cells": cells, "program": p, "cpu_seconds": round(time.process_time() - t, 2)}

def jobs(): return [(n, c, w, a) for n in range(TASKS) for c, (ws, arms, *_) in C.items() for w in ws for a in arms]
if __name__ == "__main__":
    o = Path(sys.argv[1]); o.mkdir(parents=True, exist_ok=False); t = time.time()
    with ProcessPoolExecutor(WORKERS, mp_context=get_context("fork")) as pool, open(o / "rows.jsonl", "w") as f:
        for k, x in enumerate(pool.map(one, jobs()), 1): f.write(json.dumps(x) + "\n"); f.flush()
    print("rows", k, "seconds", round(time.time() - t), "complete")
