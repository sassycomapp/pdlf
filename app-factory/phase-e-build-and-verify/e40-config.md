---
title: "e40-config"
doc-id: "mb-8575eede"
updated: "2026-12-28"
type: step
tags: ["PDLF", "documents"]
aliases: ["mb-8575eede"]
---
# Step 40 — Architecture Scan: Configuration

The fixed values of Step 40. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-e-build-and-verify/e40-reference|Step 40 Reference]]](C:/pdlf/app-factory/phase-e-build-and-verify/e40-reference.md). What the step is and why: [[[pdlf:app-factory/phase-e-build-and-verify/e40-explainer|Step 40 Explainer]]](C:/pdlf/app-factory/phase-e-build-and-verify/e40-explainer.md). What it must prove: [[[pdlf:app-factory/phase-e-build-and-verify/e40-test-spec|Step 40 Test Specification]]](C:/pdlf/app-factory/phase-e-build-and-verify/e40-test-spec.md).

`{app}` (the app's folder), `{app-run}` (the app's own run), `{run}`, `{ticket}` and "the app's documents" are as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) defines them.

## Identity

| Item | Value |
|---|---|
| Step | 40, Architecture Scan |
| Phase | E, Build and Verify |
| Carried out by | Claude Code, with the skills below |
| Runs for | Every ticket of the run, once each, in build order |
| Previous step | 35A |
| Next step | 40B |
| Gate | None |
| BFT level | Light |
| Sentinel scrutiny | None |
| Conditional | Yes; runs when the ticket added or changed a module |

## When the scan runs

A module is a Python file under `server_code\`, or one under `client_code\` that is neither a form's class nor a translation file. The scan runs when this lists a module:

```text
cd /mnt/c/dev/dev-{slug}/{app} && git diff --name-only {commit} && git ls-files --others --exclude-standard
```

`{commit}` is the commit to compare with, as [[[pdlf:app-factory/phase-e-build-and-verify/e37-config|Step 37 Configuration]]](C:/pdlf/app-factory/phase-e-build-and-verify/e37-config.md), "The commit to compare with", sets it for the ticket.

## A clear improvement

The agent decides each finding. It is marked `apply` only when all of these are true; otherwise it is marked `not done`, with the reason.

| It | Meaning |
|---|---|
| Is rated `Strong` | By the skill's own rating |
| Stays in the plan | Inside the modules of `scaffold-spec.md`; no new module; contradicts no ADR |
| Changes nothing seen from outside | No server function's name, arguments, result or access rule; no table, screen or behaviour |
| Touches the ticket's code | Files the ticket added or changed |
| Keeps every test | Every existing test can pass unchanged |

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `specifications-global\` (`spec-anvil-platform-standards`); `adr-global\` |
| The project | `pdlf-tickets\{run}\`; `docs-standard-local\`; `docs-local\` (the glossary); `adr-local\`; `pdlf-outputs\` (the receipts and reviews named under Inputs) |

## Skills and tools

| Skill or tool | Used for |
|---|---|
| `improve-codebase-architecture` | The scan. Typed-only: the agent reads its `SKILL.md` and follows it. Fixed answers: the ticket's code only, so it does not ask where to look; a plain Markdown report in place of the web page, opened for nobody; the glossary is the project's `GLOSSARY.md` and the ADRs are those of `adr-global` and `adr-local`; it asks which finding to explore: none; no questioning round; it writes no glossary and no ADR; no web search, pictures, second AI or upgrade |
| `codebase-design` | The words the scan uses for modules and seams |
| `graphify` | The code graph of the app, from its code files only, `--no-viz`, as the evidence of coupling. Made again whenever it is needed and never kept: `graphify-out\` is left out of Git |

## Inputs

| Input | Where |
|---|---|
| Ticket | `{slug}-project-library\pdlf-tickets\{run}\{ticket}.md` |
| Scaffold specification | `{slug}-project-library\docs-standard-local\scaffold-spec.md` |
| Glossary and decisions | `{slug}-project-library\docs-local\GLOSSARY.md`; `adr-local\` |
| Step 35A receipt | `{slug}-project-library\pdlf-outputs\e35a\{slug}-e35a-{run}-{ticket}-receipt.md` |
| The app | `C:\dev\dev-{slug}\{app}` |
| Standards | [[[default:specifications-global/spec-anvil-platform-standards\|Anvil Platform Standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) sections 2, 3 and 16 |

## Outputs

| Output | Where | Read by |
|---|---|---|
| Scan report | `pdlf-outputs\e40\{slug}-e40-{run}-{ticket}-scan.md`: a table with No., Files, Finding, Strength, Decision (`apply` or `not done`), Reason; or the statement that there is no finding | 40B; 39 for what is not done |
| Ledger | the Step 40 `steps` row for the ticket; its BFT record | 40B |
| Test results | `pdlf-outputs\e40\{slug}-e40-{run}-{ticket}-checks.xml` | 39 |
| Step Receipt | `pdlf-outputs\e40\{slug}-e40-{run}-{ticket}-receipt.md` | 39 |

All paths without a repository name are inside `{slug}-project-library\`.

## A ticket outside the app

For a ticket of `mb-5-mgmt-deploy`, in `C:\dev\dev-mb-5-mgmt\mb-5-mgmt-deploy`:

| Item | For that repository |
|---|---|
| A module | A Python file outside its tests |
| The scan and the graph | As above, on that repository |

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `40` |
| `step_type` | `optional` |
| `skill_family` | `matt-skills` |
| `run` | From the entry record |
| `ticket` | The ticket's slug |
| `app_number` | From the entry record |
| `status` | `in_progress` from the start; `complete`, or `skipped` when the ticket added and changed no module |
| `synthesized` | `false` |
| `artifact_path` | `pdlf-outputs\e40\{slug}-e40-{run}-{ticket}-scan.md` |
| `inputs_used` | Step 35A |

## Links

- **Governs:** [[[default:specifications-global/spec-anvil-platform-standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) (structure and code); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (names, commands and the app's documents); [[[pdlf:app-factory/phase-b-discover-and-define/b16-config]]](C:/pdlf/app-factory/phase-b-discover-and-define/b16-config.md) (glossary and ADRs); [[[pdlf:app-factory/phase-c-design-and-plan/c19-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c19-config.md) (the ticket); [[[pdlf:app-factory/phase-d-scaffold-and-assemble/d31-config]]](C:/pdlf/app-factory/phase-d-scaffold-and-assemble/d31-config.md) (scaffold specification); [[[pdlf:app-factory/phase-e-build-and-verify/e35a-config]]](C:/pdlf/app-factory/phase-e-build-and-verify/e35a-config.md) (test results); [[[pdlf:app-factory/phase-e-build-and-verify/e37-config]]](C:/pdlf/app-factory/phase-e-build-and-verify/e37-config.md) (the commit to compare); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how tests are run); [[[default:anvil-docs/workflows/app-architecture/structuring-your-app]]](C:/dev/project-library-global/anvil-docs/workflows/app-architecture/structuring-your-app.md) (app structure); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-e-build-and-verify/e40-test-spec]]](C:/pdlf/app-factory/phase-e-build-and-verify/e40-test-spec.md).
- **Topics:** PDLF; documents.
