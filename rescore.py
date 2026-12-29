"""python3 rescore.py [run6 run7]    Recompute every held-out score from the stored formula.

recheck_all.py checks the statistics but believes the scores in rows.jsonl. This script does not:
it takes the formula each row stores, runs it again on the held-out instances, and compares the
result with the published score. It covers all ten arms, OpenEvolve's included, needs no openevolve,
and takes a few minutes. Exit 0 only if every row is present once and every score matches exactly.

It cannot show that a formula was really found by the search it is credited to; only a rerun can.
It uses the published evaluator, so a mistake in the evaluator itself would not show here.
"""
import importlib.util, itertools, json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent

def check(run):
    bench, name = {"run6": ("bench6", "compare6"), "run7": ("bench7", "compare7")}[run]
    spec = importlib.util.spec_from_file_location(name, HERE / bench / f"{name}.py")
    M = importlib.util.module_from_spec(spec); sys.modules[name] = M; spec.loader.exec_module(M)
    rows = [json.loads(l) for l in (HERE / run / "rows.jsonl").open()]
    worlds = M.FAMILIES if hasattr(M, "FAMILIES") else M.WORLDS
    want = set(itertools.product(range(20), worlds, M.ARMS)); got = [(r["task"], r["world"], r["arm"]) for r in rows]
    ok = len(got) == len(set(got)) and set(got) == want
    if not ok: print(f"{run}: INCOMPLETE OR DUPLICATED: {len(got)} rows, {len(want - set(got))} missing")
    task = {}; bad = 0
    for r in rows:
        k = (r["world"], r["task"])
        if k not in task: task[k] = make(M, name, *k)
        h = task[k](r["program"])[0]
        if h != r["hidden"]:
            bad += 1
            if bad <= 5: print(f"{run}: MISMATCH {r['arm']} task {r['task']} {r['world']}: recomputed {h}, published {r['hidden']}")
    print(f"{run}: {len(rows) - bad} of {len(rows)} held-out scores recomputed identically")
    return ok and not bad

def make(M, name, world, n):
    seed = M.S.HOLD + M.BASE + n
    return M.Foreign(world, seed, 20, 2000) if name == "compare6" else M.K.Stream(world, seed, M.HELD)

if __name__ == "__main__":
    # one process per run: the two benches each ship their own search.py under the same name
    runs = sys.argv[1:] or ["run6", "run7"]
    if len(runs) > 1:
        import subprocess
        sys.exit(max(subprocess.run([sys.executable, __file__, r]).returncode for r in runs))
    sys.path[:0] = [str(HERE / {"run6": "bench6", "run7": "bench7"}[runs[0]] / "engines")]
    sys.exit(0 if check(runs[0]) else 1)
