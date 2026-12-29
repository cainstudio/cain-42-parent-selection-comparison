"""python3 analyse8.py OUT      The five planned tests of PLAN8.md, then descriptions without a verdict."""
import json, sys
from pathlib import Path
import numpy as np
from scipy.stats import wilcoxon
sys.path[:0] = [str(Path(__file__).resolve().parent)]
import compare8 as M
o = Path(sys.argv[1]); R = [json.loads(l) for l in open(o / "rows.jsonl")]
v = {(r["condition"], r["arm"], r["world"], r["task"]): r for r in R}
assert len(R) == len(v) and set(v) == {(c, a, w, n) for n, c, w, a in M.jobs()}, "rows missing, doubled or unknown: no analysis"
assert all(r["measured"] == M.BUDGET for r in R), "a row with another budget"
T = range(M.TASKS); arms3 = tuple(M.RULES)
def col(c, a, k="hidden"): return np.array([np.mean([100 * v[c, a, w, t][k] for w in M.C[c][0]]) for t in T])
def lead(c): return col(c, "archive") - sum(col(c, a) for a in arms3) / len(arms3)      # negative: the archive is better
A = lambda c: col(c, "archive")
TESTS = {   # each is written so that a NEGATIVE difference is what the hypothesis predicts
 "T1": ("axis, packing: the real axis beats the shuffled one", A("packing") - A("packing, axis shuffled")),
 "T2": ("axis, scheduling: a behaviour axis beats the score axis", A("scheduling, real axis") - A("scheduling")),
 "T3": ("axis, knapsack: fill at half time beats fill at the end", A("knapsack, real axis") - A("knapsack")),
 "T4": ("noise, knapsack: much training data increases the archive's lead", lead("knapsack, much data") - lead("knapsack")),
 "T5": ("noise, packing: little training data shrinks the archive's lead", lead("packing") - lead("packing, little data")),
}
def ci(x):
    r = np.random.default_rng(1); m = x[r.integers(0, len(x), (10000, len(x)))].mean(1); return [round(float(q), 3) for q in np.quantile(m, (.025, .975))]
def p_of(x): return 1.0 if not x.any() else float(wilcoxon(x).pvalue)
p = {k: p_of(d) for k, (_, d) in TESTS.items()}; holm = {}; top = 0.0
for i, k in enumerate(sorted(p, key=p.get)): top = max(top, min(1.0, (len(p) - i) * p[k])); holm[k] = top
def verdict(k, d): return "NOT SHOWN" if holm[k] >= .05 else ("SUPPORTED" if d.mean() < 0 else "CONTRADICTED")
def desc(x): return {"mean": round(float(x.mean()), 3), "interval": ci(x)}
cells = {c: round(float(np.mean([r["cells"] for r in R if r["condition"] == c and r["arm"] == "archive"])), 1) for c in M.C}
ratio = cells["packing, axis shuffled"] / cells["packing"]
out = {"tests": {k: {"claim": n, "difference_points": round(float(d.mean()), 3), "interval": ci(d), "as_predicted:against": [int((d < 0).sum()), int((d > 0).sum())], "p_raw": p[k], "p_corrected": holm[k], "verdict": verdict(k, d)} for k, (n, d) in TESTS.items()},
 "control_T1_occupied_cells_shuffled_over_real": {"ratio": round(ratio, 3), "acceptable_0.75_to_1.33": bool(.75 <= ratio <= 1.33)},
 "no_verdict": {"archive_lead_over_mean_of_dgm_hgm_rrsi": {c: desc(lead(c)) for c in M.C if len(M.C[c][1]) > 1},
  "held_out_percent": {c: {a: round(float(col(c, a).mean()), 3) for a in M.C[c][1]} for c in M.C},
  "held_out_minus_training": {c: {a: round(float((col(c, a) - col(c, a, "train")).mean()), 3) for a in M.C[c][1]} for c in M.C},
  "archive_by_world": {c: {w: round(100 * float(np.mean([v[c, "archive", w, t]["hidden"] for t in T])), 3) for w in M.C[c][0]} for c in M.C},
  "occupied_cells": cells}}
print(json.dumps(out, indent=1)); (o / "analysis.json").write_text(json.dumps(out, indent=1) + "\n")
