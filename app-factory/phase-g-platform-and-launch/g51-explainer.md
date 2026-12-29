---
title: "g51-explainer"
updated: "2026-12-26"
doc-id: "mb-fc4538b3"
type: step
aliases: ["mb-fc4538b3"]
---
# Step 51 — Test Client Instance: Explainer

## What it is

Step 51 puts the release onto a test client: a copy of the product that runs exactly as a paying client's does, on the same servers and database.

## How it works

At a product's first release, David makes the test client in Mgmt and the platform builds it, the same way it builds any client. Test users of every role are invited through the app. The release path is then practised: a trial version goes out, is taken back again, and nothing is lost. For the first product, a practice client also registers and pays with a test card. Then the real release goes to the test client, and the demo that prospects see gets the same version. Every later release only does that last part.

## Why it works this way

- **A real client, not an imitation.** What passes here is what a client gets.
- **Only Mgmt moves it.** Moving it by hand would test something no client ever goes through.
- **Rollback is practised before it is needed,** while nobody is affected.
- **The practice client comes through the real front door,** so registration and payment are proved.
- **The demo shows the current product.**

## What has to happen

- At a first release: David buys one low-cost domain and opens two free Cloudflare accounts, once, then carries out each list. For each product with a demo, David also makes the demo once by hand, with its own email key and storage in Mybizz's accounts; no new payment method is needed.
- David pastes the release notes into Mgmt at every release.
- The test client is then tested by Steps 42A, 43 and 52.
