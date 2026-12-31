---
title: "spec-postgres-ledger"
doc-id: "mb-dcf9c65e"
updated: "2027-01-01"
type: specification
tags: ["PDLF", "database"]
aliases: ["mb-dcf9c65e"]
---
# PDLF Postgres Ledger Specification

**Purpose:** This file is the single source of truth for the PDLF Postgres ledger — the database schema, role, connection method, and operating principles. Based on ADR [[[pdlf:pdlf-library/adr-local/postgres-ledger]]](C:/pdlf/pdlf-library/adr-local/postgres-ledger.md).

**Status:** Binding specification.


---

## Connection

| Setting | Value |
|---|---|
| Host | `localhost` |
| Port | `5433` |
| Database | `pdlf` |
| Role | `pdlf_agent` |
| Password | Held on the Windows side; an agent never sets, reads or passes one. `-w` makes `psql.exe` fail rather than ask for one |
| Installation | `C:\Program Files\PostgreSQL\15\` (Windows) |
| WSL bridge | `PSQL='C:\Program Files\PostgreSQL\15\bin\psql.exe'; powershell.exe -NoProfile -Command "& '$PSQL' -h 127.0.0.1 -p 5433 -U pdlf_agent -d pdlf -w -At -v ON_ERROR_STOP=1 -c \"<SQL>\"; exit \$LASTEXITCODE" \| tr -d '\r'` — the form the scripts use inside; an agent never types it |
| Agent doorway | `bash /mnt/c/mybizz/scripts/pdlf-sql.sh "<SQL>"`: the one way Claude Code reaches the ledger. It wraps the WSL bridge, signs in as `pdlf_agent` and runs outside the sandbox, because the sandbox blocks Windows programs |

PostgreSQL (the ledger) runs on Windows. Claude Code runs in WSL. There are **two independent
reasons** the direct route is forbidden:

1. **WSL's binfmt does not pass Linux env vars to Windows executables** — so no password
   travels from WSL; the Windows side holds it.
2. **`localhost:5432` is the wrong server from both sides.** Inside WSL it is a completely
   different PostgreSQL cluster — WSL's own native PostgreSQL 16, hosting GBrain's `gbrain`
   database, not the PDLF ledger. On the Windows side, port 5432 is WSL's localhost relay
   to that same Instance B. A bare `psql` call without the bridge (from WSL) or without
   `-p 5433` (from Windows) does not fail visibly: it **silently connects to the wrong
   server**.

An agent always uses `pdlf-sql.sh`, which applies the PowerShell bridge pattern with `-p 5433`. It executes on the Windows side,
where `localhost:5433` is the ledger cluster.

### Direct Windows PowerShell connection (human-run, not via an agent)

A separate connection pattern for a
developer running commands directly in Windows PowerShell, not through
Claude Code/WSL:

```powershell
$env:PGPASSWORD = "<value from .env>"
& "C:\Program Files\PostgreSQL\15\bin\psql.exe" -U pdlf_agent -d pdlf -h 127.0.0.1 -p 5433 -c "<SQL>"
```

One confirmed pitfall:

- **Do not build a `.sql` file via PowerShell's `Out-File` and pass it
  with `psql -f`.** `Out-File -Encoding utf8` adds a byte-order-mark
  invisible in the terminal, which `psql` fails to parse, producing
  `syntax error at or near "ï»¿ALTER"` on the first statement only. Pass
  SQL directly via `-c` instead, or verify the file is BOM-free before
  using `-f`.

Either `localhost` or `127.0.0.1` works as the host.

---

## Schema

Eight tables in schema `public`, owned by `pdlf_owner`, referentially enforced. `pdlf_agent` reads every table and writes every table except `gates` and `tasks`. The live database is the truth about columns and constraints, checked read-only through `pdlf-sql.sh`:

### `projects`

| Column | Type | Nullable | Default | Notes |
|---|---|---|---|---|
| `slug` | text | NO | — | Primary key. The project slug, hyphens kept (e.g., `mb-3-cs`) |
| `project_name` | text | NO | — | Human-readable name |
| `mode` | text | NO | — | PDLF always writes `full`. The CHECK `projects_mode_check` also allows `test`, which PDLF never writes |
| `library_path` | text | YES | — | Path to the project's project library repository |
| `gbrain_source_docs` | text | YES | — | GBrain source ID for the project library (`{slug}-project-library`) |
| `app1_path`, `app2_path`, `app3_path`, `mgmt_path` | text | YES | — | Local path of each app's code repository (`C:\dev\dev-{slug}\{slug}-app{n}`; `mgmt_path` is `C:\dev\dev-mb-5-mgmt\mb-5-mgmt`, held in the `mb-5-mgmt` row only). Client instances run on Mybizz's Hetzner application servers and have no path; `{slug}-deploy` sits beside the other app folders at `C:\dev\dev-{slug}\{slug}-deploy` |
| `app1_address`, `app2_address`, `app3_address`, `mgmt_address` | text | YES | — | Each app's Anvil address. App 2's is recorded at release |
| `is_active` | boolean | NO | `true` | Whether project is currently active |
| `created_at` | timestamptz | NO | `now()` | When the project row was created |

Primary key: `slug`. Referenced by `steps`, `gates`, `deviations`, `bft_records` and
`isc` (all via `project_slug`).

### `steps`

| Column | Type | Nullable | Default | Notes |
|---|---|---|---|---|
| `id` | integer (serial) | NO | sequence | Primary key. Target of FKs from `gates`, `deviations`, `bft_records`, `triage_findings` |
| `project_slug` | text | NO | — | FK → `projects(slug)` |
| `step_number` | text | NO | — | Step number: `02` to `10` for an entry point, `11` to `52` for a pipeline step, plus lettered sub-steps. **Text, not integer** — text supports lettered sub-steps (e.g. `35A`) |
| `sort_order` | numeric | NO | — | Numeric ordering value for the step. For a Phase G step it is the step's number. It never decides the order: the run's route does |
| `phase` | text | YES | — | Phase label; `G` for Phase G |
| `run` | text | NO | — | The run's name, as [[[pdlf:app-factory/phase-a-init/a01-config\|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) sets it; `{run}-retired-{id}` for a retired run ([[[pdlf:app-factory/phase-a-init/a01-reference\|Step 1 Reference]]](C:/pdlf/app-factory/phase-a-init/a01-reference.md) section 7) |
| `ticket` | text | NO | `''` | The ticket's slug for a row of the Phase E build loop (Steps 35 to 40B), which runs once per ticket; empty for every other step |
| `app_number` | smallint | NO | `1` | The app the row concerns: 1, 2, 3 or 5 (CHECK) |
| `step_type` | text | NO | — | `skill`, `manual`, `optional`, or `gate` (CHECK; lowercase values) |
| `skill_family` | text | YES | — | `gstack`, `matt-skills`, `claude-code`, `opencode`, `manual`, `anvil`, `mybizz` (Sentinel and the mybizz-os skills), `security`; `claude-code` for every new row of a step Claude Code carries out without a named skill, `opencode` on the rows of steps OpenCode carried out, `security`, or NULL (CHECK) |
| `skill_name` | text | YES | — | The invoked skill |
| `inputs_used` | jsonb | YES | — | Input artifacts/steps consumed by this step. On an entry point's row, the entry record (below) |
| `artifact_path` | text | YES | — | Path to step output artifact |
| `synthesized` | boolean | NO | `false` | Whether the output was produced from pre-existing inputs instead of by the step's skill. **A separate boolean — not a status value** |
| `status` | text | NO | `'pending'` | `pending`, `in_progress`, `complete`, `blocked`, `skipped` (CHECK) |
| `next_action` | text | YES | — | Agent-facing guidance for next step |
| `started_at` | timestamptz | YES | — | When execution started |
| `completed_at` | timestamptz | YES | — | When execution completed |
| `blockers` | text | YES | — | Open blocker description |
| `notes_for_next_session` | text | YES | — | Carry-over notes for the next session |
| `gbrain_query` | text | YES | — | No step writes this column |
| `gbrain_results` | text | YES | — | No step writes this column |

UNIQUE constraint: (`project_slug`, `step_number`, `run`, `ticket`), so the feature path can run Steps 12 to 16 again for every feature, and the build loop can run Steps 35 to 40B once for every ticket of a run.

**The entry record** is the `inputs_used` of the run's entry-point row (`step_number` `02` to `10`). It is written once, when the entry is taken, and every step of the run reads it from there. Its fields and values are set in [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md). The only foreign key on `steps` is
`project_slug` — there is no inter-step constraint (see Principle 2).

### `tasks`

One row for each round of work on a step from Step 11 on, or on a ticket of the build loop; as a rule there is one ([[[pdlf:pdlf-library/agency/agency-explainer]]](C:/pdlf/pdlf-library/agency/agency-explainer.md)). Written only by `pdlf-task.py`, which signs in as `pdlf_checker`; its password is held on the Windows side and no agent reads it. `pdlf_agent` may only read the table.

| Column | Type | Notes |
|---|---|---|
| `id` | integer (serial) | Primary key |
| `project_slug`, `run`, `step_number`, `ticket`, `task_no` | text, `task_no` integer | The step and its round. For a ticket of the build loop `step_number` is `39` |
| `title` | text | The step's name, or the ticket's |
| `status` | text | `pending`, `in_progress`, `complete`, `superseded` (CHECK) |
| `sheet`, `sheet_hash` | text | The list of the files outside the step's output folder that belong to the work, and the moment the round was started |
| `session`, `started_at` | text, timestamptz | The session that does the step, from Claude Code's record, and since when |
| `evidence_at`, `evidence_hash` | timestamptz, text | The evidence check passed, on this content |
| `qc_at`, `qc_by`, `qc_hash` | timestamptz, text | The QC passed the work, which QC, and on what content |
| `released_at`, `release_reason` | timestamptz, text | A release by hand. Only `pdlf_developer` writes these, with `pdlf-release.sh` |
| `completed_at` | timestamptz | When it closed |

### The lock

Three rules in the database, from `C:\mybizz\scripts\pdlf-lock.sql`. They hold for every user and every command, and the schema belongs to `pdlf_owner`, so that no agent can remove a table:

| Rule | What it refuses or does |
|---|---|
| `tasks_guard` | A start other than through `pdlf-task.py start`; a close without the evidence check and the pass of the QC on the same content; a pass by the agent that did the work; a close with an open finding that is not `ready-for-human`; any change of closed work. Its messages speak of a task and a job sheet: the round of work and its list of files |
| `steps_guard` | A step from Step 11 on that becomes `complete` or `skipped` without the QC's lock. Its message "has no task map" means that the step was never started with `pdlf-task.py`. Steps 35 to 38A, 40 and 40B of a ticket need the ticket under way or locked |
| `steps_reopened` | Makes the work of a step that is opened again, renamed or removed `superseded`, so that it is done and locked again |

### `gates`

| Column | Type | Nullable | Default | Notes |
|---|---|---|---|---|
| `id` | integer (serial) | NO | sequence | Primary key |
| `project_slug` | text | NO | — | FK → `projects(slug)` |
| `step_id` | integer | YES | — | FK → `steps(id)`. The step the gate follows; the gate belongs to that step's run |
| `gate_name` | text | NO | — | Gate identifier (e.g., `domain-locked`) |
| `passed` | boolean | NO | `false` | Whether gate was approved |
| `approved_at` | timestamptz | YES | — | When developer approved |
| `notes` | text | YES | — | Free-text gate notes |
| `reopened_at` | timestamptz | YES | — | When the developer reopened the gate |
| `reopen_reason` | text | YES | — | Why he reopened it |

A `gates` row is written only by the developer, with `pdlf-gate.sh` ([[[pdlf:pdlf-library/specifications-local/spec-gate-procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md)). `pdlf_agent` may only read the table; the script signs in as `pdlf_developer`, whose password only David holds. A gate is passed and open when its row has `passed` true and `reopened_at` empty.

### `deviations`

| Column | Type | Nullable | Default | Notes |
|---|---|---|---|---|
| `id` | integer (serial) | NO | sequence | Primary key |
| `project_slug` | text | NO | — | FK → `projects(slug)` |
| `step_id` | integer | YES | — | FK → `steps(id)`. The step the deviation belongs to |
| `description` | text | NO | — | Why the deviation was needed |
| `options_presented` | jsonb | YES | — | Three options presented to developer |
| `decision` | text | YES | — | Developer's chosen option |
| `decided_at` | timestamptz | YES | — | When the decision was made |

### `bft_records`

| Column | Type | Nullable | Default | Notes |
|---|---|---|---|---|
| `id` | integer (serial) | NO | sequence | Primary key |
| `project_slug` | text | NO | — | FK → `projects(slug)` |
| `step_id` | integer | YES | — | FK → `steps(id)` |
| `gate_id` | integer | YES | — | FK → `gates(id)` |
| `level` | text | NO | — | `full`, `light`, or `none` (CHECK) |
| `bones` | text | YES | — | Structure question answer |
| `muscle` | text | YES | — | Action question answer |
| `nerves` | text | YES | — | Information question answer |
| `fat` | text | YES | — | Filler question answer |
| `skin` | text | YES | — | Appearance question answer |
| `health` | text | YES | — | Health question answer |
| `recorded_at` | timestamptz | NO | `now()` | When the checkpoint was recorded |

### `isc`

No step writes or reads this table. It holds no row.

| Column | Type | Nullable | Default |
|---|---|---|---|
| `id` | integer (serial) | NO | sequence |
| `project_slug` | text | NO | — |
| `isc_number` | text | NO | — |
| `description` | text | NO | — |
| `verify_method` | text | YES | — |
| `status` | text | NO | `'pending'` |
| `evidence` | text | YES | — |
| `updated_at` | timestamptz | NO | `now()` |

`project_slug` is a foreign key to `projects(slug)`; (`project_slug`, `isc_number`) is unique; `status` allows `pending`, `verified`, `failed` (CHECK).

### `triage_findings`

| Column | Type | Notes |
|---|---|---|
| `id` | serial | Primary key |
| `step_id` | integer | NOT NULL. FK → `steps(id)`. The step row, and so the run and ticket, the finding belongs to. |
| `finding_id` | text | NOT NULL. Stable identifier of the finding; free-standing, with no companion table. |
| `source_step` | text | Which step produced this finding: `11, 12, 14, 15, 16, 17, 19, 20, 21, 34, 35, 35A, 36, 37, 38, 38A, 39, 40, 40B, 41, 42, 42A, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52`. NOT NULL. Every step that records a finding: Sentinel's steps and the steps whose test specifications record test failures. The live CHECK (`triage_findings_source_step_check`) allows exactly these |
| `triage_label` | text | NOT NULL. One of: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`, `clear` (CHECK includes all six) |
| `resolution_note` | text | How the finding was resolved (developer-provided) |
| `resolved_by` | text | Who resolved it |
| `resolved_at` | timestamptz | When it was resolved |
| `created_at` | timestamptz | When the row was first written |
| `concern` | text | What the security concern is |
| `asset` | text | What data or capability is at risk |
| `threat` | text | Who or what could exploit it |
| `evidence` | text | Why this was flagged |
| `severity` | text | `Low`, `Medium`, `High`, `Critical` |
| `confidence` | text | `Low`, `Medium`, `High` |
| `recommended_control` | text | Proposed fix |
| `verification` | text | How to confirm it's resolved |

