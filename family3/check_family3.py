"""Correctness checks for family 3, before any arm comparison.

1. The fast lockstep policy simulator against a plain scalar one written independently.
2. ZCL scores exactly what the paper's own definition scores.
3. The score cannot go below zero (the LP bound really is an upper bound).
4. Mutation reaches all five leaves.
"""
import math, random, sys
sys.path[:0] = ["engines"]
import numpy as np
import search as S
import knapsack as K

K.install()
assert S.LEAF == K.LEAF


def scalar(stream, prog, i):
    """Independent, deliberately slow: one instance, plain Python, no broadcasting."""
    used = 0.0; got = 0.0; n = stream.n
    for j in range(n):
        w = float(stream.w[i, j]); v = float(stream.v[i, j])
        g = {"value": np.array([[v]]), "weight": np.array([[w]]), "used": np.array([[used / K.CAP]]),
             "time": np.array([[j / n]]), "item": np.array([[w]])}
        with np.errstate(all="ignore"):
            t = float(np.nan_to_num(np.broadcast_to(S.value(prog, g), (1, 1)).astype(np.float64),
                                    nan=1e300, posinf=1e300, neginf=-1e300)[0, 0])
        if used + w <= K.CAP and v / max(w, 1e-9) >= t:
            used += w; got += v
    return got, used / K.CAP


def main():
    r = random.Random(5)
    progs = [K.zcl(1.0, 10.0)] + [S.tree(r, 3) for _ in range(31)]
    pairs = bad = 0
    for world in K.WORLDS:
        for seed in (3, 4):
            st = K.Stream(world, seed, 3)
            for p in progs:
                fast, fill = st._value(p)
                for i in range(st.count):
                    g, f = scalar(st, p, i)
                    pairs += 1
                    if abs(g - fast[i]) > 1e-6 * max(1.0, abs(g)) or abs(f - fill[i]) > 1e-9:
                        bad += 1
                        if bad < 4: print(f"  MISMATCH {world}/{seed}/{i}: {g} vs {fast[i]}")
    print(f"fast simulator vs independent scalar one: {pairs} instance-formula pairs, mismatches: {bad}")

    print("\nZCL against the paper's own formula, and the score floor:")
    worst = 0.0
    for world, (L, U, n, frac) in K.WORLDS.items():
        st = K.Stream(world, 9, 8)
        prog = K.zcl(L, U)
        got, fill = st._value(prog)
        # the paper's psi, evaluated directly rather than through the formula tree
        used = np.zeros(st.count); direct = np.zeros(st.count)
        for j in range(st.n):
            w, v = st.w[:, j], st.v[:, j]
            psi = (U * math.e / L) ** (used / K.CAP) * L / math.e
            take = (used + w <= K.CAP) & (v / w >= psi)
            used = used + np.where(take, w, 0.0); direct += np.where(take, v, 0.0)
        agree = np.allclose(got, direct)
        score = st(prog)[0]
        worst = min(worst, score)
        print(f"  {world:9} ZCL score {score:+.4f}  utilisation {fill.mean():.3f}  "
              f"matches the paper's psi: {agree}")
        assert agree, "the formula-language ZCL is not the paper's rule"
        assert score >= -1e-12, "score below zero: the LP bound is not an upper bound"
    print(f"  lowest score seen: {worst:+.2e} (must be >= 0)")

    print("\nMutation reach:")
    seen = set(); p = K.zcl(1.0, 10.0)
    for _ in range(4000):
        p, _ = S.change(p, r, S.IMPROVER, K.zcl(1.0, 10.0))
        if S.size(p) > 32: p = K.zcl(1.0, 10.0)
        seen |= {q[0] for q in (S.get(p, a) for a in S.paths(p)) if q[0] in K.LEAF}
    print(f"  leaves reached: {sorted(seen)}")
    assert set(K.LEAF) <= seen | {"c"}, f"mutation never reaches {set(K.LEAF) - seen}"
    assert bad == 0
    print("\nALL CHECKS PASS")


main()
