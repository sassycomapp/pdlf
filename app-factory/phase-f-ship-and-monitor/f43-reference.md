---
title: "f43-reference"
doc-id: "mb-6e45109d"
updated: "2026-12-26"
type: step
aliases: ["mb-6e45109d"]
---
# Step 43 — Client Instance Check: Reference

What the agent does at Step 43, in order. Agent-facing. Fixed values: [[[pdlf:app-factory/phase-f-ship-and-monitor/f43-config|Step 43 Configuration]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f43-config.md). The pattern every step follows (search, read, verify, BFT, ledger row, receipt, close, step report) is in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and is not repeated here. Every skill is invoked with the handover material and the context pack, in full ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2).

1. Read the entry record and the ledger row of Step 42A for this run. Check it is complete or skipped (test PR-01). If not: stop and raise a deviation.
2. Carry forward every input notice to this step's receipt, and read every input in the configuration.
3. Confirm the workspace settings allow writes to `~/.gstack` ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.8); if the write is refused, stop and raise a deviation.
4. Ask David to read two things in Mgmt, and check that the heartbeat reports the release version and schema fingerprint of the release (test RL-05):
    - David: in Mgmt, open the test client and read its last heartbeat (time, version, schema fingerprint and errors).
    - David: open the release and read its version and schema fingerprint.
5. Sign in with `ts_signin.py login` and run the smoke test with `/qa-only`.
6. Record the health baseline with `/canary`, and copy its figures into the baseline file.
7. Run test SC-14, and at a first release test RL-10. Write the results file.
8. On a failure: give David this hand action, then follow [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), A Failure at Step 41 or Later, and stop.
    - David: in Mgmt, open the release and press **Stop release**. It asks for your second factor. The test client instance goes back to the previous release by itself.
9. Record every test in the checks file, naming its evidence.
10. Run the secret scan of Execution Sequence item 6. Run the Light BFT. Complete the Step 43 `steps` row with the ledger values in the configuration, and write the BFT record and the Step Receipt, from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md).
11. Explain what was done. Close the step and end with the step report, as Closing a Step of [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) sets out.
