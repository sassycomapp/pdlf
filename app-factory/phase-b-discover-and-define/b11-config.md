---
title: "b11-config"
doc-id: "mb-ea7e8074"
updated: "2026-12-25"
---
# Step 11 — Init: Configuration

The fixed values of Step 11. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-b-discover-and-define/b11-reference|Step 11 Reference]]](C:/pdlf/app-factory/phase-b-discover-and-define/b11-reference.md). What the step is and why: [[[pdlf:app-factory/phase-b-discover-and-define/b11-explainer|Step 11 Explainer]]](C:/pdlf/app-factory/phase-b-discover-and-define/b11-explainer.md). What it must prove: [[[pdlf:app-factory/phase-b-discover-and-define/b11-test-spec|Step 11 Test Specification]]](C:/pdlf/app-factory/phase-b-discover-and-define/b11-test-spec.md).

## Identity

| Item | Value |
|---|---|
| Step | 11, Init |
| Phase | B, Discover and Define |
| Carried out by | Claude Code |
| Entry points that run it | 02 (route A), 03 (route B), 07 and 08 (route C) |
| Next step | 12, except entry 07 (App 3), for which Steps 12 to 16 do not run |
| Gate | None |
| BFT level | Full |
| Sentinel scrutiny | High |

## Inputs

