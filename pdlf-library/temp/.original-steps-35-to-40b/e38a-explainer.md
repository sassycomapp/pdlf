---
title: "e38a-explainer"
doc-id: "mb-4393301e"
updated: "2026-12-26"
type: step
aliases: ["mb-4393301e"]
---
# Step 38A — Package Check: Explainer

## What it is

Step 38A records Anvil's own security check of the server packages, when the ticket changed them.

## How it works

The agent asks David to copy the package report from the Anvil editor and paste it into Claude Code. The agent saves it, compares it with the local `pip-audit` result from Step 35A, and records every finding for Step 39. When the server packages have not changed, the step is skipped without asking David anything.

## Why it works this way

- **The live packages.** Anvil checks what it actually runs, which a local tool cannot see.

## What has to happen

- When asked, David copies Anvil's package report and pastes it into Claude Code.
