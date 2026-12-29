"""python3 side6.py OUT   Side comparisons, exploratory, outside the frozen seven. No verdicts."""
import json, sys
import numpy as np
from scipy.stats import wilcoxon
R = [json.loads(l) for l in open(sys.argv[1] + "/rows.jsonl")]
tasks = sorted({x["task"] for x in R}); worlds = sorted({x["world"] for x in R})
v = {(x["arm"], x["world"], x["task"]): 100 * x["hidden"] for x in R}
col = lambda a: np.array([np.mean([v[a, w, t] for w in worlds]) for t in tasks])
def ci(d):
    r = np.random.default_rng(1); m = d[r.integers(0, len(d), (10000, len(d)))].mean(1)
    return [round(float(x), 3) for x in np.quantile(m, (.025, .975))]
out = {}
for a in ("greedy", "random"):
    d = col("cain archive") - col(a)
    out["cain archive vs " + a] = {"difference_points": round(float(d.mean()), 3), "interval": ci(d),
        "cain_better:worse": [int((d < 0).sum()), int((d > 0).sum())],
        "p_uncorrected": float(f'{wilcoxon(d).pvalue:.3g}'), "verdict": "NONE: not preregistered, reported as exploratory"}
print(json.dumps(out, indent=1)); open(sys.argv[1] + "/side.json", "w").write(json.dumps(out, indent=1) + "\n")
