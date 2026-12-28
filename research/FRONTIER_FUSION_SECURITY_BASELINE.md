# Which named defects are still present, 28 December 2026
Part XI of the Frontier Fusion brief lists eleven findings and asks, for each, whether it is still present. **Reproduced where reachable. Marked INCOMPLETE where the artifacts are not in scope here. No closure is claimed without a test.**

| Finding | Status | Evidence |
|---|---|---|
| **NaN and Infinity accepted in budget controls** | **CLOSED** | Re-run just now against `quorumaudit.engine`: `nan`, `inf`, `-inf`, a text amount and a missing amount all return `deny`. An amount that is not a finite number is refused. |
| **Hash-chain truncation** | **PARTLY CLOSED, and the rest is a stated limit** | Re-run just now: invented events placed in front of a chain are now refused (`ok=False`), closed today. **Events cut from the end still leave a valid chain** (`ok=True`) unless the head is kept elsewhere and passed with `--head`, which then detects it (`ok=False`). This is a property of an unsigned log, not a bug that a patch closes, and the README says so. |
| **cain-gate case, whitespace, path and privilege bypasses** | **CLOSED for the cases we hold** | Scan 16 found 22 bypasses; all were repaired or disclosed today. Names are now compared by a skeleton; `eve` plus an invisible character, `adm\u0131n` and `\u0251dmin` are refused, each with a test. 181 tests pass. |
| **Keystone safety bypass and forgeable bundles** | **OPEN, disclosed** | Proofloop bundles are not signed. A wholly invented bundle still verifies. Stated in its README and in our own attack suite as a documented bypass. |
| **KSR-87: 11 of 12 checks, 5 of 16 seeds** | **CLOSED on the counts, OPEN on signing** | The strict verifier now passes 43 of 43 and all 16 seeds are present and re-run identically. **The records are still unsigned and their timestamps come from CAIN's own clock**, which no patch here can change, and the report folder `record/ksr87-scan15` is hashed by no verifier (Scan 16 finding K-2, open and disclosed). |
| **Prompt-firewall bypasses and benign false positives** | **INCOMPLETE** | The firewall is a private repository and outside the public scope audited here. **Not verified today. Not claimed fixed.** |
| **RSE-3 Grid2D divergence** | **INCOMPLETE** | Not reachable from this working tree. No artifact inspected, no status claimed. |
| **RSI-X policy-lineage divergence** | **INCOMPLETE** | `cain-42-rsi-x` has been private since 2026-12-26. Not inspected today. |
| **Superorganism hash mismatch** | **INCOMPLETE** | The 439 bundles are withheld. Not inspected. |
| **Withheld engine disclosures** | **OPEN by design, disclosed** | The engine, approval gate, prompt firewall and MCPGate are private, so Scan 16 could not audit them. Every public page states this. It is a limit on the evidence, not a defect to repair. |
| **RSI-X L1 to L6 execution gaps** | **INCOMPLETE** | Not reachable here. |

## The honest summary
**Three closed and tested. One partly closed with the remainder stated as a property, not a fix. Two open and disclosed. Five INCOMPLETE because the artifacts are private or out of scope.**

Five of eleven are INCOMPLETE, and the brief's own rule is that a missing artifact produces INCOMPLETE rather than a pass. **No gate here is marked PASS.** Our own attack suite still reports 11 of 34 attacks succeeding; all eleven are described in the tool READMEs, which was not true before Scan 16.
