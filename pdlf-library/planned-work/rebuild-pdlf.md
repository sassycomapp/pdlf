---
title: "rebuild-pdlf"
updated: "2026-12-25"
doc-id: "mb-117ce885"
---
# Finish PDLF before any product enters it

**Finish PDLF:** plan the whole of PDLF in one sweep, then build it, before any product enters.
- **Why it waits:** it is split into short sessions to protect David's weekly allowance.
- **Released by:** David's go-ahead for the next session.

## Objective

PDLF is a finite, completed system, ready to run an application from concept to launch. It is finished when all of these are true:

1. Every step from entry to launch is built and checked, `mb-5-mgmt` and every step in between included.
2. Every step's output is taken up by a later step or a gate, with no gap along the whole chain.
3. Nothing in PDLF waits for a later design decision.
4. Every fault in the findings file is closed.

A product's own run then proves PDLF. PDLF is not redesigned during that run.

## Order of work

1. **Planning, P1 to P8.** All planning is finished first. Nothing is rebuilt during planning.
2. **David approves the building list** that P8 writes.
3. **Building, B1 onwards.** Each building session also checks its own work.
4. **Final check.** The last B session proves the four points of the objective.

## Starting a session

- The session before starts it, on David's go-ahead, in `Projects-Global`.
- It is always set to **accept edits**, with the model and effort its table names.
- Every hand-over names the next session's number, model and effort.
- If David starts it by hand, he sets the same three things and pastes:

```text
Read C:\pdlf\pdlf-library\planned-work\rebuild-pdlf.md and do the next session in it. You may write to that file and to C:\pdlf\pdlf-library\wip\rebuild-pdlf-findings.md. Always make good use of GBrain for semantic search.
```

## Decisions

- All of PDLF is finished before a product enters it. This takes the place of "rebuild a step only when a run reaches it" in `rebuild-steps-17-to-46.md`; changing that file is part of the build.
- Good work is not redone. Each piece gets one verdict: **Keep**, **Adjust**, **Rebuild** (only when a named fault cannot be fixed by adjusting) or **New**.
- Each step's build plan is checked against `app-factory\pdlf-build-plan.md` before it is relied on.
- Each step's hand-over to the next step is checked along the whole chain.
- `C:\mybizz\mybizz-os-docs\os-reference-docs\skills-catalog.md` is kept in hand for every step.
- Each product runs to the end of its build and its release readiness check, then waits. Once Mgmt is built, each product is released. (David, 2026-12-25)
- The step module files are dropped. PDLF runs from each step's config, reference and test specification. (David, 2026-12-25)
- `app-factory-explainer.md` is deleted; `pdlf-explainer.md` is the one explainer. (David, 2026-12-25)
- The module files and the duplicate explainer are removed in the building sessions, together with every mention of them.
- Within a step, the agent works on without stopping, unless a check fails twice, a decision or hand action is David's, or a gate is reached. Every step still ends with a stop. (Q4; David, 2026-12-25)
- In the build phase, the agent carries one ticket from Step 35 to Step 38A in one go, stopping only for the reasons above, and then stops for David at the gate. (Q5; David, 2026-12-25)
- The "Ideal State" document (ISA) is dropped. (Q6; David, 2026-12-25)
- The `test` mode is dropped. Every run is a full run, and no step asks for a mode. (Q7; David, 2026-12-25)
- `pdlf-built-report.md`, `finish-pdlf.md` and `rebuild-steps-17-to-46.md` are deleted in the building sessions. (Q8; David, 2026-12-25)
- Each step's decision tree stays as the web page it is now. Archify stays in use for the applications' own diagrams. (Q9; David, 2026-12-25)
- Every correction to a finished app starts at Step 35, the build step, with one ticket. A change in what the app does, or one that needs a new table or screen, is a feature and starts at Step 12. (Q10; David, 2026-12-25)
- Where an application's features are already scoped and approved, Steps 12 and 14 keep that scope and still look for gaps, conflicts, risks and legal points. A brand-new application and a new feature keep the full challenge. (Q11; David, 2026-12-25)

## Models

| Work | Model and effort |
|---|---|
| Talking | Sonnet, low |
| Planning (P) | Opus, Medium. Never High |
| Building and checking (B) | Sonnet, Medium |
| A piece Sonnet Medium got wrong once | Sonnet, High, that piece only |

## Working rules for Claude

- David has ADHD: short bullets, one recommendation, no long discussion, no pushing to act.
- David decides intent. Claude decides technical matters.
- No helpers or subagents. Only one session of this work runs at a time.
- Search GBrain first, then confirm every fact in the real file.
- Read only what the session table lists, plus the findings file. Read each file in full, once. A fact outside the list is checked by a search or a script, not by reading the whole file.
- Simple checks are done by scripts.

## Planning sessions (Opus, Medium)

| No. | Reads | Words | State |
|---|---|---|---|
| P1 | `pdlf-build-plan.md`; `pdlf-explainer-docs\`; the skills catalog; `repo-organization.md`; the four `projects-*` documents | 26,000 | Done |
| P2 | The rest of `pdlf-library\`; `C:\pdlf\AGENTS.md`; the READMEs of `C:\pdlf` and `app-factory\` | 26,000 | Done |
| P3 | Phase A: build plans, references, settings; `system-integrity-explainer.md`, `memory-master-explainer.md`, `mybizz-os-explainer.md` (in `C:\mybizz\mybizz-os-docs\os-reference-docs\`) | 34,000 | Done |
| P4 | Phase B: build plans, references, settings | 25,000 | Done |
| P5 | Phase C: build plans, references, settings | 13,000 | Done |
| P6 | Phases D and E: build plans, references, settings | 17,000 | Next |
| P7 | Phase F: build plans, references, settings; then the design of Phase G (P1, fault 2) from `mb-5-mgmt-concept.md` and, in `project-library-global\specifications-global\`, `spec-five-app-architecture-model.md`, `spec-client-app-and-deploy.md`, `spec-client-instance-hosting.md`, `spec-client-activation-runbook.md`, `spec-deployment.md` | 20,000 | |
| P8 | The findings file, and by script the inputs and outputs of every step: the whole-chain check, concept to launch, for a product, for App 3 and for `mb-5-mgmt`; then the building session list | Small | |

- Step explainers, test specifications and flowcharts are read by the building session that changes the step.
- Each session adds to the findings file: one verdict per step or document, the faults with file and line, the rules later sessions need, and any question of intent with a recommended answer.
- P8 adds the building sessions to this note, numbered B1 onwards: one phase or less each, in build order, each naming its files, model and effort. David approves that list once per phase.

## Hand-over

Each session:
1. Writes findings as it goes, so a session that stops early loses little.
2. Stops at a clean point when it grows long, and writes what is left under **Where we are**.
3. Ends by updating **Where we are** and the session table.
4. Tells David, in three lines: what was done; what is next, with its model and effort; and to run `commit-all`.
5. Waits for David's go-ahead, then starts the next session. David can look at the weekly usage first.

## Where we are

- **Done:** P1, P2, P3, P4 and P5, 2026-12-25. Q1 to Q11 answered by David: yes to each.
- **Next:** P6. Opus, Medium, accept edits.
- **Open question:** Q12, in the findings file, with a recommended answer. It does not hold up P6. David answers it before P8.
