"""python3 verify.py OUT            checks and analyses your run (folder made by run.py)
python3 verify.py original       checks and analyses the published rows of Run 6
Options: --no-scores  skip the recalculation of every score;  --json FILE  write the full report
Shares no code with the original programs. numpy is used ONLY to draw the item streams again; scores and statistics are plain Python.
It prints what the rows say. The published numbers are shown beside them and enter no calculation or verdict."""
import argparse, json, math, random, statistics as st, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent
WORLDS = {"many small": 180, "two sizes": 120, "uniform, smaller bins": 120, "weibull, larger bins": 150}      # bin sizes; the order is part of the seed
MAIN = ["openevolve", "openevolve cells", "dgm", "dgm rescaled", "hgm", "hgm faithful", "rrsi"]; CAIN = "cain archive"
MATE = [a + ", cell mate" for a in ("dgm", "dgm rescaled", "hgm", "hgm faithful", "rrsi")] + ["cain rule, any mate"]
NAN = float("nan")

# ---------------- scores
def streams(world, seed, count, n):
    import numpy as np
    g = np.random.default_rng([seed, 11, list(WORLDS).index(world)]); out = []
    for _ in range(count):
        if world == "weibull, larger bins": x = np.clip(g.weibull(3, n) * 45, 1, 100)
        elif world == "uniform, smaller bins": x = g.integers(20, 101, n)
        elif world == "two sizes": c = g.random(n) < .5; a = g.normal(30, 5, n); b = g.normal(70, 8, n); x = np.where(c, a, b).clip(5, 110)
        else: x = g.lognormal(3.2, .6, n).clip(3, 120)
        out.append([int(v) for v in x])
    return out
def mul(a, b): return a * b
def div(a, b): return a / (1e-9 if abs(b) < 1e-9 else b)
def larger(a, b): return NAN if a != a or b != b else a if a >= b else b
def smaller(a, b): return NAN if a != a or b != b else a if a <= b else b
def power_e(a): return a if a != a else math.exp(30.0 if a > 30 else -30.0 if a < -30 else a)
TWO = {"+": lambda a, b: a + b, "-": lambda a, b: a - b, "*": mul, "/": div, "max": larger, "min": smaller, "<": lambda a, b: 1.0 if a < b else 0.0}
ONE = {"abs": abs, "sq": lambda a: a * a, "sqrt": lambda a: math.sqrt(abs(a)), "exp": power_e}
def value(f, item, room, cap):
    k = f[0]
    if k == "c": return float(f[1])
    if k in TWO: return TWO[k](value(f[1], item, room, cap), value(f[2], item, room, cap))
    if k in ONE: return ONE[k](value(f[1], item, room, cap))
    return {"item": item, "room": room, "left": room - item, "cap": cap}[k]
