---
title: "c19-explainer"
doc-id: "mb-740d0f81"
updated: "2026-12-26"
---
# Step 19 — Tickets: Explainer

## What it is

Step 19 breaks the locked plan into tickets, in the order they can be built. A ticket is a feature, or a group of parts of a large one. The tickets are the build list the rest of PDLF works through.

## How it works

The agent reads one feature's full folder at a time, and Matt Pocock's `to-tickets` skill turns it, with the plan and the test plan, into tickets in the project library's `pdlf-tickets` folder. A ticket list shows which are finished, so the work can span several sessions. The order is fixed by the UI production method: the layouts and shared parts first, then sign-in, then every other feature as its dependencies allow.

Each ticket names what it builds: each form, server function and table, the acceptance tests, the security criteria, and the plan's security, retention and export duties. The agent writes the user flows, Archify draws them and the flow of each ticket that crosses more than one form, and David approves the drawings' scope in one list and then the ticket list.

## Why it works this way

- **Every form is known.** Step 22 designs one form at a time from the tickets, so naming each form here means none is missed.
- **One sitting each.** A ticket small enough to build and test in one session is never left half built.
- **Nothing from the plan is lost.** The build reads the tickets, so every security, retention and export duty is written on one.
- **Buildable order.** Nothing is built before what it rests on.
- **Done is defined.** A ticket that names its tests says exactly when it is finished.

## What has to happen

- David approves the scope of the flow diagrams.
- David approves the ticket list.
- David commits the project library, with `commit-all`, after `/mb-close-out`.
