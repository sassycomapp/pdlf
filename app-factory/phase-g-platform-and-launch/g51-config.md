---
title: "g51-config"
updated: "2026-12-28"
doc-id: "mb-a31f6238"
type: step
tags: ["PDLF", "hosting", "testing"]
aliases: ["mb-a31f6238"]
---
# Step 51 — Test Client Instance: Configuration

The fixed values of Step 51. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-g-platform-and-launch/g51-reference|Step 51 Reference]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g51-reference.md). What the step is and why: [[[pdlf:app-factory/phase-g-platform-and-launch/g51-explainer|Step 51 Explainer]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g51-explainer.md). What it must prove: [[[pdlf:app-factory/phase-g-platform-and-launch/g51-test-spec|Step 51 Test Specification]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g51-test-spec.md).

`{app}`, `{app-run}` and `{run}` are as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), Names, sets them. `{slug}` is the product: `mb-1-fda`, `mb-2-subs`, `mb-3-cs` or `mb-4-ecom`, which is also Mgmt's `{product}`. `{tag}` is the release's tag.

## Identity

| Item | Value |
|---|---|
| Step | 51, Test Client Instance |
| Phase | G, Platform and Launch |
| Carried out by | Claude Code, with the skills below; David does the hand actions |
| Runs for | Every run of a product that has a release part |
| Previous step | 42 |
| Next step | 42A |
| Gate | None |
| BFT level | Light |
| Sentinel scrutiny | None |
| Conditional | Every release. The set-up, the rehearsal and the demo app only at a first release; the rehearsal client only for `mb-1-fda` |

A **first release** is one of a product for which no earlier run passed the gate `production-released` (Step 1 Configuration).

## Inputs

| Input | Where |
|---|---|
| Release's tag | Receipt of Step 41, `pdlf-outputs\f41\`, line `Release tag:` |
| Release notes | `pdlf-outputs\f41\{slug}-f41-{run}-release-notes.md` |
| Image record | `pdlf-outputs\f42\{slug}-f42-{run}-image.md`, from Step 42 |
| Product platform record | `docs-local\platform-record.md`, from Step 50 |
| Mgmt's platform record | `mb-5-mgmt-project-library\docs-local\platform-record.md`, from Step 49 |
| The app's roles | `access-matrix.yaml` in the app's documents |
| Earlier client record | The latest `pdlf-outputs\g51\{slug}-g51-{run}-client.md` of an earlier run, after a first release |
| Activation runbook | [[[default:specifications-global/spec-client-activation-runbook\|Client Instance Activation Runbook]]](C:/dev/project-library-global/specifications-global/spec-client-activation-runbook.md) |
| Releases | [[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-072/specification\|f-072]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-072/specification.md) |
| Test clients | [[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-070/specification\|f-070]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-070/specification.md), section 1.1; [[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-071/specification\|f-071]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-071/specification.md), section 1.2 |
| Registration and the private link | [[[default:shared-features/shared-f-003/specification\|f-003]]](C:/dev/project-library-global/shared-features/shared-f-003/specification.md), section 1.6 |
| Demo apps and the front desk | [[[default:shared-features/shared-f-014/specification\|f-014]]](C:/dev/project-library-global/shared-features/shared-f-014/specification.md), section 1.5 for what a demo app is given; [[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-073/specification\|f-073]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-073/specification.md), section 1.6 |

## Fixed names

| Thing | Value |
|---|---|
| Test client | Kind `test`; business name `Test {product}`; instance name `test-{product}`, with `{product}` the slug without `mb-{n}-` |
| Its domain | `{product}.{test domain}`; none for `mb-1-fda`, whose address is `test-fda.fda.mybizz.live` |
| Test domain | One low-cost domain of Mybizz for every test client, in the test Cloudflare account, with Cloudflare Email Routing sending every address to David's mailbox. Each test client's wizard uses the email forwarding mode |
| Test Cloudflare account | A free account of Mybizz; holds every test client's storage |
| Rehearsal client | `mb-1-fda` only: a second free Cloudflare account; kind `paying`, made only while Mgmt's Paddle environment is `sandbox` |
| `TEST_` addresses | `test_{role}_{product}@{test domain}`; the test Owner is `test_owner_{product}@{test domain}` |
| Sign-in address | `signin_addresses.test_client` in `C:\dev\dev-{slug}\{app}\tests\ts-config.yaml` |
| Demo app | `mb-2-subs`, `mb-3-cs`, `mb-4-ecom`: a copy of App 3 named `{slug}-demo`, at `demo-{product}.mybizz.live` |
| Front desk (`mb-1-fda`) | Kind `own`, instance name `mybizz`, at `mybizz.fda.mybizz.live`, storage in Mybizz's Cloudflare account, Owner `admin@mybizz.live`. It is a client: Mgmt moves it in the stages at Step 44, not at the test stage |

## Release order at a first release

`v0.9.0` and `v0.9.1` are the rehearsal versions Step 42 builds. They reach only the test client and the rehearsal client.

| Order | Release | Through |
|---|---|---|
| 1 | Test client created from `v0.9.0` | `create_test_client` |
| 2 | `v0.9.0` completes | Test, then rollout |
| 3 | Rehearsal client registers and pays (`mb-1-fda`) | The registration page |
| 4 | `v0.9.1` completes, then is rolled back for good | Test, rollout, `roll_back` |
| 5 | `{tag}` reaches the test client and stays `tested` | `start_test_release`. Step 44 rolls it out |

## When the rehearsal is repeated

Work of a first release that has passed is not repeated after a correction, unless the correction changed Mgmt's release, rollback or new-client code, or the start script or image definition in `{slug}-deploy`. It is then repeated only while the product has no client instance but `test` and `own` ones, with one new rehearsal version under the next free `v0.9` number, made as Step 42 makes them.

## Outputs

| Output | Where | Read by |
|---|---|---|
| Test client instance on `{tag}` | Mgmt | 42A, 43, 52 |
| `TEST_` users of every role | The test client instance; their sign-ins in `ts_signin.py`'s own file | 42A, 43, 52 |
| Sign-in address | `tests\ts-config.yaml` of `{app}` | 42A, 43, 52 |
| Client record | `pdlf-outputs\g51\{slug}-g51-{run}-client.md` | 42A, 43, 52, 44 |
| Demo app on `{tag}`, or the front desk | Anvil, or Mgmt | Prospects |
| Task for the front desk's code lines (`mb-1-fda`, first release) | `planned-work\front-desk-code-lines.md` | David |
| Ledger | the Step 51 `steps` row; its BFT record | 42A |
| Results | `pdlf-outputs\g51\{slug}-g51-{run}-results.md` | David |
| Test results | `pdlf-outputs\g51\{slug}-g51-{run}-checks.xml` | David |
| Step Receipt | `pdlf-outputs\g51\{slug}-g51-{run}-receipt.md` | David |

All paths without a repository name are inside `{slug}-project-library\`.

The client record holds no key, password or invitation link. It holds: the test client's reference and address; the test domain; each `TEST_` address and role; each runbook line with pass or not applicable; each release with its digest and state; at a first release the rehearsal results with the records read after the rollback, the rehearsal client's reference, and the demo app's or front desk's address. A later run copies the standing facts from the earlier record and adds its own release.

## Cost

Told to David before the first release's set-up: the test domain's yearly price in pounds, read at that moment from the registrar; and that the two free Cloudflare accounts ask for a payment method to switch R2 on. The test client, rehearsal client and front desk each take one place on a server Step 50 already pays for. A later release costs nothing.

A demo app needs no new payment method: it uses Mybizz's AWS account and Cloudflare account, both open and paid since Step 49, and the Anvil Business account.

| A demo's hand action | What it costs |
|---|---|
| The SES identity, configuration set and tenant (once) | Nothing to create |
| The demo's IAM user and key | Nothing |
| The demo's bucket and token | Nothing within R2's free 10 GB, which a bucket emptied every night stays under |
| Cloning and publishing the app, and its DNS records | Nothing beyond the Anvil Business account |
| The demo's email | Billed by use, about 7p for 1,000 emails; at most 500 emails a day for one demo, about £1 a month |

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `51` |
| `sort_order` | 51 |
| `phase` | `G` |
| `step_type` | `skill` |
| `skill_family` | `matt-skills` |
| `run` | From the entry record |
| `ticket` | Empty |
| `app_number` | From the entry record |
| `status` | `complete` when every test passes |
| `synthesized` | `false` |
| `artifact_path` | `pdlf-outputs\g51\{slug}-g51-{run}-results.md` |
| `inputs_used` | Step 42 |

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `specifications-global\` (client activation runbook, client instance hosting, deployment); `shared-features\shared-f-001\`, `shared-f-002\`, `shared-f-003\`, `shared-f-008\`, `shared-f-014\`, `shared-f-018\`; `test-suite\` |
| The project | The product's library: `docs-local\platform-record.md`, the app's documents, `pdlf-outputs\f41\`, `f42\`, `g51\`. Mgmt's library: `docs-local\platform-record.md`, `features\mb-5-mgmt-f-070\`, `f-071\`, `f-072\`, `f-073\` |

## Skills and tools

| Skill or tool | Used for |
|---|---|
| `wizard` | Writing each numbered list of David's hand actions, as steps in the conversation, never as a script that asks for a key |
| `browse` | Working through the test client instance, signed in as a `TEST_` user |
| `ts_signin.py` | Making and signing in the `TEST_` users ([[[default:test-suite/ts-method\|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md)) |

## Links

- **Governs:** [[[default:specifications-global/spec-client-activation-runbook]]](C:/dev/project-library-global/specifications-global/spec-client-activation-runbook.md) (a new client); [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (client instances); [[[default:specifications-global/spec-deployment]]](C:/dev/project-library-global/specifications-global/spec-deployment.md) (releases); [[[pdlf:pdlf-library/policy-local/pol-anvil-platform]]](C:/pdlf/pdlf-library/policy-local/pol-anvil-platform.md) (what may be done in Anvil); [[[default:security-global/cloud/sec-client-provisioning-security]]](C:/dev/project-library-global/security-global/cloud/sec-client-provisioning-security.md) (setting up safely); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (the app's documents); [[[pdlf:app-factory/phase-f-ship-and-monitor/f41-config]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f41-config.md) (the release tag); [[[pdlf:app-factory/phase-f-ship-and-monitor/f42-config]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f42-config.md) (the image); [[[pdlf:app-factory/phase-f-ship-and-monitor/f43-config]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f43-config.md) (checks of an instance); [[[pdlf:app-factory/phase-g-platform-and-launch/g49-config]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g49-config.md) (Mgmt's platform record); [[[pdlf:app-factory/phase-g-platform-and-launch/g50-config]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g50-config.md) (the product's platform record); [[[default:shared-features/shared-f-003/specification]]](C:/dev/project-library-global/shared-features/shared-f-003/specification.md) (registration link); [[[default:shared-features/shared-f-014/specification]]](C:/dev/project-library-global/shared-features/shared-f-014/specification.md) (demo apps); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how tests are run); [[[default:anvil-docs/how-to/app-server/_index]]](C:/dev/project-library-global/anvil-docs/how-to/app-server/_index.md) (the App Server); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-g-platform-and-launch/g51-test-spec]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g51-test-spec.md).
- **Topics:** PDLF; hosting; testing.
