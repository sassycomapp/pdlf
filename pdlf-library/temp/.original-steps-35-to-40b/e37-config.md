---
title: "e37-config"
doc-id: "mb-c7c8ad61"
updated: "2027-01-01"
type: step
tags: ["PDLF", "security", "testing"]
aliases: ["mb-c7c8ad61"]
---
# Step 37 — Code Review: Configuration

The fixed values of Step 37. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-e-build-and-verify/e37-reference|Step 37 Reference]]](C:/pdlf/app-factory/phase-e-build-and-verify/e37-reference.md). What the step is and why: [[[pdlf:app-factory/phase-e-build-and-verify/e37-explainer|Step 37 Explainer]]](C:/pdlf/app-factory/phase-e-build-and-verify/e37-explainer.md). What it must prove: [[[pdlf:app-factory/phase-e-build-and-verify/e37-test-spec|Step 37 Test Specification]]](C:/pdlf/app-factory/phase-e-build-and-verify/e37-test-spec.md).

`{app}` (the app's folder), `{app-run}` (the app's own run), `{run}`, `{ticket}` and "the app's documents" are as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) defines them.

## Identity

| Item | Value |
|---|---|
| Step | 37, Code Review |
| Phase | E, Build and Verify |
| Carried out by | Claude Code reviews, runs the scanner, records and ends the step; the QC carries out the Sentinel review |
| Runs for | Every ticket of the run, once each, in build order |
| Previous step | 36 |
| Next step | 38 |
| Gate | None |
| BFT level | Full |
| Sentinel scrutiny | Very High |
| Conditional | No |

## Start check

The app is committed and level with GitHub, as [[[pdlf:app-factory/phase-e-build-and-verify/e36-config|Step 36 Configuration]]](C:/pdlf/app-factory/phase-e-build-and-verify/e36-config.md), "Start check", sets out.

## The commit to compare with

| Ticket | Commit |
|---|---|
| The first ticket of a run | The one in Step 33's receipt, `pdlf-outputs\d33\{slug}-d33-{run}-receipt.md` |
| The first ticket Step 41 writes in a `release` run | `start_commit` of the entry record |
| A later ticket, also any other ticket Step 41 writes | The one in the previous ticket's Step 39 receipt, `pdlf-outputs\e39\{slug}-e39-{run}-{previous ticket}-receipt.md` |
| The correction ticket the entry writes | `start_commit` of the entry record |
| A fix round | `Commit reviewed` of the last section of this step's findings file |
| A ticket outside the app | The parent of the oldest commit named `{ticket}` in the repository; where that commit has none, every file is reviewed |

## Review standards

