---
title: "a05-explainer"
doc-id: "mb-7fc09dcb"
updated: "2026-12-14"
---
# Step 5 — Update to App 1: Explainer

## What it is

Step 5 is the entry point `update-main-app`. Its job: an update to App 1 entered into PDLF, after the project is shown healthy, as a feature when it changes what the app does and otherwise at the step David names, with the root cause of a fault found first, so that a correction never re-scopes the application.

## How it works

David starts a Claude Code session in the project's workspace, `Projects-<name>`, and runs `/pdlf-init`, then chooses this entry. The orchestrator runs the health check, asks its questions, runs the app's whole test suite once as the baseline, and writes the entry record. The run continues at Step 12 for a Feature run; otherwise the step David names.

## Why it works this way

- **A change of behaviour is a feature.** It needs describing and reviewing; a correction does not, and goes straight to the step that makes it.
- **The root cause first.** A fix made before the cause is found treats the symptom.
- **It only records.** An entry point asks and writes the entry record; every change to the project is made by the steps it joins, where it is checked.

## What has to happen

- David starts a Claude Code session in the project's workspace, `Projects-<name>`, and runs `/pdlf-init`.
- David answers the entry's questions.
- David runs `/mb-close-out` when the entry stops, and says "continue".