| Input | Where |
|---|---|
| Entry record | The `inputs_used` of the run's entry-point row ([[[pdlf:app-factory/phase-a-init/a01-config\|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md)) |
| Project row | The `projects` row: for routes A and B, and Mgmt's first entry, written by the orchestrator with the slug, the name and the mode |
| Existing project library (route B) | `C:\dev\dev-{slug}\{slug}-project-library\`, with the project's pre-development material |
| Project folders | `C:\dev\dev-{slug}\`, made by David, as listed under Standard folders |
| Blank pre-project files | `C:\pdlf\pdlf-library\templates-local\pre-project\` |
| Anvil's skills and references | `C:\mybizz\anvil-agent-references\` |
| Test templates | `C:\dev\project-library-global\test-suite\templates\` |
| Local runtime tool | `/mnt/c/dev/project-library-global/test-suite/tools/ts_local.sh` |
| Sign-in settings | [[[default:shared-features/shared-f-001/specification\|f-001 Specification]]](C:/dev/project-library-global/shared-features/shared-f-001/specification.md), section 1.1 |
| The ledger | Database `pdlf`, port 5433, through `pdlf-sql.sh` ([[[pdlf:pdlf-library/specifications-local/spec-postgres-ledger\|Spec: Postgres Ledger]]](C:/pdlf/pdlf-library/specifications-local/spec-postgres-ledger.md)) |

## Outputs

| Output | Where |
|---|---|
| Project folder | `C:\dev\dev-{slug}\` |
| App folders | `C:\dev\dev-{slug}\{slug}-app1`, `-app2`, `-app3`, `-deploy`; for Mgmt, `C:\dev\dev-mb-5-mgmt\mb-5-mgmt` |
| App repository | `sassycomapp/{slug}-app{n}` on GitHub, created by David through Anvil; `sassycomapp/{slug}-deploy`, created by David on GitHub, only if it does not exist, in the App 3 run; `sassycomapp/mb-5-mgmt`, created by David through Anvil |
| Test setup (App 1, App 5) | `{slug}-app{n}\tests\` and `{slug}-app{n}\.env` |
| Project library | `C:\dev\dev-{slug}\{slug}-project-library\`, public GitHub repository `sassycomapp/{slug}-project-library` |
| Refile map (route B) | `{slug}-project-library\wip\context-migration-map.md` |
| Entry receipt (entries 02 and 03) | `{slug}-project-library\pdlf-outputs\a02\` or `a03\`: the entry's checks file and Step Receipt |
| GBrain source | `{slug}-project-library`, federated |
| Ledger | the `projects` row; the Step 11 `steps` row; its BFT record; its `triage_findings` row |
| PR-09 evidence | `{slug}-project-library\pdlf-outputs\b11\{slug}-b11-{run}-pr09.xml` |
| Test results | `{slug}-project-library\pdlf-outputs\b11\{slug}-b11-{run}-checks.xml` (JUnit XML, ts-method section 5); `{slug}-b11-{run}-validate.json`; `{slug}-b11-{run}-gitleaks.json` |
| Step Receipt | `{slug}-project-library\pdlf-outputs\b11\{slug}-b11-{run}-receipt.md` |

## Standard folders

David makes every project's folders by hand. Step 11 checks them against this list and creates none of them. A missing folder is named to David, and the step stops until he has made it. A folder that is not on the list is left alone.

The project folder `C:\dev\dev-{slug}\` holds `{slug}-app1`, `{slug}-app2`, `{slug}-app3`, `{slug}-deploy` and `{slug}-project-library`. For Mgmt, `C:\dev\dev-mb-5-mgmt\` holds `mb-5-mgmt` and `mb-5-mgmt-project-library`.

The project library `{slug}-project-library` holds:

```
adr-local
assets-local
docs
docs\agents
docs-local
docs-local\design
docs-local\releases
docs-standard-local
features
guides-local
legal-local
pdlf-outputs
pdlf-outputs\a01
pdlf-outputs\a02
pdlf-outputs\a03
pdlf-outputs\a04
pdlf-outputs\a05
pdlf-outputs\a06
pdlf-outputs\a07
pdlf-outputs\a08
pdlf-outputs\a09
pdlf-outputs\a10
pdlf-outputs\b11
pdlf-outputs\b12
pdlf-outputs\b13
pdlf-outputs\b14
pdlf-outputs\b15
pdlf-outputs\b16
pdlf-outputs\c17
pdlf-outputs\c18
pdlf-outputs\c19
pdlf-outputs\c20
pdlf-outputs\c21
pdlf-outputs\c22
pdlf-outputs\c23
pdlf-outputs\c24
pdlf-outputs\c25
pdlf-outputs\c26
pdlf-outputs\c27
pdlf-outputs\c28
pdlf-outputs\d29
pdlf-outputs\d30
pdlf-outputs\d31
pdlf-outputs\d32
pdlf-outputs\d33
pdlf-outputs\d34
pdlf-outputs\e35
pdlf-outputs\e35a
pdlf-outputs\e36
pdlf-outputs\e37
pdlf-outputs\e38
pdlf-outputs\e38a
pdlf-outputs\e39
pdlf-outputs\e40
pdlf-outputs\e40b
pdlf-outputs\f41
pdlf-outputs\f42
pdlf-outputs\f42a
pdlf-outputs\f43
pdlf-outputs\f44
pdlf-outputs\f45
pdlf-outputs\f46
pdlf-tickets
planned-work
policy-local
pre-project
prompts-local
reference-platform-local
reference-platform-local\notes
reference-platform-local\reference
reference-platform-local\source
reports-local
reports-local\archify
reports-local\gstack
reports-local\matt-pocock
reports-local\security
sessions
specifications-local
standard-operating-procedures-local
temp
templates-local
wip
```

No folder needs a `README.md` or a starter document. Each step writes its own document when it needs one.

What belongs in each folder:

| Folder | What it holds |
|---|---|
| `adr-local\` | Decisions about the project as a whole. A decision about one feature is in that feature's folder |
| `assets-local\` | The source files of the brand: logos, images and fonts |
| `docs\agents\` | The Matt Pocock skills' configuration |
| `docs-local\` | The project's own working documents: the glossary, strategy, the schema migration log and `DESIGN.md`; the design folder of every run in `design\`; the documents of each release in `releases\` |
| `docs-standard-local\` | The standard documents every project keeps, modelled on `project-library-global\docs-standard-global\` |
| `features\` | The project's own features and its adaptations of shared features, one folder each ([[[default:docs-standard-global/docstd-feature-organisation]]](C:/dev/project-library-global/docs-standard-global/docstd-feature-organisation.md)) |
| `guides-local\` | The client-facing guides and the video scripts |
| `legal-local\` | The default clauses the clause builder offers the client, and Mybizz's agreements with the client |
| `pdlf-outputs\` | One folder per PDLF step: the Step Receipt, the test evidence and a copy of every output |
| `pdlf-tickets\` | The build tickets, one markdown file each |
| `planned-work\` | The project's planned work, one file per task |
| `policy-local\`, `specifications-local\`, `standard-operating-procedures-local\`, `prompts-local\`, `templates-local\` | Policies, specifications, procedures, prompts and templates that belong to this project only |
| `pre-project\` | The three pre-project files of a new application |
| `reference-platform-local\` | A reference platform's source code (`source\`), its documentation (`reference\`) and David's notes on it (`notes\`). Never committed |
| `reports-local\` | Reports from skills run outside a PDLF step, one folder per skill family |
| `wip\` | Work not yet in its permanent place |

## Skills and tools

| Skill or tool | Used for |
|---|---|
| `wizard` | David's exact instructions for creating an app in Anvil, switching on its Users service and adding its theme dependency |
| `setup-matt-pocock-skills` | The Matt Pocock configuration in `docs\agents\` |
| `graphify` | Route B: the code graph of the run's app, from its code files only |
| GStack `/cso` | Route B: the secret scan of the existing public repositories |
| `ts_local.sh` | The local runtime and the PR-09 run |
| `anvil --json validate .` | Test ST-01 on the cloned app |
| `mb-sentinel-review` | Security review, High scrutiny |
| [[[pdlf:pdlf-library/operating-procedures/sop-health-check\|SOP: Health Check]]](C:/pdlf/pdlf-library/operating-procedures/sop-health-check.md) | The closing self-audit |

## Foundation checks

| Check | Pass when |
|---|---|
| Ledger | Port 5433 answers; seven tables exist |
| GBrain | It answers; sources `default` and `pdlf` are registered |
| Anvil's skills | `C:\mybizz\anvil-agent-references` exists |
| Anvil command-line tool | `anvil --version` answers |
| Skills | `setup-matt-pocock-skills`, `wizard`, `graphify`, `cso` (GStack), `mb-sentinel-review` and every skill Steps 12 to 16 name are installed |
| Test tools | `java -version` is 21 or later; `gitleaks version` answers; `~/mybizz-test-tools/venv` holds `anvil-app-server`, `anvil-uplink`, `pytest`, `pyotp`, `aiosmtpd` and `PyYAML` at the versions in [[[default:test-suite/ts-method\|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md) section 9 |

## Users service settings

David switches the Users service on in the Anvil editor when he creates the app, allowing authenticator apps, security keys (FIDO2) and two-factor reset by email, and adds the `role` column. The agent then sets the values below in `anvil.yaml` with the `anvil-yaml` skill, with David's permission, as [[[default:shared-features/shared-f-001/specification|f-001 Specification]]](C:/dev/project-library-global/shared-features/shared-f-001/specification.md) section 1.1 sets them. It checks them on every app that holds code, whether or not the service was already on.

| Setting in `anvil.yaml` | Value |
|---|---|
| `use_email` | `true` |
| `allow_signup` | `false` |
| `confirm_email` | `true` |
| `allow_remember_me` | `false` |
| `require_mfa` | `true`; authenticator apps and security keys (FIDO2); two-factor reset by email allowed |
| `mfa_timeout_days` | `0` |
| `require_secure_passwords` | `true` |
| `use_token`, `use_google`, `use_facebook`, `use_microsoft`, `use_saml` | `false` |
| `user_table` | `users` |
| `allow_embedding` (app setting) | `false` |

The Users table has the text column `role`, added by David in the Data Tables view.

## Package versions

Every line of `server_code\requirements.txt` in an app that holds code names an exact version (`name==version`). For a package without one, the agent shows David the package and the version it proposes, and writes it on his yes.

## Sending an app change to Anvil

After changing a file in an app folder, the agent gives David this command, one app folder at a time, and waits until he confirms it ran:

`cd /mnt/c/dev/dev-{slug}/{slug}-app{n} && git pull && gcp`

For `{slug}-deploy` and the project library, the folder in the command is that repository's.

## Theme dependency

| Item | Value |
|---|---|
| Apps that get it | App 1 and App 5; App 2 is a clone of App 1 and has it |
| Dependency | `m3-custom-theme`, app ID `UGGJBAZUZ74XZ7VU`, package name `m3` |
| Version | The `master` branch, which holds only the released theme |
| Never alongside | Anvil's Material 3 Theme, app ID `4UK6WHQ6UX7AKELK` |
| How it is added | The theme's usage guide, section 1 (`m3-custom-theme-project-library\docs\usage-guide.md`) |
| Second dependency | Anvil Routing, app ID `3PIDO5P3H4VPEMPL`, version tag `v0.7.0`, on the same apps |

## Test setup

| Item | Value |
|---|---|
| Apps that get it | App 1 and App 5; never App 3 |
| Folders | `tests\logic\`, `tests\integration\`, `tests\security\` |
| Copied into `tests\` | `conftest.py`, `pytest.ini`, `ts-config.yaml` (with `role: app1`); `component-inventory.yaml` from `C:\dev\dev-m3-custom-theme\m3-custom-theme-project-library\docs\` |
| Copied into `tests\integration\` | `test_pr09_environment.py` |
| A copy that exists and differs from its template | Replaced by the template, with David's permission, once the earlier copy is committed |
| David's command for `.env` | `bash /mnt/c/dev/project-library-global/test-suite/tools/ts_local.sh {app folder} init` |
| `.env` keys | `TS_TARGET`, `TS_UPLINK_URL`, `ANVIL_UPLINK_KEY`, `ANVIL_CLIENT_KEY`, `TS_TEST_PASSWORD`, `TS_ROLE_COLUMN` |
| Runtime address | `http://localhost:3030`; mail catcher on port 8025 |

