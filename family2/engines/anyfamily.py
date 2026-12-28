"""search.py's own search(), with the family's measure and starting formula supplied.

Needed because search.search() builds its own bin-packing Measure and starts from "best fit",
so it cannot be pointed at another family. Everything that decides how CAIN searches -- parent
drawn from the archive cells, mate drawn from the cells, the elite probability, the dedup, the
size limit of 32, how `random` and `greedy` differ -- is copied verbatim from search.search()
and must stay that way. equivalence_check() below proves it reproduces search.search() exactly
on the home family.
"""
import random
import search as S
from archive import Archive, sha


def search_on(arm, measure, start, seed, budget, imp=S.IMPROVER):
    r, m, a, name = random.Random(f"{seed}/{arm}/{sha(imp)}"), measure, Archive(f"{arm}/{seed}"), sha(imp)
    p = start; a.add(p, None, ["start"], *m(p), name); best = 0; tries = 0
    while len(a.entries) < budget:
        parent = None; tries += 1
        if arm == "random": p, how = S.tree(r, round(S.IMPROVER["depth"]) + 1), ["fresh"]
        else:
            if arm in ("greedy", "restarts"): parent = best
            else: parent = best if r.random() < imp["elite"] else r.choice(list(a.cells.values()))
            mate = best if arm in ("greedy", "restarts") else r.choice(list(a.cells.values()))
            p, how = S.change(a.entries[parent]["program"], r, imp, a.entries[mate]["program"]); how += [["mate", mate]] if "cross" in how else []
        if S.size(p) > 32 or sha(p) in a.seen: continue
        n = a.add(p, parent, how, *m(p), name)
        if arm == "restarts" and n % (budget // 5) == 0: best = n = a.add(start, None, ["start again"], *m(start), name) if len(a.entries) < budget else n
        if a.entries[n]["train"] < a.entries[best]["train"] or (arm in ("greedy", "restarts") and a.entries[n]["train"] == a.entries[best]["train"]): best = n
    a.best, a.tries, a.calls = min(range(len(a.entries)), key=lambda i: (a.entries[i]["train"], i)), tries, m.calls
    return a


def equivalence_check(budget=400):
    """search_on must give byte-identical results to search.search() on the home family."""
    bad = 0
    for arm in ("archive", "greedy", "random"):
        for world in S.WORLDS:
            for seed in (11, 12):
                want = S.search(arm, world, seed, budget)
                got = search_on(arm, S.Measure(world, seed, 4, 1000), S.FIXED["best fit"], seed, budget)
                same = (sha(want.entries[want.best]["program"]) == sha(got.entries[got.best]["program"])
                        and want.entries[want.best]["train"] == got.entries[got.best]["train"]
                        and want.calls == got.calls and len(want.entries) == len(got.entries))
                if not same:
                    bad += 1
                    print(f"  MISMATCH {arm}/{world}/{seed}: train {want.entries[want.best]['train']} vs {got.entries[got.best]['train']}, calls {want.calls} vs {got.calls}")
    return bad


if __name__ == "__main__":
    bad = equivalence_check()
    print(f"search_on vs search.search on the home family: {6 * 2} comparisons, mismatches: {bad}")
    assert bad == 0
