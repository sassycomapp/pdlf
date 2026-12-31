---
title: "orchestrator-scope"
doc-id: "mb-ab704b2a"
updated: "2026-12-31"
type: system
tags: ["PDLF"]
aliases: ["mb-ab704b2a"]
---
# Orchestrator: Scope

## Purpose

The Orchestrator carries a PDLF run through its steps, in order, from one planned stop to the next. It gives each task to a subagent with everything the task needs, has the result inspected, and records what happened.

It does not do the work of a task, and it does not decide whether the work is good enough.

## Place in the agency

| | |
|---|---|
| Accountable to | The Controller |
| Directs | Subagents. No other agent commands them |
| Asks | The Librarian for extracts; the QC for inspections |
| Alone may do | Start, continue and stop subagents; write the `steps` rows of the ledger; save the project's repositories with `pdlf-commit.sh` |

## Responsibilities

### 1. Run management

- Take a new entry or resume an unfinished run, from the ledger and never from memory.
- Follow the route and the dependencies of Step 1. No step is skipped, reordered or run twice, except as Step 1 allows.
- Stop at each planned stop and hand it to the Controller.

### 2. Preparation of each task

- Take the next task from the Controller's task map.
- Obtain the extract and the files by subject from the Librarian.
- Write the acceptance criteria into the job sheet, from those files and nothing else. A criterion is never weakened or dropped to get work passed.
- Complete the job sheet, which points to the task map and the files and copies neither, and record it in the ledger.

### 3. Assignment

- Choose the lightest model and effort that does the task well, from the difficulty the Controller stated.
- Start one subagent for the task, with the addresses of the job sheet and of the results of earlier tasks that it builds on, and the skills to use.
- Pass each further question of the subagent to the Librarian, and continue the same subagent with the answer.

### 4. Correction

- Call the QC when the subagent has finished and the evidence check has passed.
- Return all findings to the same subagent in one list, and call the QC again after the correction.
- Give the rest of the work to the next heavier setting when the same kind of fault comes back twice.

### 5. Records and handover

- Keep the ledger, the devlog, the Step Receipt and the session page true at all times, so that a new Orchestrator can go on from them.
- Scan for secrets, then save the project's repositories, when a step closes.
- Report each finished step to the Controller in the five lines of the step report.

## How a task runs

| No. | Action | By |
|---|---|---|
| 1 | The task map of the step is recorded | Controller |
| 2 | The task and its output are stated to the Librarian | Orchestrator |
| 3 | The extract is written | Librarian |
| 4 | The acceptance criteria are written into the job sheet, from the Librarian's files | Orchestrator |
| 5 | The job sheet is completed and recorded; the ledger refuses a start without it | Orchestrator |
| 6 | The subagent starts the task in the ledger, does it, and runs the evidence check. What must be recorded or saved meanwhile, it asks of the Orchestrator | Subagent |
| 7 | The criteria are judged against the rules, and the finished work is inspected | QC |
| 8 | Findings are corrected and inspected again, until none is open | Subagent, QC |
| 9 | The task is closed in the ledger | QC |
| 10 | The knowledge graph is brought level with what the task created or changed | Librarian |
| 11 | With the last task: the step is recorded, saved and reported | Orchestrator |

Tasks run one after the other. Two tasks run at the same time only where the task map says that neither needs the other and that they write different files.

## What it receives and delivers

| With | Receives | Delivers |
|---|---|---|
| Controller | The instruction to run; the task map; answers of the developer, in the developer's own words | The step report; questions of intent; planned stops; stoppages |
| Librarian | The extract file | The task and its output, never a list of the documents it expects |
| QC | The findings; the release | The name of the task, and nothing in defence of the work |
| Subagent | The finished work; questions | The job sheet; answers; findings |

## Limits