## Fixed answers for the Matt Pocock setup

| Question | Answer |
|---|---|
| Issue tracker | Local markdown files in `pdlf-tickets\` |
| Triage labels | `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix` |
| Domain documents | Single context, shared by all the project's apps: the glossary `docs-local\GLOSSARY.md`; decisions about the project as a whole in `adr-local\` and decisions about one feature in that feature's `decisions\`, one file each, `adr-{kebab-case-name}.md`; `docs\agents\domain.md` states both |
| `CLAUDE.md` | Never created |

## Bringing an app's repository into its folder

`git clone` works only into an empty folder, and the app folder may already hold files, so it is not used. In `{slug}-app{n}`:

```
git init
git remote add origin https://github.com/sassycomapp/{slug}-app{n}.git
git fetch origin
git remote set-head origin -a
git checkout -t "$(git rev-parse --abbrev-ref origin/HEAD)"
```

## Refiling the project library (route B)

The commands David runs, one at a time, once the agent has written the refile map `wip\context-migration-map.md` and David has approved it. Everything happens inside `{slug}-project-library`; nothing is renamed and no second repository exists.

| Order | What it does | Command |
|---|---|---|
| 1 | Commits the refile map, because the script runs only on a fully committed repository | `cd ~ && bash /mnt/c/mybizz/scripts/commit-all.sh "{slug} refile map"` |
| 2 | Checks the map against the library; changes nothing | `cd /mnt/c/mybizz/scripts && python3 /mnt/c/mybizz/scripts/migrate-project-context.py {slug} --check` |
| 3 | Moves every mapped file with `git mv`, replacing a placeholder where the map says so, and repairs plain-text mentions | `cd /mnt/c/mybizz/scripts && python3 /mnt/c/mybizz/scripts/migrate-project-context.py {slug} --run` |
| 4 | Commits the library; the commit hook recognises each moved document by its doc-id and rewrites every link to it | `cd ~ && bash /mnt/c/mybizz/scripts/commit-all.sh "refile {slug} project library"` |
| 5 | Lists any link in the project library that points to nothing | `cd ~ && python3 /mnt/c/mybizz/scripts/mb-doc-check.py check --root /mnt/c/dev/dev-{slug}/{slug}-project-library` |

## Refreshing the system documents

The prompt David gives Claude Code after a project library joins GBrain:

> Run `/mb-sysdoc-creator` in Refresh mode for the systems `gbrain` and `mb-doc-check`. The project `{slug}` has a new source. Check each document's list of sources against the output of `gbrain sources list` and against `/mnt/c/mybizz/scripts/mb-doc-check.sources`, and correct only what differs.

## The `.gitignore` files

Where a repository has no `.gitignore`, the agent writes the text below into it. Where one exists, its lines are kept and every line of the text below that it lacks is added, with David's permission.

### App folders

```
# Everything committed here is pushed to Anvil. Anvil uses only anvil.yaml,
# client_code, server_code and theme. Keep everything local-only out.

