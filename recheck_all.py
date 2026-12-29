"""Recompute every published statistic from the published raw rows, independently.

Deliberately NOT the analysis scripts the runs used: this is a second implementation, written
to disagree with them if they are wrong. It reads only rows.jsonl files and compares what it
computes against the published analysis.json files. Exit 0 if everything matches.

It cannot catch a bug in an experiment -- only in the analysis of one, or tampering with the
published numbers afterwards. See REPLICATE.md.
"""
import json, sys
from pathlib import Path
import numpy as np
from scipy.stats import wilcoxon

HERE = Path(__file__).resolve().parent
bad = checked = 0

def load(run):
    rows = [json.loads(l) for l in (HERE / run / "rows.jsonl").open()]
    tasks = sorted({r["task"] for r in rows}); worlds = sorted({r["world"] for r in rows})
    v = {(r["arm"], r["world"], r["task"]): 100 * r["hidden"] for r in rows}
    return rows, tasks, worlds, v

def col(v, worlds, tasks, arm):
    return np.array([np.mean([v[arm, w, t] for w in worlds]) for t in tasks])

def holm(ps):
    out = {}; top = 0.0; n = len(ps)
    for i, k in enumerate(sorted(ps, key=ps.get)):
        top = max(top, min(1.0, (n - i) * ps[k])); out[k] = top
    return out

def boot(d):
    r = np.random.default_rng(1)
    m = d[r.integers(0, len(d), (10000, len(d)))].mean(1)
    return [round(float(x), 3) for x in np.quantile(m, (.025, .975))]

def say(ok, what, got, want):
    global bad, checked
    checked += 1
    if not ok:
        bad += 1
        print(f"   MISMATCH  {what}: recomputed {got}, published {want}")

for run in ("run2", "run4", "run6", "run7"):
    f = HERE / run / "analysis.json"
    if not f.exists(): continue
    pub = json.loads(f.read_text())
    rows, tasks, worlds, v = load(run)
    key = "tests"
    tests = pub[key]
    names = {k: (t["against"] if isinstance(t, dict) else t) for k, t in tests.items()}
    d = {k: col(v, worlds, tasks, "cain archive") - col(v, worlds, tasks, a) for k, a in names.items()}
    p = {k: float(wilcoxon(x).pvalue) for k, x in d.items()}
    hp = holm(p)
    print(f"-- {run}: {len(rows)} rows, {len(tests)} preregistered tests, {len(set(r['arm'] for r in rows))} arms")
    for k, t in tests.items():
        g = d[k]
        diffk = "difference_points" if "difference_points" in t else "diff"
        say(abs(round(float(g.mean()), 3) - t[diffk]) < 2e-3, f"{run}/{k} difference", round(float(g.mean()), 3), t[diffk])
        say(abs(round(hp[k], 5) - t["p_corrected"]) < 1e-4, f"{run}/{k} Holm p", round(hp[k], 5), t["p_corrected"])
        bw = t.get("cain_better:worse") or [t.get("better"), t.get("worse")]
        say([int((g < 0).sum()), int((g > 0).sum())] == list(bw), f"{run}/{k} better:worse",
            [int((g < 0).sum()), int((g > 0).sum())], bw)
        ivk = "interval" if "interval" in t else None
        if ivk: say(boot(g) == t[ivk], f"{run}/{k} 95% interval", boot(g), t[ivk])
        want = "INCONCLUSIVE" if hp[k] >= .05 else ("WIN" if g.mean() < 0 else "LOSS")
        say(want == t["verdict"], f"{run}/{k} verdict", want, t["verdict"])
    wp = pub.get("waste_percent") or pub.get("means") or {}
    for arm, m in wp.items():
        if not isinstance(m, dict) or "both" not in m: continue
        say(abs(round(float(col(v, worlds, tasks, arm).mean()), 3) - m["both"]) < 2e-3,
            f"{run}/{arm} mean", round(float(col(v, worlds, tasks, arm).mean()), 3), m["both"])

print()
if bad:
    print(f"FAIL: {bad} of {checked} recomputed values do not match what was published.")
    print("This is a finding. Please open an issue on the repository.")
    sys.exit(1)
print(f"OK: {checked} published values recomputed independently, all match.")
print()
print("This checked the ANALYSIS, not the experiments. To regenerate the raw data:")
print("    ./REPLICATE.sh --rerun run6")
print("Independent scientific replications of this work so far: 0.")