| Standard | Covers |
|---|---|
| The `SKILL.md` of Anvil's `server-code`, `client-modules`, `client-forms`, `data-models` and `anvil-yaml` | How Anvil code, forms, data and settings are written |
| [[[default:specifications-global/spec-anvil-platform-standards\|Anvil Platform Standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) | Mybizz's Anvil patterns |
| [[[default:policy-global/pol-common-aspects-for-mybizz-anvil-applications\|Common Aspects for Mybizz Anvil Applications]]](C:/dev/project-library-global/policy-global/pol-common-aspects-for-mybizz-anvil-applications.md) | The aspects every app shares |
| [[[default:specifications-global/spec-ui-standards\|UI Standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) and the approved screen requirements | The forms and spec sheets |
| The ticket, the feature folder and the test plan | What the change must do |

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `shared-features\` (the ticket's feature); `specifications-global\`; `policy-global\`; `security-global\`; `test-suite\` |
| The project | `pdlf-tickets\{run}\`; `features\`; `docs-local\`; `docs-standard-local\`; `adr-local\`; `pdlf-outputs\e35\`, `d33\` or `e39\` |

## Skills and tools

| Skill or tool | Used for |
|---|---|
| `code-review` | Standards and ticket, one after the other, in this session: no agent is started for them. Fixed answers: the fixed point is the commit to compare with; the specification is the ticket, the test plan, `scaffold-spec.md`, the feature folder, the screens and the spec sheets, given by path; the standards are those above; there is no issue tracker and its setup is not run |
| `cso` (GStack) | The security of the changes: `/cso --diff --base {commit}`. No web search, no second AI, no repair proposals beyond the finding, no upgrade, no project `CLAUDE.md` rules ([[[pdlf:pdlf-library/specifications-local/spec-artifact-handover\|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md), section 2.8) |
| `mb-sentinel-review` | The security review, Very High, by the QC, as `/mb-sentinel-review 37` with the ticket, against the documents Step 35 uses. A Flag or Escalate is recorded and the run goes on |
| `ts_scan.py`, `bandit`, `ts_report.py` | As [[[default:test-suite/ts-method\|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md) sets out. ST-15 checks imports and links between the common and the trade parts |
| `gitleaks` | The secret scan |

Not used: GStack's `/review`, because it applies fixes itself.

## Inputs

| Input | Where |
|---|---|
| The changes | `C:\dev\dev-{slug}\{app}`, since the commit to compare with |
| Ticket | `{slug}-project-library\pdlf-tickets\{run}\{ticket}.md` |
| Test plan | `{slug}-project-library\docs-local\design\{run}\test-plan.md`; for a correction, as [[[pdlf:app-factory/phase-e-build-and-verify/e35-config\|Step 35 Configuration]]](C:/pdlf/app-factory/phase-e-build-and-verify/e35-config.md), "For a correction", sets out |
| Scaffold specification | `{slug}-project-library\docs-standard-local\scaffold-spec.md` |
| Feature folder | `scope.md`, `specification.md` and `tests.md` of the ticket's feature, with its adaptation: `project-library-global\shared-features\shared-f-nnn\` and `{slug}-project-library\features\{slug}-f-nnn\` and `-a\` |
| Screens and spec sheets | The `screens.md` sections of the ticket's forms; `{app}\theme\assets\docs\app{n}\`, `{n}` being the app's own number |
| Review notes | `pdlf-outputs\e35\{slug}-e35-{run}-{ticket}-reviews.md` |
| Application schema and scanner settings | `{slug}-project-library\docs-local\application-schema.md`; `{app}\tests\ts-config.yaml` |

## Outputs

| Output | Where | Read by |
|---|---|---|
| Findings | `pdlf-outputs\e37\{slug}-e37-{run}-{ticket}-findings.md` | 39; 37 in a fix round |
| Security audit report | `pdlf-outputs\e37\{slug}-e37-{run}-{ticket}-cso.md` | 39 |
| Scanner results | `pdlf-outputs\e37\{slug}-e37-{run}-{ticket}-ts-scan.xml`; `…-bandit.json` | 39 |
| Ledger | the Step 37 `steps` row for the ticket; its BFT record; a `triage_findings` row for each finding, and Sentinel's own | 38, 39 |
| Test results | `pdlf-outputs\e37\{slug}-e37-{run}-{ticket}-checks.xml` | 39 |
| Step Receipt | `pdlf-outputs\e37\{slug}-e37-{run}-{ticket}-receipt.md`, recording the commit reviewed | 39 |

All paths without a repository name are inside `{slug}-project-library\`.

The findings file holds one section for the first pass and one for each fix round, each with these lines and headings:

| Line or heading | Holds |
|---|---|
| `Compared with:` | The commit to compare with |
| `Commit reviewed:` | The last commit of the app at the review |
| `## Standards`, `## Spec` | The two reports of `code-review`, as returned |
| `## Scanner` | What `ts_scan.py` and `bandit` report |
| `## Security` | The `/cso` findings |
| `## Sentinel` | Its result and label |
| `## Findings` | Every finding: file, line, severity, source; or the clean-pass statement |

## A ticket outside the app

For a ticket of `mb-5-mgmt-deploy`, in `C:\dev\dev-mb-5-mgmt\mb-5-mgmt-deploy`:

| Item | For that repository |
|---|---|
| Start check | As above, on that repository |
| Standards | `spec-testing-methodology-standards`; `security-global\`; the ticket and feature f-074 of Mgmt |
| Scanner | `bandit`; no `ts_scan.py` |
| Forms, spec sheets, wiring | None |

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `37` |
| `step_type` | `skill` |
| `skill_family` | `matt-skills` |
| `run` | From the entry record |
| `ticket` | The ticket's slug |
| `app_number` | From the entry record |
| `status` | `in_progress` from the start; `complete` when every review has run |
| `synthesized` | `false` |
| `artifact_path` | `pdlf-outputs\e37\{slug}-e37-{run}-{ticket}-findings.md` |
| `inputs_used` | Steps 35 and 36; Step 33 or Step 39 where its receipt gave the commit |

## Links

- **Governs:** [[[default:specifications-global/spec-anvil-platform-standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) (Anvil patterns); [[[default:policy-global/pol-common-aspects-for-mybizz-anvil-applications]]](C:/dev/project-library-global/policy-global/pol-common-aspects-for-mybizz-anvil-applications.md) (common aspects); [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) (forms and spec sheets); [[[default:specifications-global/spec-testing-methodology-standards]]](C:/dev/project-library-global/specifications-global/spec-testing-methodology-standards.md) (tests); [[[default:security-global/requirements/sec-requirements-server-function]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-server-function.md) (server functions); [[[default:security-global/requirements/sec-requirements-pre-merge-master-template]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-pre-merge-master-template.md) (code meant for App 2); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (names, commands and the app's documents); [[[pdlf:app-factory/phase-c-design-and-plan/c17-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c17-config.md) (application schema); [[[pdlf:app-factory/phase-c-design-and-plan/c19-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c19-config.md) (the ticket); [[[pdlf:app-factory/phase-d-scaffold-and-assemble/d31-config]]](C:/pdlf/app-factory/phase-d-scaffold-and-assemble/d31-config.md) (scaffold specification); [[[pdlf:app-factory/phase-d-scaffold-and-assemble/d33-config]]](C:/pdlf/app-factory/phase-d-scaffold-and-assemble/d33-config.md) (the first commit to compare); [[[pdlf:app-factory/phase-e-build-and-verify/e35-config]]](C:/pdlf/app-factory/phase-e-build-and-verify/e35-config.md) (the build and corrections); [[[pdlf:app-factory/phase-e-build-and-verify/e36-config]]](C:/pdlf/app-factory/phase-e-build-and-verify/e36-config.md) (start check); [[[pdlf:app-factory/phase-e-build-and-verify/e39-config]]](C:/pdlf/app-factory/phase-e-build-and-verify/e39-config.md) (the later commit to compare); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how tests are run); [[[default:anvil-docs/workflows/security/_index]]](C:/dev/project-library-global/anvil-docs/workflows/security/_index.md) (Anvil security); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-e-build-and-verify/e37-test-spec]]](C:/pdlf/app-factory/phase-e-build-and-verify/e37-test-spec.md).
- **Topics:** PDLF; security; testing.
