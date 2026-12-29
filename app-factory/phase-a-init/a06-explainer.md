---
title: "a06-explainer"
doc-id: "mb-2becc3e4"
updated: "2026-12-26"
type: step
aliases: ["mb-2becc3e4"]
---
# Step 6 — Release into App 2: Explainer

## What it is

Step 6 is the entry point `compile-master-template`. Its job: a release of App 1's approved code into App 2, `master_template`, entered into PDLF after the project is shown healthy and App 1's suite passes, so that the release steps start from a sound App 1.

## How it works

David starts a Claude Code session in the project's workspace, `Projects-<name>`, and runs `/pdlf-init`, then chooses this entry. The orchestrator checks App 1 is finished and has no active run, runs the health check and App 1's whole test suite, asks David to confirm the release and writes the entry record. The run continues at Step 41.

## Why it works this way

- **A passing App 1 only.** App 2 is built into the release image every client instance runs; a fault released into it reaches every client.
- **Finished work only.** A release taken while another run of App 1 is half built would carry that half to every client.
- **It only records.** An entry point asks and writes the entry record; every change to the project is made by the steps it joins, where it is checked.

## What has to happen

- David starts a Claude Code session in the project's workspace, `Projects-<name>`, and runs `/pdlf-init`.
- David answers the entry's questions.
- After the entry the run goes on by itself, step by step, to its first planned stop.
