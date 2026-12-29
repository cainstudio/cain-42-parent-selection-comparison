"""python3 run.py OUT --base NUMBER [--tasks 40] [--arms main|all] [--workers 1]        Plan: PLAN.md
Runs the search again with the ORIGINAL, unchanged program original/bench6/compare6.py, on random numbers of your choice.
Start it more than once with the same OUT (also on other machines that share the folder) to add workers; it continues after an interruption.
Every finished job is one file in OUT/rows. Analyse with: python3 verify.py OUT"""
import argparse, hashlib, json, os, platform, random, subprocess, sys, tempfile, time, uuid
from pathlib import Path
HERE = Path(__file__).resolve().parent; B = HERE / "original/bench6"
USED = [(0, 200_000_000), (310_000_000, 330_000_000)]            # seed ranges the project has used itself; hidden test streams use base + 10,000,000

def check_package():
    listed = dict(reversed(l.split("  ", 1)) for l in (HERE / "SHA256SUMS").read_text().splitlines())
    there = {str(f.relative_to(HERE)) for f in HERE.rglob("*") if f.is_file() and "__pycache__" not in f.parts} - {"SHA256SUMS"}
    bad = [f"missing: {f}" for f in sorted(set(listed) - there)] + [f"not in the list: {f}" for f in sorted(there - set(listed))]
    return bad + [f"changed: {f}" for f in sorted(set(listed) & there) if hashlib.sha256((HERE / f).read_bytes()).hexdigest() != listed[f]]

class Cain:
    """CAIN's parent rule written again for the loop of the competitors: parent = the best of a random kind (cell)."""
    def __init__(s, seed, mate): s.r, s.mate, s.all, s.cells = random.Random(f"{seed}/cain rule"), mate, [], {}
    def add(s, p, q, cell, parent):
        s.all.append(p)
        if cell not in s.cells or q < s.cells[cell][0]: s.cells[cell] = (q, len(s.all) - 1)
    def cell(s): return s.r.choice([n for _, n in s.cells.values()])
    def pick(s): n = s.cell(); return n, s.all[n], s.all[s.cell()] if s.mate == "cell" else s.r.choice(s.all)

class CellMate(Cain):
    """A competitor's parent rule, unchanged, with CAIN's way to choose the second parent (mate) for crossover."""
    def __init__(s, seed, rule): super().__init__(seed, "cell"); s.rule = rule
    def add(s, p, q, cell, parent): super().add(p, q, cell, parent); s.rule.add(p, q, cell, parent)
    def pick(s): n, p, _ = s.rule.pick(); return n, p, s.all[s.cell()]

def repeatable(name):
    """OpenEvolve draws from sets of program names. Their order depends on PYTHONHASHSEED, which main() sets to 0, and on names from uuid.uuid4(), which follow from the job here."""
    r = random.Random("names/" + name); uuid.uuid4 = lambda: uuid.UUID(int=r.getrandbits(128), version=4)

def load(base, tasks, so):
    os.environ.update(PACK_SO=str(so), BASE=str(base), TASKS=str(tasks), BUDGET="1000"); sys.dont_write_bytecode = True; sys.path.insert(0, str(B))
    import compare6 as M
    old = dict(M.RULES)
    M.RULES["cain rule, cell mate"] = lambda s: Cain(s, "cell"); M.RULES["cain rule, any mate"] = lambda s: Cain(s, "any")
    for a in ("hgm", "hgm faithful", "rrsi", "dgm", "dgm rescaled"): M.RULES[a + ", cell mate"] = lambda s, a=a: CellMate(s, old[a](s))
    return M, list(M.ARMS), [a for a in M.RULES if a not in old]

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); a.add_argument("out", type=Path); a.add_argument("--base", type=int, required=True)
    a.add_argument("--tasks", type=int, default=40); a.add_argument("--arms", choices=("main", "all"), default="all"); a.add_argument("--workers", type=int, default=1); a.add_argument("--repeat-original", action="store_true", help="allow seeds the project has used")
    a = a.parse_args()
    if os.environ.get("PYTHONHASHSEED") != "0": os.environ["PYTHONHASHSEED"] = "0"; os.execv(sys.executable, [sys.executable, *sys.argv])      # the order inside sets must be fixed too
    if bad := check_package(): sys.exit("The package differs from its list of hashes:\n" + "\n".join(bad))
    if not a.repeat_original and any(l < a.base + a.tasks and a.base < h or l < a.base + 10_000_000 + a.tasks and a.base + 10_000_000 < h for l, h in USED): sys.exit("These seeds were used by the project. Choose another --base, for example a random number between 400 million and 2 billion.")
    (a.out / "rows").mkdir(parents=True, exist_ok=True); (a.out / "taken").mkdir(exist_ok=True)
    children = []
    for _ in range(a.workers - 1):
        c = os.fork()
        if c == 0: children = []; break
        children.append(c)
    so = Path(tempfile.mkdtemp()) / "pack.so"; M, main_arms, more = load(a.base, a.tasks, so)      # the C part is always compiled anew, never taken from an old file
    arms = main_arms + (more if a.arms == "all" else []); import numpy, scipy
    gcc = subprocess.run(["gcc", "--version"], capture_output=True, text=True).stdout.split("\n")[0]
    info = {"base": a.base, "tasks": a.tasks, "arms": arms, "worlds": M.FAMILIES, "package": hashlib.sha256((HERE / "SHA256SUMS").read_bytes()).hexdigest(), "python": platform.python_version(), "numpy": numpy.__version__, "scipy": scipy.__version__, "gcc": gcc, "system": platform.platform(), "machine": platform.machine()}
    f = a.out / "run.json"
    try:
        with open(f, "x") as h: h.write(json.dumps(info, indent=1) + "\n")
    except FileExistsError:
        time.sleep(1); was = json.loads(f.read_text())
        if was != info: sys.exit(f"{a.out} belongs to a run with other settings: {[k for k in info if was.get(k) != info[k]]}")
    jobs = [(n, w, x) for n in range(a.tasks) for w in M.FAMILIES for x in arms]; done = 0
    for n, w, x in jobs:
        k = f"{n:03d}-{M.FAMILIES.index(w)}-{arms.index(x):02d}"
        try: os.close(os.open(a.out / "taken" / k, os.O_CREAT | os.O_EXCL))
        except FileExistsError: continue
        repeatable(f"{a.base + n}/{w}/{x}"); row = M.one((n, w, x)); t = a.out / "rows" / (k + ".part"); t.write_text(json.dumps(row) + "\n"); t.rename(a.out / "rows" / (k + ".json")); done += 1
    failed = [c for c in children if os.waitpid(c, 0)[1]]
    if failed: sys.exit(f"{len(failed)} workers failed; see their messages above")
    print(f"this worker finished {done} jobs; {len(list((a.out / 'rows').glob('*.json')))} of {len(jobs)} rows exist. If all workers have ended and rows are missing, delete OUT/taken entries without a row and start again.")
if __name__ == "__main__": main()
