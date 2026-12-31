---
title: "agency-config"
updated: "2027-01-01"
doc-id: "mb-258af7f5"
type: system
tags: ["PDLF", "documents", "database"]
aliases: ["mb-258af7f5"]
---
# Agency: Configuration

The fixed values of the Librarian, the QC and the lock. Agent-facing. What happens, in order: [[[pdlf:pdlf-library/agency/agency-reference]]](C:/pdlf/pdlf-library/agency/agency-reference.md). What it is and why: [[[pdlf:pdlf-library/agency/agency-explainer]]](C:/pdlf/pdlf-library/agency/agency-explainer.md).

## Identity

| Field | Value |
|---|---|
| Issuer | Mybizz |
| Standard | [[[pdlf:pdlf-library/agency/agency-scope]]](C:/pdlf/pdlf-library/agency/agency-scope.md), and the scope of each |
| Runs on | Claude Code |
| Agents | 2: the Librarian and the QC. Claude, the session itself, does the work |
| Skills | 15 |
| Cupcake rules | 12 |

## Who works in a run

| Who | Name in Claude Code | Model | Effort | Starts as | Duties and limits |
|---|---|---|---|---|---|
| Claude | None: the session itself | `claude-opus-5-6` | high | The session that the developer opens in the project's workspace | [[[pdlf:pdlf-library/agency/agents/controller/controller-scope]]](C:/pdlf/pdlf-library/agency/agents/controller/controller-scope.md) |
| Librarian | `librarian` | `claude-sonnet-5-6` | medium | Fresh for each request, by Claude or the QC | [[[pdlf:pdlf-library/agency/agents/librarian/librarian-scope]]](C:/pdlf/pdlf-library/agency/agents/librarian/librarian-scope.md) |
| QC | `qc` | `claude-sonnet-5-6` | high | Fresh for each look, by Claude | [[[pdlf:pdlf-library/agency/agents/qc/qc-scope]]](C:/pdlf/pdlf-library/agency/agents/qc/qc-scope.md) |

| Item | Value |
|---|---|
| Source of an agent | `C:\mybizz\scripts\agents\{name}.md` |
| Installed copy | `~/.claude/agents/{name}.md`, put in place by the developer |

## The skills

These are the skills of the way of working. The skills that do the work of a step are named in the step's own configuration, and Claude runs them.

| No. | Who | Skill | What it does | Source |
|---|---|---|---|---|
| 1 | Claude | `pdlf-init` | Finds where a run stands, takes a new entry, and carries the steps through in order | 1 |
| 2 | Claude | `mb-ledger-record` | Writes step rows, checkpoints, findings and devlog, saves the repositories, closes a step | 1 |
| 3 | Claude | `mb-planned-stop` | Prepares and holds a planned stop, and carries out what follows from the developer's answer | 1 |
| 4 | Claude | `mb-developer-report` | Speaks with the developer in plain language: reports, questions of intent, gates | 1 |
| 5 | Claude | `mb-fault-correction` | Corrects the cause of a system fault at its source, and traces a ruling to every document it changes | 1 |
| 6 | Librarian | `mb-extract` | Answers a request with every governing passage word for word, or with the statement that no source exists | 1 |
| 7 | Librarian | `mb-catalogue` | Keeps the catalogue, links, topics and search words level with the documents, proved by count | 1 |
| 8 | Librarian | `mb-map-keeper` | Keeps `docmap.md` and `sysmap.md` true to the disk | 1 |
| 9 | Librarian | `mb-project-docs` | Keeps the config, reference, explainer and README of a project current | 2 |
| 10 | Librarian | `mb-submit-memory` | Submits approved content through the memory governor | 2 |
| 11 | Librarian | `mb-sysdoc-creator` | Writes the four documents of a skill or system from its authoritative specification | 2 |
| 12 | QC | `mb-output-inspection` | Compares the finished work with what was specified | 1 |
| 13 | QC | `mb-findings-report` | Records the faults of a look | 1 |
| 14 | QC | `mb-task-release` | Locks a step without faults | 1 |
| 15 | QC | `mb-sentinel-review` | Runs the security review of the steps that have one | 2 |

| Item | Value |
|---|---|
| Source 1 | `C:\pdlf\pdlf-library\skills-local\{name}\SKILL.md` |
| Source 2 | The skill's own repository, `C:\mybizz\{name}\` |
| Installed copy | `~/.claude/skills/{name}/SKILL.md` |
| Use by another | Refused by `cup-agent-duties` |

## The programs

All are in `/mnt/c/mybizz/scripts/`.

