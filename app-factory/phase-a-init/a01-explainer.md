---
title: "a01-explainer"
doc-id: "mb-64791255"
updated: "2026-12-29"
type: step
aliases: ["mb-64791255"]
---
# Step 1 — Orchestrator: Explainer

## What it is

The orchestrator is the agent that carries one Mybizz project through PDLF. It is Step 1, but it is not a step like the others: it is what runs them. It finds where the project's work stands, takes a new entry when David starts new work, and has the steps of a run carried out in order, up to the next planned stop.

David starts each stretch of the run. Within it the orchestrator works on by itself, solves what is technical and reports after every step. It stops wherever a decision belongs to David.

## How it works

David starts a Claude Code session in the project's workspace and types `/pdlf-init`. That starts a small skill, which tells the agent to follow this step's reference with this step's configuration.

The orchestrator first checks the ledger answers, then looks for unfinished work. Every run of the project is in the ledger: its entry's row and a row for every step it has reached. A run that has not reached its end is offered to David at the point where it stopped. A product that has finished building may be waiting for the management app or for its client template; the orchestrator says so and waits.

When David starts new work, he chooses one of the entries, Steps 2 to 10: a new application, an application that brings context, a feature, an update, a release, the client template or the management app. The orchestrator checks the entry is allowed, checks a project already in PDLF is healthy, asks the entry's questions and writes the entry record into the ledger. Every later step reads it from there. A change that only repairs a fault is a correction: the entry writes its one ticket and the run starts straight at building.

The session David starts is the leading session. It sets its own model, effort and mode, which David confirms with a click where the app asks. It then goes through the run's route, the list of its steps in order. Before each step it checks that the steps it depends on are complete and every gate before it has passed.

Most steps are carried out in a session of their own, which the leading session starts with the lightest model and effort that do the work well. A ticket is one such session, from building to triage. The work is shared by the four agents of the Agency ([[[pdlf:pdlf-library/agency/agency-explainer]]](C:/pdlf/pdlf-library/agency/agency-explainer.md)). Before a task starts, the Controller has cut it from the step, the Librarian has supplied the rules that govern it, and the QC has stated what it must meet. When it ends, a program checks the evidence and the QC inspects the work. Only then does the ledger let it close. The leading session tells David in five short lines what was done, and starts the next. A step David takes part in, and every gate, runs in the leading session itself, so David talks to one session only.

At a planned stop the leading session shows David what there is to approve or to try, everything that waits for his decision, and nothing that is technical. After his answer the stretch ends. David starts the next one with `/pdlf-init`.

At a gate, the step shows David the gate summary. When he says yes, the orchestrator gives him a one-line command, `pdlf-gate.sh`, which records his approval in the ledger. The orchestrator then reads the ledger to check it is there.

## Why it works this way

- **It starts in the project's workspace.** Everything a run writes belongs to one project. The workspace settings let the agent write anywhere in that project and make every other write ask David, PDLF included.
- **The skill is only a launcher.** The steps' documents are the design, so a correction to a step never changes the skill.
- **It resumes, never restarts.** The orchestrator finds where a run stopped from the ledger alone, so David never has to remember it, and nothing already done is done again. A project starts again as a new run only when David says so: its earlier runs are renamed as retired, so their records stay and their run names are free.
- **Claude saves the work.** Every step ends committed and on GitHub, through one script that reaches only the project's own repositories. App 2 and the release tags stay with David, because they reach clients.
- **Each step opens its row at the start.** A step that stopped part-way through is then visible, and is the step the run resumes at.
- **One run at a time changes an app.** Unfinished work can then never be released along with finished work, and a fault found during a release is corrected on the code being released.
- **Products wait after building.** A release needs the management app and the client template, so no product is released before they exist.
- **The entry record is in one place.** Every step reads how the run began from the entry's row.
- **David records every gate.** A gate is the point where David commits to everything before it. The ledger's permissions block the agent from writing a gate, so a passed gate is always David's decision.
- **Planned stops, not a stop at every step.** Most steps leave David nothing to decide. The stops stand where a mistake would be costly to undo, and where there is something for him to try. A report after every step keeps him informed without holding up the work.
- **A session for each task.** A step is cut into tasks that each fit one session. Each starts with an empty memory and opens its own documents, so nothing of an earlier step is carried along by mistake. The leading session stays small, because it holds only results.
- **The model and effort fit the task.** The leading session chooses them from the difficulty the job sheet states: a light model wherever it does the job well, a heavier one only where the job needs it. David never has to choose.
- **No session passes its own work.** What a session says about its own reading proves nothing. The passes come from the session's record, from tests and from two readers who did not do the work, and the ledger refuses to close anything without them.
- **The devlog is made, not written.** It shows David every step of the project at a glance. Because it is made from the ledger each time, it cannot disagree with it.
- **One run order.** The routes and dependencies are written once, in this step's configuration, so the orchestrator and every step's own check read the same order.

## What has to happen

- David installs the `pdlf-init` skill, and again whenever its source changes.
- For a new project, David sets up the App 1 folder and the workspace before the first `/pdlf-init`.
- David chooses the run to continue or the entry to take, and answers the entry's questions.
- David says when a project starts again as a new run, and confirms which runs are retired.
- David starts each stretch with `/pdlf-init` in a new session, and types "continue" if the app pauses one.
- David records every gate's approval with `pdlf-gate.sh`.
