---
title: "a07-explainer"
doc-id: "mb-e7e98a42"
updated: "2026-12-26"
type: step
aliases: ["mb-e7e98a42"]
---
# Step 7 — Create App 3: Explainer

## What it is

Step 7 is the entry point `create-client-template`. Its job: App 3, `blank_client_template`, entered into PDLF once App 1 is finished and the project is shown healthy, so that Step 11 sets it up and Steps 47 and 48 build it and its release image definition. The design steps do not run for it, because it holds only App 1's table definitions, one startup module, the scheduled tasks and its dependency on App 2. The same run connects the project's `{slug}-deploy` repository.

## How it works

David starts a Claude Code session in the project's workspace, `Projects-<name>`, and runs `/pdlf-init`, then chooses this entry. The orchestrator checks App 1 is finished, runs the health check, asks whether App 3 exists and writes the entry record. The run continues at Step 11, route C.

## Why it works this way

- **After App 1, during the wait.** App 3 takes App 1's tables, so App 1 must be finished; the product is released only once App 3 is done.
- **No design steps.** App 3 is built from App 1's schema; there is nothing in it to scope or review.
- **`{slug}-deploy` with App 3.** The release image runs App 3, so the repository that defines the image is connected in the same run.
- **It only records.** An entry point asks and writes the entry record; every change to the project is made by the steps it joins, where it is checked.

## What has to happen

- David starts a Claude Code session in the project's workspace, `Projects-<name>`, and runs `/pdlf-init`.
- David answers the entry's questions.
- After the entry the run goes on by itself, step by step, to its first planned stop.
