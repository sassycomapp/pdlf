---
title: "e35-reference"
doc-id: "mb-a32fbe97"
updated: "2026-12-26"
---
# Step 35 — Build: Reference

What the agent does at Step 35, in order. Agent-facing. Fixed values: [[[pdlf:app-factory/phase-e-build-and-verify/e35-config|Step 35 Configuration]]](C:/pdlf/app-factory/phase-e-build-and-verify/e35-config.md). The pattern every step follows, the ticket run, its stops, its helpers and its resuming are in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and are not repeated here. Skill invocation: [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2. The per-ticket method is [[[default:docs-platform/mo-ui-production|UI Production Method]]](C:/dev/project-library-global/docs-platform/mo-ui-production.md) section 4.

After each numbered item, and at each stop, record the item in the row's `notes_for_next_session`.

## 1. Start

1. Check the start of the configuration (test PR-01). If it is not met: stop and raise a deviation. Open the row as `in_progress`. Read the ticket and every input in the configuration; for a correction, also the diagnosis. A helper then checks that the ticket, its screens, the feature folder, the application schema and the access matrix agree, and writes `## Start check`. Correct what only needs correcting. Stop only for a disagreement David must decide: a change to an approved screen requirement, or to what the app does. A new table, screen or module stops the step ([[[pdlf:pdlf-library/specifications-local/spec-gate-procedure|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md), A Change After a Gate).

## 2. Server code

2. **The access rules first.** Confirm each server function the ticket names in `access-matrix.yaml`, before its first test. A function that is missing is added with its rule, recorded as a finding, and listed under `## For the gate block`. A new server function in a planned module follows the table of Spec: Gate Procedure.

   Start the local runtime yourself, outside the sandbox, with David's approval of the command.

   Write each behaviour's test first with `tdd`, then fill its stub with `server-code`, `client-modules` and `data-models`, inside the module `scaffold-spec.md` sets. For a correction, the first test is one that shows the fault (LG-07). Level 1 tests the pure logic alone. Build and test the ticket's security criteria with `secure-software-engineering`. Every webhook stores its raw payload in the client's storage and an index row in the Data Tables, and acts once for each transaction id. Every outbound call retries with growing waits when it is refused for speed. Every change of state of a lifecycle has its test. Change an app setting only through `anvil-yaml`.

   Run Level 0 (`anvil --json validate .`, `ts_scan.py`), Level 1 and Level 2. On a failure, find its root cause with `diagnosing-bugs`, fix it and run the level again.

## 3. Forms, rework and review

3. Run `mb-form-builder` for the ticket's forms. Clear the ticket's items on the rework list, and remove the modules the disposition list marks remove for this ticket. Where a form of the ticket is a public page or part of the checkout, write its Playwright tests in the app's `tests\browser\`, as `ts-method` section 3, "Browsers", sets; Step 42A, or Step 41 for Mgmt, runs them in Firefox and WebKit. Run Levels 0 to 2 again.
4. A helper reviews the server code and the forms with their spec sheets against the screens, the feature folder and the standards, and writes `## Code and forms review`. Correct each finding and run Levels 0 to 2 again. Scan for secrets with `gitleaks`.

## 4. Stop 1

Give David the Stop 1 list of the configuration, with every name filled in, and wait.

- When he answers "change" for a form: correct `screens.md` and the form, then run Levels 0 to 2 again, scan for secrets, and give him the list again with that form. A shared screen follows its own rule: its change is global, and only the changed form goes back to him. A new table or screen stops the step.
- Record each answer in `## The look`, with the commit he looked at.
- When he says done: check in Git which parts were done, as the configuration's resume table sets.

## 5. Wiring, Level 3 and Sentinel

5. **Wiring.** A helper reviews Anvil's agent's commit. Success means only handler bodies changed, each as its spec sheet states; it writes `## Wiring review`. A change beyond handler bodies goes back to Anvil's agent as a correction prompt: give David items 3 to 5 of the list again. Then run Levels 0 to 2.

   **Level 3.** Make the `TEST_` users of the roles the flows use, and sign each in with `ts_signin.py`, on hosted App 1 (the address in `ts-config.yaml`, `signin_addresses.hosted_app1`), through `bash ts_local.sh {app folder} run-hosted ts_signin.py ...`. Where the hosted keys file is missing, give David the `init-hosted` command of `ts-method` section 3 first, with the app folder filled in, and wait until he confirms. Run every flow of the ticket, and every action in its spec sheets, in `browse`, at desktop and phone width, each role seeing only its own forms. Until the sign-in form exists, run the flows signed out. Then remove the `TEST_` rows and users and check that none remains (IN-18). Once the gate `production-released` is passed for the run `mgmt`, run Level 3 on the local runtime instead, as the configuration's "For Mgmt" table sets. Run `run-hosted ts_signin.py remove` before any `ts_local.sh start` while hosted `TEST_` users exist. Write the browser report.

   A failure is corrected at once, its cause found first, and recorded as resolved. A handler body is corrected by Claude Code. A corrected flow is run again on the local runtime, and Step 38 runs it on hosted App 1 from the committed code. A form whose look changes after David's answer is marked "see again" in `## The look`.

   **Sentinel.** Run `mb-sentinel-review` for Step 35 on the ticket's code. A Flag or Escalate is recorded with its label and corrected now, or carried to Step 39 under `## For the gate block`. Check the review's `triage_findings` row exists (PR-04).

## 6. The end

6. Stop the local runtime. Record every test in the checks file, naming its evidence. Write `## Choices` and `## For the gate block`. Run the Full BFT.
7. Copy the outputs to `pdlf-outputs\e35\`, scan for secrets, complete the Step 35 `steps` row, write the BFT record and the Step Receipt from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md), and go straight on to Step 35A.

## 7. A ticket outside the app

For a ticket of `mb-5-mgmt-deploy`, items 1, 2, 4, 6 and 7 apply in that repository, with the levels the configuration's table sets, and the Sentinel part of item 5. No Anvil runtime is started. Item 3, the wiring and the browser are not carried out. Stop 1 is items 1 and 6 of the list.

## 8. In a fix round

When Step 39 sets this step's row back to `pending`: write a test that fails for each finding, then fix it, with handler bodies corrected by Claude Code, and run Levels 0 to 2. A form whose look changes is marked "see again". There is no Stop 1, no Level 3 and no commit here: the round's one commit is Step 39's, and Step 38 runs the ticket's actions and flows again. The review notes gain a section for the round.
