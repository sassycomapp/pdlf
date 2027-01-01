---
title: "e40-explainer"
doc-id: "mb-8f756d68"
updated: "2026-12-26"
type: step
aliases: ["mb-8f756d68"]
---
# Step 40 — Architecture Scan: Explainer

## What it is

Step 40 looks, without changing anything, for places where the structure of the ticket's code could be cleaner. It runs when the ticket added or changed a module of the app's code.

## How it works

A map is made of how the code's parts depend on each other, and a scanning skill reads it against the planned modules. The agent decides each finding: a clear, safe improvement is made at Step 40B, and every other finding is written down with the reason and shown at Step 39.

## Why it works this way

- **Cleaner before review.** An improvement made now is reviewed with the rest of the ticket.
- **Technical choices are the agent's.** Only improvements that change nothing the user can see are made.

## What has to happen

- Nothing from David.