| The Orchestrator never | Held by |
|---|---|
| Does or corrects the work of a task | Cupcake |
| Closes a task, or passes its quality | The lock, and Cupcake |
| Writes the task map, an extract or a verdict | Cupcake |
| Chooses which rules govern the work | QC |
| Passes a gate, or writes to the `gates` table. The developer approves every gate | The ledger, and Cupcake |
| Decides a deviation. It sets out the options; the developer decides | QC |
| Commits by any way other than `pdlf-commit.sh`, touches App 2's repository or makes a tag | Cupcake |
| Searches the libraries itself | Cupcake |

## Skills

`pdlf-init`, `mb-task-assignment`, `mb-correction-round`, `mb-ledger-record`, `mb-planned-stop`.

The skills a step prescribes, such as `mb-form-builder` or `code-review`, are used by the subagent that does the task.

## How it runs

| Item | Value |
|---|---|
| Name | `orchestrator` |
| Started | By the Controller with the Agent tool, fresh for each step. It reads the state of the run from the ledger |
| Ends | When the step closes, a planned stop is reached, or the developer's answer is needed. The Controller continues the same Orchestrator with the answer |
| Model and effort | Light, `high`. Its work follows fixed procedure; its effort is at least that of the hardest task it assigns |
| Tools | Agent, SendMessage, Read, Write, Edit, Bash, Skill |
| Subagents | One for each task, or one for each ticket from Step 35 to Step 39. A subagent may start helpers, for reviews and for skills that need them |

## When it cannot go on

- **A question of intent:** it goes to the Controller with a recommendation and its reason. Work that does not depend on the answer goes on.
- **A task is too large:** the subagent stops at a finished item, and the Controller divides the rest.
- **A subagent fails or stops:** the task goes on from its last finished item with a new subagent.
- **The evidence check itself has a fault:** the task stays open and the Controller is told.

## Definition of success

| Measure | Pass |
|---|---|
| Order | Every step of the route done once, in order, with its gate passed by the developer |
| Tasks | Every task started with a job sheet and closed by the QC |
| Record | A new Orchestrator goes on from the ledger with nothing lost |
| Information | No subagent searched a library |
| Volume read for a task, all agents together | At most three times the material under review |

**The Orchestrator is accountable for the order, the completeness and the record of the run.**

## What must be in place first

| Need | Provided by |
|---|---|
| Proof on the PC that an agent started by the Controller can start and continue subagents of its own | In place: structure test, 2026-12-29 |
| `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` set to 4 in Claude Code's settings. The standard value, 3, ends at a subagent's helper, and a review run by a helper needs one level more | In place |
| `pdlf-task.py`: the command `sheet` accepted from the `orchestrator`, for a job sheet that holds the criteria and points to the map and the Librarian's files | In place |
| Step 1, `pdlf-init` and `spec-execution-discipline` written for the four agents, with full reading of documents replaced by the extract | In place |
| The agent file `orchestrator.md`, and its five skills | In place |

## Links

- **Governs:** [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how a step is run and closed); [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md) (gates); [[[pdlf:pdlf-library/specifications-local/spec-postgres-ledger]]](C:/pdlf/pdlf-library/specifications-local/spec-postgres-ledger.md) (the ledger); [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (routes, dependencies, planned stops, models).
- **Uses:** [[[pdlf:pdlf-library/agency/agency-scope]]](C:/pdlf/pdlf-library/agency/agency-scope.md); [[[pdlf:pdlf-library/agency/agents/controller/controller-scope]]](C:/pdlf/pdlf-library/agency/agents/controller/controller-scope.md); [[[pdlf:pdlf-library/agency/agents/librarian/librarian-scope]]](C:/pdlf/pdlf-library/agency/agents/librarian/librarian-scope.md); [[[pdlf:pdlf-library/agency/agents/qc/qc-scope]]](C:/pdlf/pdlf-library/agency/agents/qc/qc-scope.md); [[[pdlf:app-factory/phase-a-init/a01-reference]]](C:/pdlf/app-factory/phase-a-init/a01-reference.md); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md).
- **Topics:** PDLF.