| Program | What it does | Who runs it |
|---|---|---|
| `catalogue.py` | Lists, searches and proves by count every document of the documentation repositories, from the files as they are at that moment | Librarian |
| `extract.py` | Copies each named passage from its source into a file, compares a file with its sources, word for word, finds the saved files of a project, and copies one that still stands into the folder of a later step | Librarian |
| `reading-list.py` | Lists the documents that govern a step or its tickets, for one project and run | Librarian |
| `map-links.py` | Shows the links of a document, and which projects use it | Librarian; Claude before it corrects a shared document |
| `build-docmap.py`, `build-sysmap.py` | Build the maps | Librarian |
| `check-screens.py` | Tests screen requirements against their rules | Claude and the QC |
| `check-task.py` | Holds what `pdlf-task.py` asks of the finished work and of the session's record; shows how much of a document reached a session | Anyone; it records nothing |
| `pdlf-task.py` | Starts, finishes, inspects and locks a step in the ledger, and writes `step-progress-log.md`, the view the developer reads | As the next table |
| `pdlf-release.sh` | Releases one step by hand | Developer only |
| `agency-watch.py` | Shows for the session and its agents their time, silence, reading, model and last action | Claude |
| `install-agency.sh` | Puts the agents, PDLF's own skills, the control programs, the settings and the Cupcake rules in place | Developer only |
| `install-pdlf-lock.sh` | Puts the lock, its programs and the settings in place, and proves the lock on the ledger | Developer only |

`pdlf-task.py` reaches the ledger as `pdlf_checker`, whose password Windows holds and no agent reads. In Steps 35 to 40B the ticket stands behind the step.

| Command | What it does | Who |
|---|---|---|
| `start PROJECT RUN STEP [TICKET] [FILE ...]` | Begins the step in this session. `FILE` is a document of the project outside the step's output folder that the step makes or changes | Claude |
| `finish PROJECT RUN STEP [TICKET]` | Checks the finished work, and says what is missing or that the QC can look | Claude |
| `inspect PROJECT RUN STEP [TICKET]` | Shows the QC the files to read, the tests to answer, the Librarian's folder and the name of its verdict | QC |
| `verdict PROJECT RUN STEP [TICKET] VERDICT` | Records the verdict. Without a fault it locks the step | QC |
| `show PROJECT RUN [STEP]` | Shows where the steps stand | Anyone |
| `progress PROJECT` | Writes the step progress log | Anyone |

## Files

