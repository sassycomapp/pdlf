---
title: "f45-reference"
doc-id: "mb-eac0114b"
updated: "2026-12-26"
type: step
aliases: ["mb-eac0114b"]
---
# Step 45 — Production Check: Reference

What the agent does at Step 45, in order. Agent-facing. Fixed values: [[[pdlf:app-factory/phase-f-ship-and-monitor/f45-config|Step 45 Configuration]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f45-config.md). The pattern every step follows (search, read, verify, BFT, ledger row, receipt, close, step report) is in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and is not repeated here. Every skill is invoked with the handover material and the context pack, in full ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2). A step that stops and is run again resumes from `notes_for_next_session`.

1. Read the entry record and the ledger row of the step before this one: Step 44 for a product, Step 49 for Mgmt. Check it is complete or skipped (test PR-01). If not: stop and raise a deviation.
2. Carry forward every input notice to this step's receipt, and read every input in the configuration. Record the time the watch period ends in the row's `notes_for_next_session`.
3. Confirm the workspace settings allow writes to `~/.gstack` ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.8); if the write is refused, stop and raise a deviation.
4. Start the watch, as the configuration sets out for the release:
    - For a product, run `/canary` against the baseline, and ask David to read each client's heartbeat. David: in Mgmt, open the clients of the product and say which have no heartbeat, which show errors, and which Mgmt flags for memory.
    - For Mgmt, request the status endpoint. David: in Mgmt, open the error list and the scheduled tasks and say what they show.
5. A figure at "Roll back at once" is acted on at once, by item 6. A figure at "Investigate" is investigated and put to David with a recommendation.
6. To roll back, give David the hand action for the app, then follow [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), A Failure at Step 41 or Later, which reopens the gate, and stop.
    - A product: David, in Mgmt, open the current release and press **Roll back**. It asks for your second factor.
    - Mgmt: David, in the Anvil editor, set the live environment to the earlier published tag. At the first release there is no earlier tag and the correction starts straight away.
    - A fault found in Mgmt or the platform during a product's release follows that rule's line for it.
7. Run the post-release part of the assessment plan with `security-audit-methodology`.
8. Write the periodic checks into the security calendar. Where a line was added or changed, give David this hand action, and do not wait for the checks:
    - David: in Mgmt, open **Company**, choose the product (or Mgmt) and enter the date of each of the eight checks.
9. While the watch period has not passed: the row stays `in_progress`, its `notes_for_next_session` begins `Waiting for David: come back after {date and time}`, and the step is saved. The leading session tells David the date and time and ends; the next `/pdlf-init` after it goes on here.
10. When it has passed: run item 4 again; for a product, `/canary` runs with `--quick`.
11. Write the production report. Run `mb-sentinel-review` for Step 45 at Medium scrutiny. On Flag or Escalate: stop and present it to David. Check the review's `triage_findings` row exists (test PR-04).
12. Record every test in the checks file, naming its evidence.
13. Run the secret scan of Execution Sequence item 6. Run the Full BFT. Complete the Step 45 `steps` row with the ledger values in the configuration, and write the BFT record and the Step Receipt, from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md).
14. Explain what was done. Close the step and end with the step report, as Closing a Step of [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) sets out.
