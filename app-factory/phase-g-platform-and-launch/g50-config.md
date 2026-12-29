---
title: "g50-config"
updated: "2026-12-28"
doc-id: "mb-e36709b3"
type: step
tags: ["PDLF", "hosting", "security"]
aliases: ["mb-e36709b3"]
---
# Step 50 — Platform of the Product: Configuration

The fixed values of Step 50. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-g-platform-and-launch/g50-reference|Step 50 Reference]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g50-reference.md). What the step is and why: [[[pdlf:app-factory/phase-g-platform-and-launch/g50-explainer|Step 50 Explainer]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g50-explainer.md). What it must prove: [[[pdlf:app-factory/phase-g-platform-and-launch/g50-test-spec|Step 50 Test Specification]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g50-test-spec.md).

`{run}` is as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), Names, sets it. `{slug}` is the product: `mb-1-fda`, `mb-2-subs`, `mb-3-cs` or `mb-4-ecom`, which is also Mgmt's `{product}`.

## Identity

| Item | Value |
|---|---|
| Step | 50, Platform of the Product |
| Phase | G, Platform and Launch |
| Carried out by | Claude Code, with the skills below; David does the hand actions |
| Runs for | Every run of a product that has a release part |
| Previous step | 41 |
| Next step | 42 |
| Gate | None |
| BFT level | Light |
| Sentinel scrutiny | None |
| Conditional | The set-up once per product; a later run only checks |

It starts only when Step 41 of the run, Mgmt's Step 49 and the product's Step 48 are complete (Step 1 Configuration, The wait).

## Inputs

| Input | Where |
|---|---|
| Platform record | `mb-5-mgmt-project-library\docs-local\platform-record.md`, from Step 49 |
| Mgmt | `https://mgmt.mybizz.live` |
| Deployment repository | `sassycomapp/{slug}-deploy`, from Step 48 |
| Hosting specification | [[[default:specifications-global/spec-client-instance-hosting\|Client Instance Hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) |
| Server management | [[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-074/specification\|f-074]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-074/specification.md) |
| Report token | [[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-072/specification\|f-072]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-072/specification.md), section 1.1 |

## Fixed names

| Thing | Value |
|---|---|
| Hetzner project | `{slug}` |
| Hetzner firewall | Ports 80 and 443 from anywhere; port 22 from the addresses of Mgmt's setting `developer_ip_addresses`; nothing else, or Add server refuses `firewall_mismatch`. Its name is the one Mgmt's server code expects |
| Hetzner API token | Read and write, of this project only; Vault entry `hetzner_api_key_{slug}` |
| GitHub Actions secret | In `{slug}-deploy`, under the name its build workflow reads the report token from |
| First server | `CPX42` in `nbg1`, with backups, ordered by Mgmt |

## Outputs

| Output | Where | Read by |
|---|---|---|
| Joined server | Mgmt's Servers screen | 51 |
| Hetzner key | Mgmt's Vault | Mgmt's Add server and Rebuild server |
| Report token | Secret of `{slug}-deploy`; Mgmt keeps its hash | 42 |
| Product platform record | `{slug}-project-library\docs-local\platform-record.md`, with a copy in `pdlf-outputs\g50\` | 51, 52 |
| Ledger | the Step 50 `steps` row; its BFT record | 42 |
| Results | `pdlf-outputs\g50\{slug}-g50-{run}-results.md` | David |
| Test results | `pdlf-outputs\g50\{slug}-g50-{run}-checks.xml` | David |
| Step Receipt | `pdlf-outputs\g50\{slug}-g50-{run}-receipt.md` | David |

All paths without a repository name are inside `{slug}-project-library\`.

The product platform record holds no key or password: the Hetzner project and firewall names; each server's name, address, location and runner version; the database host; the date the Hetzner key was set and its due date; the date the report token was made and the secret's name.

## Cost

Told to David before the step starts, the first time only. One server is billed from the day Mgmt orders it: its monthly price in pounds is read at that moment from Client Instance Hosting section 11.

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `50` |
| `sort_order` | 50 |
| `phase` | `G` |
| `step_type` | `skill` |
| `skill_family` | `matt-skills` |
| `run` | From the entry record |
| `ticket` | Empty |
| `app_number` | From the entry record |
| `status` | `complete` when every check passes |
| `synthesized` | `false` |
| `artifact_path` | `pdlf-outputs\g50\{slug}-g50-{run}-results.md` |
| `inputs_used` | Step 41; Mgmt's Step 49 |

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `specifications-global\` (client instance hosting, client app and deploy); `security-global\cloud\`; `test-suite\` |
| The project | The product's library: `docs-local\platform-record.md`. Mgmt's library: `docs-local\platform-record.md`, `features\mb-5-mgmt-f-072\`, `f-074\` |

## Skills and tools

| Skill or tool | Used for |
|---|---|
| `wizard` | Writing each numbered list of David's hand actions, as steps in the conversation, never as a script that asks for a key |

## Links

- **Governs:** [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (servers and database); [[[default:specifications-global/spec-client-app-and-deploy]]](C:/dev/project-library-global/specifications-global/spec-client-app-and-deploy.md) (the release repository); [[[pdlf:pdlf-library/policy-local/pol-anvil-platform]]](C:/pdlf/pdlf-library/policy-local/pol-anvil-platform.md) (what may be done in Anvil); [[[default:security-global/cloud/sec-client-provisioning-security]]](C:/dev/project-library-global/security-global/cloud/sec-client-provisioning-security.md) (setting up safely); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (names, commands and the app's documents); [[[pdlf:app-factory/phase-f-ship-and-monitor/f41-config]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f41-config.md) (the finished run); [[[pdlf:app-factory/phase-g-platform-and-launch/g48-config]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g48-config.md) (the release repository); [[[pdlf:app-factory/phase-g-platform-and-launch/g49-config]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g49-config.md) (Mybizz's platform); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how tests are run); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-g-platform-and-launch/g50-test-spec]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g50-test-spec.md).
- **Topics:** PDLF; hosting; security.
