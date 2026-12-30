---
title: "agency-config"
updated: "2026-12-30"
doc-id: "mb-258af7f5"
type: system
tags: ["PDLF", "documents", "database"]
aliases: ["mb-258af7f5"]
---
# Agency: Configuration

The fixed values of the Agency and the lock. Agent-facing. What happens, in order: [[[pdlf:pdlf-library/agency/agency-reference]]](C:/pdlf/pdlf-library/agency/agency-reference.md). What it is and why: [[[pdlf:pdlf-library/agency/agency-explainer]]](C:/pdlf/pdlf-library/agency/agency-explainer.md).

## The agents

| Agent | Name in Claude Code | Duties, limits, skills, model and tools |
|---|---|---|
| Controller | `controller` | [[[pdlf:pdlf-library/agency/agents/controller/controller-scope]]](C:/pdlf/pdlf-library/agency/agents/controller/controller-scope.md) |
| Librarian | `librarian` | [[[pdlf:pdlf-library/agency/agents/librarian/librarian-scope]]](C:/pdlf/pdlf-library/agency/agents/librarian/librarian-scope.md) |
| Orchestrator | `orchestrator` | [[[pdlf:pdlf-library/agency/agents/orchestrator/orchestrator-scope]]](C:/pdlf/pdlf-library/agency/agents/orchestrator/orchestrator-scope.md) |
| QC | `qc` | [[[pdlf:pdlf-library/agency/agents/qc/qc-scope]]](C:/pdlf/pdlf-library/agency/agents/qc/qc-scope.md) |

| Item | Value |
|---|---|
| Issuer | Mybizz |
| Source of an agent | `C:\mybizz\scripts\agents\{name}.md` |
| Installed copy | `~/.claude/agents/{name}.md`, put in place by the developer |

## The programs

All are in `/mnt/c/mybizz/scripts/`.

| Program | What it does | Who runs it |
|---|---|---|
| `catalogue.py` | Lists, searches and proves by count every document of the documentation repositories, from the files as they are at that moment | Librarian |
| `extract.py` | Copies each named passage from its source into an extract, compares an extract with its sources, word for word, and finds the saved extracts of a project | Librarian makes; any agent checks |
| `reading-list.py` | Lists the documents that govern a step or its tickets, for one project and run | Librarian |
| `map-links.py` | Shows the links of a document, and which projects use it | Librarian |
| `build-docmap.py`, `build-sysmap.py` | Build the maps | Librarian |
| `check-screens.py` | Tests screen requirements against their rules | Any agent; the criteria name it as a check |
| `check-task.py` | Compares a job sheet with the record of the agent that did the task, and tests the finished work | Any agent; it records nothing |
| `pdlf-task.py` | Records maps, job sheets, starts, passes and closes in the ledger, from evidence, and writes `step-progress-log.md`, the view the developer reads | As the next table |
| `pdlf-release.sh` | Releases one task by hand | Developer only |
| `install-agency.sh` | Puts agent files and PDLF's own skills in place | Developer only |
| `install-pdlf-lock.sh` | Puts the lock, its programs and the settings in place, and proves the lock on the ledger | Developer only |

`pdlf-task.py` reaches the ledger as `pdlf_checker`, whose password Windows holds and no agent reads.

| What `pdlf-task.py` records | By |
|---|---|
| The task map | Controller |
| The job sheet | Orchestrator |
| The start of a task, and its evidence check | The subagent that does the task |
| The pass and the close | QC |
| Nothing: it shows the tasks, or writes the progress log | Any agent |

## Files

