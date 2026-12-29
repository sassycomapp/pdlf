---
title: "c17-explainer"
doc-id: "mb-7154c13e"
updated: "2026-12-26"
type: step
aliases: ["mb-7154c13e"]
---
# Step 17 — Create Anvil Data Tables: Explainer

## What it is

Step 17 builds the application's data tables in Anvil. It is the first step of Phase C and the first step that changes the live application. It takes the data design locked at Step 16, gathers every table the application uses into one file, and makes the app's tables in Anvil match that file exactly.

## How it works

Each table is defined in the feature that owns it, and a few tables that no feature owns are defined in the global table rules. The agent gathers them into one file, the application schema, which later steps read. A feature whose tables are not yet written gets them first. Every table is checked against the data design, against the plan's list of the data the application holds, and against the threat model.

The agent compares the application schema with the tables the app has now and sorts every difference into additions, renames, removals and type changes. David approves that list after the security review. David renames columns by hand, because a rename done by hand keeps the column's data. The agent then writes the whole schema into the app, and checks it. The agent saves the app, and David applies the changes with Anvil's Resolve button. When Anvil reports no mismatch, the live tables match the design.

## Why it works this way

- **One file.** Later steps read one list of tables, so no step has to gather them again or choose between two versions.
- **Renames keep their data.** Anvil treats a rename written in the app file as a removal and an addition, which loses the column's data.
- **Live clients' data is safe.** Once the application has been released, tables only grow, so no release can delete what a client holds.
- **David changes the live tables.** The agent can write the schema but cannot change the database, so no data is deleted without David seeing it first.
- **Proved before code.** Every later step writes code against these tables, so a wrong column is stopped before it is built into code.

## What has to happen

- David approves the difference list, and any feature schema the agent had to write.
- David confirms each rename the migration log does not record, and does each rename by hand.
- David clicks Resolve in Anvil and checks each removal by name.
- David confirms that the Data Tables view no longer reports a mismatch.
- David answers when the step asks; the agent does everything else.
