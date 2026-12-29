---
title: "f43-explainer"
doc-id: "mb-e972f522"
updated: "2026-12-26"
type: step
aliases: ["mb-e972f522"]
---
# Step 43 — Client Instance Check: Explainer

## What it is

Step 43 proves the test client instance is healthy on the new release, and records its health so later problems can be spotted.

## How it works

The test client reports to Mgmt which release it runs, and a short test signs in, reads, writes and tidies up. Its speed and errors are recorded as the health baseline. Clients are checked to be unable to reach each other's data, and at a first release a new client is checked to start secure.

## Why it works this way

- **One client first.** Every client moves only after one has proven the release.
- **A baseline.** Production is judged against what the same release did when it was known to be healthy.

## What has to happen

- David reads two screens in Mgmt, and stops the release there if a check fails.
