---
title: "a01-reference"
doc-id: "mb-a0973e59"
updated: "2026-12-30"
type: step
aliases: ["mb-a0973e59"]
---
# Step 1 — Orchestrator: Reference

What the Orchestrator does, in order. Agent-facing. Where an item speaks with David, the Orchestrator ends its turn with the question and the Controller puts it to him; where an item needs work on the application, a subagent does it. Fixed values: [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md). Every step it runs follows [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md); every gate follows [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure|Spec: Gate Procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md). The ledger is read and written through `pdlf-sql.sh`, as the configuration sets out.

## 1. Start

1. Check the session was started in a project workspace, `/home/dev-p/claude-workspace/Projects-<name>`, and take the slug from its `.claude/settings.local.json`: the one folder `/mnt/c/dev/dev-{slug}` in `additionalDirectories`. If there is no such workspace or folder: stop, and ask David to start a new session in the project's workspace and run `/pdlf-init` again. From here, write every file of the project through its real path, `/mnt/c/dev/dev-{slug}/...`; a step's paths written as `C:\dev\dev-{slug}\...` mean the same place.
2. Check the ledger answers. If it does not: stop and raise a deviation. The settings of the agents are in "Session settings" of the configuration (test PR-12).

## 2. The resume check

3. Read the `projects` row of the slug. If there is none, the project has no runs: continue at item 6.
4. Read every entry row of the project (`step_number` `02` to `10`) and every `steps` row of each of their runs. Place each run in the resume check of the configuration. For a product, also read Step 49 of the run `mgmt` of `mb-5-mgmt` and Step 48 of the run `app3`.
5. Present every run that can be continued, with the step it would continue at, and every other run that is not finished or retired, with what the resume check reports for it. Ask David to choose a run to continue, a new entry, or to start the project again as a new run. To continue: go to item 12 with that run's step; for an entry row that is not `complete`, go to item 7 with that entry and run name. For a new entry: continue at item 6. To start again: go to section 7.

## 3. Taking an entry

6. Present the entries of the configuration. David chooses exactly one.
7. Before anything is written for the entry, in this order:
   1. The run's name. For a feature or correction (entries 04, 05, 09, 10), ask David for its short name. For the other entries take the name from the configuration. Check it against "Run names". If it is refused, ask for another.
   2. The entry's condition in "Conditions of the entries". If it is not met: tell David what is missing, and stop.
   3. For entries 04, 05, 06, 09 and 10, read the app's commit: `git -C /mnt/c/dev/dev-{slug}/{app} rev-parse HEAD`. It is the record's `start_commit`.
   4. For entries 04 to 10, except Mgmt's first entry: run [[[pdlf:pdlf-library/operating-procedures/sop-health-check|SOP: Health Check]]](C:/pdlf/pdlf-library/operating-procedures/sop-health-check.md) and save its report under the name in the configuration (test PR-02). If any check fails: stop, and present each failure as a deviation.
   5. For entries 04, 05, 06, 09 and 10, run "The baseline suite" of the configuration (test PR-08).
8. Carry out that entry's reference, `a{nn}-reference.md`, with its configuration: its questions to David and the actions only it takes.
9. Write, in this order:
   1. For a correction, its one ticket, as "A correction's ticket" in the configuration sets out.
   2. The entry's `steps` row with the ledger values of the configuration, `status` `in_progress`, holding the entry record in `inputs_used` (test PR-01), and its Light BFT record. If the row is there from an earlier attempt, set it back to `in_progress` and write the record again. For entries 02 and 03, and Mgmt's first entry, write the `projects` row and the entry row in one command, the `projects` row first. A `projects` row that already exists takes David's name, provided the project has no run that is not retired other than this entry's own; otherwise stop and raise a deviation: the project is already in PDLF.
10. For entries 04 to 10, record the entry's tests in its checks file and write its Step Receipt, under the names in "Outputs of an entry point". For entries 02 and 03, form the receipt from the row; Step 11 writes the files. Show David the Step Receipt, then set the row `complete`.
11. Close the entry as Closing a Step of the execution discipline sets out, and go on to item 12 with the route's first step.

