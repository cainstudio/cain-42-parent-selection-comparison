"""python3 compare3.py OUT      Plan: PLAN3.md. Do the seven wins survive on four task families that no arm was ever tuned on?
Every arm: same task, same start, same mutation (CAIN's `change`, first improver), same budget of measured candidates. Only the parent choice differs."""
import json, math, os, random, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE / "engines"), str(HERE.parent / "competitors/algorithmicsuperintelligence_openevolve")]
import logging, uuid
import numpy as np
import search as S
from scale import FOREIGN, Foreign
from archive import Archive, sha
E = lambda k, d: int(os.environ.get(k, d))       # other values are for trying the program out, never for the study
TASKS, WORKERS, BASE, BUDGET = E("TASKS", 20), E("WORKERS", 2), E("BASE", 150_000_000), E("BUDGET", 1000)
FAMILIES = sorted(FOREIGN)                               # the four families no arm was ever tuned on
START = S.FIXED["best fit"]

def ops(p):
    """Every operator name in a formula, the 'components' RRSI counts for novelty."""
    out = [p[0]]
    for a in p[1:]:
        if isinstance(a, list): out += ops(a)
    return out

class HGM:
    """Huxley-Godel Machine, metauto-ai/HGM at 013872d. A parent is scored by its whole subtree, not by itself:
    tree.py:45 get_pseudo_decendant_evals, :49 get_decendant_evals, :61 mean_utility, hgm.py:360 TS_sample, :377 argmax.
    Utility here is the score 1/(1+q), in (0,1]. n_pseudo is their config default 10000 unless set lower; see PLAN2.md.
    Only the sum and the count of a node's pooled evaluations reach the Beta posterior, so neither the pseudo-count
    nor the subtree is ever built as a list: the pseudo part contributes u * n_pseudo to the sum and n_pseudo to the
    count, and each node carries a running sum and count over its strict descendants, updated along the parent chain
    as children arrive. This is arithmetically the same as pooling the lists and is checked against that version."""
    def __init__(s, seed, n_pseudo):
        s.rng = np.random.default_rng(seed); s.r = random.Random(seed); s.n_pseudo = n_pseudo
        s.u, s.up = [], []                                    # utility per node, parent per node
        s.ds, s.dc, s.progs = [], [], []                      # strict-descendant sum and count per node
    def add(s, p, q, cell, parent):
        s.u.append(1 / (1 + q)); s.up.append(parent); s.ds.append(0.0); s.dc.append(0); s.progs.append(p)
        u, a = s.u[-1], parent
        while a is not None: s.ds[a] += u; s.dc[a] += 1; a = s.up[a]       # the new node joins every ancestor's subtree
    def _pooled(s, n):
        k = s.n_pseudo if s.n_pseudo > 1 else 1                            # tree.py:45: one eval here, so the mean is u
        return s.u[n] * k + s.ds[n], k + s.dc[n]
    def pick(s):
        nodes = [i for i in range(len(s.u)) if s.u[i] > 0]                 # finite and positive, hgm.py:388
        tot = [s._pooled(i) for i in nodes]
        a = np.array([1 + x for x, _ in tot]); b = np.array([1 + c - x for x, c in tot])
        n = nodes[int(np.argmax(s.rng.beta(a, b)))]                        # Thompson sample, then argmax
        return n, s.progs[n], s.r.choice(s.progs)

class RRSI:
    """Regularized RSI, google-research/rrsi at 59cfe48, rrsi/selection.py:81 cost_rule and :97 judge, at its config defaults.
    An incumbent is replaced only when the candidate clears a noise floor and a cost budget, or wins on a shaped score with a novelty term."""
    B0, B1, WS, WC, WN, DELTA = 0.10, 40.0, 100.0, 15.0, 0.5, 0.0          # config.py:70-74; delta 0: our scoring is deterministic
    def __init__(s, seed, _=None):
        s.r = random.Random(seed); s.inc = None; s.seen = {}; s.progs = []; s.at = 0
    def add(s, p, q, cell, parent):
        s.progs.append(p); i = len(s.progs) - 1
        Sc, C = 1 / (1 + q), S.size(p)
        if s.inc is None:
            s.inc, s.at = (Sc, C), i
            for o in ops(p): s.seen[o] = s.seen.get(o, 0) + 1
            return
        dS = Sc - s.inc[0]; dC = (C - s.inc[1]) / s.inc[1] if s.inc[1] else 0.0
        nov = sum(1 for o in set(ops(p)) if o not in s.seen)
        if Sc < s.inc[0] - s.DELTA: ok = False                             # below the noise-adjusted floor
        elif dS > s.DELTA: ok = dC <= s.B0 + s.B1 * dS                      # cost budget grows with the gain
        else: ok = s.WS * dS - s.WC * dC + s.WN * nov > 0                   # shaped score
        if ok:
            s.inc, s.at = (Sc, C), i
            for o in ops(p): s.seen[o] = s.seen.get(o, 0) + 1
    def pick(s): return s.at, s.progs[s.at], s.r.choice(s.progs)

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

