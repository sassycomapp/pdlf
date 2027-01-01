---
title: "e37-explainer"
doc-id: "mb-880a9e2d"
updated: "2026-12-26"
type: step
aliases: ["mb-880a9e2d"]
---
# Step 37 — Code Review: Explainer

## What it is

Step 37 reviews everything the ticket changed, to find bugs, broken standards and security faults before the feature ships.

## How it works

Separate reviewers, none of which wrote the code, each look at the same changes. One judges them against the standards for Anvil and Mybizz, one against what the ticket asks for, one audits their security, and Sentinel reviews them at its highest level. The automatic scanner runs again. Every finding is recorded and waits for Step 39.

## Why it works this way

- **Anvil's own rules.** Code written against them is code Anvil handles correctly.
- **Independent reviews.** A mistake in reasoning is not caught by the same reasoning that made it.
- **Decided together.** All findings are fixed in one round, with one commit.

## What has to happen

- Nothing from David.
