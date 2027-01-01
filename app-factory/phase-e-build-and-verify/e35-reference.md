---
title: "e35-reference"
doc-id: "mb-a32fbe97"
updated: "2027-01-01"
type: step
aliases: ["mb-a32fbe97"]
---
# Step 35 — Build Tickets: Reference

What the agent does at Step 35, in order. Agent-facing. The step runs once for each ticket. Fixed values: [[[pdlf:app-factory/phase-e-build-and-verify/e35-config|Step 35 Configuration]]](C:/pdlf/app-factory/phase-e-build-and-verify/e35-config.md). The pattern every step follows, its stops and its resuming are in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and are not repeated here. Skill invocation: [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2. The method for forms is [[[default:docs-platform/mo-ui-production|UI Production Method]]](C:/dev/project-library-global/docs-platform/mo-ui-production.md) section 4.

Each activity has a number and a name. After each one, record its number and name in the row's `notes_for_next_session`. "The report" is the ticket's report, whose headings the configuration sets.

**A failure or finding is corrected where the activity says so, in one way:** find its cause with `diagnosing-bugs`; write a test that fails; correct the code, never the test; run the ticket's tests at Levels 0 to 2; set `resolved_at`, `resolved_by` and `resolution_note` of its `triage_findings` row. What the correction changed is looked at again, and nothing else.

## 1. Prepare

1. **Start check.** Check the start of the configuration (test PR-01). If it is not met: stop and raise a deviation. Open the row as `in_progress`. Read the ticket and every input in the configuration; for a correction, also the diagnosis. Check that the ticket, its screens, the feature folder, the application schema and the access matrix agree, and write `## Start check`. Correct what only needs correcting. Stop only for a disagreement David must decide: a change to an approved screen requirement, or to what the app does. A new table, screen or module stops the step ([[[pdlf:pdlf-library/specifications-local/spec-gate-procedure|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md), A Change After a Gate). Prove that `~/.gstack` can be written ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.8).
2. **Access rules.** Confirm each server function the ticket names in `access-matrix.yaml`, before its first test. A function that is missing is added with its rule, recorded as a finding and listed for the gate block. A new server function in a planned module follows the table of Spec: Gate Procedure.

## 2. Build

3. **Server code.** Start the local runtime yourself, with the command of Step 1's configuration. Write each behaviour's test first with `tdd`, then fill its stub with `server-code`, `client-modules` and `data-models`, inside the module `scaffold-spec.md` sets, and with `codebase-design`. For a correction, the first test is one that shows the fault (LG-07). Level 1 tests the pure logic alone. Build and test the ticket's security criteria with `secure-software-engineering`. Every webhook stores its raw payload in the client's storage and an index row in the Data Tables, and acts once for each transaction id. Every outbound call retries with growing waits when it is refused for speed. Every change of state of a lifecycle has its test. Change an app setting only through `anvil-yaml`. Run Level 0 (`anvil --json validate .`, `ts_scan.py`), Level 1 and Level 2 for the ticket; correct each failure at once.
4. **Forms.** Run `mb-form-builder` for the ticket's forms. Clear the ticket's items on the rework list, and remove the modules the disposition list marks remove for this ticket. Where a form of the ticket is a public page or part of the checkout, write its Playwright tests in the app's `tests\browser\`, as `ts-method` section 3, "Browsers", sets. Run Level 0.
5. **First save.** Scan for secrets with `gitleaks` and save the app. The wiring is later compared with this commit. A ticket without forms has no activities 4, 5 and 6.
6. **Wiring.** With `client-forms`, fill every empty event handler of the ticket's forms so that it does what the form's spec sheet states and calls the server functions it names. Change handler bodies only. Where a handler cannot do what its spec sheet states, find out which of the two is wrong and correct that one; a change to an approved screen requirement is David's. Run Levels 0 to 2 for the ticket; correct each failure at once.

## 3. Test wider and tidy

7. **Wider tests.** With `tdd`, add at Levels 1 and 2 every edge-case, integration and security test the test plan names for the ticket, and run them. Correct each failure at once.
8. **Test audit.** Run `test-audit` on the ticket's test files. Decide each weak or duplicate test yourself: strengthen it, merge it or remove it, and make no test easier to pass (PR-07). List each one, with what was done, for the gate block. David's yes at the gate is the recorded approval.
9. **Architecture scan.** Only when the ticket added or changed a module, as "When the scan runs" of the configuration sets; otherwise say so in the report. Make the code graph with `graphify`. Run `improve-codebase-architecture` with its fixed answers, against the modules and seams of `scaffold-spec.md`. It changes nothing (ST-10). Decide each finding by "A clear improvement" and write `## Scan and improvements`.
10. **Improvements.** Make each improvement marked `apply`, and nothing else, with `codebase-design` and the Anvil skill for the code it touches. One that needs a test changed is undone and reported `not done`, with the reason.
11. **Whole suite.** Run `anvil --json validate .`, `ts_scan.py` and the whole suite (PR-08). Correct each failure at once and run the suite again. Stop the local runtime.
12. **Second save.** Scan for secrets with `gitleaks` and save the app. Everything from here on is reviewed and tested from saved code.
13. **Package check.** Only when the packages changed, as "When the package check runs" of the configuration sets; otherwise say so in the report. Run `pip-audit` and `/cso --supply-chain` and save both reports. Ask David for Anvil's report, with these words and the app's folder filled in, and go on meanwhile: "In the Anvil editor, open `{app}`, then its server environment settings (the Python version and packages page). Copy the whole package security report shown there and paste it here. If none is shown, say so." Compare his report with that of `pip-audit` (ST-13). Write each difference and each vulnerability to `## Packages` and to `triage_findings`; they are decided in activity 23.

## 4. Review the code

Activities 14 to 16 change no file of the app. Their findings are corrected together in activity 17.

14. **Code review.** Take the commit to compare with from the configuration, and write it and the commit reviewed under `## Reviews`. Run `code-review` with its fixed answers. In its specification part, check also that each form and spec sheet matches its screen requirement, and that the wiring changed only handler bodies since the commit of activity 5 (DC-13). Write both reports under `## Reviews`.
15. **Security check.** Run `bandit`, and `/cso --diff` on the change with the ticket, the screens and the standards, and save the audit report. An audit that is not complete is a failed check.
16. **Sentinel.** Start the QC with the message `SENTINEL {slug} {run} 35 {ticket}`; it carries out `mb-sentinel-review`. Record its result and label, and check that its `triage_findings` row exists (PR-04).
17. **Corrections from the reviews.** Record each finding in `triage_findings` with its test ID and evidence, and list it under `## Findings`; with none, write the clean-pass statement. Start the local runtime and correct them all. Look at each changed part again with the review that found the fault. Stop the runtime, scan for secrets and save the app. A finding only David can decide waits for the group review.

## 5. Try it in the browser

One pass, with one set of test users, on hosted App 1 from the saved code. Activities 19 to 21 change no file of the app. Their findings are corrected together in activity 23.

18. **Test users.** Check that hosted App 1 shows the saved code. Make the `TEST_` users of the roles the views and flows use and sign each in, as "Signing in" of the configuration sets. Where the hosted keys file is missing, give David the `init-hosted` command of `ts-method` section 3 first, with the app folder filled in, and wait until he confirms. Start the browser with the command of Step 1's configuration. List the flows under `## Browser`, as "The flows run" of the configuration sets.
19. **Design review.** With `browse`, open each form of the ticket in every view of the configuration, save the pictures and check each form for what the configuration names.
20. **Quality testing.** Run `/qa-only` on every action and flow listed, at desktop and phone width, with `TEST_` data only. Check that each gives its stated result, that each role reaches only its own forms, that the console shows no error and that only approved hosts are contacted. When the ticket touches payments, take a successful, a declined and an authentication-required test payment through, in test mode.
21. **Speed.** Run `benchmark` on each page of the ticket's forms and write `## Speed`.
22. **Clean-up.** Remove the `TEST_` rows and users and check that none remains (IN-18). Stop the browser.

## 6. Correct and finish

23. **Triage and corrections.** Record each finding of activities 13 and 18 to 22 in `triage_findings` and under `## Findings`. Run `triage` on every open finding of the ticket and decide each as "Which findings are fixed" of the configuration sets. Put every decision that is David's to him in one numbered list, each with a recommendation, and correct the others meanwhile. A declined finding is labelled `wontfix` with its reason in `resolution_note`. Start the local runtime, correct them all, stop the runtime, scan for secrets and save the app. Then look again at what changed: changed code with `code-review` and `/cso --diff`, a changed form in its views with a new picture, a corrected flow in the browser, with test users made for it and removed after it. Repeat for every finding still there.
24. **Final suite.** When the app changed after activity 11, start the local runtime, run the whole suite again (PR-08) and stop the runtime. A failure goes back to activity 23. When nothing changed, the result of activity 11 stands.
25. **Final checks.** Check that:
    - every row of `triage_findings` for the ticket is resolved, or `wontfix` with its reason (PR-04), and every fixed finding has its test (LG-07);
    - no test in `tests\` was made easier to pass since the commit to compare with (PR-07);
    - no `TEST_` user remains: `bash ts_local.sh APP_FOLDER run-hosted ts_signin.py check` (IN-18);
    - every form of the ticket has its picture as it now stands;
    - the app is saved and level with GitHub, and holds no secret (PR-06).
26. **Report and receipt.** Write this ticket's part of the gate block, with every list filled in. Record every test in the checks file, naming its evidence. Run the Full BFT. Copy the outputs to `pdlf-outputs\e35\` and scan them for secrets. Write the BFT record and the Step Receipt from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md), with the line `App commit:` (`git rev-parse HEAD` in the app), and `Deploy commit:` where `mb-5-mgmt-deploy` exists. Run `ts_report.py --check` on the receipt (PR-05).
27. **Inspection and lock.** Finish the ticket in the lock; the QC inspects and locks it, as One Step, One Claude, One Lock of the execution discipline sets out. Write `Ready for the group review` as the first line of the row's `notes_for_next_session`; the row stays `in_progress`. Write the session page, update the devlog and save the project library. Go on to activity 1 of the next ticket of the group. After the last one, go on to activity 28.

## 7. The group review

Held once for the whole group, when every ticket of it is ready.

28. **Group review.** When the app changed after the final suite of the group's last ticket, run the whole suite once more; a failure goes back to activity 23 of the ticket whose code causes it, with a new round of that ticket. Put the gate block together from the reports of the group and show it. At the group with the sign-in ticket, show David's account list above it. For Mgmt after launch, first open the visible browser for him, as "For Mgmt" of the configuration sets. Ask: "Pass this gate? (yes / no / yes except ticket {nn})".
29. **Gate.** For the tickets he approves: give him `bash /mnt/c/mybizz/scripts/pdlf-gate.sh {slug} build-verified {run} {ticket} {ticket} ...`, naming each of them, and wait until he says it ran. Never run it and never write to `gates`. Read the rows and check that each is passed; if one is not, tell him which. For each ticket he does not approve: record his words under `## David's answer` and in `blockers`, set the row `blocked`, and write each thing he names as wrong to `triage_findings`. Then set the row `in_progress`, give `pdlf-task.py start` for the ticket, which begins a new round, move the earlier evidence as A Second Pass of the execution discipline sets out, and go to activity 23. The report stays and gains a section for the round. When it is ready again, offer the gate again for that ticket. A change to what the app does follows A Change After a Gate of the gate procedure.
30. **Close the tickets.** For each approved ticket: add `## Closed` to the ticket, with the date, the gate and the app's commit; mark its items in `rework.md` cleared; record PR-03 and BR-09 in the checks file and bring the receipt's table level with it; complete the Step 35 `steps` row. When every ticket of the group has passed, end the planned stop as At a Planned Stop of the execution discipline sets out, and name what comes next: the next group, or Step 41 when every ticket of the run has passed.

## 8. A ticket outside the app

For a ticket of `mb-5-mgmt-deploy`, the same activities apply in that repository, with the checks the configuration's table sets. Activities 2, 4 to 6, 18, 19, 21 and 22 are not carried out. No Anvil runtime is started. In activity 20, every job of the runner is run from the committed code.
