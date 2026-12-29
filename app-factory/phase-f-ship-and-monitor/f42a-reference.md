---
title: "f42a-reference"
doc-id: "mb-89d4dfcf"
updated: "2026-12-26"
type: step
aliases: ["mb-89d4dfcf"]
---
# Step 42A — Release Regression: Reference

What the agent does at Step 42A, in order. Agent-facing. Fixed values: [[[pdlf:app-factory/phase-f-ship-and-monitor/f42a-config|Step 42A Configuration]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f42a-config.md). The pattern every step follows (search, read, verify, BFT, ledger row, receipt, close, step report) is in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and is not repeated here. Every skill is invoked with the handover material and the context pack, in full ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2). Commands for signing in and for the browsers: [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md), section 3.

1. Read the entry record and the ledger row of Step 51 for this run. Check it is complete or skipped (test PR-01). If not: stop and raise a deviation.
2. Carry forward every input notice to this step's receipt, and read every input in the configuration.
3. Confirm the workspace settings allow writes to `~/.gstack` ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.8); if the write is refused, stop and raise a deviation.
4. Sign in one `TEST_` user of each role on the test client instance with `ts_signin.py login`. A session that has ended is signed in again.
5. Run `/qa-only` in Chrome on every flow of the inputs, as each role and signed out. One browser at a time.
6. Test public pages and checkout in Firefox and WebKit with the tests in `tests\browser\`, against the test client instance. A public page or checkout with no test there is a failure. An application with neither says so in the assessment results.
7. Run the release part of the assessment plan with `security-audit-methodology`. Record the headers and TLS of the hosted pages, and check that no sensitive value is in an address or left in browser storage after sign-out (test SC-09). Write the assessment results.
8. Write every finding to the findings file. On a failure: give David this hand action, then follow [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), A Failure at Step 41 or Later, and stop.
    - David: in Mgmt, open the release and press **Stop release**. It asks for your second factor. The test client instance goes back to the previous release by itself.
9. Record every test in the checks file, naming its evidence.
10. Run the secret scan of Execution Sequence item 6. Run the Light BFT. Complete the Step 42A `steps` row with the ledger values in the configuration, and write the BFT record and the Step Receipt, from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md).
11. Explain what was done. Close the step and end with the step report, as Closing a Step of [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) sets out.
