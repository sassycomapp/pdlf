---
title: "c26-reference"
doc-id: "mb-16a8e604"
updated: "2026-12-26"
type: step
aliases: ["mb-16a8e604"]
---
# Step 26 — Screens Approved: Reference

What the agent does at Step 26, in order. Agent-facing. Fixed values: [[[pdlf:app-factory/phase-c-design-and-plan/c26-config|Step 26 Configuration]]](C:/pdlf/app-factory/phase-c-design-and-plan/c26-config.md). The pattern every step follows (search, read, verify, BFT, ledger row, receipt, close, step report) is in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and is not repeated here. Every skill is invoked with the handover material and the context pack, in full ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2). The gate ceremony is in [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md) and is not repeated here.

## 1. Start

1. Read the entry record and Step 23's ledger row. Check Step 23 is complete for this run (test PR-01). If not: stop and raise a deviation.
2. Carry forward every input notice of Steps 22 and 23 to this step's receipt.
3. Read the requirement index, the design review, `DESIGN.md` and the other inputs in the configuration. Read each screen requirement when its feature is reached.

## 2. Corrections to the design system

4. For each finding that changes `DESIGN.md`: show David the point and the proposed correction in plain words, with your recommendation. Correct it only on his yes, and record it on the receipt.

## 3. The findings and the approval

Work one feature at a time, in build order, over the `new` and `changed` forms; the approval lists file shows which features are approved ([[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Long Steps and Resuming). With no `new` or `changed` form, go to item 10. For each feature:

5. Correct every finding that is yours to decide, by the configuration's table Finding outcomes, in its screen requirement. Decide each medium and low finding yourself. Where a correction changes the forms, server functions or settings tabs of the access matrix, or their scopes, correct the matrix too.
6. Check the feature's screen requirements against test DC-16 again. On a failure: correct and check again.
7. Show David the feature's list, as the configuration's table The list David approves sets out.
8. David says yes, or names the screens to change and answers the questions in the list. Correct what he names, apply his answers, and show the list again until he says yes.
9. On his yes, save the list with his answers, write each finding's outcome to the finding outcomes file, set `status: approved` in each `screens.md` once every form in it is approved, and copy it into the step folder.

## 4. Checks

10. Check DC-05 over the access matrix as it now stands, and DC-16 over every `new` and `changed` form.
11. Run `ts_report.py` with `--check` on the receipts of Steps 21 to 23 of the run (test PR-05). On a failure: present it to David and correct it at its source.
12. Record DC-05, DC-16 and PR-05 in the checks file.

## 5. The gate

13. Check that no finding is open and every `screens.md` the index names has `status: approved`. If not: return to section 3. Never offer the gate before. Finish the work in the order of [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Execution Sequence, item 6.
14. Run the Full BFT for the gate.
15. Present the gate summary block in the configuration, and follow [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md), Gate Ceremony. On no: record the blocker, set the step's `status` to `blocked`, stop. On yes: after David has run the approval command, read the `gates` row, check `screens-approved` is passed for the run, and record PR-03 in the checks file.

## 6. The end

16. Complete the Step 26 `steps` row with the ledger values in the configuration, and write the Full BFT record and the Step Receipt, from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md).
17. Explain what was done, that Phase C is closed and Phase D begins at Step 31. Close the step, then end the planned stop, as Closing a Step and At a Planned Stop of [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) set out.
