---
title: "a10-explainer"
doc-id: "mb-edac8bf6"
updated: "2026-12-26"
type: step
aliases: ["mb-edac8bf6"]
---
# Step 10 — Update to Mgmt: Explainer

## What it is

Step 10 is the entry point `update-management-app`. Its job: an update to Mgmt entered into PDLF, after the project is shown healthy, as a feature when it changes what the app does, and as a correction when something works wrongly, with the root cause found and one ticket written.

## How it works

David starts a Claude Code session in the project's workspace, `Projects-<name>`, and runs `/pdlf-init`, then chooses this entry and names the update. The orchestrator checks the app is finished and no other run of it is active, runs the health check and the baseline suite, asks for the update and whether it is a change or a fault, finds the root cause of a fault and writes the entry record. A feature continues at Step 12. A correction continues at Step 35 with its one ticket.

## Why it works this way

- **A change of behaviour is a feature.** It needs describing and reviewing; a correction only repairs what the approved design already says, so it goes straight to the build step.
- **One plain question.** David knows what is wrong or wanted; which step comes next is PDLF's to know.
- **The root cause first.** A fix made before the cause is found treats the symptom.
- **Mgmt only.** App 3 has no updates of its own: it changes only at a release, in Step 42.
- **It only records.** An entry point asks and writes the entry record; every change to the project is made by the steps it joins, where it is checked.

## What has to happen

- David starts a Claude Code session in the project's workspace, `Projects-<name>`, and runs `/pdlf-init`.
- David answers the entry's questions.
- After the entry the run goes on by itself, step by step, to its first planned stop.