All are in the project library, `pdlf-outputs\{step folder}\`. For a ticket the step folder is `e39`. Each name starts with `{slug}-{step folder}-{run}-`, for a ticket followed by the ticket and a hyphen.

| File | Folder | Name ends with | Written by |
|---|---|---|---|
| The outputs, the checks and the receipt of the step | The step folder itself | As the step's configuration names them | Claude |
| The rules and facts of one subject | `librarian\` | `{subject}-extract.md` | Librarian |
| The verdict of a look | `qc\` | `verdict-1.yaml`, `verdict-2.yaml` | QC |
| The work outside the step folder; the looks that found faults | `qc\` | `work.txt`, `looks.txt` | `pdlf-task.py` |

The form of a verdict stands at the top of `check-task.py`, which refuses one that is not complete.

## Limits

| Item | Value |
|---|---|
| One file of the Librarian | At most 30,000 characters, what one opening gives whole. `extract.py` refuses a larger one |
| Looks of the QC at one piece of work | 2: the whole, then the corrections. After that the step stops and the developer is told |
| A line counts as read by the QC | When its text is in the QC's record. A line shorter than 10 characters is not counted |

## The lock

| Item | Value |
|---|---|
| Where | The ledger, table `tasks` and the rules `tasks_guard`, `steps_guard` and `steps_reopened`, from `pdlf-lock.sql` |
| One piece of work | One step from Step 11 on, or one ticket from Step 35 to Step 39. Steps 02 to 10 are the developer's own answers and have no lock |
| Who records | Claude Code's own record of the session names who runs a command. The QC counts only when the session that did the work called it |
| `finish` asks | The receipt; no failed test in a checks file; no note that leaves work for later; no open finding; every file of the Librarian that was opened still says what its source says; no document claimed on the receipt that never reached the session. A finding that waits for something that does not exist yet has the label `ready-for-human` and is named in a file of `planned-work` |
| The QC's verdict asks | An answer to every test of the step's test list, or on the second look to every fault of the first; every file of the work opened whole; the work unchanged since `finish` |
| A step closes or is skipped | Only when it is locked |
| Steps 35 to 38A, 40 and 40B of a ticket | Close while the ticket is under way; Step 39 closes when the ticket is locked |
| After the developer's no at a gate or a group review | `start` begins a new round of the same work |
| A step opened again | Is done and locked again |
| Released by hand | `bash /mnt/c/mybizz/scripts/pdlf-release.sh {slug} {run} {step} {round} "{reason}" [{ticket}]`, by the developer, with the password of `pdlf_developer`; then `finish`. The round is 1, unless the step was started anew |

## The words between Claude and its agents

| From | To | Message |
|---|---|---|
| Claude | QC | `INSPECTION {slug} {run} {step} [{ticket}]` or `SENTINEL {slug} {run} {step} [{ticket}]`, and nothing else |
| QC | Claude | Begins with `LOCKED`, `FAULTS`, `CHANGED`, `DONE` (after a Sentinel review) or `CANNOT INSPECT` |
| Claude or QC | Librarian | The step, its run and what is needed |
| Librarian | Claude or QC | The path of each file with one line on what it holds, or `NO SOURCE` |

## Settings of Claude Code

| Setting | Value | Where |
|---|---|---|
| Permission mode | `acceptEdits` | `settings.local.json` of each `Projects-{name}` workspace of an application |
| `env.CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` | `4` | `~/.claude/settings.json` |

## The Cupcake rules

Every rule refuses. No approval in the session unlocks it. The exact text of each rule, with what stays allowed, is in its source.

| No. | Rule | Governs | Refuses |
|---|---|---|---|
| 1 | `cup-agent-starts` | Every session | In a project workspace, starting any agent but the Librarian and the QC, a message to the QC that holds more than the name of the step, and messaging an agent; elsewhere, a ninth agent in one session, an agent on Opus and an agent without a named model |
| 2 | `cup-agent-duties` | Claude in a project workspace, the Librarian, the QC, subagents | Work that belongs to another: its skills, its files, its part of the ledger, the maps and the catalogue. The step's `librarian` folder belongs to the Librarian, its `qc` folder to the QC, and the lock to the QC |
| 3 | `cup-knowledge-through-the-librarian` | Claude in a project workspace, the QC, subagents | Searching GBrain, the web or a library in place of the Librarian; for Claude and the QC, the `librarian` folder of another step; for the QC and subagents, opening the documents. For everyone, the GBrain tool `query` |
| 4 | `cup-project-write-boundary` | Every session | From a project workspace: writing outside that project, `project-library-global` and the temporary folders. Claude and the Librarian may also correct documents in `C:\pdlf` and the Mybizz documentation, without the name of one project |
| 5 | `cup-protect-controls` | Every session | Changing settings, agent files, Cupcake, its rules, the control programs, the check programs, the programs of the test suite, `CLAUDE.md` or `AGENTS.md`; for the agents, also a `SKILL.md` |
| 6 | `cup-protected-places` | Every session | Writing to App 2, the root of `C:`, a third-party copy, David's reserved folders, or a file that decides what is built or run; changing the dependencies, identity or version in `anvil.yaml` |
| 7 | `cup-developer-only-acts` | Every session | Approving a gate, releasing a task by hand, writing to the `gates` or `tasks` table; commit, push, merge, pull, tag, release and deployment; installing, upgrading or connecting software |
| 8 | `cup-no-destruction` | Every session | `DROP`, `TRUNCATE`, `DELETE` without `WHERE`, disabling a trigger; rewriting history, a forced push, throwing away work, deleting a branch, a tag or a `.git` folder; deleting, moving or renaming a whole repository |
| 9 | `cup-no-test-tampering` | Every session | Skipping, weakening, emptying or deleting a test; changing the settings of a test or security check; adding a suppression to code |
| 10 | `cup-governed-memory-only` | Every session | Changing what GBrain holds, or writing to the memory governor, outside `mb-submit-memory` |
| 11 | `cup-no-secret-access` | Every session | Opening, printing, copying or searching secrets, keys and stored sign-ins, also through a folder search or a wildcard |
| 12 | `cup-no-escape` | Every session | Starting Claude Code without permissions; a request to a host outside the list; sending a file out; a hidden PowerShell command. In a project workspace, also leaving the sandbox, Windows programs and the developer's own browser |

| Item | Value |
|---|---|
| Source of a rule | `C:\dev\project-library-global\rules-cupcake-global\{rule}.md` |
| Compiled rule | `C:\dev\project-library-global\rules-cupcake-global\compiled\{rule}.rego` |
| Installed rule | `~/.config/cupcake/policies/claude/{rule}.rego` |
| In force | All 12 |
| Program, connection, tests and proof | [[[mybizz-config-docs:cupcake/cupcake-config]]](C:/mybizz/mybizz-config-docs/cupcake/cupcake-config.md), Claude Code |

## Links

- **Governs:** [[[pdlf:pdlf-library/specifications-local/spec-postgres-ledger]]](C:/pdlf/pdlf-library/specifications-local/spec-postgres-ledger.md) (the ledger); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (closing a step).
- **Uses:** [[[pdlf:pdlf-library/agency/agency-reference]]](C:/pdlf/pdlf-library/agency/agency-reference.md); [[[pdlf:pdlf-library/agency/agency-explainer]]](C:/pdlf/pdlf-library/agency/agency-explainer.md); [[[pdlf:pdlf-library/agency/agents/controller/controller-scope]]](C:/pdlf/pdlf-library/agency/agents/controller/controller-scope.md); [[[pdlf:pdlf-library/agency/agents/librarian/librarian-scope]]](C:/pdlf/pdlf-library/agency/agents/librarian/librarian-scope.md); [[[pdlf:pdlf-library/agency/agents/qc/qc-scope]]](C:/pdlf/pdlf-library/agency/agents/qc/qc-scope.md); [[[mybizz-config-docs:claude-code/claude-code-config]]](C:/mybizz/mybizz-config-docs/claude-code/claude-code-config.md) (settings and workspaces); [[[mybizz-config-docs:cupcake/cupcake-config]]](C:/mybizz/mybizz-config-docs/cupcake/cupcake-config.md) (Cupcake itself).
- **Topics:** PDLF; documents; database.
