# Repeat Run 6 of CAIN-42 without trusting us
**Question:** which way of choosing the parent works best in an evolutionary search for bin-packing formulas? CAIN-42 claims its own. You can check that, and you may well find something else. Nobody outside the project has repeated it: **independent external replications: 0.** You need neither our permission nor our agreement, and may publish any result without telling us.

## 1. Build (once, with network)
```
docker build -t run6-repeat .
```
Without Docker: Linux, Python 3.12, gcc, `pip install -r requirements.txt`, and OpenEvolve at commit e01390d5de247f74ad12d83c147a063e5819f632 on `PYTHONPATH`.

## 2. Check the published numbers (about 10 minutes, no search is run)
```
docker run --rm --network none -v "$PWD":/package:ro run6-repeat python3 verify.py original
```
Expected: 799 of 800 scores come out the same, and seven times CAIN BETTER. The other score is a tie that depends on the last digit of `exp`; the command therefore ends with exit code 1.

## 3. Run it again with your own random numbers
Choose BASE yourself, between 400,000,000 and 2,000,000,000.
```
mkdir -p out
docker run --rm --network none -v "$PWD":/package:ro -v "$PWD/out":/out run6-repeat python3 run.py /out/mine --base BASE --tasks 20 --arms main --workers 3
docker run --rm --network none -v "$PWD":/package:ro -v "$PWD/out":/out run6-repeat python3 verify.py /out/mine --json /out/mine.json
```
800 searches of roughly 5 to 30 seconds each on one core. The run continues if you start it again. `--arms all` adds seven arms that test our weakest point, see `PLAN.md`.

## 4. Reading your result
| You see | It means |
|---|---|
| AGREES | the seven differences came out again with your numbers |
| PARTLY AGREES, DOES NOT CONFIRM | at least one difference is not shown; that is worth reporting |
| CONTRADICTS | at least one rule beat CAIN's; please report it |
| INCOMPLETE OR DAMAGED | rows are missing, double or not as planned; no verdict |
| scores do not come out again | a program or a row differs; send the lines |
| other rows than ours with OUR seeds | expected for the two openevolve arms (run 6 did not fix the order inside Python's sets); a real finding for the other eight |

## 5. Better than running our code
Write your own evaluator or your own version of a rule. `verify.py` is our second version, but the same project wrote it: an error of thinking could be in both. `original/bench6/PLAN6.md` describes the task.

## 6. Report
Fill in `REPORT_FORM.json`, or simply open an issue at github.com/cainstudio/cain-42-parent-selection-comparison. Failed repeats are kept and shown like the others. We never run code from a report. Whether a repeat counts as independent depends on your answers about ties to us, and a person outside the project should confirm it.

## Limits
- Packing only. The advantage was **not** found on scheduling (run 4) or knapsack (run 7). About a quarter of a point of waste; CAIN is best in two of the four families.
- The other systems' rules are written again by us, except OpenEvolve's. No language model takes part.
- `SHA256SUMS` shows that files are unchanged, not that they are true. Someone who changes a file and the list is not noticed: compare the hash of `SHA256SUMS` with one from another source.
- Licence: Apache-2.0. OpenEvolve is Apache-2.0 too and is not included.
- Nothing here shows recursive self-improvement or AGI.
