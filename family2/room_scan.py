"""Is there room to beat WSPT here? A short search per world. Exploratory, not a result."""
import sys, random, json
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parent / "engines")]
import numpy as np, schedule, search as S
from archive import sha
schedule.install(); assert S.LEAF == schedule.LEAF

def search(world, seed, budget, n, count):
    r = random.Random(f"{seed}/{world}"); m = schedule.Jobs(world, seed, count, n)
    pool = [schedule.WSPT]; seen = {sha(schedule.WSPT)}
    best = (m(schedule.WSPT)[0], schedule.WSPT)
    while m.calls < budget:
        p, _ = S.change(r.choice(pool), r, S.IMPROVER, r.choice(pool))
        if S.size(p) > 32 or sha(p) in seen: continue
        seen.add(sha(p)); q = m(p)[0]; pool.append(p)
        if q < best[0]: best = (q, p)
    return best

print(f"{'world':12s} {'seed':>5} {'best/WSPT':>10}  formula")
rows = []
for world in schedule.WORLDS:
    for seed in (1, 2, 3):
        q, p = search(world, 900_000 + seed, 400, 20, 8)
        rows.append({"world": world, "seed": seed, "ratio": q})
        print(f"{world:12s} {seed:>5} {q:>10.4f}  {json.dumps(p) if q < 0.995 else ''}"[:150])
best = {w: min(x["ratio"] for x in rows if x["world"] == w) for w in schedule.WORLDS}
print()
for w, v in best.items():
    print(f"  {w:12s} best {v:.4f}  -> {'ROOM' if v < 0.97 else 'little room' if v < 0.995 else 'NO ROOM'}")
