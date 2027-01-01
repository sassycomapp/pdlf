---
title: "e35a-reference"
doc-id: "mb-ca3e2562"
updated: "2026-12-26"
type: step
aliases: ["mb-ca3e2562"]
---
# Step 35A — Testing: Reference

What the agent does at Step 35A, in order. Agent-facing. Fixed values: [[[pdlf:app-factory/phase-e-build-and-verify/e35a-config|Step 35A Configuration]]](C:/pdlf/app-factory/phase-e-build-and-verify/e35a-config.md). The pattern every step follows, and the ticket run, are in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and are not repeated here. Skill invocation: [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2. After each numbered item, record the item in the row's `notes_for_next_session`.

1. Check Step 35 of the ticket is `complete` (PR-01). If not: stop and raise a deviation. Open the row. Read the ticket and every input in the configuration.
2. With `tdd`, add at Levels 1 and 2 every edge-case, integration and security test the test plan names for the ticket. Start the local runtime yourself, with the command of Step 1's configuration, and run the whole suite. On a failure, find its root cause with `diagnosing-bugs`, fix it at once, run the suite again and record the failure as resolved.
3. Run `test-audit` on the ticket's test files. Decide each weak or duplicate test yourself: strengthen it, merge it or remove it, and make no test easier to pass (PR-07). List each one, with what was done, under `## For the gate block` of the test audit. David's yes at the gate is the recorded approval. Run the suite again.
4. Run `pip-audit` and `/cso --supply-chain`. Save both reports. Write every finding to `triage_findings`; findings wait for Step 39.
5. Stop the local runtime. Record every test in the checks file, naming its evidence. Run the Light BFT.
6. Copy the outputs to `pdlf-outputs\e35a\`, scan for secrets, complete the Step 35A `steps` row, write the BFT record and the Step Receipt from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md), and go straight on to Step 40.

## In a fix round

When Step 39 sets this step's row back to `pending`: run the whole suite; audit only the tests the round changed; run `pip-audit` and `/cso --supply-chain` only when the server packages changed. A failure is corrected at once. The test audit and the reports gain a section for the round.
