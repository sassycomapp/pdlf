---
title: "agency-reference"
updated: "2026-12-30"
doc-id: "mb-6dc4bc43"
type: system
tags: ["PDLF", "documents"]
aliases: ["mb-6dc4bc43"]
---
# Agency: Reference

What the Agency does, in order. Agent-facing. Fixed values: [[[pdlf:pdlf-library/agency/agency-config]]](C:/pdlf/pdlf-library/agency/agency-config.md). What it is and why: [[[pdlf:pdlf-library/agency/agency-explainer]]](C:/pdlf/pdlf-library/agency/agency-explainer.md). Each agent carries out its part with its own skills, which hold the detail. The words the agents use between them are in the configuration.

Every `pdlf-task.py` and `pdlf-sql.sh` command is run as a command of its own, exactly as written: no `cd`, no variable, no pipe or redirect, nothing joined to it. Written otherwise, it stays in the sandbox and cannot reach the ledger.

## Part 1: The Controller divides the step

1. Ask the Librarian what the step requires and what the project holds for it. An output of a later step that is missing is no fault; anything else that is missing is corrected before the step starts.
2. Divide the step into tasks:
   - A task fits one subagent. What it must open stays within the limit of the configuration.
   - A broad step is divided by feature or group of features. A narrow, deep step stays whole.
   - Two tasks never write the same part of one file.
   - The last task of a step with several tasks checks all parts together, runs the step's own tests and writes its receipt.
   - A ticket of the build loop is one task, recorded under Step 39. It covers Steps 35 to 39.
3. State for each task its output, its scope, what makes it easy or hard, its time limit, the tasks it depends on and the files it writes.
4. Record the task map, and start the Orchestrator for the step. A timer of the task's length then runs in the background. When it ends, `python3 /mnt/c/mybizz/scripts/agency-watch.py` shows what every agent is doing.

## Part 2: The Librarian supplies the extract

5. Take the task and its output from the Orchestrator. Run `python3 /mnt/c/mybizz/scripts/reading-list.py STEP PROJECT RUN`; for a ticket add `--ticket NUMBER`, once for each ticket.
6. See what is saved: `python3 /mnt/c/mybizz/scripts/extract.py saved PROJECT WORDS / OTHER WORDS` lists the extracts of every step on the subject. A passage it marks `STANDS` is used without opening its document again; one it marks `CHANGED` is not used. Then, every time, search the catalogue on the subject, `python3 /mnt/c/mybizz/scripts/catalogue.py find WORDS / OTHER WORDS --text`, and add each document that bears on the task. Search GBrain with the tool `search` only for what the catalogue does not settle, worded as [[[default:specifications-global/spec-search-lexicon]]](C:/dev/project-library-global/specifications-global/spec-search-lexicon.md) sets out, and add what the list does not hold. A document found only this way lacks a link; add the link.
7. For each piece of work in the task, name every passage that governs it, by its file and its heading or lines. `extract.py make LIST EXTRACT` copies each one from its file, word for word, with its address.
8. Account for the reading list. The program names in the extract each document of the list that is not quoted. Open each one that can hold a rule for this output, and add what governs. Name what was considered and left out, and why.
9. Name each conflict between two documents, with both addresses.
10. Write the extract in the step's `librarian\` folder, and return its address.

## Part 3: The QC states the criteria

11. Read the extract, the documents that hold the developer's approved intent, and the step's test specification.
12. Write the criteria. Each names its source and how it is proved: by a program, by a test or by reading.
    - Every rule of the extract has at least one criterion.
    - Every test of the test specification that concerns the task has one.
    - A passage that states no rule is named with the reason.
    - `python3 /mnt/c/mybizz/scripts/check-task.py criteria CRITERIA EXTRACT` passes.
13. Name a governing rule that the extract lacks. The Librarian adds it before the work starts.

## Part 4: The Orchestrator has the work done

14. Join the task map, the extract and the criteria in the job sheet, name the skills, and record it. A refusal names what is missing. Correct that, never by leaving out a rule that governs.
15. Choose the lightest model and effort that does the task well, and start the subagent.
16. The subagent starts the task in the ledger, reads the extract and the documents under `full`, and the passages of each piece of work before it begins that piece, does the work, and runs the evidence check until it passes.
    - Where several pieces go into one output, each is drafted in the temporary folder and joined at the end, because every rule must be opened before the first writing of the output it governs.
    - A question goes to the Orchestrator, which gets the answer from the Librarian and continues the same subagent.
    - Only a subagent and the Orchestrator are ever continued. The Librarian and the QC are started fresh for every request.
    - A continued subagent answers later. The Orchestrator ends its turn with the one word WAITING; the subagent sends its answer to the Orchestrator with SendMessage, which starts the Orchestrator again.
    - The Controller does not message an Orchestrator that has reported WAITING. It waits for the report that begins with DONE.
    - A task that grew too big stops at a finished piece. The Controller makes a new task for the rest.
17. Call the QC.

## Part 5: The QC inspects and releases

18. Run `python3 /mnt/c/mybizz/scripts/check-task.py work SHEET SESSION --since STARTED`, with the session and the start that `pdlf-task.py show` gives. It lists, as LOOK lines, what must be answered.
19. Read every output in full, in parts where it is long, and compare it with the criteria and the rules. Look above all for what no program finds:
    - two documents that disagree, the matrix and the specifications included;
    - a person who may do on a screen what the rules forbid, or may not do what the rules allow;
    - work that is complete in form and wrong in sense;
    - something the scope asks for that nobody made.
