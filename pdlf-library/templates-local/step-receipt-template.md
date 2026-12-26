---
title: "step-receipt-template"
doc-id: "mb-c0c99119"
updated: "2026-12-26"
---
# PDLF Step Receipt Template

**What this is:** The single structured record of a step. It is
generated directly from the row(s) just written to the Postgres ledger — not composed
separately by the agent. If a value doesn't appear in the ledger row, it doesn't appear on the
receipt.

**Where it's kept:** In the project library, `pdlf-outputs\{step}\`. David reads the five-line step
report and the devlog; the receipt is the evidence behind them, shown when he asks.

**Where it's also saved:** As a file in the step's output folder, under the name set in
[[[pdlf:pdlf-library/specifications-local/spec-artifact-handover|Spec: Artifact Handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) section 4, so
the full run has a readable, git-tracked history alongside the queryable ledger.

**How it is filled:** every section of the template appears in the receipt, in order, filled
from the ledger. The BFT answers are printed in full, never replaced by a pointer to the
ledger row. A step adds its own sections after Tests.

---

## Template

```markdown
# Step Receipt — {project_slug} — Step {step_number} — {run}{ticket_suffix}   <!-- " — {ticket}" for Steps 35 to 40B; otherwise empty -->

Phase: {phase}   |   Type: {step_type}   |   Status: {status}
Started: {started_at}   |   Completed: {completed_at}

## What was invoked

Skill family: {skill_family}
Skill: {skill_name}
Inputs used: {inputs_used}

<!-- INPUT NOTICE lines, one for each input that was synthesized or skipped, in the wording of
     spec-execution-discipline; "None" when there is none -->
{input_notices}

## Canonical files read

<!-- every canonical file the step read, with what the step applied from it -->
| File | Applied |
|---|---|
| {canonical_file} | {what_was_applied} |

## Output

Artifact: {artifact_path}
Synthesized: {synthesized}   <!-- only rendered if TRUE, and rendered prominently — never
                                  silently omitted -->
App commit: {app_commit}   <!-- only rendered at Steps 17, 18, 32, 33 and 39, and on the entry
                                of a correction -->

## Tests

<!-- the table printed by `ts_report.py {step output folder} --prefix {slug}-{step}-{run}-` (with `{ticket}-` after the run in Steps 35 to 40B), pasted unchanged; its Total
     row is what test PR-05 checks against the evidence -->
{ts_report table}

## BFT checkpoint

Level applied: {bft_level}    <!-- full | light | none -->
<!-- if full, render all six fields below; if light, render Bones and Health; if none, state
     "No BFT — mechanical pass-through step" and nothing else -->
Bones:   {bones}
Muscle:  {muscle}
Nerves:  {nerves}
Fat:     {fat}
Skin:    {skin}
Health:  {health}

## Gate status

<!-- only rendered if this step_type = 'gate' -->
Gate: {gate_name}
Passed: {passed}
Approved at: {approved_at}

## Deviation

<!-- only rendered if a deviation row exists for this step -->
Description: {description}
Options presented: {options_presented}
Decision: {decision}

## Ledger row written

<!-- the literal row(s) inserted, shown verbatim — this is the "shown, not just claimed" part -->
steps:        {raw steps row as inserted}
gates:        {raw gates row, if applicable}
bft_records:  {raw bft_records row, if applicable}
deviations:   {raw deviations row, if applicable}

## Close-out

Closed by the agent: session page {file}; saved: {each repository with its commit}.

## Blockers

<!-- always rendered, even when empty — state "None" explicitly rather than omitting the
     section, so its absence is never ambiguous with "not checked" -->
{blockers}

## Notes for next session

<!-- always rendered, even when empty — state "None" explicitly -->
{notes_for_next_session}

## Next action

{next_action}

---
Type "continue" to proceed to the next step, or raise anything you want changed first.
```

---

## Worked example

This is what a real receipt would look like for a gate step (Step 16, `domain-modeling`) — filled in with plausible values, so you can see the shape before it's wired up for real.

```markdown
# Step Receipt — mb-3-cs — Step 16 — app1

Phase: B   |   Type: gate   |   Status: complete
Started: 2026-07-04 14:02:11+00   |   Completed: 2026-07-04 14:09:47+00

## What was invoked

Skill family: matt-skills
Skill: /grill-with-docs (using domain-modeling internally)
Inputs used: {"plan_file": "design-doc.md", "steps": ["12", "14", "15"]}

None

## Canonical files read

| File | Applied |
|---|---|
| specifications-global/spec-nomenclature.md | Naming of every glossary term |

## Output

Artifact: dev-{slug}\{slug}-project-library\docs-local\GLOSSARY.md, adr-local\adr-checkout-session-model.md
Synthesized: false

## Tests

<!-- the table printed by `ts_report.py {step output folder} --prefix {slug}-{step}-{run}-`, pasted unchanged; its Total
     row is what test PR-05 checks against the evidence -->
{ts_report table}

## BFT checkpoint

Level applied: full
Bones:   Domain terms locked: Session, Cart, Reservation Hold
Muscle:  Logic — glossary terms had to necessarily follow from the reviewed plan, not invented
Nerves:  Analyzing — decomposed the plan into discrete named concepts
Fat:     Cut "Wishlist" as out of scope per the plan's scope section
Skin:    Presented as glossary + ADR pair, conclusion-first
Health:  Good in itself — terms are consistent with existing GLOSSARY.md; good for project — unblocks step 17/19

## Gate status

Gate: domain-locked
Passed: true
Approved at: 2026-07-04 14:11:03+00

## Close-out

Closed by the agent: session page {file}; saved: {each repository with its commit}.

## Blockers

None

## Notes for next session

Developer wanted "Wishlist" reconsidered for a future initiative — noted here so it isn't
forgotten, without reopening scope now.

## Next action

Proceed to Step 17 — manual creation of Anvil data tables per the ADR above.

---
Type "continue" to proceed to the next step, or raise anything you want changed first.
```

---

*Step Receipt template version 1.0. Consumes: `steps`, `gates`, `bft_records`, `deviations`
tables from the `pdlf` Postgres database. Produces: inline chat output +
`{slug}-project-library\pdlf-outputs\{step}\{slug}-{step}-{run}-receipt.md`.*
