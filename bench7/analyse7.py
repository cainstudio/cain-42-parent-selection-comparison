"""python3 analyse7.py OUT      The three planned tests and the side results."""
import json, sys
import numpy as np
from scipy.stats import wilcoxon
R = [json.loads(l) for l in open(sys.argv[1] + "/rows.jsonl")]; arms = list(dict.fromkeys(x["arm"] for x in R)); tasks = sorted({x["task"] for x in R}); worlds = sorted({x["world"] for x in R})
v = {(x["arm"], x["world"], x["task"]): 100 * x["hidden"] for x in R}; assert len(v) == len(R) == len(arms) * len(tasks) * len(worlds) and {x["measured"] for x in R} == {1000}
col = lambda a, ws=worlds: np.array([np.mean([v[a, w, t] for w in ws]) for t in tasks])
def ci(d): r = np.random.default_rng(1); m = d[r.integers(0, len(d), (10000, len(d)))].mean(1); return [round(float(x), 3) for x in np.quantile(m, (.025, .975))]
T = {"T1": "openevolve", "T2": "openevolve cells", "T3": "dgm", "T4": "dgm rescaled", "T5": "hgm", "T6": "hgm faithful", "T7": "rrsi"}; d = {k: col("cain archive") - col(a) for k, a in T.items()}; p = {k: float(wilcoxon(x).pvalue) for k, x in d.items()}; holm = {}; top = 0
for i, k in enumerate(sorted(p, key=p.get)): top = max(top, min(1, (7 - i) * p[k])); holm[k] = top
out = {"tests": {k: {"against": T[k], "difference_points": round(float(d[k].mean()), 3), "interval": ci(d[k]), "cain_better:worse": [int((d[k] < 0).sum()), int((d[k] > 0).sum())], "p_corrected": round(holm[k], 5), "verdict": "INCONCLUSIVE" if holm[k] >= .05 else "WIN" if d[k].mean() < 0 else "LOSS"} for k in T},
       "waste_percent": {a: {"both": round(float(col(a).mean()), 3), **{w: round(float(col(a, [w]).mean()), 3) for w in worlds}, "seconds": round(float(np.mean([x["seconds"] for x in R if x["arm"] == a])), 1)} for a in arms}}
print(json.dumps(out, indent=1)); open(sys.argv[1] + "/analysis.json", "w").write(json.dumps(out, indent=1) + "\n")
