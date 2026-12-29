---
title: "g52-config"
updated: "2026-12-28"
doc-id: "mb-263d9402"
type: step
tags: ["PDLF", "hosting", "security", "personal data and law"]
aliases: ["mb-263d9402"]
---
# Step 52 — Launch Conditions: Configuration

The fixed values of Step 52. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-g-platform-and-launch/g52-reference|Step 52 Reference]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g52-reference.md). What the step is and why: [[[pdlf:app-factory/phase-g-platform-and-launch/g52-explainer|Step 52 Explainer]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g52-explainer.md). What it must prove: [[[pdlf:app-factory/phase-g-platform-and-launch/g52-test-spec|Step 52 Test Specification]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g52-test-spec.md).

`{app}`, `{app-run}` and `{run}` are as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), Names, sets them. `{slug}` is the product. `{tag}` is the release's tag.

## Identity

| Item | Value |
|---|---|
| Step | 52, Launch Conditions |
| Phase | G, Platform and Launch |
| Carried out by | Claude Code, with the skills below; David does the hand actions |
| Runs for | Every run of a product that has a release part |
| Previous step | 43 |
| Next step | 44 |
| Gate | None |
| BFT level | Full |
| Sentinel scrutiny | None |
| Conditional | Each item as its "When" below; a later release does items 5, 6 and 11 as due |

A **first release** is one of a product for which no earlier run passed the gate `production-released` (Step 1 Configuration). The **first product** released is `mb-1-fda` (Step 1 Configuration, The wait). The **last** of the four is the product whose run starts when the other three have passed that gate.

`mb-1-fda`'s front desk is a client instance like any other: it is not tested here, and Mgmt moves it in the release stages at Step 44.

## The items, in order of work

One at a time. Each is recorded in the launch record before the next starts.

| Order | Item | Test | When |
|---|---|---|---|
| 1 | Realistic load; memory and connections recorded | Condition 2 | First release |
| 2 | The database connection is cut; the app reconnects by itself | RL-15 | First release |
| 10 | The rehearsal client leaves: export, then removal of everything | RL-08, Mgmt's removal | First product, first release |
| 3 | A Ubicloud failover | RL-15, condition 5 | First product, first release |
| 4 | A backup restored completely in a drill | RL-02 | First release |
| 5 | The exit export, complete and usable | RL-08 | First release, and a release with a table change |
| 6 | The legal documents system | The tests of `shared-f-026` | First release, and when a legal document changed |
| 7 | The incident drill | RL-22 | First release |
| 8 | Rebuild server | Condition 3 | First release |
| 9 | Rebuild into a second database service | Condition 3 | First product, first release |
| 11 | Every video on Step 41's list exists in English | Rule 11 of `shared-f-006` | Every release |
| 12 | The opening list | SC-16 | Last of the four products, first release |

Item 10 comes before items 3 and 9 because the rehearsal client counts as a paying client. **Items 3 and 9 touch every client of Mybizz: they run only while no client pays**, unless a real emergency calls for them. Item 8 runs only while the product has no paying client.

A passed item is not repeated after a correction, unless the correction changed what that item tests.

## The opening list

Carried out once, in item 12.

| Part | Done when |
|---|---|
| The outside penetration test | David has ordered it, or recorded in mb-5-mgmt-project-library\planned-work\ that it waits for income (SC-16) |
| Mgmt's Paddle environment moves from `sandbox` to `live` | David has made one real payment and refunded it |
| The registration switch of each product | Ready. David opens it when he wants to start selling |

The second and third parts may be done after Step 44 of this run; Step 46 does not close until both are done or David has put a date on them in `mb-5-mgmt-project-library\planned-work\`.

## Inputs

| Input | Where |
|---|---|
| Client record | `pdlf-outputs\g51\{slug}-g51-{run}-client.md`, from Step 51 |
| Sign-in address | `tests\ts-config.yaml` of `{app}`, from Step 51 |
| Health baseline and smoke result | `pdlf-outputs\f43\`, from Step 43 |
| Image record | `pdlf-outputs\f42\{slug}-f42-{run}-image.md`, from Step 42 |
| Video list | `pdlf-outputs\f41\{slug}-f41-{run}-videos.md`, from Step 41 |
| Migration log | `docs-local\schema-migration-log.md`, section `## Release {tag}`, from Step 41 |
| Product platform record | `docs-local\platform-record.md`, from Step 50 |
| Mgmt's platform record | `mb-5-mgmt-project-library\docs-local\platform-record.md`, from Step 49 |
| Incident response plan | `docs-standard-local\incident-response-plan.md`, the product's own |
| Flows to load | `docs-local\user-flows.md` and the test plans of the app's documents |
| Backup private key | David's password manager (Step 49); he types it into Mgmt only |
| Paddle's environments | [[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-076/specification\|f-076]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-076/specification.md), section 1.8 |
| Releases, servers, database, health, incidents | Mgmt: [[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-074/specification\|f-074]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-074/specification.md), [[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-073/specification\|f-073]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-073/specification.md), [[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-080/specification\|f-080]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-080/specification.md) |
| Exit export | [[[default:shared-features/shared-f-008/specification\|f-008]]](C:/dev/project-library-global/shared-features/shared-f-008/specification.md); exit: [[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-071/specification\|f-071]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-071/specification.md), section 1.4 |
| Legal documents tests | [[[default:shared-features/shared-f-026/tests\|f-026 Tests]]](C:/dev/project-library-global/shared-features/shared-f-026/tests.md) |
| Conditions before the first paying client | [[[default:specifications-global/spec-client-instance-hosting\|Client Instance Hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md), section 10 |

## Fixed values

| Thing | Value |
|---|---|
| Load | 4 signed-in sessions for 30 minutes, on the roles of the flows |
| Flows file | `C:\dev\dev-{slug}\{app}\tests\load_flows.py` |
| Load passes when | No flow error; the highest memory of the test client's container stays below 80%; its highest database connections are within the limit shown. Response times are recorded |
| Exit-test client (item 5) | A second `test` client, instance name `exit-{product}`, at `exit-{product}.{test domain}` (`mb-1-fda`: none), made for the item and removed by it |
| Second database service (item 9) | `mybizz-db-2`, set up as Step 49 sets up `mybizz-db`, with the same provisioning password |
| Video address | `https://media.mybizz.live/help/en/{video_key}.mp4` |

## Cost

Told to David before the item starts, in pounds, the price read at that moment: item 8, a second application server for the hours it runs beside the old one; item 9, a second database service until the old one is removed (Client Instance Hosting section 11); item 12, one real payment, which is refunded less Paddle's charge, and the penetration test where David orders it, whose price David approves when it is known.

## Outputs

| Output | Where | Read by |
|---|---|---|
| Launch record, with `## Opening list` where it ran | `pdlf-outputs\g52\{slug}-g52-{run}-launch.md` | 44, 46 |
| Flows file | `tests\load_flows.py` of `{app}` | A later release |
| Load results | `pdlf-outputs\g52\{slug}-g52-{run}-load.xml` | 44 |
| Audit findings | `pdlf-outputs\g52\{slug}-g52-{run}-audit.md` | David |
| Platform records, brought up to date | `docs-local\platform-record.md`; Mgmt's, after item 9 | Later steps |
| Ledger | the Step 52 `steps` row; its BFT record | 44 |
| Test results | `pdlf-outputs\g52\{slug}-g52-{run}-checks.xml` | 44 |
| Step Receipt | `pdlf-outputs\g52\{slug}-g52-{run}-receipt.md` | 44 |

All paths without a repository name are inside `{slug}-project-library\`.

The launch record is one table: item, result (passed, failed, not due), date, evidence; then the measured figures of item 1 and, where item 12 ran, `## Opening list`. It holds no key or password.

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `52` |
| `sort_order` | 52 |
| `phase` | `G` |
| `step_type` | `skill` |
| `skill_family` | `matt-skills` |
| `run` | From the entry record |
| `ticket` | Empty |
| `app_number` | From the entry record |
| `status` | `complete` when every item due has passed |
| `synthesized` | `false` |
| `artifact_path` | `pdlf-outputs\g52\{slug}-g52-{run}-launch.md` |
| `inputs_used` | Step 43 |

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `specifications-global\` (client instance hosting, deployment, security architecture); `shared-features\shared-f-006\`, `shared-f-008\`, `shared-f-026\`; `security-global\infrastructure\`, `security-global\cloud\`; `test-suite\` |
| The project | The product's library: `docs-local\`, `docs-standard-local\`, the app's documents, `pdlf-outputs\f41\`, `f42\`, `f43\`, `g51\`, `g52\`. Mgmt's library: `docs-local\platform-record.md`, `features\mb-5-mgmt-f-070\`, `f-071\`, `f-073\`, `f-074\`, `f-076\`, `f-080\` |

## Skills and tools

| Skill or tool | Used for |
|---|---|
| `wizard` | Writing each numbered list of David's hand actions, as steps in the conversation, never as a script that asks for a key |
| `ts_load.py` | The load of item 1 ([[[default:test-suite/ts-method\|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md), section 3) |
| `ts_signin.py`, `browse` | Signing in as a `TEST_` user and working in the test client |
| `/qa-only` | The smoke tests |
| `security-audit-methodology` | Reviewing what the items showed against the security documents |
| `diagnosing-bugs` | Finding the cause when an item fails |

## Fixed answers for `/qa-only`

Those of the [[[pdlf:app-factory/phase-f-ship-and-monitor/f43-config|Step 43 Configuration]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f43-config.md), Fixed answers for `/qa-only`.

## Links

- **Governs:** [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (servers and database); [[[default:specifications-global/spec-deployment]]](C:/dev/project-library-global/specifications-global/spec-deployment.md) (releases); [[[default:specifications-global/spec-security-architecture]]](C:/dev/project-library-global/specifications-global/spec-security-architecture.md) (conditions before the first paying client); [[[pdlf:pdlf-library/policy-local/pol-anvil-platform]]](C:/pdlf/pdlf-library/policy-local/pol-anvil-platform.md) (what may be done in Anvil); [[[default:security-global/infrastructure/sec-backup-recovery-integrity]]](C:/dev/project-library-global/security-global/infrastructure/sec-backup-recovery-integrity.md) (backups); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (names, commands and the app's documents); [[[pdlf:app-factory/phase-c-design-and-plan/c17-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c17-config.md) (migration log); [[[pdlf:app-factory/phase-c-design-and-plan/c19-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c19-config.md) (user flows); [[[pdlf:app-factory/phase-f-ship-and-monitor/f41-config]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f41-config.md) (videos and migration); [[[pdlf:app-factory/phase-f-ship-and-monitor/f42-config]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f42-config.md) (the image); [[[pdlf:app-factory/phase-f-ship-and-monitor/f43-config]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f43-config.md) (health baseline and fixed answers); [[[pdlf:app-factory/phase-g-platform-and-launch/g49-config]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g49-config.md) (Mgmt's platform record); [[[pdlf:app-factory/phase-g-platform-and-launch/g50-config]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g50-config.md) (the product's platform record); [[[pdlf:app-factory/phase-g-platform-and-launch/g51-config]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g51-config.md) (the test client); [[[default:shared-features/shared-f-006/scope]]](C:/dev/project-library-global/shared-features/shared-f-006/scope.md) (help videos); [[[default:shared-features/shared-f-008/specification]]](C:/dev/project-library-global/shared-features/shared-f-008/specification.md) (exit export); [[[default:shared-features/shared-f-026/tests]]](C:/dev/project-library-global/shared-features/shared-f-026/tests.md) (legal documents); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how tests are run); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-g-platform-and-launch/g52-test-spec]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g52-test-spec.md).
- **Topics:** PDLF; hosting; security; personal data and law.
