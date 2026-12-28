"""python3 transfer.py OUT      Plan: PLAN5.md. Packing formulas scored on scheduling under the declared mapping."""
import json, os, sys, time
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE / "engines")]
import search as S
import schedule
schedule.install()

E = lambda k, d: int(os.environ.get(k, d))
TASKS, BASE, HELD = E("TASKS", 20), E("BASE", 170_000_000), (40, 20)
WORLDS = ["medium", "tight"]
BEST_FIT = S.FIXED["best fit"]          # packing's STARTING formula: the control


class Mapped(schedule.Jobs):
    """Scores a PACKING formula on scheduling under PLAN5.md's mapping.

    item -> p            size of the thing
    room -> d - t        space available
    left -> d - t - p    space left after
    cap  -> sum(p)       the domain's scale
    Only the variables change. The formula, the argmax and the objective are untouched.
    The WSPT reference in the denominator stays scheduling-native: it is inherited unchanged,
    so the score is always "weighted tardiness as a percent of WSPT's on these instances".
    """
    def __call__(self, prog):
        self.calls += 1
        return float(self._mapped(prog).sum()) / self.ref, None, None

    def _mapped(self, prog):
        p, d, w = self.p, self.d, self.w
        rows = np.arange(self.count)
        work = np.broadcast_to(p.sum(1, keepdims=True), p.shape)
        done = np.zeros(p.shape, bool); clock = np.zeros((self.count, 1)); twt = np.zeros(self.count)
        for _ in range(self.n):
            room = np.broadcast_to(d - clock, p.shape)
            g = {"item": p, "room": room, "left": room - p, "cap": work}
            with np.errstate(all="ignore"):
                v = np.nan_to_num(np.broadcast_to(S.value(prog, g), p.shape).astype(np.float64),
                                  nan=-1e300, posinf=1e300, neginf=-1e300)
            j = np.where(done, -np.inf, v).argmax(1)
            clock = clock + p[rows, j][:, None]
            twt += w[rows, j] * np.maximum(0.0, clock[:, 0] - d[rows, j])
            done[rows, j] = True
        return twt


def champions():
    """The 160 formulas CAIN's archive found in runs 1 and 2, each with its PACKING score."""
    out = []
    for run in ("run1", "run2"):
        for line in open(HERE.parent / run / "rows.jsonl"):
            r = json.loads(line)
            if r["arm"] == "cain archive": out.append({"run": run, "task": r["task"], "world": r["world"],
                                                       "program": r["program"], "packing": r["hidden"]})
    return out


if __name__ == "__main__":
    o = Path(sys.argv[1]); o.mkdir(parents=True, exist_ok=False); t0 = time.time()
    champs = champions()
    assert len(champs) == 160, len(champs)
    # Chosen on packing, with no reference to any scheduling score.
    carried = min(champs, key=lambda c: (c["packing"], json.dumps(c["program"])))
    print("carried forward (best packing score %.5f, from %s task %d %s):\n  %s\n"
          % (carried["packing"], carried["run"], carried["task"], carried["world"], json.dumps(carried["program"])), flush=True)
    rows = []
    for n in range(TASKS):
        for world in WORLDS:
            seed = BASE + n
            native = schedule.Jobs(world, S.HOLD + seed, *HELD)          # scheduling's own variables
            mapped = Mapped(world, S.HOLD + seed, *HELD)                 # packing variables, mapped
            assert abs(native(schedule.WSPT)[0] - 1.0) < 1e-12
            rec = {"task": n, "world": world,
                   "wspt": 100.0,
                   "best_fit_mapped": 100 * mapped(BEST_FIT)[0],
                   "carried": 100 * mapped(carried["program"])[0],
                   "champions": [100 * mapped(c["program"])[0] for c in champs]}
            rec["champion_median"] = float(np.median(rec["champions"]))
            rec["champion_best_on_scheduling"] = min(rec["champions"])   # selection-biased, no verdict
            rows.append(rec)
            print(f"  task {n:>2} {world:7s}  carried {rec['carried']:8.2f}  best fit mapped {rec['best_fit_mapped']:8.2f}  median of 160 {rec['champion_median']:8.2f}", flush=True)
    (o / "rows.json").write_text(json.dumps({"mapping": "PLAN5.md", "n_champions": len(champs), "rows": rows}, indent=1) + "\n")
    print("tasks", len(rows), "seconds", round(time.time() - t0), "complete")
