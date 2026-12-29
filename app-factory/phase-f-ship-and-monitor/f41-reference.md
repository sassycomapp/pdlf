---
title: "f41-reference"
doc-id: "mb-638f4cb1"
updated: "2026-12-26"
type: step
aliases: ["mb-638f4cb1"]
---
# Step 41 — Release Readiness: Reference

What the agent does at Step 41, in order. Agent-facing. Fixed values: [[[pdlf:app-factory/phase-f-ship-and-monitor/f41-config|Step 41 Configuration]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f41-config.md). The pattern every step follows (search, read, verify, BFT, ledger row, receipt, close, step report) is in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and is not repeated here. Every skill is invoked with the handover material and the context pack, in full ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2).

This step works one feature at a time and resumes where it stopped (Long Steps and Resuming). A second pass after a failure runs every item again, after the earlier pass's evidence has moved to `round-{n}\` (A Second Pass).

## 1. Start

1. Read the entry record. Check the start (PR-01): for a run with tickets, the Step 39 row of every ticket is `complete` and the gate `build-verified` is passed for every ticket, and every `triage_findings` row of the tickets' steps is resolved or `wontfix`. For a Release run, its entry row is `complete`, and so is every correction ticket it has had. If not: stop and raise a deviation. Check the Step 39 receipts match their evidence with `ts_report.py --check` (PR-05).
2. Read every input in the configuration. Check the app is committed and level with GitHub; for Mgmt, `mb-5-mgmt-deploy` too. Work out the release's tag.
3. Open the row. Run the `~/.gstack` check.

## 2. The suite

4. Make the `TEST_` users of the roles of the access matrix and sign each in, as [[[pdlf:pdlf-library/policy-local/pol-testing-and-quality|Policy: Testing and Quality]]](C:/pdlf/pdlf-library/policy-local/pol-testing-and-quality.md), Signing in, sets out: `bash ts_local.sh APP_FOLDER run-hosted ts_signin.py make ROLE...`, then `login`. Where the hosted keys file is missing, first give David the `init-hosted` command of `ts-method` section 3 and wait. Where the app is tested locally, use `run` after the runtime starts.
5. Unless the app is tested locally: name the tables to back up and give David the downloads into `before\`, and wait (configuration, Backups).
6. Run `ts_scan.py` on the app (ST-10). Start the local runtime and check its connections (PR-09); with `tdd`, run the whole suite at Levels 1 and 2 and every release test the test plans name; for Mgmt, its own release tests too; stop the runtime unless the next items use it.
7. Compare the suite with the entry's baseline results, test by test, and write `…-compare.md`. A test that passed then and fails or is missing now is a failure of this run, unless a gate block approved its removal. A test that failed then and fails now still fails the step, and the report says it was there before. A run of entry 02, 03 or 08 has no baseline; say so.

## 3. The app in the browser

8. List every feature and its flows under `## Flows` of `…-flows.md`. For each unfinished feature, give a helper its flows, the screens, spec sheets, roles, address and saved sessions; it runs `/qa-only` with `TEST_` data only, writes each finding with its evidence and severity, fixes nothing and ends. When a session has ended, sign the role in again and continue. Mark the feature finished and record it in the row.
9. For Mgmt, run the registration pages in Firefox and WebKit.
10. After every flow passed and unless the app is tested locally: give David the downloads into `after\`, and wait; compare the two sets (IN-18).

## 4. Security and speed

11. Run the pre-release part of the assessment plan in the threat model with `security-audit-methodology`, and check the threat model covers every trust boundary this release adds or changes (SC-17). Run `/cso` on the whole app.
12. Run the ZAP passive scan as the configuration sets out (SC-18). Nothing else is running.
13. Record the performance baseline with `benchmark` (BR-06).

## 5. The release

14. Compare `anvil.yaml`'s `db_schema` with the previous release tag. A first release sets the full schema. A later one only adds tables and nullable columns; anything else is a failure. Write `## Release {tag}` in the schema migration log: the changes, the migration plan and its rollback, or the line "No table change."
15. Write the release notes in English, French, German, Spanish and Italian, in plain text, from the closed tickets and, for a Release run, from the commits since the previous tag. Say what a user sees; name no internal thing.
16. Write the video list from the requirement indexes.
17. At a first release, run every first-release check. A missing legal text is not a correction: tell David what is missing and wait.

## 6. Verdict

18. Write each failure and finding to `triage_findings`, `source_step` `41`, and to `…-findings.md`. A High or Critical finding, a failing test or a ZAP high or medium alert is a failure. For every other finding, put them to David in one numbered list, each with a recommendation: fix, or leave with his reason (`wontfix`).
19. On a failure, or a finding David says to fix: remove the `TEST_` users and check none remains; write the one correction ticket; move this pass's evidence to `round-{n}\` (the findings file stays); set the Step 41 row `pending`. Where the failure rule's items 5 or 6 apply, carry them out with David first. Say what comes next: Step 35 for the ticket, a group of its own, then Step 41 again.
20. When the pass is clean, mark the findings of earlier rounds resolved.
21. Remove the `TEST_` users and check none remains (`ts_signin.py remove`, then `check`) (IN-18). Stop the local runtime if it runs.
22. Write the readiness report, with the server packages under `## Server packages`. Scan everything the step wrote for secrets.
23. With `wizard`, give David the tag command and wait. Then check the tag points at the release commit and is on GitHub (`git ls-remote --tags origin {tag}`) (PR-06).

## 7. The end

24. Record every test in the checks file, naming its evidence. Run the Full BFT. Complete the Step 41 `steps` row, write the BFT record and the Step Receipt from the [[[pdlf:pdlf-library/templates-local/step-receipt-template|Step Receipt Template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md), with `Release tag:` and `Release commit:`.
25. Explain what was done and what comes next: a product waits for Mgmt's Step 49 and its App 3 run, unless both are done; Mgmt goes to Step 44. Close the step, then end the planned stop, as Closing a Step and At a Planned Stop of [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) set out.
