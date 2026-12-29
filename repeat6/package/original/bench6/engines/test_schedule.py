"""Checks the fast lockstep scheduler against a plain scalar one written separately."""
import sys, random
sys.path[:0] = ["engines"] if "engines" not in sys.path[0] else []
import numpy as np, schedule, search as S
schedule.install()

def naive(jobs, prog, i):
    """One instance, one job at a time, no vectorising. Independent of Jobs._tardiness."""
    p, d, w = jobs.p[i].tolist(), jobs.d[i].tolist(), jobs.w[i].tolist()
    left = set(range(len(p))); clock = 0.0; twt = 0.0
    while left:
        best, bv = None, None
        for j in sorted(left):
            g = {"p": np.array([p[j]]), "d": np.array([d[j]]), "w": np.array([w[j]]),
                 "t": np.array([clock]), "item": np.array([p[j]])}
            with np.errstate(all="ignore"):
                v = float(np.nan_to_num(np.broadcast_to(S.value(prog, g), (1,)).astype(float),
                                        nan=-1e300, posinf=1e300, neginf=-1e300)[0])
            if bv is None or v > bv: best, bv = j, v      # ties -> lowest index, as argmax does
        clock += p[best]; twt += w[best] * max(0.0, clock - d[best]); left.discard(best)
    return twt

r = random.Random(7); bad = 0; checked = 0
progs = [schedule.WSPT, ["-", ["c", 0.0], ["d"]], ["-", ["c", 0.0], ["p"]], ["w"], ["c", 1.0],
         ["-", ["d"], ["t"]], ["/", ["w"], ["max", ["-", ["d"], ["t"]], ["c", 1.0]]]]
for _ in range(25):
    progs.append(S.change(r.choice(progs), r, S.IMPROVER, r.choice(progs))[0])
for world in schedule.WORLDS:
    for seed in (1, 2):
        j = schedule.Jobs(world, seed, 3, 9)
        fast = {k: j._tardiness(p) for k, p in enumerate(progs)}
        for k, p in enumerate(progs):
            for i in range(3):
                checked += 1
                a, b = float(fast[k][i]), naive(j, p, i)
                if abs(a - b) > 1e-6: bad += 1; print(f"  MISMATCH {world} seed{seed} prog{k} inst{i}: fast={a} naive={b}")
print(f"compared {checked} instance-formula pairs, mismatches: {bad}")
assert bad == 0
print("leaves reachable by mutation:", sorted({x for p in progs for x in str(p).split(chr(39)) if x in schedule.LEAF}))