# Secrets: never committed
.env
.env.*
*.pem
*.key
credentials*.json

# Python
__pycache__/
*.pyc
.venv/
venv/
.pytest_cache/

# Test output: evidence goes to the project library's pdlf-outputs
test-results/
*.junit.xml
.coverage
htmlcov/

# Code graph and local tool state
graphify-out/
.gbrain/
.opencode/
.gstack/

# OS and editor
Thumbs.db
.DS_Store
*.log

# Archive folders stay on the PC only
archive/
```

### `{slug}-deploy`

```
# This repository defines the release image. Nothing secret is ever committed:
# every client's settings and keys are held on the Hetzner server only.

# Secrets: never committed
.env
.env.*
*.pem
*.key
credentials*.json

# Build output and local tool state
build/
dist/
.opencode/
.gstack/

# OS and editor
Thumbs.db
.DS_Store
*.log

# Archive folders stay on the PC only
archive/
```

### Project library

```
# OS
Thumbs.db
.DS_Store

# Python / virtual env
.venv/
venv/
__pycache__/
*.pyc

# Node
node_modules/

# Logs / temp
*.log
tmp/
temp/

# GBrain / local runtime
.gbrain/
.pglite/
.cache/
dist/
build/

# Secrets
.env
.env.*

# Local tool state
.opencode/
.gstack/
graphify-out/

# Reference platform material: research only, never committed
reference-platform-local/*

# Archive folders stay on the PC only
archive/
```

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `11` |
| `step_type` | `skill` |
| `skill_family` | `claude-code` |
| `run` | `app1` for routes A and B; `app3` or `mgmt` for route C |
| `app_number` | 1 for routes A and B; 3 or 5 for route C |
