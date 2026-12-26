---
title: "e40b-reference"
doc-id: "mb-7cc93d36"
updated: "2026-12-26"
---
# Step 40B — Improvements: Reference

What the agent does at Step 40B, in order. Agent-facing. Fixed values: [[[pdlf:app-factory/phase-e-build-and-verify/e40b-config|Step 40B Configuration]]](C:/pdlf/app-factory/phase-e-build-and-verify/e40b-config.md). The pattern every step follows, the ticket run, its stops, its helpers and its resuming are in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and are not repeated here. Skill invocation: [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2. After each numbered item, and at each stop, record the item in the row's `notes_for_next_session`.

1. Check Step 40 of the ticket is `complete` or `skipped` (PR-01). If not: stop and raise a deviation. Open the row. Read the ticket and every input in the configuration.
2. If the scan report marks nothing `apply`, or Step 40 is `skipped`: go to item 5.
3. Make each improvement marked `apply`, and nothing else, with `codebase-design` and the Anvil skill for the code it touches. One that needs a test changed, or anything outside "A clear improvement" of [[[pdlf:app-factory/phase-e-build-and-verify/e40-config|Step 40 Configuration]]](C:/pdlf/app-factory/phase-e-build-and-verify/e40-config.md), is undone and reported `not done`, with the reason.
4. Start the local runtime yourself, outside the sandbox, with David's approval of the command. Run `anvil --json validate .`, `ts_scan.py` and the whole suite (PR-08). On a failure, find its root cause with `diagnosing-bugs`, fix it at once, run again and record the failure as resolved under `40B`. Stop the local runtime. Mark a form whose look changed "see again".
5. Write the improvement report. Record every test in the checks file, naming its evidence. Run the Light BFT. Scan the app for secrets with `gitleaks`.
6. **Stop 2.** When the app holds something uncommitted or not pushed, give David the command of the configuration and wait. Then check the app is clean and level with GitHub.
7. Copy the outputs to `pdlf-outputs\e40b\`, scan for secrets, complete the Step 40B `steps` row, write the BFT record and the Step Receipt from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md), and go straight on to Step 36.
