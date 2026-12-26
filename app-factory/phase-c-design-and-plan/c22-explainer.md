---
title: "c22-explainer"
doc-id: "mb-f982342e"
updated: "2026-12-26"
---
# Step 22 — Screen Requirements: Explainer

## What it is

Step 22 writes a screen requirement for every form the tickets name. A screen requirement is the full design of one form, in words and tables: what is on it, which theme component shows each part and why, what data it shows, what each action does, who may use it and what every text says.

## How it works

The agent works one feature at a time, so a large application may take several sessions; a session that stops carries on at the first unfinished feature. For each feature it reads the feature folder, which is the complete requirement.

A shared screen that an earlier product already had approved is reused as it is. It is listed for this product and nothing about it is written again. A product that needs such a screen differently records only the difference in its own adaptation.

For each other form, the agent writes the screen requirement from the model in `project-library-global`. For every element it names the theme component that serves that element best, and says why that component is better than the others that could do the job. A plain Anvil component is used only where the theme has nothing for the purpose.

The result is listed in the requirement index: every form, whether it is new, changed or reused, and the help videos it needs. The access matrix gains the forms, server functions and settings tabs of the tickets. Every new or changed requirement is a draft; David approves them at Step 26.

## Why it works this way

- **Design before build.** `mb-form-builder` builds each form exactly as its approved requirement says, so the design decisions are made here, where David can see and approve them.
- **One shared screen, designed once.** A screen David has approved is not designed again, so products cannot overwrite each other's approvals and he is not asked twice.
- **The best component, not the first.** Comparing the candidates and justifying each choice makes full use of the theme on every screen.
- **Nothing guessed.** Every component, property, column and function is taken from the document that defines it, so the builder never invents one.

## What has to happen

- David answers the questions the documents do not settle.
- Only David commits the project library, with `commit-all`, after `/mb-close-out`.
