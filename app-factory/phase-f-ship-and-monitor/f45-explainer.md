---
title: "f45-explainer"
doc-id: "mb-b969afeb"
updated: "2026-12-26"
type: step
aliases: ["mb-b969afeb"]
---
# Step 45 — Production Check: Explainer

## What it is

Step 45 watches the released app in real use for a day and finishes the release's security checks.

## How it works

The released app is compared with the health and speed recorded before release. For a product, that means every client instance, or the test client at a first release; for Mgmt, its status page, error list and timed jobs. A serious problem rolls the release back at once. The post-release security checks run, and the dates of the regular checks are written down and handed to Mgmt, which reminds David of them.

## Why it works this way

- **Real use finds real problems.** Watching against a baseline catches what testing missed.
- **A day is enough to show a fault, and short enough to act on.**

## What has to happen

- David reads screens in Mgmt, rolls back if the agent calls for it, enters the check dates, and comes back the next day.
