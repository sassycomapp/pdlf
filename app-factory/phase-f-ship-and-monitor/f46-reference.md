---
title: "f46-reference"
doc-id: "mb-2630906c"
updated: "2026-12-26"
type: step
aliases: ["mb-2630906c"]
---
# Step 46 — Learning: Reference

What the agent does at Step 46, in order. Agent-facing. Fixed values: [[[pdlf:app-factory/phase-f-ship-and-monitor/f46-config|Step 46 Configuration]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f46-config.md). The pattern every step follows (search, read, verify, BFT, ledger row, receipt, close, step report) is in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and is not repeated here. Every skill is invoked with the handover material and the context pack, in full ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2). The gate ceremony is in [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md) and is not repeated here. A failure at this step follows [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), A Failure at Step 41 or Later.

1. Read the entry record and the ledger row of Step 45 for this run. Check it is complete or skipped (test PR-01). If not: stop and raise a deviation.
2. Carry forward every input notice to this step's receipt, and read every input in the configuration.
3. Where this run carried out the opening list, check it as the configuration sets out. An open item with no date: tell David what is open and stop.
4. Confirm the workspace settings allow writes to `~/.gstack` ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.8); if the write is refused, stop and raise a deviation.
5. Run `/retro` on the build's history, and `/learn export`.
6. Sort each lesson by the table in the configuration. Present all of them in one numbered list, each with where it goes, and ask David once to name any he does not want.
7. Write each remaining lesson into its source ([[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Writing Outside the Project's Folder), and add a test where it fixes a problem.
8. Submit each written source to GBrain by following `mb-submit-memory`.
9. Write the retrospective. Record every test in the checks file, naming its evidence.
10. Run `ts_report.py --check` on the receipts of Steps 44 and 45 (test PR-05). On a failure: correct it at its source.
11. Run the secret scan of Execution Sequence item 6. Run the Full BFT for the gate. Set the step's row `in_progress`, present the gate summary block and ask David: "Pass this gate?"
12. On no: record the blocker, set the step's `status` to `blocked`, stop.
13. On yes: give David the command, `bash /mnt/c/mybizz/scripts/pdlf-gate.sh {slug} released {run}`, and wait until he confirms it ran. Never run it and never write to the `gates` table. Read the `gates` row; if it is not passed, stop. Record PR-03.
14. Complete the Step 46 `steps` row with the ledger values in the configuration, and write the Full BFT record and the Step Receipt, from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md).
15. Explain what was done and that the run is closed. Close the step, then end the planned stop, as Closing a Step and At a Planned Stop of [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) set out.
