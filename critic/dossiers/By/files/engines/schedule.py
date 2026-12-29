"""A second task family: single-machine scheduling to minimise total weighted tardiness.

Deliberately NOT bin packing. Different decision (which job to run next, not which bin to use),
different variables (processing time, due date, weight, clock), different objective (lateness
weighted by importance, not wasted space), different evaluator. What is shared on purpose is the
search machinery: search.py's formula representation, mutation operators and size limit are used
unchanged, so a comparison between arms measures the parent rule and not the domain.

Instances follow Potts and Van Wassenhove's standard generator: p ~ U[1,100], w ~ U[1,10],
due dates spread by a tardiness factor TF and a range RDD. The four worlds are four (TF, RDD)
settings, from loose deadlines to tight ones.

Score: total weighted tardiness summed over the instances, as a fraction of what WSPT (weight over processing time, the
textbook rule) achieves on the same instances. 1.0 means no better than WSPT. Lower is better.
"""
import numpy as np
import search as S

LEAF = ("p", "d", "w", "t", "c")            # processing time, due date, weight, clock, constant
WORLDS = {"loose": (0.2, 0.6), "medium": (0.4, 0.6), "tight": (0.6, 0.4), "very tight": (0.8, 0.4)}
WSPT = ["/", ["w"], ["p"]]                   # the reference rule, and every arm's starting formula

def install():
    """Point search.py's mutation at this family's leaves. The runner asserts this took effect."""
    S.LEAF = LEAF

class Jobs:
    """Scores a formula on `count` instances of `n` jobs at once, one scheduling step at a time."""
    def __init__(self, world, seed, count, n):
        tf, rdd = WORLDS[world]
        rng = np.random.default_rng([seed, 23])
        self.p = rng.integers(1, 101, (count, n)).astype(np.float64)
        self.w = rng.integers(1, 11, (count, n)).astype(np.float64)
        total = self.p.sum(1, keepdims=True)
        self.d = np.maximum(1.0, np.floor(total * (1 - tf - rdd / 2) + total * rdd * rng.random((count, n))))
        self.n, self.count, self.calls = n, count, 0
        # Totals, not per-instance ratios: an instance on which WSPT already reaches zero
        # tardiness would otherwise divide by nothing and swamp the mean.
        self.ref = float(self._tardiness(WSPT).sum())
        assert self.ref > 0, "this world leaves WSPT nothing to improve; it cannot score anything"

    def _tardiness(self, prog):
        p, d, w = self.p, self.d, self.w
        rows = np.arange(self.count)
        done = np.zeros(p.shape, bool); clock = np.zeros((self.count, 1)); twt = np.zeros(self.count); wspt = w / p; self.differ = 0
        for _ in range(self.n):
            # "item" is not a leaf of this family: it is only the shape template search.py's
            # value() uses when a formula contains a constant. No formula can refer to it.
            g = {"p": p, "d": d, "w": w, "t": np.broadcast_to(clock, p.shape), "item": p}
            with np.errstate(all="ignore"):
                v = np.nan_to_num(np.broadcast_to(S.value(prog, g), p.shape).astype(np.float64),
                                  nan=-1e300, posinf=1e300, neginf=-1e300)
            j = np.where(done, -np.inf, v).argmax(1)
            self.differ += int((wspt[rows, j] < np.where(done, -np.inf, wspt).max(1)).sum())
            clock = clock + p[rows, j][:, None]
            twt += w[rows, j] * np.maximum(0.0, clock[:, 0] - d[rows, j])
            done[rows, j] = True
        return twt

    def __call__(self, prog):
        """(score, cell, behaviour) -- the same three values search.py's archive expects."""
        self.calls += 1
        ratio = float(self._tardiness(prog).sum()) / self.ref
        a = self.differ / (self.n * self.count)          # share of decisions that differ from WSPT
        cell = (min(7, int(S.size(prog) // 4)), min(9, int(a * 10)))
        return ratio, cell, [round(a, 9), S.size(prog) / 32]
