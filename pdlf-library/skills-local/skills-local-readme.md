---
title: "README"
doc-id: "mb-1e7a8e2e"
updated: "2027-01-01"
type: system
aliases: ["mb-1e7a8e2e"]
---
# skills-local

PDLF's own skills, one folder per skill, each holding its `SKILL.md`. A skill here is the source; the installed copy is `~/.config/opencode/skills/{skill}/SKILL.md`, which Claude Code reaches through its link in `~/.claude/skills/`, and `commit-all.sh` copies the source over it whenever they differ. The commit hook never touches a `SKILL.md` file, so its frontmatter stays in the skill form (`name`, `description`) and its paths are written plainly.

| Skill | What it does | Used at |
|---|---|---|
| `pdlf-init` | Finds where the run stands, takes a new entry, and carries the steps through | By Claude, Step 1 and every step |
| `mb-ledger-record` | Writes the ledger and the devlog, saves the repositories, closes a step | By Claude, for every step |
| `mb-planned-stop` | Prepares and holds a planned stop | By Claude, at planned stops |
| `mb-developer-report` | Speaks with the developer: reports, questions, gates | By Claude |
| `mb-fault-correction` | Corrects the cause of a fault at its source; traces a ruling to every document | By Claude, when a fault or a ruling comes |
| `mb-extract` | Saves the rules and facts of a step in its folder, word for word with addresses, or says "no source" | By the Librarian, for every step |
| `mb-catalogue` | Keeps the catalogue, links and topics level with the disk | By the Librarian, at planned stops |
| `mb-map-keeper` | Keeps `docmap.md` and `sysmap.md` true to the disk | By the Librarian, at planned stops |
| `mb-output-inspection` | Compares the finished work with what was specified | By the QC, for every step |
| `mb-findings-report` | Records the faults | By the QC, when something is wrong |
| `mb-task-release` | Locks the step | By the QC, when nothing is wrong |

Every skill is registered in `C:\mybizz\mybizz-os-docs\os-reference-docs\skills-catalog.md`, with the PDLF steps that use it.
