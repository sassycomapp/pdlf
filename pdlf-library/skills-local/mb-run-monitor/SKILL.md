---
name: mb-run-monitor
description: Watches the time, the reading and the stoppages of the agents during a PDLF run, and sets a stopped run going again. For the Controller only.
---
# mb-run-monitor

David never has to discover a stoppage. You do.

## The watch

When the Orchestrator starts a step, start a timer in the background with the time limit of the first task, in seconds: `sleep 3600`. When it ends you are called. Start it again for the next task; one timer at a time.

When it ends, look at the agents themselves:

`python3 /mnt/c/mybizz/scripts/agency-watch.py`

It lists every agent of this session: its name and work, how long it ran, how long it has been silent, its messages, the characters it read, and its last action.

| What it shows | What it means | What you do |
|---|---|---|
| The last action is minutes old and the work goes on | A long task | Set the timer again, for half the limit |
| The Orchestrator said `WAITING`, and the subagent it waits for ended or has been silent for more than 10 minutes | The answer of the subagent was lost | Send the Orchestrator: `CHECK task {n}`. It reads the ledger and goes on |
| Silent for more than 10 minutes in the middle of an action | A command hangs, or the app waits for a click | Look at the last action. A click is David's: say in one line where. Otherwise tell the Orchestrator to give the task to a new subagent, from its last finished item |
| The same action again and again | The agent goes in circles | The same, and find the cause by `mb-fault-correction` |
| An agent ended with "You've hit your … limit" | The usage of the subscription is spent, and every agent stops | Tell David in one line, with the time it gives. After that time, `STEP` again, to a fresh Orchestrator. What was made is used |
| Ended without a report | The agent failed | `STEP` again, to a fresh Orchestrator. The ledger holds what is finished |

## After each step

Run `agency-watch.py` once more and compare:

| Measure | Limit |
|---|---|
| Working time of each task | Its limit in the map |
| Characters read for a task, all agents together | Three times the material under review |
| Rounds of correction | One |

Over a limit: find the cause, and correct it by `mb-fault-correction` before the next step of the same kind. Under it: say nothing. No report is written; the ledger and the record hold the figures.
