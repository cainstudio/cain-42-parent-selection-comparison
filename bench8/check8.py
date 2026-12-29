"""python3 check8.py    Checks that must pass before the plan is frozen. Uses seeds 900,001 and 900,002, never the study's."""
import json, random, sys, hashlib
from pathlib import Path
import numpy as np
import compare8 as M
S, J, K = M.S, M.J, M.K; R = random.Random(8); bad = 0; H = Path(__file__).resolve().parent
def ok(name, good, note=""):
    global bad; bad += not good; print("PASS" if good else "FAIL", name, note)
# 1. the new axes leave the score alone
for name, new, old, worlds, leaf, args in (("scheduling", M.JobsDeviation, J.Jobs, M.SCHED, J.LEAF, (8, 20)), ("knapsack", M.StreamHalf, K.Stream, M.KNAP, K.LEAF, (4,))):
    S.LEAF = leaf; n = same = 0; axis = []; oldaxis = []
    for w in worlds:
        a, b = new(w, 900001, *args), old(w, 900001, *args)
        for _ in range(60):
            p = S.tree(R, 4); x, y = a(p), b(p); n += 1; same += x[0] == y[0] and x[1][0] == y[1][0]; axis.append(x[1][1]); oldaxis.append(y[1][1])
    ok(f"{name}: same score with the new axis", same == n, f"{same}/{n}; classes used, new {len(set(axis))}, old {len(set(oldaxis))}")
S.LEAF = J.LEAF; m = M.JobsDeviation("medium", 900001, 8, 20); ok("WSPT deviates from WSPT in no decision", m(J.WSPT)[2][0] == 0.0)
# 2. unchanged conditions reproduce published rows of runs 6, 7 and 4
pub = H.parent / "pub"
for run, cond, base, arms, name in (("run6", "packing", 150_000_000, ("archive", "rrsi"), "cain archive"), ("run7", "knapsack", 170_000_000, ("archive", "hgm"), "cain archive"), ("run4", "scheduling", 160_000_000, ("archive",), "cain archive")):
    rows = {(r["task"], r["world"], r["arm"]): r for r in map(json.loads, open(pub / run / "rows.jsonl"))}; keep = M.BASE; M.BASE = base
    for arm in arms:
        w = M.C[cond][0][0]; x = json.loads(json.dumps(M.one((3, cond, w, arm)))); y = rows[3, w, name if arm == "archive" else arm]
        ok(f"{cond}, {arm}: same row as published {run}", all(x[k] == y[k] for k in ("hidden", "train", "program")))
    M.BASE = keep
# 3. shuffling keeps the score, keeps occupancy similar, breaks the link to the candidate
S.LEAF = M.PACK_LEAF; f = M.Foreign("many small", 900002, 4, 1000); g = M.Shuffled(M.Foreign("many small", 900002, 4, 1000), 900002); P = [S.tree(R, 4) for _ in range(300)]
x, y = [f(p) for p in P], [g(p) for p in P]
ok("shuffled: same score and size class", all(a[0] == b[0] and a[1][0] == b[1][0] for a, b in zip(x, y)))
same = sum(a[1] == b[1] for a, b in zip(x, y)); ok("shuffled: axis changed for many candidates", same < 0.8 * len(P), f"unchanged {same}/{len(P)}; cells {len({a[1] for a in x})} real, {len({b[1] for b in y})} shuffled")
# 4. engines are the published ones
h = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
for a, b in (("anyfamily.py", "bench7/engines"), ("archive.py", "bench7/engines"), ("knapsack.py", "bench7/engines"), ("search.py", "bench7/engines"), ("pack.c", "bench7/engines"), ("scale.py", "bench6/engines"), ("schedule.py", "bench6/engines"), ("schedule.py", "family2/engines")):
    ok(f"{a} identical to {b}", h(H / "engines" / a) == h(pub / b / a))
ok("rules3.py identical to bench3/compare3.py", h(H / "engines/rules3.py") == h(pub / "bench3/compare3.py"))
print("ALL CHECKS PASS" if not bad else f"{bad} CHECKS FAILED"); sys.exit(bool(bad))
