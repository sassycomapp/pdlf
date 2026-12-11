---
title: "pdlf-claude-code-migration"
updated: "2026-12-11"
doc-id: "mb-32de8eba"
---
# PDLF — Move from OpenCode to Claude Code

## 1. What this is

PDLF moves from OpenCode to Claude Code. Claude runs the PDLF steps directly in Claude Code, with access to every local repository and to GBrain. David is asked only about preference or intent, and receives a report at the end of every step and at every gate. The copy-and-paste relay between Claude Code and OpenCode ends.

PDLF is a work in progress. It has been built for the most part but not yet proven by a real run. The first application through PDLF is `mb-3-cs`. PDLF is adjusted as the run shows what works, with David's approval for each change.

Development order: Mybizz CS, then Mybizz Front Desk Assistant, then Mybizz Shop. Launch order: Mybizz Front Desk Assistant, then Mybizz CS, then Mybizz Shop.

## 2. Why

1. OpenCode's agent wrote to files without understanding what was being built, and found ways around Cupcake, including helper agents that Cupcake could not govern.
2. There is no guarantee that OpenCode's agent uses GBrain, so every report went back to Claude for checking.
3. The relay between the two tools was tedious and repeated many times in each step.
4. OpenCode runs were expensive, even on a low-cost model.

## 3. Decisions

1. **Schemas.** Claude builds schemas in `anvil.yaml` using the Anvil agent reference skills (`anvil-yaml`, `data-models`) in `C:\mybizz\anvil-agent-references\skills`. David does only the Resolve step in Anvil.
2. **Write authority in a run.** A step's `-config.md` output list is David's approval for that step's writes. Claude does not ask file by file.
3. **Accept-edits mode.** Claude Code runs in accept-edits mode. Auto mode is switched off for every session.
4. **Helper agents.** Allowed. A helper agent is held to exactly the same controls as the main session (proven 2026-12-11).
5. **Controls.** Claude works unhindered by trivial controls. Claude Code is governed by its own permission rules and sandbox, not by Cupcake. Cupcake governs OpenCode only. Each rule has exactly one home.
6. **Gates.** The gates are locked in the ledger database: only `pdlf_developer`, used by `pdlf-gate.sh`, can write the gates table. David passes and reopens gates; a reopen records when and why, and never deletes. A reopened Step 16 gate means Step 21's gate is reopened too where the change affects the concept.

## 4. Controls for Claude Code

| Former Cupcake rule | Home in Claude Code |
|---|---|
| Agent never approves a gate | Ledger database: `pdlf_agent` cannot write `gates` |
| Writes stay inside the business (`mg-grant`) | Sandbox write fence per business, plus "ask" rules; the Claude app asks David instead of `mg-grant` |
| Web access allowlist (`net-grant`) | Sandbox network allowlist; web tools ask David |
| No reading secret files | Permission deny rules and sandbox read fence |
| No commits, pushes, merges, history rewriting | Permission deny rules |
| No installs, lockfile changes, unapproved packages | Permission deny rules |
| No destructive database actions | Permission deny rules |
| Protect `AGENTS.md` and `CLAUDE.md` | Permission "ask" rules |
| Protect the controls themselves | Permission deny rules and sandbox write fence on the settings file, Cupcake's files and the two ledger scripts |
| Block `anvil.yaml` writes; block helper agents; security tooling, warnings, tests, CI, build paths, instruction-shaped files | Dropped |

Configuration and procedures: `C:\mybizz\mybizz-config-docs\claude-code\` and `C:\mybizz\mybizz-config-docs\postgresql\`.

## 5. Order of work

Each task starts only when the one before it is done.

| # | Task | Status |
|---|---|---|
| 1 | Write this record. | Done |
| 2 | Governance: Claude Code controls, ledger users, gate reopen, governance proof test, documentation. | Done 2026-12-11 |
| 3 | Sanity audit of `project-library-global` and the concept and scoping documents of `mb-3-cs`, `mb-1-fda` and `mb-4-ecom`; apply `pdlf-todo.md` and the Step 16 gate addendum (reopening Steps 16 and 21 as required); confirm the state at the end of Step 22. | Next |
| 4 | Realign PDLF for Claude Code: install the PDLF skills as Claude Code skills (`pdlf-init`, `mb-close-out`, Anvil, GStack, Matt Pocock); update `commit-all.sh`, which copies changed skills into OpenCode only; update the user manual, `pdlf-init`, the ledger and gate specifications, the sequential-enforcement policy and every document that names OpenCode, Cupcake or `mg-grant`. Then Step 23 resumes in Claude Code. | Waiting |
