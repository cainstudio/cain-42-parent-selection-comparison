"""Does this family have room? Run BEFORE any arm comparison, and recorded whatever it says.

A family is only usable if a search can beat the reference rule by a worthwhile margin but
cannot trivially drive the score to zero. Measured by drawing candidates at random and taking
the best, which is the weakest possible search: whatever it reaches, a real search reaches too.
"""
import random, sys
sys.path[:0] = ["engines"]
import search as S
import knapsack as K

K.install()
N = 400
print(f"{'world':10}{'ZCL':>9}{'best of ' + str(N):>14}{'gain':>9}   verdict")
for world, (L, U, n, frac) in K.WORLDS.items():
    gains = []
    for seed in (101, 102, 103):
        st = K.Stream(world, seed, 4)
        zcl = st(K.zcl(L, U))[0]
        r = random.Random(seed)
        best = min(st(S.tree(r, 3))[0] for _ in range(N))
        best = min(best, zcl)
        gains.append((zcl, best))
    z = sum(g[0] for g in gains) / 3; b = sum(g[1] for g in gains) / 3
    floor_ok = b > 0.02
    room_ok = z - b > 0.02
    verdict = "usable" if (floor_ok and room_ok) else ("excluded: no room above the reference" if not room_ok
              else "excluded: reachable floor is ~0, the task is too easy")
    print(f"{world:10}{z:9.4f}{b:14.4f}{z - b:9.4f}   {verdict}")
