---
title: "e36-reference"
doc-id: "mb-60ebe004"
updated: "2026-12-26"
type: step
aliases: ["mb-60ebe004"]
---
# Step 36 — Design Review: Reference

What the agent does at Step 36, in order. Agent-facing. Fixed values: [[[pdlf:app-factory/phase-e-build-and-verify/e36-config|Step 36 Configuration]]](C:/pdlf/app-factory/phase-e-build-and-verify/e36-config.md). The pattern every step follows, the ticket run, its stops, its helpers and its resuming are in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and are not repeated here. Skill invocation: [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2. After each numbered item, and at each stop, record the item in the row's `notes_for_next_session`.

1. Check Step 40B of the ticket is `complete` or `skipped` (PR-01). If not: stop and raise a deviation. Open the row. For a ticket outside the app, complete it as `skipped`, write the receipt and go straight on to Step 37.
2. Pass the start check of the configuration. Read the ticket and every input in the configuration. A ticket without forms: the findings file says there is no form to review; go to item 6.
3. Prove `~/.gstack` can be written ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.8). Make the `TEST_` users of the roles the views use and sign each in, as "Signing in" sets out. Start the browser with the command of Step 1's configuration.
4. Start a helper ([[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Reviews Run in Helpers). It is given only the list of forms, the ticket, the feature folder, the screens, the inputs for theme and access, the views, the checks, the saved sessions and the `browse` answers. It opens each form in every view, saves the pictures, checks each form, writes the findings file and ends. It changes no form and no file of the app.
5. Remove the `TEST_` users and check none remains (`remove`, `check`; IN-18). Stop the browser.
6. Record each finding in `triage_findings` under `36`, with its test ID and evidence; it waits for Step 39. Record every test in the checks file, naming its evidence. Run the Full BFT.
7. Copy the outputs to `pdlf-outputs\e36\`, scan for secrets, complete the Step 36 `steps` row, write the BFT record and the Step Receipt from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md), and go straight on to Step 37.

## In a fix round

When Step 39 sets this step's row back to `pending`: pass the start check, and carry out items 3 to 7 for the forms the round changed only. The findings file gains a section for the round.
