---
title: "c21-reference"
doc-id: "mb-06a9bf5e"
updated: "2026-12-26"
type: step
aliases: ["mb-06a9bf5e"]
---
# Step 21 — Concept Check: Reference

What the agent does at Step 21, in order. Agent-facing. Fixed values: [[[pdlf:app-factory/phase-c-design-and-plan/c21-config|Step 21 Configuration]]](C:/pdlf/app-factory/phase-c-design-and-plan/c21-config.md). The pattern every step follows (search, read, verify, BFT, ledger row, receipt, close, step report) is in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and is not repeated here. Every skill is invoked with the handover material and the context pack, in full ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2). The gate ceremony is in [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md) and is not repeated here.

## 1. Start

1. Read the entry record and Step 20's ledger row. Check Step 20 is complete for this run (test PR-01). If not: stop and raise a deviation.
2. Carry forward every input notice of Steps 17 to 20 to this step's receipt.
3. Read in full the concept documents in the configuration that serve the whole run, and the first concept. Feature documents are read one feature at a time, at item 4.

## 2. The check

4. Take the features one at a time, as "Order of the check" in the configuration sets out. Check every pair of the feature's documents and run the fixed checks on them. Settle each contradiction as at item 6, then mark the feature finished in the concept check report.
5. Check every pair of the whole application's documents against each other, and run the fixed checks that concern the whole run, "Changed since the first concept" and "Scope held" among them. Write each pair and what was compared into the report.
6. For each contradiction: write it into the report, show David the two statements and your recommended correction, correct the source document with his decision as "Corrections" in the configuration sets out, and check the pair again.
7. Write the verdict into the report once no contradiction remains.

## 3. Checks

8. Run the Receipts check in the configuration (test PR-05). On a failure: present it to David and correct it at its source.
9. Record DC-11 and PR-05 in the checks file.
10. Run `mb-sentinel-review` for Step 21 at Medium scrutiny on the report. On Flag or Escalate: stop and present it to David. Check the review's `triage_findings` row exists (test PR-04).
11. Run `gitleaks` on the project library's working tree (test PR-06).

## 4. The gate

12. Run the Full BFT for the gate. Step 21's `steps` row is `in_progress`.
13. Show David the changes since the first concept, as a short list in plain words.
14. Present the gate summary block in the configuration and ask David: "Pass this gate? (yes/no)".
15. On no: record the blocker, set the step's `status` to `blocked`, stop.
16. On yes: give David the command that records his approval, `bash /mnt/c/mybizz/scripts/pdlf-gate.sh {slug} concept-locked {run}`, and wait until he confirms it ran. Never run it and never write to the `gates` table. Read the `gates` row and check `concept-locked` is passed for the run; if it is not, stop. Record PR-03 in the checks file.

## 5. The end

17. Complete the Step 21 `steps` row with the ledger values in the configuration, and write the Full BFT record and the Step Receipt, from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md). Before the receipt is shown, run `gitleaks` again over what was written since item 11.
18. Explain what was done and that the concept is locked. Close the step, then end the planned stop, as Closing a Step and At a Planned Stop of [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) set out.
