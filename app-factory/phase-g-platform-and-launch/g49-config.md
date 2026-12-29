---
title: "g49-config"
updated: "2026-12-28"
doc-id: "mb-4cff0502"
type: step
tags: ["PDLF", "hosting", "security", "outside services"]
aliases: ["mb-4cff0502"]
---
# Step 49 — Platform of Mybizz: Configuration

The fixed values of Step 49. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-g-platform-and-launch/g49-reference|Step 49 Reference]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g49-reference.md). What the step is and why: [[[pdlf:app-factory/phase-g-platform-and-launch/g49-explainer|Step 49 Explainer]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g49-explainer.md). What it must prove: [[[pdlf:app-factory/phase-g-platform-and-launch/g49-test-spec|Step 49 Test Specification]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g49-test-spec.md).

`{app}`, `{app-run}` and `{run}` are as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md), Names, sets them. The slug of this step is `mb-5-mgmt`.

## Identity

| Item | Value |
|---|---|
| Step | 49, Platform of Mybizz |
| Phase | G, Platform and Launch |
| Carried out by | Claude Code, with the skills below; David does the hand actions |
| Runs for | The run `mgmt` and every later Mgmt run |
| Previous step | 44 |
| Next step | 45 |
| Gate | None |
| BFT level | Full |
| Sentinel scrutiny | High |
| Conditional | The whole platform once; a later run only when the provisioning runner changed, otherwise nothing to do |

## Inputs

| Input | Where |
|---|---|
| Mgmt, published | Step 44 of this run; `https://mgmt.mybizz.live` |
| Mgmt's server code | `C:\dev\dev-mb-5-mgmt\mb-5-mgmt` |
| The provisioning runner's code | `C:\dev\dev-mb-5-mgmt\mb-5-mgmt-deploy`, built by Mgmt's Steps 35 to 39 |
| Mgmt's task notes | `mb-5-mgmt-project-library\planned-work\`: `ai-gateway-accounts.md`, `mgmt-r2-bucket.md`, `mybizz-live-routes.md`, `paddle-account-and-product.md` |
| Hosting specification | [[[default:specifications-global/spec-client-instance-hosting\|Client Instance Hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) |
| Server management | [[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-074/specification\|f-074]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-074/specification.md) |
| Mgmt's Vault names | [[[mb-5-mgmt-project-library:features/mb-5-mgmt-f-002-a/mb-5-mgmt-f-002-a-schema\|f-002-a]]](C:/dev/dev-mb-5-mgmt/mb-5-mgmt-project-library/features/mb-5-mgmt-f-002-a/mb-5-mgmt-f-002-a-schema.md) |

## Fixed names

| Thing | Value |
|---|---|
| Runner package | `ghcr.io/sassycomapp/mb-5-mgmt-runner`, public |
| Database service | `mybizz-db`: Germany, `standard-2`, one standby, maintenance Sunday 06:00 UK time |
| Database firewall at the end of this step | No rule: nothing connects until Add server adds a server |
| Provisioning database role | `mybizz_provisioning`: may sign in, create databases and create roles, and nothing else |
| Mybizz's R2 bucket | `mybizz-mgmt` |
| Registration and referral addresses | `mybizz.live/register/{product}` and `mybizz.live/r/{code}`, each redirected (302, query kept) to the same path on `mgmt.mybizz.live` |
| Relay address | `mgmt.mybizz.live`, the address of Mgmt |
| Paddle | The sandbox; notifications to `https://mgmt.mybizz.live/_/api/paddle` |
| Amazon SES | Region `eu-west-1`; alarms at a 4% bounce rate and a 0.08% complaint rate |
| Uptime monitor | UptimeRobot, HTTP, every 5 minutes, `https://mgmt.mybizz.live/_/api/status` |
| Supplier accounts | Opened with `admin@mybizz.live`, each protected by a second factor |

## Values David types into Mgmt's Vault

| Entry | Holds |
|---|---|
| `ubicloud_api_key` | Ubicloud API key |
| `database_admin_address` | The database service's host and port |
| `database_provisioning_password` | Password of `mybizz_provisioning` |
| `mybizz_r2_access_key_id`, `mybizz_r2_secret_access_key` | Keys limited to the bucket `mybizz-mgmt` |
| `cloudflare_api_token` | Token of Mybizz's Cloudflare user |
| `paddle_api_key_sandbox`, `paddle_notification_secret_sandbox` | Paddle sandbox |
| `aws_ses_access_key_id`, `aws_ses_secret_access_key`, `ses_smtp_password` | Amazon SES |
| `aws_polly_access_key_id`, `aws_polly_secret_access_key` | Amazon Polly; the only permission is `polly:SynthesizeSpeech` |
| `groq_api_key` | Groq |
| `google_client_id`, `google_client_secret` | Google calendar client |
| `uptimerobot_api_key` | UptimeRobot |

The Meta entries are typed once Meta has verified Mybizz-Live Ltd. The FreeAgent entries belong to the Company screen and not to client instances.

## Settings David enters in Mgmt

Not secret, so they are settings and not Vault entries (f-074, section 1.8).

| Setting | Holds |
|---|---|
| `backup_public_key` | The `age` public key settings copies are encrypted with |
| `developer_ssh_public_key`, `developer_ip_addresses` | What a new server lets the developer in with |
| `mybizz_r2_endpoint`, `mybizz_r2_bucket` | The S3 address and name of Mybizz's R2 bucket |

## Outputs

| Output | Where | Read by |
|---|---|---|
| Runner package, named in Mgmt (`runner_release`) | GitHub container registry; Mgmt's Servers screen | 50 |
| Database service, its firewall and provisioning role | Ubicloud; Mgmt's Vault | 50, 51, 52 |
| The Vault entries above | Mgmt's Vault | 50, 51, 52 |
| The settings above | Mgmt's Servers screen | 50, 51, 52 |
| Paddle sandbox products and prices | Paddle; Mgmt's Billing screen | 51, 52 |
| Email, AI and voice accounts | Amazon, Groq; Mgmt's Vault | 51, 52 |
| Addresses and uptime monitor | Cloudflare, Anvil, UptimeRobot | 50, 51, 52 |
| Backup private key | David's password manager only | 52 |
| Platform record | `mb-5-mgmt-project-library\docs-local\platform-record.md`, with a copy in `pdlf-outputs\g49\` | 45, each product's 50, 52 |
| Audit findings | `pdlf-outputs\g49\mb-5-mgmt-g49-{run}-audit.md` | David |
| Ledger | the Step 49 `steps` row; its BFT record | 45 |
| Results | `pdlf-outputs\g49\mb-5-mgmt-g49-{run}-results.md` | David |
| Test results | `pdlf-outputs\g49\mb-5-mgmt-g49-{run}-checks.xml` | David |
| Step Receipt | `pdlf-outputs\g49\mb-5-mgmt-g49-{run}-receipt.md` | David |

All paths without a repository name are inside `mb-5-mgmt-project-library\`.

The platform record holds no key or password. It holds: the runner's version and digest; the database service's name, host, size, standby and window; each Vault entry's name with the date it was set and, where the Keys screen shows one, its due date; Mybizz's Cloudflare user; the five settings; the addresses and DNS records; the Paddle sandbox price ids; the SES alarms; the Groq spend limit and alerts; the monitor.

## Cost

Told to David before the step starts. The database service is billed from the day it is created: its monthly price in pounds is read at that moment from Client Instance Hosting section 11, stage 1. Groq, Amazon SES and Amazon Polly bill by use.

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `49` |
| `sort_order` | 49 |
| `phase` | `G` |
| `step_type` | `skill` |
| `skill_family` | `matt-skills` |
| `run` | From the entry record |
| `ticket` | Empty |
| `app_number` | 5 |
| `status` | `complete` when every test passes |
| `synthesized` | `false` |
| `artifact_path` | `pdlf-outputs\g49\mb-5-mgmt-g49-{run}-results.md` |
| `inputs_used` | Step 44 |

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `specifications-global\` (client instance hosting, integration); `shared-features\shared-f-002\`, `shared-f-018\`; `security-global\cloud\`, `security-global\infrastructure\`, `security-global\secrets\`; `test-suite\` |
| The project | `features\mb-5-mgmt-f-002-a\`, `f-070\`, `f-071\`, `f-073\`, `f-074\`, `f-076\`, `f-079\`; `planned-work\` |

## Skills and tools

| Skill or tool | Used for |
|---|---|
| `wizard` | Writing each numbered list of David's hand actions, as steps in the conversation, never as a script that asks for a key |
| `security-audit-methodology` | Reviewing the finished platform against the security documents of the canonical folders |
| `mb-sentinel-review` | The Sentinel review of the step |
| `cosign` | Verifying the runner package's signature |

## Links

- **Governs:** [[[default:specifications-global/spec-client-instance-hosting]]](C:/dev/project-library-global/specifications-global/spec-client-instance-hosting.md) (servers and database); [[[pdlf:pdlf-library/policy-local/pol-anvil-platform]]](C:/pdlf/pdlf-library/policy-local/pol-anvil-platform.md) (what may be done in Anvil); [[[default:specifications-global/spec-integration]]](C:/dev/project-library-global/specifications-global/spec-integration.md) (outside services); [[[default:security-global/infrastructure/sec-backup-recovery-integrity]]](C:/dev/project-library-global/security-global/infrastructure/sec-backup-recovery-integrity.md) (backups); [[[default:security-global/infrastructure/sec-database-access-control]]](C:/dev/project-library-global/security-global/infrastructure/sec-database-access-control.md) (database access); [[[default:security-global/secrets/sec-secret-rotation-policy]]](C:/dev/project-library-global/security-global/secrets/sec-secret-rotation-policy.md) (secrets); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (names, commands and the app's documents); [[[pdlf:app-factory/phase-f-ship-and-monitor/f44-config]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f44-config.md) (Mgmt published); [[[default:shared-features/shared-f-002/specification]]](C:/dev/project-library-global/shared-features/shared-f-002/specification.md) (the Vault); [[[default:shared-features/shared-f-018/specification]]](C:/dev/project-library-global/shared-features/shared-f-018/specification.md) (email accounts); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how tests are run); [[[default:anvil-docs/deployment/custom-domains]]](C:/dev/project-library-global/anvil-docs/deployment/custom-domains.md) (Mgmt's address); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-g-platform-and-launch/g49-test-spec]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g49-test-spec.md).
- **Topics:** PDLF; hosting; security; outside services.
