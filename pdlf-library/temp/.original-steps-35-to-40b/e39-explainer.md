---
title: "e39-explainer"
doc-id: "mb-b60e120f"
updated: "2026-12-26"
type: step
aliases: ["mb-b60e120f"]
---
# Step 39 — Triage: Explainer

## What it is

Step 39 decides every finding made for the ticket, fixes what is to be fixed, and prepares the ticket for the gate `build-verified`, where David signs it off together with the other tickets of its group. The next group starts only after that.

## How it works

Matt Pocock's `triage` labels every finding. All fixes are made together in a fix round: each gets a test that fails first, the app is saved once, and the reviews and tests look again at what changed. A round that leaves something wrong is followed by another, until nothing is. When nothing is open, the whole test suite runs and the receipts are checked against their evidence. The ticket is then ready, and the next ticket of the group is built.

When the whole group is ready, David sees one block: what to try in the browser and as which role, and for each ticket what was fixed and declined, functions added, tests changed and technical choices made. At the group with the sign-in ticket, he also gets the list for making his own accounts. He may approve all of the group or leave out a ticket. For what he approves he runs one command; those tickets are closed, their old-code items are marked cleared and the app's commit is recorded. A ticket he does not approve is corrected and offered again.

## Why it works this way

- **Nothing left open.** Every finding is fixed or declined with a reason.
- **One round, not one for each finding.** The reviews and tests then run again once.
- **A group, not a ticket.** About six tickets that belong together give David something whole to try, and a wrong pattern is still seen before it spreads far.
- **Closed only after the yes.** A ticket that did not pass is never marked done.
- **He tries it himself.** A sign-off rests on what David has seen and used.

## What has to happen

- David decides what is put to him.
- David tries the work of the group in the browser and answers yes, no, or yes except a ticket.
- On yes, David runs the `pdlf-gate.sh` command the agent gives him.
