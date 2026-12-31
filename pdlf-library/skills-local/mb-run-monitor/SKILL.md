---
name: mb-run-monitor
description: Watches the time, the reading and the stoppages of the agents during a PDLF run, reports a stopped agent within 10 minutes, and sets a stopped run going again. For the Controller only.
---
# mb-run-monitor

David never has to discover a stoppage. You do, and tell him within 10 minutes.

## The watch

While a step runs, keep one timer in the background: `sleep 300`. Each time it ends, run `python3 /mnt/c/mybizz/scripts/agency-watch.py`, and start the timer again.

It lists every agent of this session: its name and work, how long it ran, how long it has been silent, its messages, the characters it read, and its last action. An agent that should be working and has been silent for 5 minutes or more has stopped: looking every 5 minutes, you learn of it within 10. Then tell David in one plain line what stopped and what you are doing, and do it.

| What it shows | What it means | What you do |
|---|---|---|
| The Orchestrator said `WAITING`, and the subagent it waits for has ended or stopped | The answer of the subagent was lost | Send the Orchestrator: `CHECK task {n}`. It reads the ledger and goes on |
| Silent in the middle of an action | A command hangs, or the app waits for a click | Look at the last action. A click is David's: say in one line where. A long test goes on: say so only when it passes its own time. Otherwise tell the Orchestrator to give the task to a new subagent, from its last finished item |
| The same action again and again | The agent goes in circles | The same, and find the cause by `mb-fault-correction` |
| An agent ended with "You've hit your … limit" | The usage of the subscription is spent, and every agent stops | Tell David the time it gives. After that time, `STEP` again, to a fresh Orchestrator. What was made is used |
| Ended without a report | The agent failed | `STEP` again, to a fresh Orchestrator. The ledger holds what is finished |

## After each step

Run `agency-watch.py` once more and compare:

| Measure | Limit |
|---|---|
| Working time of each task | Its `minutes` in the map |
| Characters read for a task, all agents together | Under 1,500,000 |
| Rounds of correction | One |
| Agents whose memory was cleared | None |

Over a limit: find the cause, and correct it by `mb-fault-correction` before the next step of the same kind. Under it: say nothing. No report is written; the ledger and the record hold the figures.
