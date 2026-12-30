---
title: "README"
doc-id: "mb-1e7a8e2e"
updated: "2026-12-30"
type: system
aliases: ["mb-1e7a8e2e"]
---
# skills-local

PDLF's own skills, one folder per skill, each holding its `SKILL.md`. A skill here is the source; the installed copy is `~/.config/opencode/skills/{skill}/SKILL.md`, which Claude Code reaches through its link in `~/.claude/skills/`, and `commit-all.sh` copies the source over it whenever they differ. The commit hook never touches a `SKILL.md` file, so its frontmatter stays in the skill form (`name`, `description`) and its paths are written plainly.

| Skill | What it does | Used at |
|---|---|---|
| `mb-extract` | Answers a request for rules or facts with an extract, word for word with addresses, or "no source" | By the Librarian, for every task |
| `mb-catalogue` | Keeps the catalogue, links and topics level with the disk | By the Librarian, after a task that changed documents, and at planned stops |
| `mb-map-keeper` | Keeps `docmap.md` and `sysmap.md` true to the disk | By the Librarian, at planned stops |
| `pdlf-init` | Finds where the run stands, takes a new entry, and opens each step of the run | By the Orchestrator, Step 1 and every step |
| `mb-agent-direction` | Carries a run from one planned stop to the next, by directing the other three agents | By the Controller, throughout a run |
| `mb-step-breakdown` | Divides a step into tasks and records the task map | By the Controller, at the start of each step |
| `mb-run-monitor` | Watches time, reading and stoppages of the agents | By the Controller, throughout a run |
| `mb-fault-correction` | Corrects the cause of a fault at its source; traces a ruling to every document | By the Controller, when a fault or a ruling comes |
| `mb-developer-report` | Speaks with the developer: reports, questions, planned stops, gates | By the Controller |
| `mb-task-assignment` | Prepares a task with its rules and criteria and gives it to a subagent | By the Orchestrator, for every task |
| `mb-correction-round` | Has the work inspected and corrected until the QC closes the task | By the Orchestrator, for every task |
| `mb-ledger-record` | Writes the ledger and the devlog, saves the repositories, closes a step | By the Orchestrator, for every task and step |
| `mb-planned-stop` | Prepares and finishes a planned stop | By the Orchestrator, at planned stops |
| `mb-acceptance-criteria` | States what a task must meet, before the work starts | By the QC, for every task |
| `mb-output-inspection` | Inspects the finished work whole | By the QC, for every task |
| `mb-findings-report` | Records a verdict with findings | By the QC, when something is wrong |
| `mb-task-release` | Records the pass and closes the task | By the QC, when nothing is wrong |
| `mb-fault-tracing` | Finds what let a fault through | By the QC, for every finding |

Every skill is registered in `C:\mybizz\mybizz-os-docs\os-reference-docs\skills-catalog.md`, with the PDLF steps that use it.
