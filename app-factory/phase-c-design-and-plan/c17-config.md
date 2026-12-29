---
title: "c17-config"
doc-id: "mb-536f2e3d"
updated: "2026-12-28"
type: step
tags: ["PDLF", "database", "security"]
aliases: ["mb-536f2e3d"]
---
# Step 17 — Create Anvil Data Tables: Configuration

The fixed values of Step 17. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-c-design-and-plan/c17-reference|Step 17 Reference]]](C:/pdlf/app-factory/phase-c-design-and-plan/c17-reference.md). What the step is and why: [[[pdlf:app-factory/phase-c-design-and-plan/c17-explainer|Step 17 Explainer]]](C:/pdlf/app-factory/phase-c-design-and-plan/c17-explainer.md). What it must prove: [[[pdlf:app-factory/phase-c-design-and-plan/c17-test-spec|Step 17 Test Specification]]](C:/pdlf/app-factory/phase-c-design-and-plan/c17-test-spec.md).

## Identity

| Item | Value |
|---|---|
| Step | 17, Create Anvil data tables |
| Phase | C, Design and Plan; the first step of the phase |
| Carried out by | Claude Code, with the skills below; David renames and applies. Anvil's agent is not used |
| Runs for | Every run whose route holds it. A run with no table change runs it, records that on its receipt and completes |
| Previous step | 16 |
| Next step | 18 |
| Gate | None |
| BFT level | Light |
| Sentinel scrutiny | High |
| Conditional | No. A `{folder}-schema.md` is written only where one is missing; renames and removals occur only when the difference list has them |

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `docs-platform\` (authoritative schema, feature register), `shared-features\` (the application's features), `specifications-global\`, `adr-global\`, `policy-global\`, `docs-standard-global\`, `test-suite\`; `anvil-docs\` is searched |
| The project | `docs-local\`, `adr-local\`, `features\`, `pdlf-outputs\b16\`, `pdlf-outputs\c17\` |

## Skills and tools

| Skill or tool | Used for |
|---|---|
| `data-models` | Writing a missing `{folder}-schema.md`; table ownership and client access |
| `anvil-yaml` | Writing and checking `db_schema` in `anvil.yaml` |
| `secure-software-engineering` | Each table's access, checked against Step 15's threat model |
| `wizard` | David's instructions: renames, commit, Resolve |
| `anvil --json validate anvil.yaml` | Test ST-01 on `anvil.yaml` |
| `ts_scan.py` | Tests ST-06, ST-07 and ST-15 on the app |
| `gitleaks` | The secret scan |
| `mb-sentinel-review` | Security review, High scrutiny |

## Inputs

`{app}` (the app's folder) and `{app-run}` (the app's own run) are as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) defines them, and so are the app's documents.

| Input | Where |
|---|---|
| Reviewed plan, with the data design and the Data Inventory | `{slug}-project-library\docs-local\design\{run}\design-doc.md`, and the plan among the app's documents |
| Glossary | `{slug}-project-library\docs-local\GLOSSARY.md` |
| ADRs | `{slug}-project-library\adr-local\` |
| Access matrix and threat model | `{slug}-project-library\docs-local\design\{app-run}\` |
| Domain map | `{slug}-project-library\pdlf-outputs\b16\{slug}-b16-{run}-domain-map.*` |
| Step 16 receipt | `{slug}-project-library\pdlf-outputs\b16\{slug}-b16-{run}-receipt.md` |
| Feature register | [[[default:docs-platform/project-suite-scope/mybizz-feature-register]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-feature-register.md) |
| Feature folders | `scope.md`, `specification.md`, `tests.md` and, where it exists, `{folder}-schema.md` of every feature and part the register gives the application, with its adaptation: `project-library-global\shared-features\shared-f-nnn\` and `{slug}-project-library\features\{slug}-f-nnn\` and `-a\` |
| Global table rules and the tables no feature owns | `project-library-global\docs-platform\authoritative-schema.md` |
| Schema migration log | `{slug}-project-library\docs-local\schema-migration-log.md`; created by this step where it is missing |
| The app's schema | `C:\dev\dev-{slug}\{app}\anvil.yaml`, `db_schema` |
| The app's test copies | `C:\dev\dev-{slug}\{app}\tests\ts-config.yaml` and `tests\component-inventory.yaml` |
| Theme inventory | `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\component-inventory.yaml` |
| Test configuration template | `C:\dev\project-library-global\test-suite\templates\ts-config.yaml` |
| Context pack | [[[pdlf:pdlf-library/specifications-local/spec-skill-context-pack\|Spec: Skill Context Pack]]](C:/pdlf/pdlf-library/specifications-local/spec-skill-context-pack.md) |

## Outputs

| Output | Where |
|---|---|
| Missing feature schemas | The `{folder}-schema.md` of the feature that owns each table, as [[[default:docs-standard-global/docstd-feature-organisation]]](C:/dev/project-library-global/docs-standard-global/docstd-feature-organisation.md) sets out |
| Application schema | `docs-local\application-schema.md` |
| Schema difference list | `pdlf-outputs\c17\{slug}-c17-{run}-schema-diff.md`: additions, renames, removals and type changes, table by table |
| David's instructions | `pdlf-outputs\c17\{slug}-c17-{run}-instructions.md`, written with `wizard` |
| App schema | `{app}\anvil.yaml`, `db_schema` |
| App test copies | `{app}\tests\component-inventory.yaml`, equal to the theme's; in `{app}\tests\ts-config.yaml`, the theme keys equal to the template's, `application_schema` and `core_tables` |
| Migration log rows | `docs-local\schema-migration-log.md`, one row per change, with its migration plan |
| Step-folder copies | `pdlf-outputs\c17\{slug}-c17-{run}-application-schema.md`; `-anvil-db-schema.yaml` (the `db_schema` section) |
| Test results | `pdlf-outputs\c17\{slug}-c17-{run}-checks.xml` (JUnit XML, [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) section 5); the scanner report `{slug}-c17-{run}-ts-scan.xml` |
| Step Receipt | `pdlf-outputs\c17\{slug}-c17-{run}-receipt.md`, recording the app's commit |
| Ledger | the Step 17 `steps` row; its BFT record; its `triage_findings` row |

All paths without a repository name are inside `{slug}-project-library\`.

## The application schema

`docs-local\application-schema.md` is the one file later steps read for tables. "Authoritative schema" means only the global rules and the tables no feature owns.

| Item | Value |
|---|---|
| Holds | Every table the application applies: each table of each feature and part the register gives it, and the tables no feature owns |
| Made | By a script that copies the columns from the sources. A link column whose target table the application does not apply is left out |
| Changed | Never by hand. Each run of this step writes it again |
| First line | States that it is generated by Step 17 and is never edited by hand |
| Each table | A heading with the table's name in backticks; on its own lines under it `**Part:** common` or `**Part:** trade`, and the owning feature (or "none"); then its columns |
| Part | As the feature's `{folder}-schema.md` or the plan marks it ([[[default:adr-global/adr-common-and-trade-modules]]](C:/dev/project-library-global/adr-global/adr-common-and-trade-modules.md)). Where neither marks a table, David is asked, with a recommended mark |

## Schema rules

| Rule | Source |
|---|---|
| Every table refuses client access: `client: none` | `spec-anvil-platform-standards` section 10; `data-models` |
| Every table has `created_at` (datetime, UTC) | `pol-common-aspects-for-mybizz-anvil-applications` |
| Every core table has `metadata` (Simple Object) | `pol-common-aspects-for-mybizz-anvil-applications`, aspect 4 |
| No column separates clients (`tenant`, `client_id`, `org_id`, `instance_id`) | `adr-dependency-based-not-multi-tenant`; Mgmt, below |
| No column holds a secret; credentials live only in the Vault | `spec-anvil-platform-standards` |
| The five log and control tables exist: `health_log`, `activity_log`, `error_log`, `webhook_log`, `rate_limits` | test ST-07 |
| Every kind of data in the Data Inventory has its table, and each retention period can be carried out from a date the table holds | The plan's Data Inventory |
| No common table links to a trade table | `adr-common-and-trade-modules`, test ST-15 |
| Table and column names are the glossary's terms | `GLOSSARY.md` |

## Scanner settings

Set in `{app}\tests\ts-config.yaml` before `ts_scan.py` runs.

| Key | Value |
|---|---|
| `application_schema` | `../{slug}-project-library/docs-local/application-schema.md` |
| `core_tables` | Every table whose `{folder}-schema.md` (or `authoritative-schema.md`) gives it `metadata` |

## For Mgmt

Mgmt (`app_number` 5) is not a client instance. Where a rule applies to client instances:

| Item | For Mgmt |
|---|---|
| `client_id` | Allowed, as a link to Mgmt's own `clients` table (test ST-06) |
| Roles | Owner and Staff only, and signed out. Other roles are "none" |
| App language | English only. Texts still use phrase keys |
| Exit export and retention | Mgmt's own daily copy (f-070) and its own retention rules |

## Difference kinds

| Kind | How it is applied | Data |
|---|---|---|
| Addition (table or column) | Through `anvil.yaml` and Resolve | No data affected |
| Rename (table or column) | By David, by hand in the Data Tables view, before `anvil.yaml` is written | Kept |
| Removal (table or column) | Through `anvil.yaml` and Resolve, each checked by name by David | Deleted |
| Type change | As a removal and an addition, each checked by name by David | Deleted |

A rename is taken from `schema-migration-log.md`. When a column disappears and another appears in the same table with no log row, David is asked whether it is a rename.

**After go-live.** Once the gate `production-released` has passed for any run of the application (a `gates` row of the project with `passed` true), the step accepts additions only. A rename, removal or type change stops the step.

**Before go-live,** in a feature run, a rename, removal or type change is a breaking change: David approves each one by name.

## Commands the agent runs

| When | Command |
|---|---|
| After the renames | `bash /mnt/c/mybizz/scripts/pdlf-commit.sh {slug} {app} --pull` |
| After the checks pass | `bash /mnt/c/mybizz/scripts/pdlf-commit.sh {slug} {app} "Step 17: data tables"` |

Where the step changed nothing in the app, neither is run.

## Hand-over to Step 18

| Item | Where |
|---|---|
| App schema, as committed | `{app}\anvil.yaml` |
| Application schema | `docs-local\application-schema.md` |
| Recorded commit | The Step 17 receipt |
| Schema migration log | `docs-local\schema-migration-log.md` |
| Step Receipt | `pdlf-outputs\c17\{slug}-c17-{run}-receipt.md` |

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `17` |
| `step_type` | `skill` |
| `skill_family` | `anvil` |
| `run` | From the entry record |
| `app_number` | From the entry record |
| `status` | `complete` when David confirms no schema mismatch remains, or when there was nothing to apply |
| `synthesized` | `false` |
| `artifact_path` | `{app}\anvil.yaml` |
| `inputs_used` | Step 16 |

## Links

- **Governs:** [[[pdlf:pdlf-library/specifications-local/spec-skill-context-pack]]](C:/pdlf/pdlf-library/specifications-local/spec-skill-context-pack.md) (context pack); [[[default:docs-platform/authoritative-schema]]](C:/dev/project-library-global/docs-platform/authoritative-schema.md) (global table rules); [[[default:specifications-global/spec-anvil-platform-standards]]](C:/dev/project-library-global/specifications-global/spec-anvil-platform-standards.md) (client access and secrets); [[[default:adr-global/adr-common-and-trade-modules]]](C:/dev/project-library-global/adr-global/adr-common-and-trade-modules.md) (common and trade tables); [[[default:adr-global/adr-dependency-based-not-multi-tenant]]](C:/dev/project-library-global/adr-global/adr-dependency-based-not-multi-tenant.md) (no client column); [[[default:docs-standard-global/docstd-feature-organisation]]](C:/dev/project-library-global/docs-standard-global/docstd-feature-organisation.md) (schema files); [[[default:policy-global/pol-common-aspects-for-mybizz-anvil-applications]]](C:/dev/project-library-global/policy-global/pol-common-aspects-for-mybizz-anvil-applications.md) (common aspects); [[[default:security-global/requirements/sec-requirements-data-table-creation]]](C:/dev/project-library-global/security-global/requirements/sec-requirements-data-table-creation.md) (security of tables); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (the app's documents); [[[pdlf:app-factory/phase-b-discover-and-define/b15-config]]](C:/pdlf/app-factory/phase-b-discover-and-define/b15-config.md) (access matrix and threat model); [[[pdlf:app-factory/phase-b-discover-and-define/b16-config]]](C:/pdlf/app-factory/phase-b-discover-and-define/b16-config.md) (glossary and data design); [[[default:docs-platform/project-suite-scope/mybizz-feature-register]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-feature-register.md) (which product has which feature); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how tests are run); [[[default:anvil-docs/ai-agent/anvil-ai-agent]]](C:/dev/project-library-global/anvil-docs/ai-agent/anvil-ai-agent.md) (Anvil's own agent); [[[default:anvil-docs/data-tables/data-tables-in-code]]](C:/dev/project-library-global/anvil-docs/data-tables/data-tables-in-code.md) (tables); [[[default:anvil-docs/data-tables/links-between-tables]]](C:/dev/project-library-global/anvil-docs/data-tables/links-between-tables.md) (links); [[[default:anvil-docs/data-tables/indexes]]](C:/dev/project-library-global/anvil-docs/data-tables/indexes.md) (indexes); [[[default:anvil-docs/data-tables/data-security]]](C:/dev/project-library-global/anvil-docs/data-tables/data-security.md) (client access); [[[default:anvil-docs/data-tables/multiple-databases]]](C:/dev/project-library-global/anvil-docs/data-tables/multiple-databases.md) (databases and migration); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-c-design-and-plan/c17-test-spec]]](C:/pdlf/app-factory/phase-c-design-and-plan/c17-test-spec.md).
- **Topics:** PDLF; database; security.
