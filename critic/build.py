"""python3 build.py      Builds the eight dossiers from the public repository's history. x = as it was, y = known mistakes repaired."""
import subprocess
from pathlib import Path
H = Path(__file__).resolve().parent; PUB = H.parent / "pub" if (H.parent / "pub").exists() else H.parent
def old(c, f): return subprocess.run(["git", "-C", str(PUB), "show", f"{c}:{f}"], capture_output=True, text=True, check=True).stdout
def sub(t, *pairs):
    for a, b in pairs:
        assert t.count(a) == 1, (t.count(a), a); t = t.replace(a, b)
    return t
MATE = ("mate = best if arm in (\"greedy\", \"restarts\") else r.choice(list(a.cells.values()))", "mate = best if arm in (\"greedy\", \"restarts\") else r.randrange(len(a.entries))")
R3, R4, R2, RK = "6b2bb4a", "d2f955c", "f20cd8b", "6c0e77b"
def scale(c, d):
    t = old(c, d + "/engines/scale.py"); i = t.index("\ndef run(world"); return t[:i] + "\n# (the rest of this file, an older study's runner, is not used here and is left out)\n"
D = {}
# A: run 3 on four packing families
s, cmp3 = old(R3, "bench3/engines/search.py"), old(R3, "bench3/compare3.py")
A = {"PLAN3.md": old(R3, "bench3/PLAN3.md"), "compare3.py": cmp3, "analyse3.py": old(R3, "bench3/analyse3.py"), "engines/search.py": s, "engines/archive.py": old(R3, "bench3/engines/archive.py"), "engines/scale.py": scale(R3, "bench3")}
D["Ax"] = A
i, j = cmp3.index("def cain_on_foreign"), cmp3.index("def one(job)")
NEW = '''def cain_on_foreign(kind, world, seed, imp=S.IMPROVER):
    """CAIN's own three strategies, with the foreign family in place of the home measure: the body of S.search."""
    r, m, a, name = random.Random(f"{seed}/{kind}/{sha(imp)}"), Foreign(world, seed, 4, 1000), Archive(f"{kind}/{seed}"), sha(imp)
    a.add(START, None, ["start"], *m(START), name); best = 0
    while len(a.entries) < BUDGET:
        parent = None
        if kind == "random": p, how = S.tree(r, round(S.IMPROVER["depth"]) + 1), ["fresh"]
        else:
            if kind == "greedy": parent = best
            else: parent = best if r.random() < imp["elite"] else r.choice(list(a.cells.values()))
            mate = best if kind == "greedy" else r.randrange(len(a.entries))
            p, how = S.change(a.entries[parent]["program"], r, imp, a.entries[mate]["program"])
        if S.size(p) > 32 or sha(p) in a.seen: continue
        n = a.add(p, parent, how, *m(p), name)
        if a.entries[n]["train"] < a.entries[best]["train"] or (kind == "greedy" and a.entries[n]["train"] == a.entries[best]["train"]): best = n
    b = min(range(len(a.entries)), key=lambda i: (a.entries[i]["train"], i))
    return a.entries[b]["program"], a.entries[b]["train"], m.calls

'''
D["Ay"] = {**A, "compare3.py": sub(cmp3[:i] + NEW + cmp3[j:], ("from archive import sha", "from archive import Archive, sha")), "engines/search.py": sub(s, MATE)}
# B: run 4 on scheduling
k, l = cmp3.index("def ops(p)"), cmp3.index("RULES = {")
rules = "# from bench3/compare3.py; only the parts that compare4.py imports are shown\nimport json, logging, math, random, uuid\nimport numpy as np\nimport search as S\n\n" + cmp3[k:l]
an = old(R4, "family2/engines/anyfamily.py"); sc = old(R4, "family2/engines/schedule.py"); s4 = old(R4, "family2/engines/search.py")
B = {"PLAN4.md": old(R4, "family2/PLAN4.md"), "compare4.py": old(R4, "family2/compare4.py"), "analyse4.py": old(R4, "family2/analyse4.py"), "bench3/compare3.py": rules, "engines/anyfamily.py": an, "engines/schedule.py": sc, "engines/search.py": s4, "engines/archive.py": old(R4, "family2/engines/archive.py")}
D["Bx"] = B
sc2 = sub(sc, ("        self.calls += 1\n        ratio = float(self._tardiness(prog).sum()) / self.ref\n        cell = (min(7, int(S.size(prog) // 4)), min(9, int(min(1.0, ratio) * 9)))\n        return ratio, cell, [round(ratio, 9), S.size(prog) / 32]",
 "        self.calls += 1\n        ratio = float(self._tardiness(prog).sum()) / self.ref\n        a = self.differ / (self.n * self.count)          # share of decisions that differ from WSPT\n        cell = (min(7, int(S.size(prog) // 4)), min(9, int(a * 10)))\n        return ratio, cell, [round(a, 9), S.size(prog) / 32]"),
 ("twt = np.zeros(self.count)\n", "twt = np.zeros(self.count); wspt = w / p; self.differ = 0\n"),
 ("            clock = clock + p[rows, j][:, None]\n", "            self.differ += int((wspt[rows, j] < np.where(done, -np.inf, wspt).max(1)).sum())\n            clock = clock + p[rows, j][:, None]\n"))