RULES = {"hgm": lambda s: HGM(s, 10), "hgm faithful": lambda s: HGM(s, 10000), "rrsi": RRSI,
         "dgm": lambda s: DGM(s, False), "dgm rescaled": lambda s: DGM(s, True), "openevolve": lambda s: OpenEvolve(s, False), "openevolve cells": lambda s: OpenEvolve(s, True)}
CAIN = {"cain archive": "archive", "greedy": "greedy", "random": "random"}
ARMS = (*CAIN, *RULES)

def outside(arm, world, seed):
    r, m, rule = random.Random(f"{seed}/{arm}"), Foreign(world, seed, 4, 1000), RULES[arm](seed); seen = {sha(START)}
    q, cell, _ = m(START); rule.add(START, q, cell, None); best = (q, 0, START)
    while m.calls < BUDGET:
        at, parent, mate = rule.pick(); p, _ = S.change(parent, r, S.IMPROVER, mate)
        if S.size(p) > 32 or sha(p) in seen: continue          # the same rule as in CAIN's search
        seen.add(sha(p)); q, cell, _ = m(p); rule.add(p, q, cell, at); best = min(best, (q, m.calls, p))
    return best[2], best[0], m.calls

def cain_on_foreign(kind, world, seed, imp=S.IMPROVER):
    """CAIN's own three strategies, with the foreign family in place of the home measure: the body of S.search."""
    r, m, a, name = random.Random(f"{seed}/{kind}/{sha(imp)}"), Foreign(world, seed, 4, 1000), Archive(f"{kind}/{seed}"), sha(imp)
    a.add(START, None, ["start"], *m(START), name); best = 0
    while len(a.entries) < BUDGET:
        parent = None
        if kind == "random": p, how = S.tree(r, round(S.IMPROVER["depth"]) + 1), ["fresh"]
        else:
            if kind == "greedy": parent = best
            else: parent = best if r.random() < imp["elite"] else r.choice(list(a.cells.values()))
            mate = best if kind == "greedy" else r.randrange(len(a.entries))
            p, how = S.change(a.entries[parent]["program"], r, imp, a.entries[mate]["program"])
        if S.size(p) > 32 or sha(p) in a.seen: continue
        n = a.add(p, parent, how, *m(p), name)
        if a.entries[n]["train"] < a.entries[best]["train"] or (kind == "greedy" and a.entries[n]["train"] == a.entries[best]["train"]): best = n
    b = min(range(len(a.entries)), key=lambda i: (a.entries[i]["train"], i))
    return a.entries[b]["program"], a.entries[b]["train"], m.calls

def one(job):
    n, world, arm = job; seed = BASE + n; t = time.time()
    if arm in CAIN: p, q, calls = cain_on_foreign(CAIN[arm], world, seed)
    else: p, q, calls = outside(arm, world, seed)
    return {"task": n, "world": world, "arm": arm, "hidden": Foreign(world, S.HOLD + seed, 20, 2000)(p)[0], "train": q, "measured": calls, "program": p, "seconds": round(time.time() - t, 2)}

if __name__ == "__main__":
    o = Path(sys.argv[1]); o.mkdir(parents=True, exist_ok=False); t = time.time()
    with ProcessPoolExecutor(WORKERS) as pool, open(o / "rows.jsonl", "w") as f:
        for k, x in enumerate(pool.map(one, [(n, w, a) for n in range(TASKS) for w in FAMILIES for a in ARMS]), 1): f.write(json.dumps(x) + "\n"); f.flush()
    print("rows", k, "seconds", round(time.time() - t), "complete")