All are in the project library, `pdlf-outputs\{step folder}\`: the extracts in its folder `librarian\`, the others in `tasks\`. For a ticket the step folder is `e39`. `{part}` is empty, or the ticket followed by a hyphen. Each name starts with `{slug}-{step folder}-{run}-{part}`.

| File | Name ends with | Written by |
|---|---|---|
| Task map | `map.yaml` | Controller |
| Extract of a task | `task-{nn}-extract.md` | Librarian |
| Extract of a question | `question-{name}-extract.md` | Librarian |
| Criteria | `task-{nn}-criteria.yaml` | QC |
| Job sheet | `task-{nn}.yaml` | Orchestrator |
| Verdict | `task-{nn}-verdict.yaml` | QC |

The job sheet points to the map, the extract and the criteria, and copies none of them. The form of each file stands at the top of `check-task.py`, which refuses one that is not complete.

## Limits

| Item | Value |
|---|---|
| What a task may have to open | At most 400,000 characters, about a third of an agent's memory. `check-task.py` refuses a larger job sheet |
| A line counts as opened | When its text is in the agent's record. Lines of 40 characters or more are counted |
| A rule counts as opened in time | When all its lines reached the agent before the first writing of the output it governs, and again after each clearing of the agent's memory in which that output is written |
| Check programs that criteria may name | `check-screens.py`. A new one is added to `PROGRAMS` in `check-task.py`, with its tests |

## The lock

| Item | Value |
|---|---|
| Where | The ledger, table `tasks` and the rules `tasks_guard`, `steps_guard` and `steps_reopened`, from `pdlf-lock.sql` |
| A task starts | Only with a recorded job sheet |
| Who records | Claude Code's own record of the session names the agent and who started it. The QC counts only when the Orchestrator or the Controller called it |
| A changed job sheet, extract or criteria | Is recorded again by the Orchestrator, which empties the evidence and the pass |
| A task closes | Only with the evidence check and the pass of the QC on the same content, given by another agent than the one that did the task, and with no open finding. A finding that waits for something that does not exist yet has the label `ready-for-human` and is named in a file of `planned-work` |
| A step closes or is skipped | Only when every task of its map is closed. Steps 02 to 10 are the developer's own answers and have no task |
| Steps 35 to 38A, 40 and 40B of a ticket | Close while the ticket's task is under way; Step 39 closes when that task has closed |
| A step opened again | Loses its tasks, which are done again |
| Released by hand | `bash /mnt/c/mybizz/scripts/pdlf-release.sh {slug} {run} {step} {task} "{reason}" [{ticket}]`, by the developer, with the password of `pdlf_developer` |

## Not yet in place

- The agent files `controller`, `orchestrator` and `qc`. `librarian` is in place.
- The 9 Cupcake rules that hold each agent to its limits: written, and compiled when the agents are installed. The 18 rules for every session are in force.

## Links

- **Governs:** [[[pdlf:pdlf-library/specifications-local/spec-postgres-ledger]]](C:/pdlf/pdlf-library/specifications-local/spec-postgres-ledger.md) (the ledger); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (closing a step).
- **Uses:** [[[pdlf:pdlf-library/agency/agency-reference]]](C:/pdlf/pdlf-library/agency/agency-reference.md); [[[pdlf:pdlf-library/agency/agency-explainer]]](C:/pdlf/pdlf-library/agency/agency-explainer.md); [[[pdlf:pdlf-library/agency/agents/controller/controller-scope]]](C:/pdlf/pdlf-library/agency/agents/controller/controller-scope.md); [[[pdlf:pdlf-library/agency/agents/librarian/librarian-scope]]](C:/pdlf/pdlf-library/agency/agents/librarian/librarian-scope.md); [[[pdlf:pdlf-library/agency/agents/orchestrator/orchestrator-scope]]](C:/pdlf/pdlf-library/agency/agents/orchestrator/orchestrator-scope.md); [[[pdlf:pdlf-library/agency/agents/qc/qc-scope]]](C:/pdlf/pdlf-library/agency/agents/qc/qc-scope.md); [[[mybizz-config-docs:claude-code/claude-code-config]]](C:/mybizz/mybizz-config-docs/claude-code/claude-code-config.md) (settings and workspaces).
- **Topics:** PDLF; documents; database.
