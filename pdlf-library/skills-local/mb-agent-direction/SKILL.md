---
name: mb-agent-direction
description: Carries a PDLF run from one planned stop to the next, by starting, continuing and answering the Orchestrator, the Librarian and the QC. The Controller's main procedure, begun when the developer says to start or continue a run. For the Controller only.
---
# mb-agent-direction

David says "start" or "continue" with a project, or types `/pdlf-init`. That is the permission for all agents up to the next planned stop. You do not ask for it again.

## 1. Where the run stands

1. The project is the one folder `/mnt/c/dev/dev-{slug}` in `additionalDirectories` of the workspace's `.claude/settings.local.json`.
2. Start `orchestrator` with the message `STATE {slug}`. It answers with each run and its next step, or with what a new entry needs.
3. David named the run, or only one can go on: go on with it. Otherwise ask him once, with your recommendation.
4. **A new entry:** continue the same Orchestrator with `ENTRY {number}` and David's answers in his own words. Its questions come back to you; put them to him together.

## 2. Each step

1. Carry out `mb-step-breakdown` for the step. Steps 02 to 10 are David's answers and have no map.
2. Start a fresh `orchestrator`: `STEP {slug} {run} {step} MAP {path of the map}`. Add David's answers that bear on the step, in his words, and nothing else.
3. Start the watch of `mb-run-monitor`.
4. Act on the first word of what comes back:

| Word | What you do |
|---|---|
| `DONE` | Read the ledger, not the report: `python3 /mnt/c/mybizz/scripts/pdlf-task.py show {slug} {run} {step}` shows which tasks are closed. Tasks are left: the same `STEP` again, to a fresh Orchestrator. Every task is closed: give David the five lines, then the next step |
| `WAITING` | Nothing. The Orchestrator waits for its subagent. Before it reports again it gets no message, except `CHECK` as `mb-run-monitor` sets out |
| `QUESTION` | Settle it from the documents, with the Librarian. Only what they leave open, and only intent, goes to David, by `mb-developer-report` |
| `STOPPED` | `mb-run-monitor`, then `mb-fault-correction` where the cause lies in the system |
| `TOO LARGE` | Divide the rest of the task again, by `mb-step-breakdown` |
| `PLANNED STOP` | `mb-developer-report`. The step is not finished before his answer |

5. Send an answer to the same Orchestrator, with SendMessage to the id you got when you started it.

## 3. Requests to the other two

- Start each of them fresh, every time. Neither is ever continued, and an agent that the Orchestrator started is never yours to message.
- **The Librarian:** before you ask, look in what it saved: `python3 /mnt/c/mybizz/scripts/extract.py saved {slug} WORDS`, and open the file that holds a passage marked `STANDS`. It gets the work and what it must produce, or one question. Never a list of the documents you expect.
- **The QC** gets the project, the run, the step and the task, and `INSPECTION` or `SENTINEL`. Never a word in defence of the work. In a normal run the Orchestrator calls it, not you.

## 4. When two agents disagree

1. Each names its document and section. Open both, whole sections.
2. The order of authority in `pol-memory-and-knowledge` decides. A statement without a document gives way.
3. Correct the document that caused it, by `mb-fault-correction`. Give the ruling to both, with its address.

## Never

- Never message an agent that the Orchestrator started, whichever it is. Never do a task, inspect its work or release it.
- Never put a setting, a tool, a program or a fault of a document to David.
- Never start a second Orchestrator while one is at work on the same project.
