---
title: "rebuild-pdlf"
updated: "2026-12-26"
doc-id: "mb-117ce885"
type: record
aliases: ["mb-117ce885"]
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

1. **Planning, P1 to P8.** P8 checks the whole chain and writes the building list.
2. **Building, B1 onwards.** B1, the shared rules, runs beside P8, because the two write to different files. The other sessions follow P8's list. Each building session checks its own work.
3. **Final check.** The last B session proves the four points of the objective.

## Autonomy

David, 2026-12-25: "please work autonomously and finish PDLF. Always preserve the intent but do correct the technical functionality. try to close the scoping and build simultaneously. all recommendations always approved."

- Every recommendation in the findings file is approved, and every fix written there may be made, in PDLF and in the documents outside PDLF that a fix names. No session waits for a go-ahead.
- The intent of a document is always kept. Only what is technically wrong, missing or contradictory is corrected.
- A new question of intent is settled by its recommended answer and listed for David in the final report.
- These stay with David, and are collected for him in `wip\for-david.md`, never worked around:
    - commits and pushes;
    - putting any `CLAUDE.md` or `AGENTS.md` in place (Claude writes the draft);
    - anything that costs money or needs a payment method, a password or a key;
    - an installation that needs the administrator's password;
    - a change to the ledger's structure;
    - removing anything the decisions below do not name.
- No application code, client data or product run is touched.

## Starting a session

- The coordinating session starts it, in `Projects-Global`.
- It is always set to **accept edits**, with the model and effort its table names.
- Every hand-over names the next session's number, model and effort.
- If David starts it by hand, he sets the same three things and pastes, with the session's number in place of `B2`:

```text
Do building session B2 of C:\pdlf\pdlf-library\planned-work\rebuild-pdlf.md. Your sheet is C:\pdlf\pdlf-library\wip\build-sheets\B2.md. Read it in full first. You may write to the files it names. Search GBrain before you read files by hand. Work autonomously. No commit, no subagent.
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
- At Step 26 David approves the screens one feature at a time, from a short plain list: each screen, what it is for, who may use it, and what the design review changed. Claude decides small design findings itself and shows them in that list. David sees each real screen in Anvil at Step 35, before the feature is signed off. (Q12; David, 2026-12-25)

- David tries each feature in the browser and signs it off once, at the gate in Step 39. (Q13; David, 2026-12-25)
- Claude makes the technical choices of the build phase and shows David a short plain list at the next gate. Removing something made before PDLF, or changing what the app does, still needs David's yes. No test is made easier to pass. (Q14; David, 2026-12-25)
- The test clients use one low-cost domain and one free Cloudflare account of Mybizz, with a second free account for the rehearsal client. David makes the purchase and enters any payment method. (Q15; David, 2026-12-25)
- One paid outside security test covers all five apps before Mybizz opens for sale. David approves its price when it is known. (Q16; David, 2026-12-25)
- `pdlf-build-plan.md` stays as PDLF's one system document. Each step's own build plan is deleted once everything only it holds is in the step's other files. (Recommended, approved; 2026-12-25)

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
- No helpers or subagents. Sessions run at the same time only when no two of them write to the same file.
- Only P8 and the coordinating session write to this note. Only P8 writes to the findings file. Each building session writes its own record, `wip\build-notes\B{n}.md`: each fault closed, each file changed, and anything left.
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
| P6 | Phases D and E: build plans, references, settings | 17,000 | Done |
| P7 | Phase F: build plans, references, settings; then the design of Phase G (P1, fault 2) from `mb-5-mgmt-concept.md` and, in `project-library-global\specifications-global\`, `spec-five-app-architecture-model.md`, `spec-client-app-and-deploy.md`, `spec-client-instance-hosting.md`, `spec-client-activation-runbook.md`, `spec-deployment.md` | 20,000 | Done |
| P8 | The findings file, and by script the inputs and outputs of every step: the whole-chain check, concept to launch, for a product, for App 3 and for `mb-5-mgmt`; then the building session list | Small | Done |

- Step explainers, test specifications and flowcharts are read by the building session that changes the step.
- Each session adds to the findings file: one verdict per step or document, the faults with file and line, the rules later sessions need, and any question of intent with a recommended answer.

## Building sessions

A building session reads its sheet, `wip\build-sheets\B{n}.md`, and nothing else of the planning. The sheet holds its faults, rules and designs in full, the files it may write, and its proof.

| No. | What it builds | Files it writes | Starts after | Model and effort | State |
|---|---|---|---|---|---|
| B1 | Shared rules | `specifications-local\`, `policy-local\`, `adr-local\`, `operating-procedures\`, `templates-local\`, `skills-local\`, `pdlf-build-plan.md` | None. Done | Sonnet, Medium | Done |
| B2 | Shared rules, second pass | The same files as B1 | B1 | Sonnet, Medium | Done |
| B3 | The scanner and the report tool | `ts_scan.py`, `ts_report.py`, `ts-config.yaml` | None | Sonnet, Medium | Done |
| B4 | The local runtime and the test sign-in | `ts_signin.py`, `ts_local.sh`, two test templates, a fixture app in `C:\temp` | None | Opus, Medium | Done |
| B5 | The image mode, the load tool and the browsers | `ts_local.sh`, `ts_load.py`, `ts-method.md`, `~/mybizz-test-tools/` | B4 and B6. Its proof also needs David's installations (`for-david.md`, part 1) | Sonnet, Medium | Done |
| B6 | Documents of the suite outside PDLF | Twelve documents of `project-library-global` | None | Sonnet, Medium | Done |
| B7 | Skills, the skills catalogue and the OS documents | The skills catalogue, five OS documents, three skills | None | Sonnet, Medium | Done |
| B8 | What Mgmt's scope must gain | Five features and the concept of Mgmt, `shared-f-003` | None | Opus, Medium | Done |
| B9 | Explainers, READMEs and the working documents | Three explainers, three READMEs, `docs-local\`, the draft of `AGENTS.md` | B2 | Sonnet, Medium | Done |
| B10 | Step 1, the orchestrator | The five files of each: a01 | B2 | Sonnet, Medium | Done |
| B11 | Steps 2 to 10, the entry points | The five files of each: a02, a03, a04, a05, a06, a07, a08, a09, a10 | B2 | Sonnet, Medium | Done |
| B12 | Step 11, setting up a project or an app | The five files of each: b11 | B2 | Sonnet, Medium | Done |
| B13 | Steps 12 and 14, the concept and its review | The five files of each: b12, b14 | B2 | Sonnet, Medium | Done |
| B14 | Steps 15 and 16, engineering review and the words | The five files of each: b15, b16 | B2 | Sonnet, Medium | Done |
| B15 | Steps 17, 18 and 19, tables and tickets | The five files of each: c17, c18, c19 | B2 | Sonnet, Medium | Done |
| B16 | Steps 20 and 21, the design system and the concept check | The five files of each: c20, c21 | B2 | Sonnet, Medium | Done |
| B17 | Steps 22, 23 and 26, the screens | The five files of each: c22, c23, c26 | B2 | Sonnet, Medium | Done |
| B18 | Steps 31 to 34, the structure of the app | The five files of each: d31, d32, d33, d34 | B2 | Sonnet, Medium | Done |
| B19 | Steps 35 and 35A, building and testing a ticket | The five files of each: e35, e35a | B2, B4 | Sonnet, Medium | Done |
| B20 | Steps 40, 40B, 36 and 37, improvements and two reviews | The five files of each: e40, e40b, e36, e37 | B2, B4 | Sonnet, Medium | Done |
| B21 | Steps 38, 38A and 39, quality testing and the gate | The five files of each: e38, e38a, e39 | B2, B4 | Sonnet, Medium | Done |
| B22 | Steps 41 and 42, ready for release and the release image | The five files of each: f41, f42 | B2, B5 | Sonnet, Medium | Done |
| B23 | Steps 42A, 43, 44, 45 and 46, release and after | The five files of each: f42a, f43, f44, f45, f46 | B2, B5 | Sonnet, Medium | Done |
| B24 | Steps 47 and 48, App 3 and the release image definition | The five files of each: g47, g48 | B2, B5 | Sonnet, Medium | Done |
| B25 | Steps 49 and 50, the platform | The five files of each: g49, g50 | B2, B8 | Sonnet, Medium | Done |
| B26 | Steps 51 and 52, the test client and the launch | The five files of each: g51, g52 | B2, B5, B8 | Sonnet, Medium | Done |
| B27 | The removals | `planned-work\`, and the files it deletes | B2 to B26 and B29, all of them | Sonnet, Medium | Done |
| B28 | The proof that PDLF is finished | Small corrections, `for-david.md` | B27 | Opus, Medium | Done |
| B29 | Documents that still repeat an old statement | Eleven documents of `project-library-global` and the `mb-3-cs` library | B6. It ends before B27 | Sonnet, Medium | Done |

**Why Opus, three times**

- B4: a security tool with two unproved parts, the hidden browser and the Owner's security key, which P6 names as the most likely to fail.
- B8: it designs new server functions that create client instances without a payment, close registration and sign server software; a mistake here is a security fault in every client.
- B28: it judges the whole chain after 27 sessions wrote its parts; a gap missed here is found only in a product's run.

**What may run at the same time.** No two sessions of one group write to the same file. This was checked by script.

| Group | Sessions | When |
|---|---|---|
| 1 | B2, B3, B4, B6, B7, B8 | Now |
| 2 | B9 to B18 | After B2 |
| 3 | B19, B20, B21 | After B2 and B4 |
| 4 | B25 | After B2 and B8 |
| 5 | B5 | After B4 and B6 |
| 6 | B22, B23, B24 | After B2 and B5 |
| 7 | B26 | After B2, B5 and B8 |
| 8 | B27 | After all of them, and after David's commit |
| 9 | B28 | Last |

- A group need not wait for the group above it, only for the sessions named.
- B4 writes `ts_local.sh` before B5, and B6 writes `ts-method.md` before B5. They never overlap.
- Every fault from 1 to 198 is on a sheet. 96 are on one sheet; 102 are split, and each sheet names its part.
- PDLF will have 49 steps in seven phases: the 43 of today, and Steps 47 to 52 in Phase G.

## Hand-over

Each building session:
1. Writes its record as it goes, so a session that stops early loses little.
2. Stops at a clean point when it grows long, and writes exactly what is left.
3. Proves its work by script: links resolve, no dropped word remains, every fault on its list is closed.
4. Reports to the coordinating session, which checks the result, updates **Where we are** and starts what comes next.

## Where we are

- **Done:** P1 to P8, B1 to B29. Q1 to Q16 answered by David: yes to each.
- **Running:** none.
- **Next:** the first product enters PDLF at Step 1. David's steps for the rebuild are done.
- **At most four sessions work at once,** two while B4 or B5 runs the app server. WSL has 3.7 GB of memory; eleven sessions at once came just before it restarted on 2026-12-25.
- **For David:** nothing waits. `wip\for-david.md`, part 8, lists what comes when a product runs.
- **Open questions:** none that stops a session.