D["By"] = {**B, "engines/schedule.py": sc2, "engines/search.py": sub(s4, MATE), "engines/anyfamily.py": sub(an, MATE, ("mate drawn from the cells", "mate drawn from all entries"))}
# C: run 2 on packing
s2 = old(R2, "bench2/engines/search.py")
C = {"PLAN2.md": old(R2, "bench2/PLAN2.md"), "compare2.py": old(R2, "bench2/compare2.py"), "analyse2.py": old(R2, "bench2/analyse2.py"), "engines/search.py": s2, "engines/archive.py": old(R2, "bench2/engines/archive.py")}
D["Cx"] = C; D["Cy"] = {**C, "engines/search.py": sub(s2, MATE)}
# D: the replication kit
md, sh = old(RK, "REPLICATE.md"), old(RK, "REPLICATE.sh")
tree = subprocess.run(["git", "-C", str(PUB), "ls-tree", "-r", "--name-only", RK], capture_output=True, text=True, check=True).stdout
K = {"REPLICATE.md": md, "REPLICATE.sh": sh, "bench6/compare6.py": old(RK, "bench6/compare6.py"), "bench6/analyse6.py": old(RK, "bench6/analyse6.py"), "LIST OF ALL PUBLISHED FILES": tree}
D["Dx"] = K
D["Dy"] = {**K, "REPLICATE.md": sub(md,
  ("This regenerates the raw data rather than trusting ours.", "A rerun also needs gcc and the real `openevolve` package at the commit we used:\n\n    pip install \"git+https://github.com/algorithmicsuperintelligence/openevolve@e01390d5de247f74ad12d83c147a063e5819f632\"\n\nThis regenerates the raw data rather than trusting ours."),
  ("Every run is seeded and deterministic. If your rerun produces different rows, either the\nseeding is not as deterministic as we believe, your environment differs in a way we failed to\npin, or we are wrong. All three are findings.", "Eight arms are deterministic for a given seed. The two OpenEvolve arms are not, so expect their\nrows to move between reruns. If a row of another arm differs, your environment differs in a way we\nfailed to pin, or we are wrong. Either is a finding."),
  ("**The competitors are our reimplementations.** HGM, RRSI, DGM and OpenEvolve were\n   reimplemented from their papers and source, with commits recorded, because we would not\n   execute third-party code.", "**Most competitor rules are our reimplementations.** HGM, RRSI and DGM were\n   reimplemented from their papers and source, with commits recorded. The OpenEvolve arms run its\n   real `ProgramDatabase`, inside our search loop and without a language model.")),
 "REPLICATE.sh": sub(sh, ("    out=../rerun-", "    $PY -c \"import openevolve\" 2>/dev/null || { echo \"openevolve is needed for two arms; see REPLICATE.md\"; exit 1; }\n    out=../rerun-"))}
for n, files in D.items():
    d = H / "dossiers" / n
    for f, t in files.items(): p = d / "files" / f; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(t)
    (d / "dossier.txt").write_text("\n".join(f"===== FILE: {f} =====\n{t}" for f, t in files.items()))
    print(n, len(files), "files", len((d / "dossier.txt").read_text()), "characters")