def length(f): return 1 + sum(length(x) for x in f[1:] if isinstance(x, list))
def waste(f, world, seed, count, n):
    cap, memo, bins, bound = WORLDS[world], {}, 0, 0
    def rank(s, r):
        if (s, r) not in memo:
            v = value(f, float(s), float(r), float(cap)); memo[s, r] = -1e300 if v != v or v == -math.inf else 1e300 if v == math.inf else v
        return memo[s, r]
    for items in streams(world, seed, count, n):
        bound += -(-sum(items) // cap); rooms = {}                         # rooms: free space -> number of open bins
        for s in items:
            best = None
            for r in sorted(r for r in rooms if r >= s) + [cap]:            # a new bin is the last choice; the first of equals wins
                if best is None or rank(s, r) > top: best, top = r, rank(s, r)
            if best == cap: bins += 1
            else:
                rooms[best] -= 1
                if not rooms[best]: del rooms[best]
            if best > s: rooms[best - s] = rooms.get(best - s, 0) + 1
    return bins / bound - 1
def rescore(job):
    row, base = job; s = base + row["task"]; h = waste(row["program"], row["world"], 10_000_000 + s, 20, 2000); t = waste(row["program"], row["world"], s, 4, 1000)
    return [f"{k}: row says {row[k]}, recalculated {v}" for k, v in (("hidden", h), ("train", t)) if abs(v - row[k]) > 1e-12]

# ---------------- statistics
def signed_rank(d):
    """exact two-sided test over all 2^n signs; zeros are dropped, ties share their rank"""
    d = [x for x in d if x]; n = len(d)
    if not n: return 1.0
    o = sorted(abs(x) for x in d); twice = [sum(v < abs(x) for v in o) * 2 + sum(v == abs(x) for v in o) + 1 for x in d]; total = sum(twice); ways = [1] + [0] * total
    for k in twice:
        for t in range(total, k - 1, -1): ways[t] += ways[t - k]
    w = sum(k for k, x in zip(twice, d) if x > 0); return min(1.0, 2 * sum(ways[:min(w, total - w) + 1]) / 2 ** n)
def holm(p):
    out, top = {}, 0.0
    for i, k in enumerate(sorted(p, key=p.get)): top = max(top, min(1.0, (len(p) - i) * p[k])); out[k] = top
    return out
def interval(d):
    r = random.Random(1); m = sorted(st.fmean(r.choices(d, k=len(d))) for _ in range(10000)); return [round(m[249], 3), round(m[9749], 3)]
def table(v, tasks, worlds, rivals):
    d = {a: [st.fmean(v[CAIN, w, t] - v[a, w, t] for w in worlds) for t in tasks] for a in rivals}; p = holm({a: signed_rank(x) for a, x in d.items()})
    return {a: {"difference": round(st.fmean(x), 3), "interval": interval(x), "better": sum(y < 0 for y in x), "worse": sum(y > 0 for y in x), "p_corrected": p[a], "verdict": "INCONCLUSIVE" if p[a] >= .05 else "CAIN BETTER" if st.fmean(x) < 0 else "CAIN WORSE"} for a, x in d.items()}
def fits_prediction(new, old):
    """is the new mean inside the 95% range the original run predicts for a run of this size? normal approximation"""
    s = math.sqrt(st.variance(old) / len(old) + st.variance(new) / len(new)); return abs(st.fmean(new) - st.fmean(old)) <= 1.96 * s

# ---------------- rows
def problems(rows, tasks, arms):
    out, seen = [], {}
    for r in rows:
        k = (r["arm"], r["world"], r["task"])
        if k in seen: out.append(f"twice: {k}")
        seen[k] = 1
        if r["measured"] != 1000: out.append(f"not 1000 candidates: {k} has {r['measured']}")
        if length(r["program"]) > 32: out.append(f"formula too long: {k}")
        if not all(isinstance(r[x], (int, float)) and math.isfinite(r[x]) for x in ("hidden", "train")): out.append(f"no number: {k}")
    want = {(a, w, t) for a in arms for w in WORLDS for t in range(tasks)}
    return out + [f"missing: {k}" for k in sorted(want - set(seen))] + [f"not planned: {k}" for k in sorted(set(seen) - want)]
def analyse(rows, tasks):
    v = {(r["arm"], r["world"], r["task"]): 100 * r["hidden"] for r in rows}; arms = {r["arm"] for r in rows}; T = range(tasks); W = list(WORLDS); no = "weibull, larger bins"
    out = {"A: the seven published tests": table(v, T, W, MAIN), "B: against the two simplest searches": table(v, T, W, ["greedy", "random"]), f"C: the seven tests without '{no}'": table(v, T, [w for w in W if w != no], MAIN)}
    if set(MATE) <= arms: out["D: same rule for the second parent"] = table(v, T, W, MATE)
    out["mean waste in percent"] = {a: {"all": round(st.fmean(v[a, w, t] for w in W for t in T), 3), **{w: round(st.fmean(v[a, w, t] for t in T), 3) for w in W}} for a in sorted(arms, key=lambda a: st.fmean(v[a, w, t] for w in W for t in T))}
    return out, {a: [st.fmean(v[CAIN, w, t] - v[a, w, t] for w in W) for t in T] for a in MAIN + ["greedy", "random"]}
def read(where):
    if where == "original": return [json.loads(l) for l in open(HERE / "original/rows.jsonl")], {"base": 150_000_000, "tasks": 20, "arms": [CAIN, "greedy", "random"] + MAIN}
    d = Path(where); return [json.loads(f.read_text()) for f in sorted((d / "rows").glob("*.json"))], json.loads((d / "run.json").read_text())

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); a.add_argument("where"); a.add_argument("--no-scores", action="store_true"); a.add_argument("--json", type=Path); a.add_argument("--workers", type=int, default=1); a = a.parse_args()
    rows, info = read(a.where); bad = problems(rows, info["tasks"], info["arms"]); report = {"run": info, "rows": len(rows), "problems": bad}
    if bad: print(f"INCOMPLETE OR DAMAGED: {len(bad)} problems, no verdict is given. First ones:", *bad[:5], sep="\n  ")
    else:
        if a.no_scores: print("Scores were NOT recalculated.")
        else:
            with ProcessPoolExecutor(a.workers) as pool: wrong = [(r["arm"], r["world"], r["task"], x) for r, x in zip(rows, pool.map(rescore, [(r, info["base"]) for r in rows], chunksize=4)) if x]
            report["scores that do not come out again"] = wrong; print(f"Scores recalculated from the formulas: {len(rows) - len(wrong)} of {len(rows)} rows come out the same.", *wrong[:5], sep="\n  ")
        res, d = analyse(rows, info["tasks"]); _, d0 = analyse(read("original")[0], 20); report["results"] = res
        for name, t in res.items():
            print("\n" + name)
            for k, x in t.items():
                if "verdict" in x: print(f"  CAIN minus {k:26} {x['difference']:+.3f}  {str(x['interval']):18} better:worse {x['better']}:{x['worse']}  corrected p {x['p_corrected']:.5f}  {x['verdict']}")
                else: print(f"  {k:28}", "  ".join(f"{y:.3f}" for y in x.values()))
        report["published mean difference"] = {k: round(st.fmean(x), 3) for k, x in d0.items()}
        if a.where != "original":
            report["inside the range predicted by the original"] = f = {k: fits_prediction(d[k], d0[k]) for k in d}; n = sum(x["verdict"] == "CAIN BETTER" for x in res["A: the seven published tests"].values()); lost = sum(x["verdict"] == "CAIN WORSE" for x in res["A: the seven published tests"].values())
            report["outcome"] = o = "CONTRADICTS" if lost else "AGREES" if n == 7 else "PARTLY AGREES" if n else "DOES NOT CONFIRM"
            print("\nPublished mean differences, for comparison:", report["published mean difference"], "\nInside the range the original predicts:", f, f"\n\nYour run {o} the published claim: {n} of 7 tests confirmed, {lost} reversed.")
    if a.json: a.json.write_text(json.dumps(report, indent=1) + "\n")
    sys.exit(bool(bad) or bool(report.get("scores that do not come out again")))
if __name__ == "__main__": main()
