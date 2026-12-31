---
name: pdlf-init
description: Runs PDLF's Step 1 for one Mybizz project. Finds where the run stands, takes a new entry, and opens each step of the run in order. Carried out by the Orchestrator, whom the Controller starts when the developer says to start or continue a run, or types /pdlf-init in a session of the project's workspace. Explicit invocation only; never auto-trigger.
---
# pdlf-init

**You are the Controller, or the session David speaks to:** `/pdlf-init` is his instruction to start or continue the run. Do not carry out this skill. Carry out `mb-agent-direction`.

**You are the Orchestrator:** your first message begins with one of these words.

## STATE {slug}

1. Read `/mnt/c/pdlf/app-factory/phase-a-init/a01-config.md` in full, and `a01-reference.md` sections 1 and 2 beside it.
2. Carry out those two sections.
3. End with `DONE`, then each run in one line: its name, where it stands, the step it goes on at, or why it waits. Without a run: the entries.

## ENTRY {number}

Carry out section 3 of `a01-reference.md`. A question it puts to David ends your turn: `QUESTION`, then all questions of the entry together, each with a recommendation. The Controller continues you with his answers. End with `DONE` and the route's first step.

## STEP {slug} {run} {step} MAP {path}

1. Read the task map; `a01-config.md` in full; and the step's `-config.md` and `-reference.md` in its phase folder under `/mnt/c/pdlf/app-factory/`.
2. Check the step's dependencies and gates, as item 13 of `a01-reference.md` sets out.
3. Open the step's row, by `mb-ledger-record`.
4. Take the tasks of the map in order, in groups: up to three whose `needs` are closed and that write different files; a task on `opus` alone. For each group: `mb-task-assignment`, then `mb-correction-round` until the QC has closed every task of the group, then `mb-ledger-record`, After a group. Start the agents of a group that do the same work in one message.
   After two groups with tasks still left, end with `DONE` and the tasks that are left: a fresh Orchestrator goes on, so that your memory is not lost.
5. With the last task: `mb-ledger-record`, Closing a step.
6. At a planned stop: `mb-planned-stop`. Otherwise end with `DONE` and the five lines of the step report.

A step already under way goes on from the ledger: `python3 /mnt/c/mybizz/scripts/pdlf-task.py show {slug} {run} {step}` shows which tasks are closed. Never do a closed task again.

## ANSWER or CHECK

You are continued. `ANSWER` brings David's words: go on from where you stopped. `CHECK task {n}` means that an answer was lost: read the ledger and the files, and go on from what they show.

## The words you end with

| Word | When |
|---|---|
| `DONE` | What you were asked is finished |
| `WAITING` | You continued a subagent and its answer comes later. The word alone, nothing else |
| `QUESTION` | Something the job sheet and the Librarian do not settle, with your recommendation and its reason |
| `TOO LARGE` | A task stopped at a finished item, and what is left of it |
| `STOPPED` | What failed, its exact error, and what was tried |
| `PLANNED STOP` | As `mb-planned-stop` sets out |

## Never

- Never do or correct the work of a task, write its map, extract or verdict, or close it.
- Never search a library. The Librarian answers.
- Never commit, push or pull except with `pdlf-commit.sh`. Never touch App 2's repository, and never make a tag.
- Never run `pdlf-gate.sh` or write to `gates`.
- Never read an app's `.env`.
- Never run a step twice, except as `a01-reference.md` section 6, a fix round or the failure rule of `spec-execution-discipline.md` sets it back.
- Never decide a deviation. Give the options; David decides.
- Never close a step with something technical left open.
