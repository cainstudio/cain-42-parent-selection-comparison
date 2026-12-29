"""Usage: tar xzf result/rows.tgz; python3 after.py   (numpy, scipy)
After the frozen analysis (not planned): second count of the tests with scipy, effect of the mate rule, families one by one."""
import glob, json, sys, numpy as np
from scipy.stats import wilcoxon
R = [json.load(open(f)) for f in glob.glob("rows/*.json")]; W = sorted({r["world"] for r in R}); A = sorted({r["arm"] for r in R}); T = max(r["task"] for r in R) + 1
X = np.full((len(A), len(W), T), np.nan)
for r in R: X[A.index(r["arm"]), W.index(r["world"]), r["task"]] = 100 * r["hidden"]
assert not np.isnan(X).any(); g = np.random.default_rng(1); at = lambda a: X[A.index(a)]
def say(name, d): b = g.choice(d, (10000, len(d))).mean(1); print(f"  {name:52s} {d.mean():+.3f} [{np.quantile(b, .025):+.3f}, {np.quantile(b, .975):+.3f}]  better:worse {np.sum(d < 0)}:{np.sum(d > 0)}  p {wilcoxon(d).pvalue:.5f}")
C = "cain archive"; M = ["openevolve", "openevolve cells", "dgm", "dgm rescaled", "hgm", "hgm faithful", "rrsi", "greedy", "random"]
print("CAIN minus other, mean of four families, p not corrected:"); [say(o, (at(C) - at(o)).mean(0)) for o in M]
print("Same rule with CAIN's mate rule minus without:"); [say(o, (at(o + ", cell mate") - at(o)).mean(0)) for o in M[2:7]]; say("cain rule, cell mate - any mate", (at("cain rule, cell mate") - at("cain rule, any mate")).mean(0))
print("Greedy and random minus the other systems' rules:"); [say(f"{s} - {o}", (at(s) - at(o)).mean(0)) for s in ("greedy", "random") for o in M[:7]]
print("Family by family, mean waste in percent, best first:")
for i, w in enumerate(W): o = np.argsort(X[:, i].mean(1)); print(f"  {w}: " + ", ".join(f"{A[k]} {X[k, i].mean():.3f}" for k in o[:4]) + f" | CAIN place {list(o).index(A.index(C)) + 1} of {len(A)}")
print("CAIN minus greedy and random, family by family:"); [say(f"{w}: {o}", at(C)[i] - at(o)[i]) for i, w in enumerate(W) for o in ("greedy", "random")]
