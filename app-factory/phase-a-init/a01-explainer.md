---
title: "a01-explainer"
doc-id: "mb-64791255"
updated: "2026-12-26"
---
# Step 1 — Orchestrator: Explainer

## What it is

The orchestrator is the agent that carries one Mybizz project through PDLF. It is Step 1, but it is not a step like the others: it is what runs them. It finds where the project's work stands, takes a new entry when David starts new work, and runs the steps of a run in order, stopping for David after every one.

The orchestrator never runs on its own. It is David's tool, and it stops wherever a decision belongs to him.

## How it works

David starts a Claude Code session in the project's workspace and types `/pdlf-init`. That starts a small skill, which tells the agent to follow this step's reference with this step's configuration.

The orchestrator first checks the ledger answers, then looks for unfinished work. Every run of the project is in the ledger: its entry's row and a row for every step it has reached. A run that has not reached its end is offered to David at the point where it stopped. A product that has finished building may be waiting for the management app or for its client template; the orchestrator says so and waits.

When David starts new work, he chooses one of the entries, Steps 2 to 10: a new application, an application that brings context, a feature, an update, a release, the client template or the management app. The orchestrator checks the entry is allowed, checks a project already in PDLF is healthy, asks the entry's questions and writes the entry record into the ledger. Every later step reads it from there. A change that only repairs a fault is a correction: the entry writes its one ticket and the run starts straight at building.

Once it knows the step, the orchestrator sets its own session for it: the model, the effort and the mode that accepts edits. David confirms with a click where the app asks.

The orchestrator then runs the run's route, the list of its steps in order. Before each step it checks that the steps it depends on are complete and every gate before it has passed. Every step opens its own row as it starts and ends by asking David to close out the session. The next step starts in a new session. The one exception is the building of a ticket, which runs in one session up to its gate.

At a gate, the step shows David the gate summary. When he says yes, the orchestrator gives him a one-line command, `pdlf-gate.sh`, which records his approval in the ledger. The orchestrator then reads the ledger to check it is there.

## Why it works this way

- **It starts in the project's workspace.** Everything a run writes belongs to one project. The workspace settings let the agent write anywhere in that project and make every other write ask David, PDLF included.
- **The skill is only a launcher.** The steps' documents are the design, so a correction to a step never changes the skill.
- **It resumes, never restarts.** The orchestrator finds where a run stopped from the ledger alone, so David never has to remember it, and nothing already done is done again. A project starts again as a new run only when David says so: its earlier runs are renamed as retired, so their records stay and their run names are free.
- **Each step opens its row at the start.** A step that stopped part-way through is then visible, and is the step the run resumes at.
- **One run at a time changes an app.** Unfinished work can then never be released along with finished work, and a fault found during a release is corrected on the code being released.
- **Products wait after building.** A release needs the management app and the client template, so no product is released before they exist.
- **The entry record is in one place.** Every step reads how the run began from the entry's row.
- **David records every gate.** A gate is the point where David commits to everything before it. The ledger's permissions block the agent from writing a gate, so a passed gate is always David's decision.
- **The model and effort are fixed for each step.** The steps that decide or audit get the most thought, and fixed checks get a lighter model. Written once in the configuration, the choice is the same every time, and David never has to make it.
- **The devlog is made, not written.** It shows David every step of the project at a glance. Because it is made from the ledger each time, it cannot disagree with it.
- **One run order.** The routes and dependencies are written once, in this step's configuration, so the orchestrator and every step's own check read the same order.

## What has to happen

- David installs the `pdlf-init` skill, and again whenever its source changes.
- For a new project, David sets up the App 1 folder and the workspace before the first `/pdlf-init`.
- David chooses the run to continue or the entry to take, and answers the entry's questions.
- David says when a project starts again as a new run, and confirms which runs are retired.
- David runs `/mb-close-out` after every step.
- David records every gate's approval with `pdlf-gate.sh`.
