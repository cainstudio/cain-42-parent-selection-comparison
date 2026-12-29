"""python3 challenge/tamper_test.py    Damage copies of this package and see whether --check notices.

Each case names what we expect. "missed" is expected for the last two: someone who rewrites the whole
package and its hash lists consistently can only be caught by the git history or by a real rerun.
Exit 0 if every case behaves as listed.
"""
import json, os, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
SRC = Path(__file__).resolve().parents[1]

def rehash(d):
    f = sorted(str(p.relative_to(d)) for p in d.rglob("*") if p.is_file() and ".git" not in p.parts and "__pycache__" not in p.parts and p.name != "SHA256SUMS")
    (d / "SHA256SUMS").write_text(subprocess.run(["sha256sum", *f], cwd=d, capture_output=True, text=True, check=True).stdout)
def rows(d, change, run="run7"):
    p = d / run / "rows.jsonl"; r = [json.loads(l) for l in p.open()]; r = change(r) or r
    p.write_text("".join(json.dumps(x) + "\n" for x in r))
def lower(r):                        # make CAIN look a little better, on every row
    for x in r:
        if x["arm"] == "cain archive": x["hidden"] *= .9
def sub(p, a, b):
    t = p.read_text(); assert a in t, (p, a); p.write_text(t.replace(a, b, 1))
def analysis(d):
    out = subprocess.run([sys.executable, "analyse7.py", "../run7"], cwd=d / "bench7", capture_output=True, text=True, check=True); return out
def wrong_seed(d):
    sub(d / "bench7/compare7.py", "170_000_000", "171_000_000"); h = subprocess.run(["sha256sum", *[l.split()[1] for l in (d / "bench7/FROZEN7.sha256").open()]], cwd=d / "bench7", capture_output=True, text=True, check=True).stdout
    (d / "bench7/FROZEN7.sha256").write_text(h); rehash(d)

CASES = {   # name: (damage, expected result of --check)
 "nothing changed": (lambda d: None, "passes"),
 "raw data file missing": (lambda d: (d / "run6/rows.jsonl").unlink(), "caught"),
 "one source line changed": (lambda d: sub(d / "bench6/compare6.py", "0.10", "0.11"), "caught"),
 "frozen plan reworded, manifest rebuilt": (lambda d: (sub(d / "bench7/PLAN7.md", "mid-field", "first"), rehash(d)), "caught"),
 "last 100 rows cut off, manifest rebuilt": (lambda d: (rows(d, lambda r: r[:700]), rehash(d)), "caught"),
 "published verdict changed to WIN, manifest rebuilt": (lambda d: (sub(d / "run7/analysis.json", "INCONCLUSIVE", "WIN"), rehash(d)), "caught"),
 "scores improved, analysis and manifest rebuilt": (lambda d: (rows(d, lower), analysis(d), rehash(d)), "caught"),
 "seed changed, frozen list and manifest rebuilt": (wrong_seed, "caught"),
 "commentary reworded, manifest rebuilt": (lambda d: (sub(d / "run7/RESULT7.md", "No advantage shown", "Advantage shown"), rehash(d)), "missed"),
 "freeze time changed, manifest rebuilt": (lambda d: (sub(d / "bench7/FROZEN7_AT", "2026-12-29", "2026-12-20"), rehash(d)), "missed"),
}
def one(kv):
    name, (damage, want) = kv
    with tempfile.TemporaryDirectory() as t:
        d = Path(t) / "p"; shutil.copytree(SRC, d, ignore=shutil.ignore_patterns(".git", "__pycache__")); damage(d)
        x = subprocess.run(["sh", "REPLICATE.sh", "--check"], cwd=d, capture_output=True, text=True, env={**os.environ, "PY": sys.executable})
    got = ("passes" if name == "nothing changed" else "missed") if x.returncode == 0 else "caught"
    why = [l.strip() for l in x.stdout.splitlines() if any(w in l for w in ("MISMATCH", "ALTERED", "INCOMPLETE"))]
    return {"case": name, "expected": want, "observed": got, "exit": x.returncode, "first_message": (why or [(x.stderr.strip().splitlines() or [""])[-1]])[0][:160] if x.returncode else ""}
if __name__ == "__main__":
    with ThreadPoolExecutor(2) as pool: out = list(pool.map(one, CASES.items()))
    for r in out: print(f"{'as expected' if r['expected'] == r['observed'] else 'UNEXPECTED '} | {r['case']}: {r['observed']} {('(' + r['first_message'] + ')') if r['first_message'] else ''}")
    bad = sum(r["expected"] != r["observed"] for r in out); print(f"{len(out) - bad} of {len(out)} cases as expected"); sys.exit(bool(bad))
