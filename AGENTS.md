---
title: "AGENTS"
doc-id: "mb-a65c6e3a"
updated: "2026-12-28"
---
# AGENTS.md — PDLF

## What this location is

`C:\pdlf` is the PDLF system: the framework that builds Anvil applications step by step, with gates, reviews, QA and verification. PDLF is a system, not a project, and has no code repository. All work on PDLF happens here.

The global instructions govern everything this file does not cover, including Git, permissions, credentials, links and close-out: `~/.claude/CLAUDE.md` for Claude Code, `~/.config/opencode/AGENTS.md` for OpenCode. A PDLF run takes its rules from the skill `pdlf-init`, the step files and the project library's `AGENTS.md`, not from this file.

## Structure

| Folder | What it holds |
|---|---|
| `app-factory/` | The steps, one folder per phase (`phase-a-init` to `phase-g-platform-and-launch`). Each step has five files (for example `b11-config.md`, `b11-reference.md`, `b11-test-spec.md`, `b11-explainer.md` and `b11-decision-tree.html`); `pdlf-build-plan.md` sits at the top. See `app-factory/app-factory-readme.md` |
| `pdlf-library/` | What every step shares: ADRs, specifications, policies, templates, explainers and working documents. See `pdlf-library/pdlf-library-readme.md` |

## Standing rules

1. All PDLF work happens in `C:\pdlf`. There is no other workshop or copy of PDLF.
2. No project data is kept in `C:\pdlf`. Each step's outputs for a project go to that project library's step folder, `{slug}-project-library\pdlf-outputs\{step}\`.
3. A rule shared by steps lives once, in `pdlf-library` or `pdlf-build-plan.md`; a step links to it.
4. How step documents are written and checked is in `pdlf-library/docs-local/app-factory-docs-update-method.md`.
