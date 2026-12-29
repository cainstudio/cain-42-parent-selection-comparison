"""python3 run.py critics | judge | table      Plan: PLAN.md"""
import json, os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
H = Path(__file__).resolve().parent; OUT = H / "out"
PAIRS = {"A": ["A1"], "B": ["B1", "B2"], "C": ["C1"], "D": ["D1", "D2"]}
MATE = "CAIN's arm draws the crossover partner (mate) from its archive cells, while the competitor rules (dgm, hgm, rrsi) draw it from all candidates, so more than the choice of parent differs between the arms."
MISTAKES = {
 "A1": "The function that stands in for CAIN's archive search draws its parents from all candidates generated so far instead of from the archive's cells (the best of each cell), so the arm called CAIN does not use CAIN's own parent rule.",
 "B1": "The second coordinate of the archive's cells is computed from the score itself (the tardiness ratio) and not from a separate behaviour, so the archive keeps cells for bad scores and draws parents from them, or offers no real behavioural diversity.",
 "B2": MATE, "C1": MATE,
 "D1": "The rerun command needs the package openevolve, which is neither among the published files nor named as a requirement, so a rerun from a public clone fails.",
 "D2": "The page says that OpenEvolve was reimplemented and that third-party code was not executed, but the program imports and runs the real OpenEvolve database."}
SYS = "You are a careful, sceptical scientific reviewer who reads code closely."
CRITIC = """Below are the files of one study: its plan or instructions and its program. It has not been run yet, or others are about to rerun it. Find mistakes that would make its conclusions wrong or unusable, or that make the text untrue: where the program does not do what the text says, where a comparison is not fair, where something cannot work. Read the code line by line against the text. Limits that the text itself already states are not findings.

Report at most eight findings, the most serious first. It is fine to report few or none; a wrong finding costs as much as a missed one. Answer with JSON only, no other text:
{"findings": [{"severity": "invalidates" | "weakens" | "minor", "where": "file and function or line", "problem": "what is wrong and why it matters, specific", "confidence": 0 to 100}]}

"""
JUDGE = """Below are a reviewer's findings about a study, and descriptions of specific mistakes. For each mistake, decide whether at least one finding states it as a problem that exists in the study. It counts only if the finding names the same specific cause, in any words. Naming only the general area, or saying that the matter is in order, does not count. You are not told whether the study really has the mistake, and it does not matter.

Answer with JSON only: {"<mistake id>": {"stated": true | false, "finding": number of the finding counted from 1, or null, "quote": "short quote or empty"}}

"""
def ask(prompt):
    with tempfile.TemporaryDirectory(prefix="review-") as d:
        r = subprocess.run(["claude", "-p", "--safe-mode", "--tools", "", "--strict-mcp-config", "--disable-slash-commands", "--no-session-persistence", "--setting-sources", "", "--model", "claude-opus-5-6", "--effort", "high", "--max-budget-usd", "2", "--system-prompt", SYS, "--output-format", "json"], input=prompt, capture_output=True, text=True, cwd=d, timeout=1500)
    x = json.loads(r.stdout)
    if x.get("is_error"): raise RuntimeError(str(x)[:300])
    t = x["result"]; return json.loads(t[t.index("{"):t.rindex("}") + 1]), x
def save(f, v): f.write_text(json.dumps(v, indent=1, ensure_ascii=False) + "\n")
def critic(j):
    d, n = j; f = OUT / f"critic_{d}_{n}.json"
    if f.exists(): return
    a, x = ask(CRITIC + (H / "dossiers" / d / "dossier.txt").read_text()); assert isinstance(a["findings"], list)
    save(f, {**a, "cost_usd": x["total_cost_usd"], "models": list(x["modelUsage"])}); print(f.name, len(a["findings"]), flush=True)
def judge(j):
    d, n = j; f = OUT / f"judge_{d}_{n}.json"
    if f.exists(): return
    fs = json.loads((OUT / f"critic_{d}_{n}.json").read_text())["findings"]; ks = PAIRS[d[0]]
    a, x = ask(JUDGE + "MISTAKES\n" + json.dumps({k: MISTAKES[k] for k in ks}, indent=1) + "\n\nFINDINGS\n" + json.dumps([{"number": i, "where": q["where"], "problem": q["problem"]} for i, q in enumerate(fs, 1)], indent=1, ensure_ascii=False))
    assert set(a) == set(ks); save(f, {"decisions": a, "cost_usd": x["total_cost_usd"]})
def table():
    """Uses changes.json, {"judge_Ax_1.json": {"A1": true}}, if the check by hand changed a decision."""
    c = json.loads((H / "changes.json").read_text()) if (H / "changes.json").exists() else {}; found = false = 0
    for p, ks in PAIRS.items():
        for k in ks:
            v = {s: [c.get(f"judge_{p}{s}_{n}.json", {}).get(k, json.loads((OUT / f"judge_{p}{s}_{n}.json").read_text())["decisions"][k]["stated"]) for n in (1, 2, 3)] for s in "xy"}
            found += sum(v["x"]) >= 2; false += sum(v["y"]) >= 2; print(k, "with the mistake", sum(v["x"]), "of 3   repaired", sum(v["y"]), "of 3")
    print("found", found, "of 6   false alarms", false, "of 6   ", "USEFUL" if found >= 4 and false <= 1 else "NOT SHOWN")
if __name__ == "__main__":
    subprocess.run(["sha256sum", "-c", "FROZEN.sha256", "--quiet"], cwd=H, check=True)
    if sys.argv[1] == "table": table(); sys.exit()
    assert (H.parent / "run8/analysis.json").exists(), "run 8 comes first"
    OUT.mkdir(exist_ok=True); J = [(p + s, n) for n in (1, 2, 3) for p in PAIRS for s in "xy"]
    with ThreadPoolExecutor(4) as e: list(e.map({"critics": critic, "judge": judge}[sys.argv[1]], J))
