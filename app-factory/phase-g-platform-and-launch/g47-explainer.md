---
title: "g47-explainer"
updated: "2026-12-26"
doc-id: "mb-8db8eb09"
type: step
aliases: ["mb-8db8eb09"]
---
# Step 47 — Client App (App 3): Explainer

## What it is

Step 47 makes App 3, the small app that every client's copy of the product runs.

## How it works

App 3 borrows everything it shows and does from App 2, the released application. It keeps only what has to sit with the client's own data: the list of tables, the sign-in rules, one line that opens the first screen, and the timetable of jobs that run by themselves.

## Why it works this way

- **One place for code.** A fix made once reaches every client.
- **Nothing extra.** A screen or piece of code added to App 3 would silently replace App 2's version for every client, so the build refuses it.
- **Copied from App 1 by script.** The tables and settings are the tested ones, not retyped.
- **Empty screens are expected.** App 2 is filled at the first release, so Anvil shows a warning until then. The trial image of the next step is what proves App 3 works.

## What has to happen

- The product's release is ready (Step 41) and Step 11 has set up App 3.
- David presses Resolve in Anvil.
