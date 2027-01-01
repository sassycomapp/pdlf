---
title: "e35-explainer"
doc-id: "mb-7febe5a3"
updated: "2027-01-01"
type: step
aliases: ["mb-7febe5a3"]
---
# Step 35 — Build: Explainer

## What it is

Step 35 builds one ticket of an application and proves it works. It is the first step of the ticket run that ends at Step 39. It runs once for every ticket, in build order.

## How it works

The agent checks that the ticket and its approved documents agree, builds the server code test-first, then the forms exactly as David approved them, and reviews both against the standards. It then connects the forms to the server code, and checks that only that connecting work changed and that each connection does what its spec sheet states. The agent saves the app, opens every form and tries every flow in the browser, and has the security review run.

## Why it works this way

- **Server first, then forms.** A form is wired to code that already works, so a fault is found in one place.
- **Built as approved.** Each form comes from the screen requirement David approved. The agent compares it with that requirement in the browser, and David sees it at the group review.
- **One hand builds and connects.** The agent that wrote the server code and the forms knows both sides of each connection, so David carries no prompts from one tool to another.
- **No agent judges its own work.** The QC, which did not write the ticket, inspects it whole at Step 39 and alone locks it.
- **The sign-off is last.** David signs off once for a group of tickets, after the reviews and corrections, so what he approves is what ships.

## What has to happen

- David answers only what the documents do not settle: a change to an approved screen, or to what the app does.
