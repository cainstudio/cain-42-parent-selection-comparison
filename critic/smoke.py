import sys; from pathlib import Path
w = sys.argv[1]; d = Path(__file__).resolve().parent / "dossiers" / w / "files"; sys.path[:0] = [str(d / "engines"), str(d), str(d / "bench3")]
import os; os.environ["BUDGET"] = "150"
if w[0] == "A":
    import compare3 as c
    for k in ("archive", "greedy", "random"): print(w, k, c.cain_on_foreign(k, c.FAMILIES[0], 900401)[1:])
    print(c.outside("dgm", c.FAMILIES[0], 900401)[1:])
if w[0] == "B":
    import compare4 as c; print(w, [(a, c.one((900401 - c.BASE, "medium", a))["measured"]) for a in ("cain archive", "greedy", "random", "hgm", "dgm")])
if w[0] == "C":
    import compare2 as c; print(w, [(a, c.one((900401 - c.BASE, "weibull", a))["measured"]) for a in ("cain archive", "rrsi", "hgm")])
