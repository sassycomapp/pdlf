---
title: "g50-explainer"
updated: "2026-12-26"
doc-id: "mb-69c213a0"
type: step
aliases: ["mb-69c213a0"]
---
# Step 50 — Platform of the Product: Explainer

## What it is

Step 50 gives one product a place for its client instances and joins that place to Mgmt.

## How it works

David makes the product's own project at the server supplier and gives Mgmt a key to it. He gives the product's release builder a token so it can report to Mgmt. Then one button in Mgmt orders and sets up the first server. A later release only checks that the servers answer and have room.

## Why it works this way

- **One project for each product.** A key that leaks reaches one product's servers only.
- **Mgmt builds the server.** Every server is set up the same way, with nothing done by hand on it.
- **Before the release is copied.** The release builder needs its token the first time it runs.

## What has to happen

- Mgmt's platform and the product's client app and release image definition are ready first.
- David says yes to the monthly cost, then carries out each list.
