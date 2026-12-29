"""python3 rerun_without_openevolve.py BENCH OUT    Rerun eight of the ten arms, without openevolve.

WHY THIS EXISTS: the published runners need the real `openevolve` package for two of their ten
arms, and that package is not vendored in this repository. Without it the whole run dies at the
first openevolve job. This script is the fallback for a machine that cannot install it -- an
offline or sealed environment.

WHAT IT IS NOT: this is NOT the preregistered comparison. The frozen plans specify ten arms and
seven tests. Running eight arms gives FIVE of those seven tests, and the Holm correction then
spans five rather than seven, so the corrected p-values are NOT comparable to the published ones
and are not a replication of them. Use analyse_without_openevolve.py, which says so in its output.

To replicate the actual published result you need openevolve. See REPLICATE.md.

The frozen files are not modified. This script imports the frozen runner and reuses its own
`one()` unchanged, so every row it produces is computed by exactly the published code.
"""
import importlib.util, json, multiprocessing, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

bench, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2])
mod_name = {"bench6": "compare6", "bench7": "compare7"}.get(bench.name)
if not mod_name:
    sys.exit("usage: rerun_without_openevolve.py bench6|bench7 OUT")
sys.path[:0] = [str(bench), str(bench / "engines"), str(bench.parent / "bench3")]
spec = importlib.util.spec_from_file_location(mod_name, bench / f"{mod_name}.py")
M = importlib.util.module_from_spec(spec); sys.modules[mod_name] = M; spec.loader.exec_module(M)

ARMS = tuple(a for a in M.ARMS if "openevolve" not in a)
assert len(ARMS) == 8, ARMS
worlds = M.FAMILIES if hasattr(M, "FAMILIES") else M.WORLDS
print(f"{mod_name}: {len(ARMS)} arms (openevolve excluded), {M.TASKS} tasks, {len(worlds)} worlds")
print("NOT the preregistered ten-arm comparison. See this file's docstring.")

out.mkdir(parents=True, exist_ok=False)
jobs = [(n, w, a) for n in range(M.TASKS) for w in worlds for a in ARMS]
t = time.time()
# fork, so the workers inherit this module table. The frozen runner is loaded by file path and
# a spawned or forkserver child cannot re-import it by name: that fails with ConnectionResetError.
try:
    ctx = multiprocessing.get_context("fork")
except ValueError:                                   # no fork on this platform: run in-process
    ctx = None
if ctx is None:
    print("fork unavailable: running single-process, which is slower but identical.")
    rows = map(M.one, jobs)
    with open(out / "rows.jsonl", "w") as f:
        for k, x in enumerate(rows, 1): f.write(json.dumps(x) + "\n"); f.flush()
    print("rows", k, "seconds", round(time.time() - t), "complete"); raise SystemExit
with ProcessPoolExecutor(M.WORKERS, mp_context=ctx) as pool, open(out / "rows.jsonl", "w") as f:
    for k, x in enumerate(pool.map(M.one, jobs), 1):
        f.write(json.dumps(x) + "\n"); f.flush()
print("rows", k, "seconds", round(time.time() - t), "complete")
