---
title: "e38-reference"
doc-id: "mb-1c768333"
updated: "2026-12-26"
type: step
aliases: ["mb-1c768333"]
---
# Step 38 — Quality Testing: Reference

What the agent does at Step 38, in order. Agent-facing. Fixed values: [[[pdlf:app-factory/phase-e-build-and-verify/e38-config|Step 38 Configuration]]](C:/pdlf/app-factory/phase-e-build-and-verify/e38-config.md). The pattern every step follows, the ticket run, its stops, its helpers and its resuming are in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and are not repeated here. Skill invocation: [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.

After each numbered item, and at each stop, record the item in the row's `notes_for_next_session`.

1. Check Step 37 of the ticket is `complete` or `skipped` (test PR-01). If not: stop and raise a deviation. Open the row. Check the app is committed and level with GitHub; if it is not, stop. Read the ticket and every input in the configuration.
2. Prove the write access to `~/.gstack` ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.8).
3. List the flows to run, as the configuration's "The flows run" sets, under `## Flows run` of the findings file.
4. Make the `TEST_` users of the roles the flows use and sign each in, with the commands of Step 1's configuration. On hosted App 1: `bash ts_local.sh APP_FOLDER run-hosted ts_signin.py make ROLE...`, then `... run-hosted ts_signin.py login ROLE --url URL --state FILE` for each role. Where the flows run on the local runtime, start it and use `run` in place of `run-hosted`; the commands `login` prints load each session.
5. Give a helper the ticket, the screens, the spec sheets, the flow list, the standards, the address and the saved sessions. It runs `/qa-only` on every action and flow listed, with `TEST_` data only, and checks that each gives its stated result, that each role reaches only its own forms, that the console shows no error and that only approved hosts are contacted. When the ticket touches payments, it takes a successful, a declined and an authentication-required test payment through, in test mode. It then runs `benchmark` on each page of the ticket's forms. It writes every finding, with its evidence and severity, or the clean pass, in the findings file, writes the speed results, fixes nothing, and ends. When a session has ended, sign the role in again and continue.
6. Remove the `TEST_` rows and users (`ts_signin.py remove`) and check that none remains (IN-18).
7. Write each finding to `triage_findings`, `source_step` `38`, `triage_label` `needs-triage`, with its test ID and evidence. Run `mb-sentinel-review` for Step 38 on the findings. A Flag or Escalate is recorded with its label and carried to Step 39. Check the review's row exists (PR-04).
8. Stop the local runtime if it was started. Record every test in the checks file, naming its evidence. Run the Full BFT.
9. Copy the outputs to `pdlf-outputs\e38\`, scan for secrets, complete the Step 38 `steps` row, write the BFT record and the Step Receipt from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md), and go straight on to Step 38A.

## A ticket outside the app

For a ticket of `mb-5-mgmt-deploy`: items 1 and 7 to 9, and in place of items 2 to 6 the helper runs every job of the runner from the committed code, as the configuration sets, and writes the findings file.

## In a fix round

When Step 39 sets this step's row back to `pending`: run the ticket's own actions and flows only, and `benchmark` on the pages of the forms the round changed. The `TEST_` users are made again and removed again. The findings file gains a section `## Round {n}`, `{n}` being the number of this pass, as Step 39 gives it; nothing above it is changed. Each finding of an earlier pass is stated there as gone or still there.
