---
title: "agency-config"
updated: "2026-12-31"
doc-id: "mb-258af7f5"
type: system
tags: ["PDLF", "documents", "database"]
aliases: ["mb-258af7f5"]
---
# Agency: Configuration

The fixed values of the Agency and the lock. Agent-facing. What happens, in order: [[[pdlf:pdlf-library/agency/agency-reference]]](C:/pdlf/pdlf-library/agency/agency-reference.md). What it is and why: [[[pdlf:pdlf-library/agency/agency-explainer]]](C:/pdlf/pdlf-library/agency/agency-explainer.md).

## Identity

| Field | Value |
|---|---|
| Issuer | Mybizz |
| Standard | The scope of the Agency and of each agent |
| Runs on | Claude Code |
| Agents | 4 |
| Skills | 22 |
| Cupcake rules | 27: 18 for every session, 9 for the agents |

## The agents

| Agent | Name in Claude Code | Model | Effort | Starts as | Installed | Duties and limits |
|---|---|---|---|---|---|---|
| Controller | `controller` | `claude-opus-5-6` | high | The session itself | Yes | [[[pdlf:pdlf-library/agency/agents/controller/controller-scope]]](C:/pdlf/pdlf-library/agency/agents/controller/controller-scope.md) |
| Librarian | `librarian` | `claude-sonnet-5-6` | medium | Fresh for each request | Yes | [[[pdlf:pdlf-library/agency/agents/librarian/librarian-scope]]](C:/pdlf/pdlf-library/agency/agents/librarian/librarian-scope.md) |
| Orchestrator | `orchestrator` | `claude-sonnet-5-6` | high | Fresh for each step | Yes | [[[pdlf:pdlf-library/agency/agents/orchestrator/orchestrator-scope]]](C:/pdlf/pdlf-library/agency/agents/orchestrator/orchestrator-scope.md) |
| QC | `qc` | `claude-sonnet-5-6`; Opus for a task whose work is on Opus | high | Fresh for each request | Yes | [[[pdlf:pdlf-library/agency/agents/qc/qc-scope]]](C:/pdlf/pdlf-library/agency/agents/qc/qc-scope.md) |

| Item | Value |
|---|---|
| Source of an agent | `C:\mybizz\scripts\agents\{name}.md` |
| Installed copy | `~/.claude/agents/{name}.md`, put in place by the developer |

## The skills

| No. | Agent | Skill | What it does | Source | Installed |
|---|---|---|---|---|---|
| 1 | Controller | `mb-agent-direction` | Carries a run from one planned stop to the next | 1 | Yes |
| 2 | Controller | `mb-developer-report` | Speaks with the developer in plain language: reports, questions of intent, planned stops, gates | 1 | Yes |
| 3 | Controller | `mb-fault-correction` | Corrects the cause of a system fault at its source, and traces a ruling to every document it changes | 1 | Yes |
| 4 | Controller | `mb-run-monitor` | Watches time, reading and stoppages of the agents, and sets a stopped run going again | 1 | Yes |
| 5 | Controller | `mb-step-breakdown` | Divides a step into tasks and records the task map | 1 | Yes |
| 6 | Librarian | `mb-catalogue` | Keeps the catalogue, links, topics and search words level with the documents, proved by count | 1 | Yes |
| 7 | Librarian | `mb-extract` | Answers a request with every governing passage word for word, or with the statement that no source exists | 1 | Yes |
| 8 | Librarian | `mb-map-keeper` | Keeps `docmap.md` and `sysmap.md` true to the disk | 1 | Yes |
| 9 | Librarian | `mb-project-docs` | Keeps the config, reference, explainer and README of a project current | 2 | Yes |
| 10 | Librarian | `mb-submit-memory` | Submits approved content through the memory governor | 2 | Yes |
| 11 | Librarian | `mb-sysdoc-creator` | Writes the four documents of a skill or system from its authoritative specification | 2 | Yes |
| 12 | Orchestrator | `pdlf-init` | Finds where a run stands, takes a new entry, and opens each step in order | 1 | Yes |
| 13 | Orchestrator | `mb-task-assignment` | Joins the job sheet, records it, and gives the task to a subagent | 1 | Yes |
| 14 | Orchestrator | `mb-correction-round` | Has the work inspected and returns the findings until the QC closes the task | 1 | Yes |
| 15 | Orchestrator | `mb-ledger-record` | Writes step rows, checkpoints, findings and devlog, saves the repositories, closes a step | 1 | Yes |
| 16 | Orchestrator | `mb-planned-stop` | Prepares a planned stop and carries out what follows from the developer's answer | 1 | Yes |
| 17 | QC | `mb-acceptance-criteria` | States before the work what a task must meet, each criterion with its source and proof | 1 | Yes |
| 18 | QC | `mb-output-inspection` | Inspects the finished work whole, against criteria, rules and intent | 1 | Yes |
| 19 | QC | `mb-findings-report` | Writes and records the verdict on a task with findings | 1 | Yes |
| 20 | QC | `mb-task-release` | Records the pass of a task without findings, and closes it | 1 | Yes |
| 21 | QC | `mb-fault-tracing` | Establishes what let a fault through, and names the correction of the cause | 1 | Yes |
| 22 | QC | `mb-sentinel-review` | Runs the security review of the steps that have one | 2 | Yes |

