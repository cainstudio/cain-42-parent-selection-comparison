"""python3 compare.py OUT      Plan: PLAN.md. Whose way of choosing parents finds better formulas, when everything else is the same?
Every arm: same task, same start, same way of changing a formula (CAIN's `change`, first improver), same number of measured candidates."""
import json, logging, math, os, random, sys, time, uuid
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE / "engines"), str(HERE.parent / "competitors/algorithmicsuperintelligence_openevolve")]
import search as S
from archive import sha
E = lambda k, d: int(os.environ.get(k, d))       # other values are for trying the program out, never for the study
TASKS, WORKERS, BASE, BUDGET = E("TASKS", 40), E("WORKERS", 2), E("BASE", 130_000_000), E("BUDGET", 1000)
START = S.FIXED["best fit"]

class DGM:
    """Parent rule of jennyzzt/dgm at a565fd2d, DGM_outer.py, its defaults: score_child_prop and keep_all. The original reads its scores
    from disk after agent runs; the formula is written again here. Its scores are shares of solved tasks, 0 to 1. `rescaled` spreads ours over 0 to 1."""
    def __init__(s, seed, rescaled): s.r, s.rescaled, s.items = random.Random(seed), rescaled, []
    def add(s, p, q, cell, parent):
        s.items.append([p, 1 / (1 + q), 0])
        if parent is not None: s.items[parent][2] += 1
    def pick(s):
        v = [x[1] for x in s.items]; lo, hi = min(v), max(v)
        if s.rescaled: v = [(x - lo) / (hi - lo) if hi > lo else .5 for x in v]
        w = [1 / (1 + math.exp(-10 * (x - .5))) / (1 + i[2]) for x, i in zip(v, s.items)]
        n = s.r.choices(range(len(w)), w)[0]; return n, s.items[n][0], s.r.choice(s.items)[0]

class OpenEvolve:
    """The real ProgramDatabase of openevolve at e01390d5. `default`: its own settings. `cells`: one island and the two features CAIN's archive uses."""
    def __init__(s, seed, cells):
        from openevolve.config import DatabaseConfig
        from openevolve.database import Program, ProgramDatabase
        logging.disable(logging.CRITICAL); random.seed(seed); s.P = Program; s.cells = cells; s.k = s.t = 0
        s.db = ProgramDatabase(DatabaseConfig(random_seed=seed, log_prompts=False, **(dict(num_islands=1, feature_dimensions=["length", "early"], feature_bins=10) if cells else {})))
    def add(s, p, q, cell, parent):
        m = {"combined_score": 1 / (1 + q)}
        if s.cells: m |= {"length": float(cell[0]), "early": float(cell[1])}
        s.t += 1; i = str(uuid.UUID(int=random.getrandbits(128)))
        s.db.add(s.P(id=i, code=json.dumps(p), parent_id=parent, metrics=m), iteration=s.t, target_island=s.k)
        if parent is not None:
            s.db.increment_island_generation(s.k)
            if s.db.should_migrate(): s.db.migrate_programs()
        s.k = (s.k + 1) % len(s.db.islands)
    def pick(s):
        a, more = s.db.sample_from_island(s.k, 5); return a.id, json.loads(a.code), json.loads(random.choice(more).code if more else a.code)

RULES = {"dgm": lambda s: DGM(s, False), "dgm rescaled": lambda s: DGM(s, True), "openevolve": lambda s: OpenEvolve(s, False), "openevolve cells": lambda s: OpenEvolve(s, True)}
CAIN = {"cain archive": "archive", "greedy": "greedy", "random": "random"}
ARMS = (*CAIN, *RULES)

def outside(arm, world, seed):
    r, m, rule = random.Random(f"{seed}/{arm}"), S.Measure(world, seed, 4, 1000), RULES[arm](seed); seen = {sha(START)}
    q, cell, _ = m(START); rule.add(START, q, cell, None); best = (q, 0, START)
    while m.calls < BUDGET:
        at, parent, mate = rule.pick(); p, _ = S.change(parent, r, S.IMPROVER, mate)
        if S.size(p) > 32 or sha(p) in seen: continue          # the same rule as in CAIN's search
        seen.add(sha(p)); q, cell, _ = m(p); rule.add(p, q, cell, at); best = min(best, (q, m.calls, p))
    return best[2], best[0], m.calls

def one(job):
    n, world, arm = job; seed = BASE + n; t = time.time()
    if arm in CAIN: a = S.search(CAIN[arm], world, seed, BUDGET); p, q, calls = a.entries[a.best]["program"], a.entries[a.best]["train"], a.calls
    else: p, q, calls = outside(arm, world, seed)
    return {"task": n, "world": world, "arm": arm, "hidden": S.hidden(world, seed)(p)[0], "train": q, "measured": calls, "program": p, "seconds": round(time.time() - t, 2)}

if __name__ == "__main__":
    o = Path(sys.argv[1]); o.mkdir(parents=True, exist_ok=False); t = time.time()
    with ProcessPoolExecutor(WORKERS) as pool, open(o / "rows.jsonl", "w") as f:
        for k, x in enumerate(pool.map(one, [(n, w, a) for n in range(TASKS) for w in S.WORLDS for a in ARMS]), 1): f.write(json.dumps(x) + "\n"); f.flush()
    print("rows", k, "seconds", round(time.time() - t), "complete")
