---
title: "e39-reference"
doc-id: "mb-43a89cf2"
updated: "2026-12-26"
---
# Step 39 — Triage: Reference

What the agent does at Step 39, in order. Agent-facing. Fixed values: [[[pdlf:app-factory/phase-e-build-and-verify/e39-config|Step 39 Configuration]]](C:/pdlf/app-factory/phase-e-build-and-verify/e39-config.md). The pattern every step follows, the ticket run, its stops, its helpers and its resuming are in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and are not repeated here. Skill invocation: [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.

After each numbered item, and at each stop, record the item in the row's `notes_for_next_session`. The gate ceremony is in [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md) and is not repeated here.

## 1. Start

1. Check Step 38A of the ticket is `complete` or `skipped` (test PR-01). If not: stop and raise a deviation. Open the row. Read the ticket and every input in the configuration.

## 2. Triage

2. Run `triage` on every open finding of the ticket, from Steps 35 to 38A. Write each category and label to `triage_findings` and the triage record, and decide each as the configuration's "Which findings are fixed" sets. Put every decision that is David's to him in one numbered list, each with a recommendation, and wait. A declined finding is labelled `wontfix` with its reason in `resolution_note`.
3. When a finding is to be fixed, carry out the fix round, section 3. When none is, go to section 4.

## 3. The fix round

4. Record `fix round, pass {n}` in the row's `notes_for_next_session`; this row stays `in_progress`. For each finding to be fixed, find its root cause with `diagnosing-bugs` and write it under `## Fix round {n}`.
5. Move the files of the earlier pass to `round-{n-1}\`, as the configuration's table sets, receipts included. Then set the `steps` rows of Steps 35, 35A, 36, 37, 38 and 38A of the ticket back to `pending`.
6. Run Step 35, by "In a fix round" of [[[pdlf:app-factory/phase-e-build-and-verify/e35-reference|Step 35 Reference]]](C:/pdlf/app-factory/phase-e-build-and-verify/e35-reference.md): a failing test for each fix, then the fix. Then Step 35A, by "In a fix round" of [[[pdlf:app-factory/phase-e-build-and-verify/e35a-reference|Step 35A Reference]]](C:/pdlf/app-factory/phase-e-build-and-verify/e35a-reference.md).
7. Scan for secrets, give David the round's commit command, and wait. Check the repository is committed and level with GitHub. Nothing is reviewed or tested on hosted App 1 before this.
8. Run Steps 36, 37, 38 and 38A in turn, each by its own "In a fix round".
9. For each finding the rerun shows gone, set `resolved_at`, `resolved_by` and `resolution_note` in `triage_findings`. Then go back to item 2 for every new finding and every finding still there. A finding still there after the second fix round goes to David.

## 4. Checks

10. Check every row of `triage_findings` for the ticket is resolved, or `wontfix` with its reason (PR-04), and every fixed finding has its test (LG-07).
11. Start the local runtime, outside the sandbox, with David's approval of the command; run the whole suite (PR-08); stop the runtime. A failure is a finding, `source_step` `39`: go back to item 2.
12. Compare `tests\` with the commit the configuration names (PR-07). Every test strengthened, merged or removed as a duplicate goes on the gate block. A test made easier to pass is put right, and the suite run again.
13. Run `ts_report.py --check` on the receipts of Steps 35 to 38A of the ticket (PR-05). A receipt that does not match its evidence is written again from the evidence; a difference that remains is a finding.
14. Check no `TEST_` user remains: `bash ts_local.sh APP_FOLDER run-hosted ts_signin.py check`, outside the sandbox, with David's approval (IN-18). If one remains, run `remove` and check again.
15. Check the forms. List every form of the ticket. Compare each with the commit David looked at in `## The look` (`git diff` on its files); a form that changed is marked "see again". Do not offer the gate while a form has no "right", or is marked "see again" and is not on the gate block.

## 5. The gate

16. Check the app is committed and level with GitHub, and every step row of the ticket from 35 to 38A is `complete` or `skipped`. Run the Full BFT for the gate.
17. Write the gate block into the triage record and show it, with every list filled in. At the sign-in ticket, show David's account list above it. For each form marked "see again", ask him to open it in the Anvil editor before he answers. For Mgmt after launch, first open the visible browser for him, outside the sandbox: start the runtime, run `ts_signin.py make ROLE` and `ts_signin.py login ROLE --url http://localhost:3030` through `bash ts_local.sh APP_FOLDER run`, then, with `BROWSE_STATE_FILE=/tmp/mybizz-runtime/{app folder}/signin/browse.json`, run the `goto`, `cookie-import` and `goto` that `login` prints, and `browse handoff "Try the feature, then answer in Claude"`. After his answer run `browse stop`, `ts_signin.py remove` and `bash ts_local.sh APP_FOLDER stop`. The row stays `in_progress`. Ask: "Pass this gate? (yes/no)".
18. On no: record his words under `## David's answer` and in `blockers`, set the row `blocked`, and stop. The ticket stays open, its rework items stay, and no commit is recorded. When the run resumes, show the blocker and the gate block again. Anything he names as wrong is written to `triage_findings`, `source_step` `39`; set the row `in_progress` and go back to item 2. A change to what the app does follows A Change After a Gate of the gate procedure.
19. On yes: give him `bash /mnt/c/mybizz/scripts/pdlf-gate.sh {slug} build-verified {run} {ticket}` and wait until he says it ran. Never run it and never write to `gates`. Read the row and check it is passed for this ticket; if not, stop. Record PR-03 and BR-09.

## 6. The end

20. Add `## Closed` to the ticket: the date, the gate and the app's commit. Mark the ticket's items in `rework.md` cleared. No step-folder copy of an earlier step is changed.
21. Record every test in the checks file, naming its evidence. Copy the outputs to `pdlf-outputs\e39\`, scan for secrets, complete the Step 39 `steps` row, write the Full BFT record and the Step Receipt from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md), with the line `App commit:` (`git rev-parse HEAD` in the app), and `Deploy commit:` where `mb-5-mgmt-deploy` exists.
22. Explain what was done, show the receipt, and name the next ticket, or Step 41 when every ticket has passed. Stop and ask David to run `/mb-close-out`. The next ticket starts in a new session.
