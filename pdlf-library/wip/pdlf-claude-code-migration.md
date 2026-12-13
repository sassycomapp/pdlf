---
title: "pdlf-claude-code-migration"
updated: "2026-12-13"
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

## 6. Handover for task 3

The session that agreed this move and completed tasks 1 and 2 ended on 2026-12-11. Task 3 starts in a new Claude Code session in `Projects-Global` (the workspace with no single-business write fence, because the audit spans every repository). That session reads this record in full first.

### 6.1 How to start

1. Read this record, then `C:\mybizz\mybizz-config-docs\claude-code\` (explainer, config, reference, learnings) and `C:\mybizz\mybizz-config-docs\postgresql\postgresql-reference.md` (ledger and gate commands).
2. David opens task 3 with a scoping discussion of its salient aspects. Nothing is read in depth, written or run for task 3 before that discussion fixes the scope.

### 6.2 Proposed task 3 scope, for that discussion

1. **Documents:** the concept and scoping folders of each project library, plus the specifications, ADRs, policies and standards of `project-library-global`; `anvil-docs` and `test-suite` excluded as reference material.
2. **Findings:** one file, `C:\pdlf\pdlf-library\wip\pdlf-sanity-review.md`, one numbered finding per problem, each with Claude's recommended fix; David decides intent and preference only.
3. **Order:** `project-library-global` first, then `mb-3-cs`, `mb-1-fda`, `mb-4-ecom`; one business per session on the Pro plan, each session ending with this section updated.

### 6.3 State at handover

1. **Ledger:** `mb-3-cs` run `app1` has two passed gates: `domain-locked` (Step 16, 2026-11-12) and `concept-locked` (Step 21, 2026-11-18). Reopening uses `pdlf-gate.sh reopen`, run by David.
2. **App 1 (`mb-3-cs-app1`) uncommitted changes:** `anvil.yaml` loses the four `paypal_*` fields; `.anvil_editor.yaml` drops `paystack_service`; `.gitignore` gains `.claude/` (Claude's, needed for the sandbox helper folder). The first two were not made by Claude and are unconfirmed; they are checked in the task 3 audit before App 1 is committed.
3. **Open work reported in `mb-3-cs` (from `pdlf-todo.md` and `master-task-list.md`):** A6 financial realignment, including the 2026-12-08 schema change marked NOT YET APPLIED in the schema migration log; master task list item 1, reopening Steps b12 to b16 for the shared selling module and the Stripe design; item 2, the Clause Builder amendment; the Enterprise plan. `system-adjustments-task-list.md` no longer exists (commit "System adjustments list cleared", 2026-12-10).
4. **Misfiled document:** `C:\dev\project-library-global\docs-platform\stripe-config.md` is a configuration-type document; configuration documents belong in `C:\mybizz\mybizz-config-docs`.

### 6.4 Noted for task 4

1. The installed `mb-close-out` skill (`~/.config/opencode/skills/mb-close-out/SKILL.md`) differs from its source (`C:\mybizz\mb-close-out\mb-close-out.md`); compare before porting. The skill still hands David `mg-grant` lines.
2. `commit-all.sh` copies changed skills into OpenCode's skills folder only.
3. `mybizz-structure.md` states the docmap was last updated on 14 November 2026; `build-docmap.py` last rebuilt it on 2026-12-11.
4. Run settings for `Projects-FDA` and `Projects-Shop` are created before their first PDLF run, as `claude-code-reference.md` sets out.
5. **Step 11 redesign (suite redesign audit, 2026-12-13):** the project-context folder is dropped. A new project's context goes straight into its project library, and a new project starts in a Claude Code session.
6. **PDLF wording:** the remaining "business" wording in PDLF that means a Mybizz project becomes "project", as already done in `project-library-global`.
7. **Step 16:** writes common terms to the global glossary (`project-library-global/specifications-global/GLOSSARY.md`) and trade terms to the project's own glossary.
8. **mb-project-docs** (`C:\mybizz\mb-project-docs\mb-project-docs.md`) gains Mybizz-FDA and Mybizz-Subs.
9. **Easyship research, before any build:** from Easyship's public documentation only. Mybizz does not sign up to Easyship; each client connects its own account.

### 6.5 Working rules learned with David

1. Every instruction to David is one numbered list followed top to bottom, each step naming where it happens and what success looks like; nothing else mixed in.
2. When a step happens in another Claude session, the instruction says which session, what to paste, what to click and what to bring back.
3. `commit-all.sh` runs only while Claude is idle.
