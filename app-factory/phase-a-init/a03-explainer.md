---
title: "a03-explainer"
doc-id: "mb-038d00e9"
updated: "2026-12-26"
type: step
aliases: ["mb-038d00e9"]
---
# Step 3 — New application with context: Explainer

## What it is

Step 3 is the entry point `new-app-with-context`. Its job: a Mybizz project that already has material (apps, documents, a reference platform) but has not run through PDLF, entered with that material named: which apps exist, which documents its project library already holds and which reference platform it follows, so that Step 11 sets it up around what exists and Step 12 reads those documents.

## How it works

David starts a Claude Code session in the project's workspace, `Projects-<name>`, and runs `/pdlf-init`. He chooses this entry, gives the project's name, says which apps exist and whether a reference platform is followed, and confirms the list of documents found in the project library. The orchestrator confirms the answers against the folders and writes the project's row and the entry record. The run continues at Step 11, which sets the project up around what exists.

## Why it works this way

- **The context named at the entry.** Step 11 sets the project up around what exists, and Step 12 redevelops the application around its context. Both read the same answers from the entry record, so neither has to ask again or guess.
- **It only records.** An entry point asks and writes the entry record; every change to the project is made by the steps it joins, where it is checked.

## What has to happen

- David starts a Claude Code session in the project's workspace, `Projects-<name>`, and runs `/pdlf-init`.
- David answers the entry's questions.
- After the entry the run goes on by itself, step by step, to its first planned stop.