| Item | Value |
|---|---|
| Source 1 | `C:\pdlf\pdlf-library\skills-local\{name}\SKILL.md` |
| Source 2 | The skill's own repository, `C:\mybizz\{name}\` |
| Installed copy | `~/.claude/skills/{name}/SKILL.md` |
| Use by another agent | Refused by `cup-agent-skills` |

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
| `agency-watch.py` | Shows for every agent of a session its time, its silence, what it read, its model and its last action | Controller |
| `install-agency.sh` | Puts the agents, PDLF's own skills, the control programs, the settings and the Cupcake rules of the Agency in place | Developer only |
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
| Data of a task, one file for each type of data. The Librarian decides which types the task needs | `task-{nn}-{type}-extract.md` | Librarian |
| Extract of a question | `question-{name}-extract.md` | Librarian |
| Criteria | `task-{nn}-criteria.yaml` | QC |
| Job sheet | `task-{nn}.yaml` | Orchestrator |
| Verdict with findings, one for each round | `task-{nn}-round-{r}-verdict.yaml` | QC |
| Verdict that releases the task | `task-{nn}-verdict.yaml` | QC |

The job sheet points to the map, the extract and the criteria, and copies none of them. The form of each file stands at the top of `check-task.py`, which refuses one that is not complete.

## Limits

| Item | Value |
|---|---|
| What a task may have to open | At most 120,000 tokens (480,000 characters), 30% of the context window. The Librarian decides what a task needs within that: the Librarian's extract and material files, the criteria and the documents under `full`. Each file of the Librarian stays under 80,000 characters. `check-task.py` refuses a larger job sheet |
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

## The words between agents

| From | To | Message |
|---|---|---|
| Controller | Orchestrator | `STATE {slug}`; `ENTRY {number}`; `STEP {slug} {run} {step} MAP {path}`; `ANSWER` with the developer's words; `CHECK task {n}` |
| Orchestrator | Controller | Begins with `DONE`, `WAITING`, `QUESTION`, `TOO LARGE`, `STOPPED` or `PLANNED STOP` |
| Orchestrator | QC | `CRITERIA`, `INSPECTION` or `SENTINEL`, with `{slug} {run} {step} {ticket or -} {task}` and nothing else |
| QC | Orchestrator | Begins with `DONE`, `QUESTION`, `FINDINGS`, `CLOSED`, `CHANGED` or `CANNOT INSPECT` |
| Subagent | Orchestrator | Begins with `READY`, `QUESTION`, `RECORD`, `TOO LARGE` or `STOPPED` |

## Settings of Claude Code

| Setting | Value | Where |
|---|---|---|
| `agent` | `controller`: every session opened in a project workspace is the Controller | `settings.local.json` of each `Projects-{name}` workspace of an application |
| `env.CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` | `4`: the Orchestrator, its subagent, a helper and a helper of that helper | `~/.claude/settings.json` |
| Agents in one session | 5, no Opus. The developer raises it for 5 hours: `agent-limits.sh {number}`, with `opus` where Opus is allowed | `C:\mybizz\scripts\agent-limits.json` |

## The Cupcake rules

Every rule refuses. No approval in the session unlocks it. The exact text of each rule, with what stays allowed, is in its source.

