---
title: "e37-reference"
doc-id: "mb-7004c91f"
updated: "2026-12-26"
type: step
aliases: ["mb-7004c91f"]
---
# Step 37 — Code Review: Reference

What the agent does at Step 37, in order. Agent-facing. Fixed values: [[[pdlf:app-factory/phase-e-build-and-verify/e37-config|Step 37 Configuration]]](C:/pdlf/app-factory/phase-e-build-and-verify/e37-config.md). The pattern every step follows, the ticket run, its stops, its helpers and its resuming are in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and are not repeated here. Skill invocation: [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2. After each numbered item, and at each stop, record the item in the row's `notes_for_next_session`.

The helpers run one after another ([[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), Reviews Run in Helpers). No file of the app is changed in this step.

1. Check Step 36 of the ticket is `complete` or `skipped` (PR-01). If not: stop and raise a deviation. Open the row. Pass the start check of the configuration.
2. Read the ticket and every input in the configuration. Take the commit to compare with, and write it and the commit reviewed at the head of the findings file.
3. Prove `~/.gstack` can be written ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.8).
4. Run `code-review` with its fixed answers. Ask its specification helper to check also that each form and spec sheet matches its screen requirement, and that the wiring commit changed only handler bodies (DC-13). Copy both reports into the findings file as returned.
5. Run `ts_scan.py` on the app (ST-02 to ST-12, ST-15) and `bandit`.
6. Start a helper for `/cso --diff`. It is given only the change, the ticket, the screens and the standards. It writes the audit report and ends. An audit that is not complete is a failed check.
7. Start a helper for `mb-sentinel-review`, given the same. Record its result and label, and check its `triage_findings` row exists (PR-04).
8. Under `## Findings`, write every finding with its file, line and severity; with none, the clean-pass statement. Record each in `triage_findings` under `37`, with its test ID and evidence, where Sentinel's row does not already hold it. Every finding waits for Step 39.
9. Record every test in the checks file, naming its evidence. Run the Full BFT.
10. Copy the outputs to `pdlf-outputs\e37\`, scan for secrets, complete the Step 37 `steps` row, write the BFT record and the Step Receipt from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md), and go straight on to Step 38.

## In a fix round

When Step 39 sets this step's row back to `pending`: carry out every item on the changes since the last review only. The findings file gains a section for the round.
