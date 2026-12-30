---
name: mb-planned-stop
description: Prepares a planned stop of a PDLF run for the Controller, and carries out what follows from the developer's answer. For the Orchestrator only.
---
# mb-planned-stop

Which stops a run has is in `a01-config.md`, The planned stops. The Controller holds the stop with David. You prepare it and finish it.

## 1. Before

1. Every step of the stretch is closed, except the gate step's own row. No technical finding is open. Every repository of the project is saved and level with GitHub. What is not, is put right first.
2. Collect:
   - what David approves or tries: the gate block, the group's finished features, or the result to read;
   - every question of the stretch that waited for him, each with a recommendation;
   - the facts under `## Facts for approval` in every session page since the last stop, without repeats;
   - every file in an `outside/` folder of the stretch, with the repository it belongs to.
3. At a gate, the summary is as `spec-gate-procedure.md` sets out, with the Full BFT passed. For a group of tickets, section 5 of `e39-reference.md`; the runs of the test suite and the visible browser are done by a subagent.
4. End your turn: `PLANNED STOP {step}`, then these four parts under those headings.

## 2. After his answer

**`ANSWER yes`:**

1. At a gate, read its row in `gates`. Not there, or not passed: `QUESTION`, "the gate is not recorded yet".
2. Close the step, by `mb-ledger-record`.
3. When files for outside the project were put in place, compare each with its original (`cmp`), and have a subagent remove the `outside/` folder.
4. Save the project library.
5. End with `DONE` and the five lines, for the whole stretch.

**`ANSWER no`:** write his words into the row's `blockers`. Tell the Controller `QUESTION: a task for the correction`, with what must change. When the map holds the new task, go on with it by `mb-task-assignment`, and hold the stop again.
