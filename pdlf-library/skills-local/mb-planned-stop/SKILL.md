---
name: mb-planned-stop
description: Prepares and holds a planned stop of a PDLF run, and carries out what follows from the developer's answer. For Claude in a PDLF run.
---
# mb-planned-stop

Which stops a run has is in `a01-config.md`, The planned stops.

## 1. Before

1. Every step of the stretch is locked and closed, except the gate step's own row. No technical finding is open. Every repository of the project is saved and level with GitHub. What is not, is put right first.
2. Correct what waits in `planned-work/system-faults.md`, by `mb-fault-correction`.
3. Collect:
   - what David approves or tries: the gate block, the group's finished features, or the result to read;
   - every question of the stretch that waited for him, each with a recommendation;
   - the facts under `## Facts for approval` in every session page since the last stop, without repeats;
   - every file in an `outside/` folder of the stretch, with the repository it belongs to.
4. At a gate, the summary is as `spec-gate-procedure.md` sets out, with the Full BFT passed. For a group of tickets, section 7 of `e35-reference.md`.
5. In one message to `librarian`: prepare the project's documents by `mb-project-docs` up to its presentation, and check each governed fact by `mb-submit-memory` up to its report.

## 2. With David

Show him, in this order: what is finished; what he approves or tries, with exactly what to look at; the facts to be remembered, as one short list; the question, yes or no.

**Yes:**

1. At a gate, give him the gate's command from `a01-config.md`, "The gates". Never run it. When he says it ran, read the gate's row in `gates`. Not there, or not passed: tell him that it is not recorded yet.
2. Close the step, by `mb-ledger-record`.
3. Have the Librarian finish what he approved: the project's documents, the facts, the catalogue and the maps.
4. Save the project library.
5. When files for outside the project are ready, or a repository outside the project changed, give him one command that puts them in place and ends with `commit-all.sh`. Compare each file with its original (`cmp`) and remove the `outside/` folder.
6. The five lines, for the whole stretch. The last says: open a new session and type `/pdlf-init`.

**No:** write his words into the row's `blockers`. Give `python3 /mnt/c/mybizz/scripts/pdlf-task.py start {slug} {run} {step}` for a new round, correct what he named, have the QC lock it, and hold the stop again.
