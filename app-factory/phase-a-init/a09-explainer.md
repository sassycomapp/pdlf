---
title: "a09-explainer"
doc-id: "mb-37bd0ef7"
updated: "2026-12-26"
type: step
aliases: ["mb-37bd0ef7"]
---
# Step 9 — Feature for Mgmt: Explainer

## What it is

Step 9 is the entry point `add-feature-management-app`. Its job: a new feature for Mgmt entered into PDLF with its statement and its own short name, after the project is shown healthy, so that Step 12 describes the feature against the app's approved design without re-scoping the app.

## How it works

David starts a Claude Code session in the project's workspace, `Projects-<name>`, and runs `/pdlf-init`, then chooses this entry and names the feature. The orchestrator checks the app is finished and no other run of it is active, runs the health check and the app's whole test suite as the baseline, asks for the feature in David's words and writes the entry record. The run continues at Step 12, route C.

## Why it works this way

- **A feature, not a new application.** The app is already defined; the feature path describes only the feature, against the approved design.
- **A finished app only.** A feature is designed against what is built, not against a design still under way.
- **A baseline first.** A failure found after the feature is built is only the feature's if the suite passed before it.
- **Mgmt only.** App 3 has no features of its own: it changes only at a release, in Step 42.
- **It only records.** An entry point asks and writes the entry record; every change to the project is made by the steps it joins, where it is checked.

## What has to happen

- David starts a Claude Code session in the project's workspace, `Projects-<name>`, and runs `/pdlf-init`.
- David answers the entry's questions.
- After the entry the run goes on by itself, step by step, to its first planned stop.
