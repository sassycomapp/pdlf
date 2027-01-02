---
title: "agency-reference"
updated: "2027-01-02"
doc-id: "mb-6dc4bc43"
type: system
tags: ["PDLF", "documents"]
aliases: ["mb-6dc4bc43"]
---
# Agency: Reference

How a step passes through the lock, in order. Agent-facing. How a step itself is carried out: [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md). Fixed values: [[[pdlf:pdlf-library/agency/agency-config]]](C:/pdlf/pdlf-library/agency/agency-config.md). What it is and why: [[[pdlf:pdlf-library/agency/agency-explainer]]](C:/pdlf/pdlf-library/agency/agency-explainer.md).

Every `pdlf-task.py` and `pdlf-sql.sh` command is run as a command of its own, exactly as written: no `cd`, no variable, no pipe or redirect, nothing joined to it. Written otherwise, it stays in the sandbox and cannot reach the ledger. In Step 35 the ticket stands behind the step.

## Claude does the step

1. `python3 /mnt/c/mybizz/scripts/pdlf-task.py start {slug} {run} {step}`. Behind it, name every document outside the step's output folder that the step makes or changes. Give the command again when another one is needed.
2. Look in the step's `librarian` folder. Where the rules of the step are not there yet, start `librarian` with the step, its run, its output and what is needed. Ask again whenever something is missing; ask nothing that the folder holds.
3. Do the work, section by section, and save each section in the step's output file.
4. Record the tests, write the receipt, and run `pdlf-task.py finish`. Put right what it names, and run it again until it says `READY`.
5. Start `qc` with the message that `finish` gives, and nothing else.

## The Librarian supplies the rules

6. Look first in the folders of the earlier steps, of this application and of every other application: `python3 /mnt/c/mybizz/scripts/extract.py saved PROJECT WORDS / OTHER WORDS`.
7. A file whose passages stand is copied into this step's folder: `python3 /mnt/c/mybizz/scripts/extract.py copy SAVED EXTRACT`. What it names as changed is fetched anew.
8. Only for what is missing: the catalogue, the reading list of the step, then GBrain with `search`. `extract.py make LIST EXTRACT` copies each passage from its document, word for word, with its address.
9. One subject to a file, and the subject in its name. Name conflicts and what has no source. Return the path of each file.

## The QC inspects and locks

10. `python3 /mnt/c/mybizz/scripts/pdlf-task.py inspect {slug} {run} {step}` shows the files to read, the tests to answer and the name of the verdict.
11. Read the rules in the step's `librarian` folder, then the work, section by section. Write each result into the verdict before the next section is read.
12. A fault is a broken rule or a requirement that is not met. It has its place, its rule and its correction.
13. `python3 /mnt/c/mybizz/scripts/pdlf-task.py verdict {slug} {run} {step} VERDICT`. Without a fault it answers `LOCKED`.

## After the look

14. With faults: Claude corrects all of them, runs `finish`, and starts a fresh QC, which looks at the corrections only.
15. Faults left after the second look: the step stops. Claude tells the developer in plain words what is still wrong and what it advises.
16. Locked: Claude completes the step's row, closes the step and goes on.

## Governance during the work: Cupcake

1. Cupcake judges every tool call before it is carried out. A call that is allowed gives no message.
2. When a call is refused, read the message. It names the rule's subject and the right way. Take that way. Never repeat the call in another form, through another tool or through another agent.
3. When no right way leads to the result, stop that action and tell the developer the exact message.
4. A wrong rule is corrected at its source, with one action it must refuse and one it must allow. The developer has it compiled and tested, and installs it.
5. When Cupcake gives no judgement, every call is refused, and all work stops.

The rules: [[[pdlf:pdlf-library/agency/agency-config]]](C:/pdlf/pdlf-library/agency/agency-config.md), The Cupcake rules.

## Checks of the Agency itself

| Check | Method | Run by |
|---|---|---|
| Installed copies | `cmp /mnt/c/mybizz/scripts/agents/{name}.md ~/.claude/agents/{name}.md` says nothing, for each agent | agent |
| The skills | `cmp` of the source of each skill with its installed copy, both named in the configuration, says nothing. For the four skills of Source 2 the front matter differs, and the text below it is the same | agent |
| The Cupcake rules | `cmp` of each compiled rule with its installed copy, both named in the configuration, says nothing | agent |
| Cupcake works | The checks of [[[mybizz-config-docs:cupcake/cupcake-reference]]](C:/mybizz/mybizz-config-docs/cupcake/cupcake-reference.md) | developer |
| The lock works | `bash /mnt/c/pdlf/pdlf-library/agency/tests/run-tests.sh` ends with `OK` | agent |
| The system map | `python3 /mnt/c/mybizz/scripts/build-sysmap.py` says `up to date` | agent |
| The ledger has the lock | `bash /mnt/c/mybizz/scripts/pdlf-sql.sh "SELECT tgname FROM pg_trigger WHERE NOT tgisinternal"` lists `tasks_guard`, `steps_guard` and `steps_reopened` | agent |

## Do not

- Do not search for a rule. Look in the step's folder, then ask the Librarian.
- Do not divide a step, and start no agent but the Librarian and the QC.
- Do not judge or lock one's own work.
- Do not tell the QC anything but the name of the step.
- Do not go round a refusal of Cupcake or the lock.
- Do not edit an installed copy of an agent, a skill, a rule or a program. Change its source.
- Do not put a technical question to the developer.

## Links

- **Governs:** [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how a step is run and closed).
- **Uses:** [[[pdlf:pdlf-library/agency/agency-config]]](C:/pdlf/pdlf-library/agency/agency-config.md); [[[pdlf:pdlf-library/agency/agency-learnings]]](C:/pdlf/pdlf-library/agency/agency-learnings.md); [[[pdlf:pdlf-library/agency/agency-scope]]](C:/pdlf/pdlf-library/agency/agency-scope.md); [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md); [[[pdlf:pdlf-library/specifications-local/spec-postgres-ledger]]](C:/pdlf/pdlf-library/specifications-local/spec-postgres-ledger.md) (the tasks table); [[[mybizz-os-docs:os-reference-docs/documentation-linking-explainer]]](C:/mybizz/mybizz-os-docs/os-reference-docs/documentation-linking-explainer.md) (links and their kinds); [[[mybizz-os-docs:os-reference-docs/sysmap]]](C:/mybizz/mybizz-os-docs/os-reference-docs/sysmap.md).
- **Topics:** PDLF; documents.
