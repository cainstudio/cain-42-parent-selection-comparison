"""python3 scale.py OUT      Plan: PLAN.md. search.py, archive.py and pack.c are unchanged from the twelve-line study."""
import json, os, random, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
import search as S
from archive import Archive, sha
E = lambda k, d: int(os.environ.get(k, d))      # other values are for trying the program out, never for the study
TASKS, WORKERS, BASE, UNIT = E("TASKS", 60), E("WORKERS", 5), E("BASE", 40_000_000), E("UNIT", 1000)
LEVELS = [UNIT // 4, UNIT // 2, UNIT, 2 * UNIT, 4 * UNIT, 8 * UNIT, 16 * UNIT]
HERE = Path(__file__).resolve().parent

def draw(kind, rng, n):
    if kind == "weibull": return np.clip(rng.weibull(3, n) * 45, 1, 100)
    if kind == "uniform": return rng.integers(20, 101, n)
    if kind == "two sizes": return np.where(rng.random(n) < .5, rng.normal(30, 5, n), rng.normal(70, 8, n)).clip(5, 110)
    return (rng.lognormal(3.2, .6, n)).clip(3, 120)
# name: (sizes, bin). None of these four is ever used in a search.
FOREIGN = {"weibull, larger bins": ("weibull", 150), "uniform, smaller bins": ("uniform", 120), "two sizes": ("two sizes", 120), "many small": ("many small", 180)}
class Foreign(S.Measure):
    def __init__(self, name, seed, count=20, n=2000):
        kind, self.cap = FOREIGN[name]; rng = np.random.default_rng([seed, 11, sorted(FOREIGN).index(name)])
        self.inst = [np.ascontiguousarray(draw(kind, rng, n).astype(np.int32)) for _ in range(count)]
        self.low = sum(-(-int(i.sum()) // self.cap) for i in self.inst); self.n = n * count; self.calls = 0

# (the rest of this file, an older study's runner, is not used here and is left out)
