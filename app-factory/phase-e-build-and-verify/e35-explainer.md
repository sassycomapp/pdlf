---
title: "e35-explainer"
doc-id: "mb-7febe5a3"
updated: "2026-12-26"
---
# Step 35 — Build: Explainer

## What it is

Step 35 builds one ticket of an application and proves it works. It is the first step of the ticket run that ends at David's gate in Step 39. It runs once for every ticket, in build order.

## How it works

The agent checks that the ticket and its approved documents agree, builds the server code test-first, then the forms exactly as David approved them, and has a helper review both. David then does one list of hand actions: commit the app, look at each form, and have Anvil's own agent connect the forms to the server code. The agent checks that only that connecting work changed, tries every flow in the browser, and has the security review run.

## Why it works this way

- **Server first, then forms.** A form is wired to code that already works, so a fault is found in one place.
- **Built as approved.** Each form comes from the screen requirement David approved, and David sees it in Anvil before it is wired.
- **One list, one stop.** David's time is taken once, for the things only he can do.
- **No agent judges its own work.** A helper with an empty memory reviews what the agent wrote.
- **The sign-off is last.** David signs off once, at the gate, after the reviews, so what he approves is what ships.

## What has to happen

- David does the one list the agent gives him, in order.
- David answers only what the documents do not settle: a change to an approved screen, or to what the app does.
