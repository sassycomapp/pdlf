---
title: "rebuild-pdlf"
updated: "2026-12-25"
doc-id: "mb-117ce885"
---
# Finish PDLF before any product enters it

**Finish PDLF:** plan the whole of PDLF in one sweep, then build it, before Mybizz-FDA enters.
- **Why it waits:** it is split into short sessions to protect David's weekly allowance.
- **Released by:** David starts a session with the message below.

## Start message for every session

Start a new session in `Projects-Global`, choose the model named in the session table, and paste:

```text
Read C:\pdlf\pdlf-library\planned-work\rebuild-pdlf.md and do the next session in it. You may write to that file and to C:\pdlf\pdlf-library\wip\rebuild-pdlf-findings.md.
```

## Decisions

- All of PDLF is finished before a product enters it. This takes the place of "rebuild a step only when a run reaches it" in `rebuild-steps-17-to-46.md`; changing that file is part of the build.
- Good work is not redone. Each piece gets one verdict: **Keep**, **Adjust**, **Rebuild** (only when a named fault cannot be fixed by adjusting) or **New**.
- Each step's build plan is checked against `app-factory\pdlf-build-plan.md` before it is relied on.
- Each step's hand-over to the next step is checked along the whole chain.
- `C:\mybizz\mybizz-os-docs\os-reference-docs\skills-catalog.md` is kept in hand for every step.

## Models

| Work | Model and effort |
|---|---|
| Talking | Sonnet, low |
| Planning | Opus, Medium. Never High |
| Building and checking | Sonnet, Medium |
| A piece Sonnet Medium got wrong once | Sonnet, High, that piece only |

## Working rules for Claude

- David has ADHD: short bullets, one recommendation, no long discussion, no pushing to act.
- David decides intent. Claude decides technical matters.
- No helpers, subagents or side sessions.
- Read only what the session table lists, plus the findings file. Read each file in full, once.
- Simple checks are done by scripts.

## Planning sessions (Opus, Medium)

| No. | Reads |
|---|---|
| P1 | `pdlf-build-plan.md`; `pdlf-explainer-docs\`; the skills catalog; `repo-organization.md`; the four `projects-*` documents |
| P2 | The rest of `pdlf-library\`; `system-integrity-explainer.md`, `memory-master-explainer.md`, `mybizz-os-explainer.md` |
| P3 | Phase A: build plans, references, settings |
| P4 | Phase B: build plans, references, settings |
| P5 | Phase C: build plans, references, settings |
| P6 | Phases D and E: build plans, references, settings |
| P7 | Phase F: the same; then the design of Phase G (finding 2 of P1), the whole-chain check and the build session list |

- Step explainers, test specifications and flowcharts are read by the building session that changes the step.
- P1 creates the findings file. Each session adds: one verdict per step, the faults with file and line, the rules later sessions need, and any question of intent with a recommended answer.
- P7 adds the building sessions to this note: one phase or less each, in build order, each naming its files. David approves that list once per phase.

## Hand-over

Each session:
1. Writes findings as it goes, so a session that stops early loses little.
2. Ends by updating **Where we are**, then stops.
3. Tells David, in three lines: what was done, what is next, and to run `commit-all`.

## Where we are

- **Done:** decisions agreed; reading measured at about 170,000 words; P1, 2026-12-25.
- **Next:** David looks at the weekly usage, then P2.
- **Open questions:** Q1 to Q3 in `wip\rebuild-pdlf-findings.md`. None stops P2. Q1 is answered before P7.
