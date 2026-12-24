---
title: "a08-explainer"
doc-id: "mb-714f8928"
updated: "2026-12-25"
---
# Step 8 — Create Mgmt: Explainer

## What it is

Step 8 is the entry point `create-management-app`. Its job: Mgmt, the management app, entered into PDLF for the project `mb-5-mgmt`, once the four projects are built and shown healthy, so that Step 11 sets it up and Steps 12 to 16 design it: it creates, releases to and removes client instances through each application server's provisioning runner, receives every client instance's heartbeat, resizes a client's container and the database service when they need it, enforces every client's fair-use limits, runs each client's exit handover, and reminds David of Mybizz's insurance, certification and company deadlines.

## How it works

David starts a Claude Code session in the project's workspace, `Projects-<name>`, and runs `/pdlf-init`, then chooses this entry. At Mgmt's first entry there is nothing in PDLF yet to check: the orchestrator asks the project's name and mode and writes the project's row, and Step 11 sets up the project library and runs the health check at its end. At any later entry the orchestrator runs the health check first. It asks its questions and writes the entry record. The run continues at Step 11, route C.

## Why it works this way

- **Designed, unlike App 3.** Mgmt is an application of its own, with its own users and work, so it runs through the design steps.
- **It only records.** An entry point asks and writes the entry record; every change to the project is made by the steps it joins, where it is checked.

## What has to happen

- David starts a Claude Code session in the project's workspace, `Projects-<name>`, and runs `/pdlf-init`.
- David answers the entry's questions.
- David runs `/mb-close-out` when the entry stops, and says "continue".