## 4. Running the run

12. Take the step the resume check gives. A step outside the run's route is never taken.
13. Check its dependencies in the configuration are `complete` or `skipped`, and every gate before it in the route is passed for the run (test PR-01). If the step is Step 50, also check no other run of the app is active. If the run is waiting: report which wait, and stop. If any other check fails: find out why, and correct what a step before left undone; stop only where the correction is David's to decide.
14. Take the step's task map from the Controller. Then, for each task in turn, prepare its job sheet with the Librarian's extract and the QC's criteria, as Tasks and the Lock of the execution discipline sets out (test PR-15), and have it done: choose the model and effort as "Session settings" of the configuration sets out, and start a subagent for it. When it has ended, have the QC inspect and close the task, then prepare the next job sheet. For the tickets, this is one subagent for each ticket of the group, one after the other. A step already under way without a task map gets its map first, and its unfinished work is the first task.
15. End with the step report, which the Controller gives to David. Then:
    1. **The next step belongs to the same stretch:** the Controller starts a fresh Orchestrator at item 12 with it, without waiting.
    2. **A planned stop is reached:** it is held as At a Planned Stop of the execution discipline sets out, and the session's work ends. The next stretch starts with `/pdlf-init` in a new session.
    3. **The route has no further step:** say the run is finished.

## 5. At a gate

16. Only the Controller offers a gate. When the step's reference reaches its gate, after its gate summary and David's yes, the Controller gives David the command of the configuration for the gate, with the slug, the run and, for `build-verified`, every ticket he approved, and waits until he confirms it ran. No agent runs it or writes to the `gates` table.
17. The Orchestrator reads the `gates` row for the gate and the run. If it is not there and passed: tell David and stop. Otherwise the step continues past its gate (test PR-03).

## 6. Re-running part of a run

Used when a design changes after a gate has passed, so the steps behind the gate must run again. In a correction such a change is not made: it becomes a feature. Steps before the run's first gate (Step 11 and the entry) are never re-run; their foundation is checked with [[[pdlf:pdlf-library/operating-procedures/sop-health-check|SOP: Health Check]]](C:/pdlf/pdlf-library/operating-procedures/sop-health-check.md) instead.

18. Write the `deviations` row: what changed, the options, and David's decision naming the first step to re-run. Nothing below is done without that decision.
19. Give David the reopen command of the configuration for each passed gate at or after the first step to re-run, latest gate first, one at a time. Wait until he confirms each, then read its `gates` row: `reopened_at` must be set.
20. Set every `steps` row of the run from the first step to re-run onwards back to `pending`: write the earlier completion date and receipt path into `notes_for_next_session`, then clear `completed_at`. Never delete a row. Keep the earlier evidence as the execution discipline's A Second Pass sets out.
21. Run the health check on the project and save its report in `pdlf-outputs\a01\`. If any check fails: stop, and present each failure as a deviation.
22. Go to item 12 with the first step to re-run. Each re-run step writes its outputs again; the earlier versions stay in Git history. Each gate is passed again by David at its own step.

## 7. Starting a project again as a new run

Used only when David says a project starts again. Its earlier runs are retired and the project takes a new entry. Nothing in the ledger is deleted: gates, BFT records, deviations and findings stay attached to their `steps` rows.

23. Present every run of the project: its entry, its steps, its passed gates and every unresolved `triage_findings` row of its steps.
24. Save the project library with `pdlf-commit.sh`, and note its last commit, so the earlier material stays readable in Git history.
25. Ask David to confirm the retirement, naming the runs. Nothing below is done without his yes.
26. Write the `deviations` row: the runs retired, the library's last commit and David's decision.
27. For each run not yet retired, give every one of its `steps` rows the retired name, with the statement of the configuration. Read the rows back: none holds the old name.
28. Continue at item 6. David takes entry 03 for a product, because the project library holds the project's material, and entry 08 again for Mgmt.
