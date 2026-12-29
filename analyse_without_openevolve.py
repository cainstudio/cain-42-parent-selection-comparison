"""python3 analyse_without_openevolve.py OUT    The five tests that survive without openevolve.

NOT the preregistered analysis. The frozen plans specify seven tests with Holm over seven.
Dropping the two openevolve arms leaves five, and Holm over five is less conservative, so these
corrected p-values are NOT comparable with the published ones. Treated as exploratory.
"""
import json, sys
import numpy as np
from scipy.stats import wilcoxon

R = [json.loads(l) for l in open(sys.argv[1] + "/rows.jsonl")]
tasks = sorted({x["task"] for x in R}); worlds = sorted({x["world"] for x in R})
arms = sorted({x["arm"] for x in R})
assert not any("openevolve" in a for a in arms), "openevolve rows present: use the frozen analyser"
v = {(x["arm"], x["world"], x["task"]): 100 * x["hidden"] for x in R}
col = lambda a: np.array([np.mean([v[a, w, t] for w in worlds]) for t in tasks])
T = {"T3": "dgm", "T4": "dgm rescaled", "T5": "hgm", "T6": "hgm faithful", "T7": "rrsi"}
d = {k: col("cain archive") - col(a) for k, a in T.items()}
if len(tasks) < 6:
    raise SystemExit(f"Only {len(tasks)} task(s) in this output. A signed-rank test needs more; the "
                     f"frozen plans use 20. If you reduced TASKS for a smoke test, that worked -- the "
                     f"rows are there -- but there is nothing to test yet. Re-run without TASKS set.")
p = {k: float(wilcoxon(x).pvalue) for k, x in d.items()}
holm = {}; top = 0.0
for i, k in enumerate(sorted(p, key=p.get)): top = max(top, min(1, (5 - i) * p[k])); holm[k] = top
def ci(x):
    r = np.random.default_rng(1); m = x[r.integers(0, len(x), (10000, len(x)))].mean(1)
    return [round(float(q), 3) for q in np.quantile(m, (.025, .975))]
out = {
 "WARNING": "NOT the preregistered analysis. Five tests, Holm over five, because the two "
            "openevolve arms could not run. The published result uses seven tests with Holm over "
            "seven. These p-values are NOT comparable to the published ones.",
 "tests": {k: {"against": T[k], "difference_points": round(float(d[k].mean()), 3),
               "interval": ci(d[k]),
               "cain_better:worse": [int((d[k] < 0).sum()), int((d[k] > 0).sum())],
               "p_corrected_over_FIVE": round(holm[k], 5)} for k in T},
 "waste_percent": {a: round(float(col(a).mean()), 3) for a in arms}}
print(json.dumps(out, indent=1))
open(sys.argv[1] + "/analysis_without_openevolve.json", "w").write(json.dumps(out, indent=1) + "\n")
