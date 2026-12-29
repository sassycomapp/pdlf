---
title: "f44-reference"
doc-id: "mb-ac475804"
updated: "2026-12-26"
type: step
aliases: ["mb-ac475804"]
---
# Step 44 — Release: Reference

What the agent does at Step 44, in order. Agent-facing. Fixed values: [[[pdlf:app-factory/phase-f-ship-and-monitor/f44-config|Step 44 Configuration]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f44-config.md). The pattern every step follows (search, read, verify, BFT, ledger row, receipt, close, step report) is in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and is not repeated here. The gate ceremony is in [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md) and is not repeated here. A failure at any item below follows [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), A Failure at Step 41 or Later.

1. Read the entry record and the ledger row of the step before this one in the run's route: Step 52 for a product, Step 41 for Mgmt. Check it is complete or skipped (test PR-01). If not: stop and raise a deviation.
2. Carry forward every input notice to this step's receipt, and read every input in the configuration.
3. Check `triage_findings` has no open finding for the run. If it has: stop and present them to David.
4. Run `ts_report.py --check` on the receipt of every input step (test PR-05). On a failure: correct it at its source.
5. For Mgmt, before the gate:
    - Request `https://media.mybizz.live/help/en/{video_key}.mp4` for every video on the list of Step 41; each answers. A missing video is made by the film pipeline: tell David which, and wait.
    - Read the release's section of the migration log: it says "No table change.", or every change it lists is an addition of a table or a column.
6. Run the Full BFT for the gate. Set the step's row `in_progress`, present the gate summary block of the run's app and ask David: "Pass this gate?"
7. On no: record the blocker, set the step's `status` to `blocked`, stop.
8. On yes: give David the command that records his approval, `bash /mnt/c/mybizz/scripts/pdlf-gate.sh {slug} production-released {run}`, and wait until he confirms it ran. Never run it and never write to the `gates` table. Read the `gates` row; if it is not passed, stop. Record PR-03.
9. For a product, release the image through Mgmt. Give David these hand actions, then wait for what the screen shows:
    - David: in Mgmt, open the release and press **Start rollout**. Confirm the smoke test passed (Step 43), choose now or a start time, and give your second factor.
    - David: each stage takes about 30 minutes to check. Come back and tell the agent what the release's screen shows: completed, or rolled back.
    - A rollout that outlasts the session is recorded in the row's `notes_for_next_session`, and the step resumes here. Mgmt sends the release notes to clients itself.
10. For Mgmt, publish the tag of Step 41. Search `anvil-docs\` for the current names of the buttons before giving them.
    - David: in the Anvil editor of `mb-5-mgmt`, open the environments of the app, set the live environment to the published version of the tag `{version}`, not to `master`, and confirm.
    - Then check the live Mgmt with a smoke test that reads and changes nothing: `https://mgmt.mybizz.live/_/api/status` answers, the public pages load signed out, and David signs in, opens the dashboard and changes nothing.
11. For a product, complete the rows of every covered waiting run, as the configuration sets out.
12. Write the release record. Record every test in the checks file, naming its evidence.
13. Run the secret scan of Execution Sequence item 6. Complete the Step 44 `steps` row with the ledger values in the configuration, and write the Full BFT record and the Step Receipt, from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md).
14. Explain what was done. Close the step, then end the planned stop, as Closing a Step and At a Planned Stop of [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) set out.
