"""The third task family: online knapsack with irrevocable accept/reject decisions.

STRUCTURALLY different from the first two families, which is the whole point of building it.
Packing and scheduling both score every available candidate and take the argmax, so a formula
and any increasing transform of it (f, 2f, f+1, exp(f)) make exactly the same decisions there:
only the ranking matters. Here the formula produces a THRESHOLD that is compared against an
arriving item's value density, so its absolute magnitude decides and monotone transforms
change the answer. A rule that is good at ranking says nothing about where to put a threshold.

Each item arrives once, in order. Accept it (if it fits) or lose it forever. Maximise value.

Reference rule: the ZCL threshold policy (Zhou, Chakrabarty & Lukose, "Budget Constrained
Bidding in Keyword Auctions and Online Knapsack Problems", WINE 2008), psi(z) = (U e / L)^z
* L / e with z the fraction of capacity used. Reimplemented here from the paper's definition.
It is expressible in this family's formula language, exactly as best fit and WSPT were in
theirs, so every arm can start from it and the search begins at a real published algorithm.

Score is 1 - value / fractional-LP-bound: lower is better, as in the other two families.
"""
import math
import numpy as np
import search as S

LEAF = ("value", "weight", "used", "time", "c")
# used: fraction of capacity consumed. time: fraction of the arrival sequence elapsed.
# value and weight: the item being decided. "density" is deliberately NOT a leaf -- a formula
# that wants value/weight has to build it, so the family does not hand over the answer.

WORLDS = {
    #            L     U    n   items are up to this share of capacity
    "narrow":  (1.0,  4.0, 60, 0.10),
    "wide":    (1.0, 20.0, 60, 0.10),
    "lumpy":   (1.0, 10.0, 40, 0.30),
    "crowded": (1.0, 10.0, 200, 0.05),
}
CAP = 1000.0


def zcl(L, U):
    """psi(z) = (U e / L)^z * L / e, written in the formula language."""
    return ["*", ["exp", ["*", ["used"], ["c", round(math.log(U * math.e / L), 6)]]],
            ["c", round(L / math.e, 6)]]


def install():
    """Point search.py's mutation at this family's leaves. The runner asserts this took effect."""
    S.LEAF = LEAF


class Stream:
    def __init__(self, world, seed, count):
        L, U, n, frac = WORLDS[world]
        rng = np.random.default_rng([seed, 41])
        self.w = np.ceil(rng.uniform(0.02, frac, (count, n)) * CAP)
        # densities log-uniform on [L, U]: the range ZCL's competitive ratio is stated over
        self.dens = np.exp(rng.uniform(math.log(L), math.log(U), (count, n)))
        self.v = self.w * self.dens
        self.n, self.count, self.calls = n, count, 0
        self.L, self.U = L, U
        self.bound = self._lp_bound()
        assert (self.bound > 0).all()
        # Totals, not per-instance ratios, for the same reason as the scheduling family: one
        # instance where the reference does unusually well must not swamp the mean.
        self.ref = float(self.bound.sum())

    def _lp_bound(self):
        """Fractional optimum: take items by density until the capacity runs out, last one
        split. An upper bound on the offline integral optimum, so the score cannot go below 0."""
        out = np.zeros(self.count)
        for i in range(self.count):
            order = np.argsort(-self.dens[i])
            w, v = self.w[i][order], self.v[i][order]
            cw = np.cumsum(w)
            k = int(np.searchsorted(cw, CAP))
            out[i] = v[:k].sum() + (self.dens[i][order][k] * (CAP - (cw[k - 1] if k else 0.0)) if k < self.n else 0.0)
        return out

    def _value(self, prog):
        """All instances in lockstep: n steps total, not n * count.
        Returns (value taken per instance, fraction of capacity used per instance)."""
        used = np.zeros((self.count, 1))
        got = np.zeros(self.count)
        for i in range(self.n):
            w = self.w[:, i:i + 1]
            v = self.v[:, i:i + 1]
            g = {"value": v, "weight": w, "used": used / CAP,
                 "time": np.full_like(w, i / self.n), "item": w}
            with np.errstate(all="ignore"):
                t = np.nan_to_num(np.broadcast_to(S.value(prog, g), w.shape).astype(np.float64),
                                  nan=1e300, posinf=1e300, neginf=-1e300)
            fits = (used + w) <= CAP
            take = fits & (v / np.maximum(w, 1e-9) >= t)
            used = used + np.where(take, w, 0.0)
            got += np.where(take, v, 0.0)[:, 0]
        return got, used[:, 0] / CAP

    def __call__(self, prog):
        """(value missed as a share of the fractional bound, cell, behaviour). Lower is better."""
        self.calls += 1
        got, fill = self._value(prog)
        short = 1.0 - float(got.sum()) / self.ref
        # Behaviour: formula size, and how much of the capacity the policy actually consumes.
        # Utilisation is a genuine descriptor here -- a timid threshold leaves the knapsack
        # half empty, a reckless one fills it with cheap items -- and both score badly.
        f = float(np.mean(fill))
        cell = (min(7, int(S.size(prog) // 4)), min(9, int(min(1.0, max(0.0, f)) * 9)))
        return short, cell, [round(short, 9), round(f, 9), S.size(prog) / 32]
