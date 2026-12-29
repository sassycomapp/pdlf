---
title: "e40-reference"
doc-id: "mb-e275399d"
updated: "2026-12-26"
type: step
aliases: ["mb-e275399d"]
---
# Step 40 — Architecture Scan: Reference

What the agent does at Step 40, in order. Agent-facing. Fixed values: [[[pdlf:app-factory/phase-e-build-and-verify/e40-config|Step 40 Configuration]]](C:/pdlf/app-factory/phase-e-build-and-verify/e40-config.md). The pattern every step follows, the ticket run, its stops, its helpers and its resuming are in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and are not repeated here. Skill invocation: [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2. After each numbered item, and at each stop, record the item in the row's `notes_for_next_session`.

1. Check Step 35A of the ticket is `complete` or `skipped` (PR-01). If not: stop and raise a deviation. Open the row. Read the ticket and every input in the configuration.
2. Find whether the ticket added or changed a module, as "When the scan runs" sets out. If it did not: record PR-01, complete the row as `skipped`, write the receipt and go straight on to Step 40B.
3. Note the output of `git status --porcelain` in the app. Make the code graph with `graphify`. Run `improve-codebase-architecture` with its fixed answers, against the modules and seams of `scaffold-spec.md`. It changes nothing.
4. Decide each finding by "A clear improvement" and write the scan report.
5. Check `git status --porcelain` shows what it showed in item 3 (ST-10). Record every test in the checks file, naming its evidence. Run the Light BFT.
6. Copy the outputs to `pdlf-outputs\e40\`, scan for secrets, complete the Step 40 `steps` row, write the BFT record and the Step Receipt from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md), and go straight on to Step 40B.