The `build-verified` gate queries this table: every row of every step row of the run and ticket (Steps 35 to 39) must have `triage_label = 'wontfix'` or `resolved_at IS NOT NULL`. No open finding remains. The `.scratch/` triage output is transient input; the ledger row is authoritative.

```sql
SELECT t.id FROM triage_findings t JOIN steps s ON s.id = t.step_id
WHERE s.project_slug = '{slug}' AND s.run = '{run}' AND s.ticket = '{ticket}'
  AND t.triage_label <> 'wontfix' AND t.resolved_at IS NULL;
```

---

## Principles

1. **The ledger is the single source of truth.** If it is not in `pdlf`, it did not happen.
2. **The database enforces that a step is proven; the orchestrator enforces the order of the steps.** The lock, above, refuses to close unproven work. The only foreign key on `steps` is `project_slug → projects(slug)`; there is no inter-step constraint. Step dependencies vary per step and are held in the orchestrator's run order ([[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md)). The orchestrator checks that order before writing a step's ledger row; that is the enforcement point. A database rule for the order would need a second, hand-maintained copy of the dependency graph, with nothing keeping the two in step. The only legitimate writer is the agent, operating through a PDLF step; a raw write that bypasses the orchestrator is a policy violation before it reaches the schema.
3. **Step Receipts are generated from ledger rows.** The receipt IS the ledger row, formatted for reading — not a separately composed summary.
4. **No other register.** There is no state file, log or completion report beside the ledger. The devlog is a view made from it, never a source.
5. **No narrative gloss can diverge from what actually happened.** The receipt is a snapshot of the row at the time it was written.

## Links

- **Uses:** [[[pdlf:pdlf-library/agency/agency-config]]](C:/pdlf/pdlf-library/agency/agency-config.md) (who runs which command); [[[pdlf:pdlf-library/adr-local/postgres-ledger]]](C:/pdlf/pdlf-library/adr-local/postgres-ledger.md) (the decision); [[[pdlf:pdlf-library/specifications-local/spec-gate-procedure]]](C:/pdlf/pdlf-library/specifications-local/spec-gate-procedure.md) (gates recorded); [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (configuration).
- **Topics:** PDLF; database.
