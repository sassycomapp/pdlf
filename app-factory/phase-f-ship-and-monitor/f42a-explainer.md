---
title: "f42a-explainer"
doc-id: "mb-7cffd04f"
updated: "2026-12-26"
type: step
aliases: ["mb-7cffd04f"]
---
# Step 42A — Release Regression: Explainer

## What it is

Step 42A tests the whole release on the test client instance, which runs the new release image exactly as a client's instance would.

## How it works

The agent signs in as each kind of user and goes through every flow of the app in the browser. Pages a visitor or a paying customer sees are tried in the other two browser engines as well. The release's own security checks are run. A failure stops the release, and the test client goes back to the release before.

## Why it works this way

- **Test what ships.** The release image is what clients run, so it is what is tested.
- **Customers use any browser.** A booking or a payment page that fails in one browser fails for the customers who use it.

## What has to happen

- If a test fails, David stops the release in Mgmt.
