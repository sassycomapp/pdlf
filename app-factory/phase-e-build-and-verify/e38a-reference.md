---
title: "e38a-reference"
doc-id: "mb-ee5b1678"
updated: "2027-01-01"
type: step
aliases: ["mb-ee5b1678"]
---
# Step 38A — Package Check: Reference

What the agent does at Step 38A, in order. Agent-facing. Fixed values: [[[pdlf:app-factory/phase-e-build-and-verify/e38a-config|Step 38A Configuration]]](C:/pdlf/app-factory/phase-e-build-and-verify/e38a-config.md). The pattern every step follows, the ticket run, its stops, its reviews and its resuming are in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and are not repeated here. Skill invocation: [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.

After each numbered item, and at each stop, record the item in the row's `notes_for_next_session`.

1. Check Step 38 of the ticket is `complete` (test PR-01). If not: stop and raise a deviation. Open the row. Read the ticket and every input in the configuration.
2. Decide whether the step runs, as the configuration's "When it runs" sets. If it does not: record the checks, set the row `skipped`, write the receipt, and go straight on to Step 39.
3. Ask David for Anvil's report, with these words and the app's folder filled in, and wait: "In the Anvil editor, open `{app}`, then its server environment settings (the Python version and packages page). Copy the whole package security report shown there and paste it here. If none is shown, say so." Save what he pastes as the package report.
4. Compare the report with Step 35A's `pip-audit` result (ST-13). Write each difference and each vulnerability to the package report and to `triage_findings`, `source_step` `38A`, `triage_label` `needs-triage`. Findings wait for Step 39.
5. Record every test in the checks file, naming its evidence.
6. Copy the outputs to `pdlf-outputs\e38a\`, scan for secrets, complete the Step 38A `steps` row, write the Step Receipt from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md), and go straight on to Step 39.

## In a fix round

When Step 39 sets this step's row back to `pending`, the step runs the same way; the configuration says when it runs.
