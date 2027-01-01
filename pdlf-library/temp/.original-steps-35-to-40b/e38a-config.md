---
title: "e38a-config"
doc-id: "mb-fe48d787"
updated: "2026-12-28"
type: step
tags: ["PDLF", "testing", "security"]
aliases: ["mb-fe48d787"]
---
# Step 38A — Package Check: Configuration

The fixed values of Step 38A. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-e-build-and-verify/e38a-reference|Step 38A Reference]]](C:/pdlf/app-factory/phase-e-build-and-verify/e38a-reference.md). What the step is and why: [[[pdlf:app-factory/phase-e-build-and-verify/e38a-explainer|Step 38A Explainer]]](C:/pdlf/app-factory/phase-e-build-and-verify/e38a-explainer.md). What it must prove: [[[pdlf:app-factory/phase-e-build-and-verify/e38a-test-spec|Step 38A Test Specification]]](C:/pdlf/app-factory/phase-e-build-and-verify/e38a-test-spec.md).

`{app}`, `{app-run}`, `{run}`, `{ticket}` and "the app's documents" are as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) defines them.

## Identity

| Item | Value |
|---|---|
| Step | 38A, Package Check |
| Phase | E, Build and Verify |
| Carried out by | Claude Code; David copies Anvil's report |
| Runs for | Every ticket of the run, once each, in build order; again in a fix round |
| Previous step | 38 |
| Next step | 39 |
| Stops for David | One, to copy Anvil's report, only when the step runs |
| Gate | None |
| BFT level | None |
| Sentinel scrutiny | None |
| Conditional | Yes; `skipped` when the server packages have not changed, and for a ticket of `mb-5-mgmt-deploy` |

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `test-suite\` |
| The project | `pdlf-outputs\e35a\` |

## Skills and tools

No skill.

| Skill or tool | Used for |
|---|---|
| `ts_report.py` | The evidence table, as [[[default:test-suite/ts-method\|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md) sets out |
| `gitleaks` | The secret scan |

## When it runs

The step runs when `server_spec` in `C:\dev\dev-{slug}\{app}\anvil.yaml` differs from its value at the commit Step 37 compares with for this ticket, as [[[pdlf:app-factory/phase-e-build-and-verify/e37-config|Step 37 Configuration]]](C:/pdlf/app-factory/phase-e-build-and-verify/e37-config.md) sets. In a fix round, it runs when the round's commit changed `server_spec`.

## Inputs

| Input | Where |
|---|---|
| Anvil's package report | The Anvil editor, the app's server environment settings; David copies it |
| Step 35A's `pip-audit` result | `{slug}-project-library\pdlf-outputs\e35a\{slug}-e35a-{run}-{ticket}-pip-audit.json` |

## Outputs

| Output | Where | Read by |
|---|---|---|
| Package report, only when the step runs | `pdlf-outputs\e38a\{slug}-e38a-{run}-{ticket}-packages.md`: Anvil's report as copied, and each difference from `pip-audit` | 39 |
| Findings rows | `triage_findings`, `source_step` `38A` | 39 |
| Test results | `pdlf-outputs\e38a\{slug}-e38a-{run}-{ticket}-checks.xml` | 39 |
| Step Receipt | `pdlf-outputs\e38a\{slug}-e38a-{run}-{ticket}-receipt.md` | 39 |
| Ledger | the Step 38A `steps` row for the ticket | 39 |

All paths without a repository name are inside `{slug}-project-library\`.

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `38A` |
| `step_type` | `manual` |
| `skill_family` | `manual` |
| `run` | From the entry record |
| `ticket` | The ticket's slug |
| `app_number` | From the entry record |
| `status` | `in_progress` from the start; then `complete`, or `skipped` |
| `synthesized` | `false` |
| `artifact_path` | The package report; when skipped, the receipt |
| `inputs_used` | Step 38 |

## Links

- **Governs:** [[[default:security-global/infrastructure/sec-dependency-version-currency]]](C:/dev/project-library-global/security-global/infrastructure/sec-dependency-version-currency.md) (package versions); [[[default:security-global/infrastructure/sec-dependency-skill-supply-chain]]](C:/dev/project-library-global/security-global/infrastructure/sec-dependency-skill-supply-chain.md) (package safety); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (names, commands and the app's documents); [[[pdlf:app-factory/phase-e-build-and-verify/e35a-config]]](C:/pdlf/app-factory/phase-e-build-and-verify/e35a-config.md) (the package audit); [[[pdlf:app-factory/phase-e-build-and-verify/e37-config]]](C:/pdlf/app-factory/phase-e-build-and-verify/e37-config.md) (the commit to compare); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how tests are run); [[[default:anvil-docs/server/custom-packages/_index]]](C:/dev/project-library-global/anvil-docs/server/custom-packages/_index.md) (Python packages); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-e-build-and-verify/e38a-test-spec]]](C:/pdlf/app-factory/phase-e-build-and-verify/e38a-test-spec.md).
- **Topics:** PDLF; testing; security.