20. Write the verdict:
    - findings: each with its place, its rule by document and section, and its correction; none for a pass;
    - answers: one for each LOOK line, copied exactly, with the answer and its source.
21. With findings, the Orchestrator returns them to the same subagent in one list. The waiting of point 16 applies. After the correction the evidence check runs again, and the QC inspects again.
22. Record the verdict with `python3 /mnt/c/mybizz/scripts/pdlf-task.py pass SHEET VERDICT`. Findings empty the pass. Without findings, close the task with `pdlf-task.py close SHEET`.
23. For each finding, name what let it through: a rule nobody named, a missing link, a check that does not exist. The Librarian corrects the knowledge; the Controller corrects everything else.

## Part 6: The Librarian brings the knowledge level

24. Take each document that the task created or changed into the catalogue, with its links and topics, and bring the maps level. GBrain follows when `commit-all.sh` runs at the planned stop.

The Orchestrator then takes the next task, or closes the step and reports to the Controller.

## Governance during the work: Cupcake

1. Cupcake judges every tool call before it is carried out. A call that is allowed gives no message.
2. When a call is refused, read the message. It names the rule's subject and the right way.
3. Take the right way it names. Never repeat the call in another form, through another tool or through another agent.
4. When no right way leads to the result, stop that action and report the exact message: a subagent to the Orchestrator, the Orchestrator and the QC to the Controller.
5. The Controller decides whether the action was wrong or the rule is wrong. It corrects a wrong rule in its source, with one action the rule must refuse and one it must allow.
6. The developer has the rule compiled and tested with `mb-compile-rules`, and installs it. The new rules hold for sessions opened after that.
7. When Cupcake gives no judgement, every call is refused. All work stops, and the Controller tells the developer.

The rules, with the agent each one governs and what it refuses: [[[pdlf:pdlf-library/agency/agency-config]]](C:/pdlf/pdlf-library/agency/agency-config.md), The Cupcake rules.

## Reporting

- Every fault and conflict goes to the Controller with a proposed correction. Only a question of what a product does, for whom or at what cost goes on to the developer.
- A setting or fault of a tool, a program or a PDLF document is the Controller's to settle. The documents say what is right.

## Checks of the Agency itself

| Check | Method | Run by |
|---|---|---|
| Installed copies | `cmp /mnt/c/mybizz/scripts/agents/{name}.md ~/.claude/agents/{name}.md` says nothing, for each agent | agent |
| The skills | `cmp` of the source of each skill with its installed copy, both named in the configuration, says nothing. For the four skills of Source 2 the front matter differs, and the text below it is the same | agent |
| The Cupcake rules | `cmp` of each compiled rule with its installed copy, both named in the configuration, says nothing | agent |
| Cupcake works | The checks of [[[mybizz-config-docs:cupcake/cupcake-reference]]](C:/mybizz/mybizz-config-docs/cupcake/cupcake-reference.md) | developer |
| The system map | `python3 /mnt/c/mybizz/scripts/build-sysmap.py` says `up to date` | agent |
| The ledger has the lock | `bash /mnt/c/mybizz/scripts/pdlf-sql.sh "SELECT tgname FROM pg_trigger WHERE NOT tgisinternal"` lists `tasks_guard`, `steps_guard` and `steps_reopened` | agent |

## Authoritative sources

| Source | Where |
|---|---|
| Agents of Claude Code | https://code.claude.com/docs/en/sub-agents |
| The Cupcake rules | `C:\dev\project-library-global\rules-cupcake-global\` |
| The skills | `C:\pdlf\pdlf-library\skills-local\`, and the repositories of the four skills named in the configuration |
| The programs | `C:\mybizz\scripts\`: `reading-list.py`, `check-task.py`, `check-screens.py`, `pdlf-task.py`, `map-links.py`, `build-sysmap.py`, `agency-watch.py`, `pdlf-lock.sql` |

## Do not

- Do not search for a rule. Ask the Librarian.
- Do not start a task without a recorded job sheet.
- Do not judge or release one's own work.
- Do not tell the QC anything but the name of the task.
- Do not go round a refusal of Cupcake or the lock.
- Do not edit an installed copy of an agent, a skill, a rule or a program. Change its source.
- Do not put a technical question to the developer.

## Links

- **Governs:** [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how a step is run and closed).
- **Uses:** [[[pdlf:pdlf-library/agency/agency-config]]](C:/pdlf/pdlf-library/agency/agency-config.md); [[[pdlf:pdlf-library/agency/agency-learnings]]](C:/pdlf/pdlf-library/agency/agency-learnings.md); [[[pdlf:pdlf-library/agency/agency-scope]]](C:/pdlf/pdlf-library/agency/agency-scope.md); [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md); [[[pdlf:pdlf-library/specifications-local/spec-postgres-ledger]]](C:/pdlf/pdlf-library/specifications-local/spec-postgres-ledger.md) (the tasks table); [[[mybizz-os-docs:os-reference-docs/documentation-linking-explainer]]](C:/mybizz/mybizz-os-docs/os-reference-docs/documentation-linking-explainer.md) (links and their kinds); [[[mybizz-os-docs:os-reference-docs/sysmap]]](C:/mybizz/mybizz-os-docs/os-reference-docs/sysmap.md).
- **Topics:** PDLF; documents.
