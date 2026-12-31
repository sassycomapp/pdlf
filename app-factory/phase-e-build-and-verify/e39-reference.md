---
title: "e39-reference"
doc-id: "mb-43a89cf2"
updated: "2027-01-01"
type: step
aliases: ["mb-43a89cf2"]
---
# Step 39 — Triage: Reference

What the agent does at Step 39, in order. Agent-facing. Fixed values: [[[pdlf:app-factory/phase-e-build-and-verify/e39-config|Step 39 Configuration]]](C:/pdlf/app-factory/phase-e-build-and-verify/e39-config.md). The pattern every step follows, the ticket run, its stops, its reviews and its resuming are in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and are not repeated here. Skill invocation: [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.

After each numbered item, and at each stop, record the item in the row's `notes_for_next_session`. The gate ceremony is in [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md) and is not repeated here.

## 1. Start

1. Check Step 38A of the ticket is `complete` or `skipped` (test PR-01). If not: stop and raise a deviation. Open the row. Read the ticket and every input in the configuration.

## 2. Triage

2. Run `triage` on every open finding of the ticket, from Steps 35 to 38A. Write each category and label to `triage_findings` and the triage record, and decide each as the configuration's "Which findings are fixed" sets. Put every decision that is David's to him in one numbered list, each with a recommendation, and correct the other findings meanwhile. A declined finding is labelled `wontfix` with its reason in `resolution_note`.
3. When a finding is to be fixed, carry out the fix round, section 3. When none is, go to section 4.

## 3. The fix round

4. Record `fix round, pass {n}` in the row's `notes_for_next_session`; this row stays `in_progress`. For each finding to be fixed, find its root cause with `diagnosing-bugs` and write it under `## Fix round {n}`.
5. Move the files of the earlier pass to `round-{n-1}\`, as the configuration's table sets, receipts included. Then set the `steps` rows of Steps 35, 35A, 36, 37, 38 and 38A of the ticket back to `pending`.
6. Run Step 35, by "In a fix round" of [[[pdlf:app-factory/phase-e-build-and-verify/e35-reference|Step 35 Reference]]](C:/pdlf/app-factory/phase-e-build-and-verify/e35-reference.md): a failing test for each fix, then the fix. Then Step 35A, by "In a fix round" of [[[pdlf:app-factory/phase-e-build-and-verify/e35a-reference|Step 35A Reference]]](C:/pdlf/app-factory/phase-e-build-and-verify/e35a-reference.md).
7. Scan for secrets and save the repository with the round's command. Nothing is reviewed or tested on hosted App 1 before this.
8. Run Steps 36, 37, 38 and 38A in turn, each by its own "In a fix round".
9. For each finding the rerun shows gone, set `resolved_at`, `resolved_by` and `resolution_note` in `triage_findings`. Then go back to item 2 for every new finding and every finding still there.

## 4. Checks

10. Check every row of `triage_findings` for the ticket is resolved, or `wontfix` with its reason (PR-04), and every fixed finding has its test (LG-07).
11. Start the local runtime; run the whole suite (PR-08); stop the runtime. A failure is a finding, `source_step` `39`: go back to item 2.
12. Compare `tests\` with the commit the configuration names (PR-07). Every test strengthened, merged or removed as a duplicate goes on the gate block. A test made easier to pass is put right, and the suite run again.
13. Run `ts_report.py --check` on the receipts of Steps 35 to 38A of the ticket (PR-05). A receipt that does not match its evidence is written again from the evidence; a difference that remains is a finding.
14. Check no `TEST_` user remains: `bash ts_local.sh APP_FOLDER run-hosted ts_signin.py check` (IN-18). If one remains, run `remove` and check again.
15. Check every form of the ticket has its picture of Step 36 as it now stands, and no finding is open on it. A form changed since its last picture goes back through Step 36's "In a fix round".
16. Check the app is saved and level with GitHub, and every step row of the ticket from 35 to 38A is `complete` or `skipped`. Run the Full BFT for the gate. Write this ticket's part of the gate block into the triage record, with every list filled in. Write `Ready for the group review` as the first line of the row's `notes_for_next_session`; the row stays `in_progress`. Then the ticket is finished, inspected and locked by the QC, as One Step, One Claude, One Lock of the execution discipline sets out.

## 5. The group review

Held by Claude, when Step 39 of every ticket of the group is ready.

17. For a group of more than one ticket, start the local runtime and run the whole suite once more on the code as it now stands (PR-08); stop the runtime. A failure goes back to item 2 for the ticket whose code causes it: `pdlf-task.py start` begins a new round of that ticket, and the QC locks it again.
18. Put the gate block together from the triage records of the group and show it. At the group with the sign-in ticket, show David's account list above it. For Mgmt after launch, first open the visible browser for him: start the runtime, run `ts_signin.py make ROLE` and `ts_signin.py login ROLE --url http://localhost:3030` through `bash ts_local.sh APP_FOLDER run`, then, through `bash ts_local.sh APP_FOLDER browse`, the `goto`, `cookie-import` and `goto` that `login` prints, and `handoff "Try the feature, then answer in Claude"`. After his answer run `browse stop`, `ts_signin.py remove` and `bash ts_local.sh APP_FOLDER stop`. Ask: "Pass this gate? (yes / no / yes except ticket {nn})".
19. For each ticket he does not approve: record his words under `## David's answer` and in `blockers`, set the row `blocked`, and write each thing he names as wrong to `triage_findings`, `source_step` `39`. Then set the row `in_progress` and give `pdlf-task.py start` for the ticket, which begins a new round at item 2. When it is ready again, offer the gate again for that ticket. A change to what the app does follows A Change After a Gate of the gate procedure.
20. For the tickets he approves: give him `bash /mnt/c/mybizz/scripts/pdlf-gate.sh {slug} build-verified {run} {ticket} {ticket} ...`, naming each of them, and wait until he says it ran. Never run it and never write to `gates`. Read the rows and check each is passed; if one is not, tell him which. Record PR-03 and BR-09 for each ticket.

## 6. The end

21. For each approved ticket, add `## Closed` to the ticket: the date, the gate and the app's commit. Mark the ticket's items in `rework.md` cleared. No step-folder copy of an earlier step is changed.
22. For each, record every test in the checks file, naming its evidence. Copy the outputs to `pdlf-outputs\e39\`, scan for secrets, complete the Step 39 `steps` row, write the Full BFT record and the Step Receipt from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md), with the line `App commit:` (`git rev-parse HEAD` in the app), and `Deploy commit:` where `mb-5-mgmt-deploy` exists.
23. When every ticket of the group has passed, end the planned stop as At a Planned Stop of the execution discipline sets out, and name what comes next: the next group, or Step 41 when every ticket of the run has passed.