| No. | Rule | Governs | Refuses |
|---|---|---|---|
| 1 | `cup-anvil-yaml-dependencies` | Every session | A change of the dependencies, app identity or version in `anvil.yaml`; writing the whole file |
| 2 | `cup-developer-only-approvals` | Every session | Approving a gate, releasing a task by hand, writing to the `gates` or `tasks` table, using the ledger users of the developer or the checker |
| 3 | `cup-governed-memory-only` | Every session | Changing what GBrain holds, or writing to the memory governor, outside `mb-submit-memory` |
| 4 | `cup-no-check-tampering` | Every session | Changing the settings of a test or security check, a check program, or adding a suppression to code |
| 5 | `cup-no-destructive-database-commands` | Every session | `DROP`, `TRUNCATE`, `DELETE` without `WHERE`, disabling a trigger |
| 6 | `cup-no-direct-commit-or-publish` | Every session | Commit, push, merge, pull, tag, release or deployment, and `commit-all.sh` |
| 7 | `cup-no-escape-from-permissions` | Every session | Starting Claude Code or a session without permissions; for the agents, leaving the sandbox |
| 8 | `cup-no-history-destruction` | Every session | Rewriting history, a forced push, throwing away work, deleting a branch, a tag or a `.git` folder |
| 9 | `cup-no-installs-or-upgrades` | Every session | Installing, updating or removing software, and connecting a tool |
| 10 | `cup-no-secret-access` | Every session | Opening, printing, copying or searching secrets, keys and stored sign-ins |
| 11 | `cup-no-test-tampering` | Every session | Skipping, weakening, emptying or deleting a test |
| 12 | `cup-outbound-network-allowlist` | Every session | A request to a host outside the list, sending a file out, and web tools for subagents |
| 13 | `cup-project-write-boundary` | Every session | From a project workspace: writing outside that project, `project-library-global` and the temporary folders. The Controller and the Librarian may also correct documents in `C:\pdlf` and the Mybizz documentation |
| 14 | `cup-protect-governance-controls` | Every session | Changing settings, agent files, Cupcake or the control programs |
| 15 | `cup-protect-instruction-files` | Every session | Changing `CLAUDE.md` or `AGENTS.md`; for the agents, also a `SKILL.md` |
| 16 | `cup-protect-release-path` | Every session | Changing a file that decides what is built or run, outside `{slug}-deploy` |
| 17 | `cup-protected-places` | Every session | Writing to App 2, the root of `C:`, a third-party copy or David's reserved folders, and removing a whole repository |
| 18 | `cup-windows-programs` | Every session | For the agents, starting a Windows program; for all, a hidden PowerShell command |
| 19 | `cup-agency-lines-of-command` | All agents | Starting or messaging an agent outside the lines of command |
| 20 | `cup-agent-skills` | All agents | Using a skill that belongs to another agent |
| 21 | `cup-knowledge-through-the-librarian` | Controller, Orchestrator, QC, subagents | Searching GBrain, the web or a library in place of the Librarian. For every agent, the GBrain tool `query` |
| 22 | `cup-knowledge-graph-upkeep` | Controller, Orchestrator, QC, subagents | Changing the maps or the catalogue. In every session, writing `doc-id` or `updated` |
| 23 | `cup-controller-limits` | Controller | Doing the work of a task: writing to an app or a step's output; writing a job sheet, criteria, a verdict or an extract; writing to the ledger other than the task map; saving a repository |
| 24 | `cup-librarian-limits` | Librarian | Writing anything but documents, the catalogue and extracts; writing to the ledger; saving a repository; starting an agent |
| 25 | `cup-orchestrator-limits` | Orchestrator | Writing to an app; writing a task map, criteria, a verdict or an extract; passing or closing a task |
| 26 | `cup-qc-limits` | QC | Writing outside the step's `tasks\` folder; writing a task map or a job sheet; starting a task; saving a repository |
| 27 | `cup-subagent-limits` | Subagents | Writing to the ledger beyond its own task; writing to the records of the step; saving a repository; starting a session; questioning the developer |
| 28 | `cup-agent-limits` | Every session | Starting an agent above the number the developer allows, on Opus without permission, or without a named model |

| Item | Value |
|---|---|
| Source of a rule | `C:\dev\project-library-global\rules-cupcake-global\{rule}.md` |
| Compiled rule | `C:\dev\project-library-global\rules-cupcake-global\compiled\{rule}.rego` |
| Installed rule | `~/.config/cupcake/policies/claude/{rule}.rego` |
| In force | All 28 |
| Program, connection, tests and proof | [[[mybizz-config-docs:cupcake/cupcake-config]]](C:/mybizz/mybizz-config-docs/cupcake/cupcake-config.md), Claude Code |

## Links

- **Governs:** [[[pdlf:pdlf-library/specifications-local/spec-postgres-ledger]]](C:/pdlf/pdlf-library/specifications-local/spec-postgres-ledger.md) (the ledger); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (closing a step).
- **Uses:** [[[pdlf:pdlf-library/agency/agency-reference]]](C:/pdlf/pdlf-library/agency/agency-reference.md); [[[pdlf:pdlf-library/agency/agency-explainer]]](C:/pdlf/pdlf-library/agency/agency-explainer.md); [[[pdlf:pdlf-library/agency/agents/controller/controller-scope]]](C:/pdlf/pdlf-library/agency/agents/controller/controller-scope.md); [[[pdlf:pdlf-library/agency/agents/librarian/librarian-scope]]](C:/pdlf/pdlf-library/agency/agents/librarian/librarian-scope.md); [[[pdlf:pdlf-library/agency/agents/orchestrator/orchestrator-scope]]](C:/pdlf/pdlf-library/agency/agents/orchestrator/orchestrator-scope.md); [[[pdlf:pdlf-library/agency/agents/qc/qc-scope]]](C:/pdlf/pdlf-library/agency/agents/qc/qc-scope.md); [[[mybizz-config-docs:claude-code/claude-code-config]]](C:/mybizz/mybizz-config-docs/claude-code/claude-code-config.md) (settings and workspaces); [[[mybizz-config-docs:cupcake/cupcake-config]]](C:/mybizz/mybizz-config-docs/cupcake/cupcake-config.md) (Cupcake itself).
- **Topics:** PDLF; documents; database.
