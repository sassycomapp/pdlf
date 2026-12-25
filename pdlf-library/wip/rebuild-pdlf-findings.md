---
title: "rebuild-pdlf-findings"
updated: "2026-12-25"
doc-id: "mb-06df98cf"
---
# Rebuild PDLF — Findings

The working record of the planning sessions in `planned-work\rebuild-pdlf.md`. Each session adds its own section. Line numbers are as read on the date of the session.

Short names used here:

- **BP** = `app-factory\pdlf-build-plan.md`
- **EX** = `pdlf-library\pdlf-explainer-docs\pdlf-explainer.md`
- **SL** = `pdlf-library\pdlf-explainer-docs\pdlf-step-list.md`
- **TE** = `pdlf-library\pdlf-explainer-docs\pdlf-testing-explainer.md`
- **SC** = `C:\mybizz\mybizz-os-docs\os-reference-docs\skills-catalog.md`
- **SD** = `C:\dev\project-library-global\docs-platform\project-suite-scope\mybizz-suite-design.md`
- **DEC** = `mybizz-suite-decisions.md`, in the same folder as SD

## Questions for David

Q1 to Q9: David answered yes to each, 2026-12-25. The decisions are in `rebuild-pdlf.md`. Q10 (from P3) is open; it does not hold up P4.

| No. | Question | Recommended answer | Why the documents do not settle it |
|---|---|---|---|
| Q1 | Does each product stop before release (Step 42) and wait until Mgmt is built? | Yes. Each product runs to the end of its build and its release readiness check. Once Mgmt is built, each product is released. | Searched GBrain, SD, DEC and `spec-deployment.md`. SD section 3 builds Mgmt after the four products. Steps 42 to 44 need Mgmt running. No document says what a product does in between. |
| Q2 | May the step "module" files be dropped? | Yes. All 43 are empty, and PDLF already runs from each step's settings and reference files. A module would be a second copy of the same facts. | BP line 181 wants modules. `finish-pdlf.md` says their design is still to be settled with David. |
| Q3 | May `app-factory-explainer.md` be deleted? | Yes. It is a word-for-word copy of `pdlf-explainer.md`. Nothing is lost. | Any removal needs David's own approval. |
| Q4 | Within a step, may the agent work on without stopping, unless a check fails twice, a decision or hand action is David's, or a gate is reached? | Yes. Make the trial rule permanent. Every step still ends with a stop. | Searched GBrain, `spec-execution-discipline.md`, `rebuild-steps-17-to-46.md` and the user manual. The first allows it, the second calls it a trial, the third forbids it. |
| Q5 | In the build phase, may the agent carry one ticket from Step 35 to Step 38A in one go, stopping only for the reasons in Q4, and then stop for David at the gate? | Yes. Otherwise David stops nine times for every ticket. The tests and the gate still decide. | `phase-e-streamlining.md` leaves it for David after three real features. PDLF must not wait for a later decision. |
| Q6 | May the "Ideal State" document (ISA) be dropped? | Yes. No step makes it and its table is empty. The approved concept, the test plan and the gates already say what done means. | `pol-memory-and-knowledge.md` wants it; no step document names it. |
| Q7 | May the `test` mode be dropped, so every run is a full run? | Yes. It changes nothing today, so it is one question less for David. | Steps 2, 3 and 8 ask for it; no step has a shortened form. |
| Q8 | May these three files be deleted in the building sessions: `pdlf-built-report.md`, `finish-pdlf.md` and `rebuild-steps-17-to-46.md`? | Yes. `rebuild-pdlf.md` replaces all three. | Any removal needs David's own approval. |
| Q9 | May each step's decision tree stay as the web page it is now, instead of being redrawn with Archify? | Yes. All 43 exist and are made from the step's own text. Archify allows about 12 boxes a drawing. It stays in use for the applications' own diagrams. | `pdlf-skills-scoping-strategy.md` line 103 says the change to Archify is very important to David. Only David can set that aside. |
| Q10 | May every correction to a finished app start at Step 35, the build step, so that David is never asked to name a step? | Yes. A correction gets one ticket, is built, tested and passes the gate like any other. Anything that changes what the app does, or needs a new table or screen, is a feature and starts at Step 12. | Searched GBrain, BP and Steps 5 and 10. BP line 167 has David name the step, but as written no correction can start (fault 52), and naming a step is a technical choice. |

## P1 — System plan, explainers, catalogue, projects documents

### State of the steps (counted by script)

- 43 steps are in use: A 10, B 5, C 8, D 4, E 9, F 7. Seven numbers are unused, each with a placeholder file: 13, 24, 25, 27, 28, 29, 30.
- All 43 have a build plan, config, reference, explainer, test specification and decision tree with content.
- All 43 module files are empty (front matter only).
- No step's written files are missing. This supports "good work is not redone".

### Verdicts

P1 covers documents, not steps. Step verdicts start at P3.

| Document | Verdict | Main reason |
|---|---|---|
| `pdlf-build-plan.md` | Adjust | Sound rules; out-of-date status, order and step lists (faults 1 to 13) |
| `pdlf-explainer.md` | Adjust | Faults 14 to 17 |
| `app-factory-explainer.md` | Remove (Q3, agreed) | Identical to `pdlf-explainer.md` except its `doc-id` |
| `pdlf-step-list.md` | Adjust | Follows the order chosen under faults 1 and 2 |
| `pdlf-testing-explainer.md` | Adjust | Faults 18 and 19 |
| `skills-catalog.md` | Adjust | Faults 20 to 23 |
| `repo-organization.md` | Keep | No fault that affects PDLF |
| `projects-explainer.md` | Adjust | Fault 24 |
| `projects-config.md`, `projects-reference.md`, `projects-learnings.md` | Keep | No fault that affects PDLF |

### Faults that break the chain

1. **Release needs Mgmt before Mgmt exists.** `f42-config.md` line 42 has Mgmt move the test client instance; `f43-config.md` line 29 reads its heartbeat in Mgmt; `f44-reference.md` line 17 uses Mgmt's Release action. But BP line 153, `a08-build-plan.md` line 14 and SD lines 38 to 40 build Mgmt only after the four products. `a08-build-plan.md` also wants the four products "shown healthy" first, which only Mgmt can show. Fix (Q1, agreed): each product waits after Step 41 until Mgmt is built; Step 8's condition becomes "the four products are built".
2. **Phase G is not designed, and Step 42 needs what it builds.** BP lines 171 and 281 and EX line 82 build App 3, the release image definition and the test client instance in Phase G, after Step 46. App 3's own route is "11, then Phase G" (`a01-config.md` line 76). `f42-config.md` lines 31 to 42 already need all three. Verdict for Phase G: **New**. Fix: P7 designs its steps and places the set-up of all three ahead of Step 42. No planning session lists Phase G today, so it is added to P7. The design covers everything from Step 41 to launch, `mb-5-mgmt` included.
3. **Step 41 uses the test client instance before Step 42 supplies it.** `f41-config.md` lines 40 and 41 prove the exit export and the legal documents there. At a first release no test client instance runs the release yet. Fix: move both checks to Step 42A or 43. P7 confirms.

### Faults in the system build plan

4. **Lines 14 to 18, 247 to 249:** call PDLF "in its discovery and conceptualisation stage" and the design of every step unsettled. All 43 steps are written. Fix: state what is; keep only what is truly open.
5. **Lines 125 and 269; TE line 46; `app-factory-docs-update-method.md` line 27; the planned-work files `rebuild-steps-17-to-46.md`, `finish-pdlf.md` and `prove-test-suite-and-memory-pipeline.md`:** prove PDLF on `mb-3-cs`, phase by phase. The agreed plan finishes PDLF before any product enters, and DEC decision 70 (2026-12-24) builds in number order, so `mb-1-fda` is first. Fix: write "the first product that enters PDLF", never a product's name, because `projects-learnings.md` L14 keeps build order out of design.
6. **Line 137:** "At most two projects run at once." SD line 33 says one at a time. Fix: one at a time.
7. **Line 181 against line 277:** three unused steps against seven. Fix: seven, stated once.
8. **Line 60:** lists output folders for whole step ranges, unused steps included; `b11-config.md` lines 88 to 104 does the same. Fix: only the 43 steps in use. Existing empty folders in the project libraries are left alone unless David approves their removal.
9. **Line 263 (rule 4.5) against lines 222 and 224:** "one step file, nothing beside it" against seven files per step. Fix: remove rule 4.5. Rules 4.1 to 4.8 sit in section 10 and need its numbers.
10. **Line 257 (rule 4.2):** advice for designing Phase C, which is already written. Fix: keep the rule, drop the advice.
11. **Line 35:** names Claude's web interface as architect. `projects-explainer.md` line 31 has Claude do the work in Claude Code. Fix: Claude Code is both.
12. **Line 111:** gives £119 a month for every client. Mybizz-FDA is £45 a month with no annual plan. Fix: point to the Tiers Model and state no price.
13. **Lines 60 and 205:** the skill families differ, and Archify and Graphify are missing from line 205. No step uses Magdoub's wireframe skill (SC line 96). Fix: point to the catalogue and remove Magdoub.

### Faults in the explainers

14. **EX line 149:** says explainer videos are on YouTube. BP line 183 and `pol-anvil-platform.md` line 41 say `media.mybizz.live`. Fix: `media.mybizz.live`.
15. **EX line 18:** says the modules are what runs. `pdlf-init` item 3 runs the config, reference and test specification. Fix (Q2, agreed): the modules are dropped.
16. **EX line 28 against lines 112 to 120:** Magdoub in one list and not the other. Fix as fault 13.
17. **EX lines 163, 165 and 166:** link labels do not match their targets: "App Factory Explainer" opens the copy, "Run Plan" opens a build plan due for deletion, "Step Mapping" opens the built report, also due for deletion. Fix: link the step list for step order and step meaning.
18. **TE line 20:** says 102 application tests. The catalogue has 124. Fix: state no number.
19. **TE line 21:** says ten process tests. `spec-pdlf-process-tests.md` has eleven, PR-01 to PR-11. Fix: state no number.

### Faults in the skills catalogue

20. **Line 146:** describes `pdlf-init` as started in OpenCode from the App 1 folder. It starts in Claude Code from the project's workspace.
21. **Line 23:** explains a Status column the table does not have.
22. **Line 138:** lists `mb-close-out` at unused steps c27, c28, d29 and d30.
23. **Skills listed for a step whose config and reference never name them** (script check). The step's planning session decides which side is wrong:

| Step | Skills |
|---|---|
| c20 | `mb-sentinel-review` |
| e35 | `client-forms`, `codebase-design` |
| e40b | `client-forms`, `client-modules`, `data-models`, `server-code`, `tdd` |

### Fault in the projects documents

24. **`projects-explainer.md` line 27:** calls App 3 the blank copy each new client receives. BP lines 86 and 94 have every client instance run App 3 inside the release image. Line 29 says 46 steps; 43 are in use.

### Rules the later sessions need

1. BP states the intent. Where a step differs from BP, the step is corrected, unless BP is listed as faulty above.
2. A step is **built** when its documents are complete and checked. It is **proven** when the first product runs through it. Only "built" is needed before a product enters.
3. Every step: starts with a GBrain search; reads the real file before applying it; uses the catalogue's skill; stops for David; writes its ledger row, BFT record and Step Receipt; never commits.
4. Every output of a step is named as an input by a later step or used at a gate. Every input names the step that makes it. Note both for each step, so that P8 can check the whole chain.
5. Gates in the current design, in EX line 66: `domain-locked`, `concept-locked`, `screens-approved`, `architecture-verified`, `build-verified` (each feature), `production-released`, `released`. BP line 249 still calls the gates unsettled. P2 confirms them in `spec-gate-procedure.md`.
6. Shared rules live once, in BP section 8 or a specification. A step that repeats one gets **Adjust**.
7. No step names a product as the proving product (fault 5).
8. Steps 42 to 44 run only once Mgmt is built. No step reads, writes or names a module file.
9. No build plan is deleted before P8 is done, because P8 checks the chain against them.

### Left for later sessions

- **P2:** gates (rule 5); `app-factory-docs-update-method.md` (fault 5); OpenCode or Cupcake mentions in `spec-postgres-ledger.md` and `pdlf-built-report.md`; two open Step 16 findings named in `finish-pdlf.md`.
- **P3:** Step 8's entry condition (fault 1). The catalogue and Steps 5 and 10 agree on `diagnosing-bugs`, which only their references name.
- **P5, P6, P7:** the skill gaps in fault 23; faults 1 to 3.

## P2 — The PDLF library, AGENTS.md and the READMEs

File names below are in `C:\pdlf\pdlf-library\` unless a path says otherwise. Fault numbers continue from P1.

### The gates, confirmed

The seven gates are settled. `spec-gate-procedure.md` lines 55 to 61, Step 1's configuration (`a01-config.md` lines 125 to 131), the seven step configurations and the script `pdlf-gate.sh` all agree.

| Gate | Recorded at step | How often |
|---|---|---|
| `domain-locked` | 16 | Once per run |
| `concept-locked` | 21 | Once per run |
| `screens-approved` | 26 | Once per run |
| `architecture-verified` | 34 | Once per run |
| `build-verified` | 39 | Once per ticket |
| `production-released` | 44 | Once per run |
| `released` | 46 | Once per run |

BP line 249 still calls the gates unsettled. Fix: remove that wording (adds to fault 4). Whether App 3 or Mgmt needs a gate of its own is part of P7's design of Phase G.

### Points P1 left for P2, closed

| Point | Result |
|---|---|
| Gates | Confirmed, above |
| `app-factory-docs-update-method.md` | Fault 40 |
| OpenCode in `spec-postgres-ledger.md` | Line 101 is right: the live ledger holds four `opencode` rows from the first `mb-3-cs` run, so the value stays |
| Cupcake in `pdlf-built-report.md` | One mention, line 46. The report is removed (Q8, agreed) |
| Step 16 finding 1: a change David authorises after a later approval | Closed. BP line 244 now holds the rule |
| Step 16 finding 2: no layout budget for the architecture renderer | Closed. `C:\mybizz\mb-archify-scope\mb-archify-scope.md` line 277 names the source files to read instead |
| Step 16 finding 3: Archify recovery (in the same receipt, read from Git history) | Closed. BP line 245 now holds the rule |

### Verdicts

| Document | Verdict | Main reason |
|---|---|---|
| `C:\pdlf\AGENTS.md` | Adjust | Fault 38. David puts it in place |
| `C:\pdlf\README.md`, `app-factory\README.md` | Adjust | Faults 38 and 39 |
| `README.md` | Adjust | Fault 39 |
| `skills-local\README.md` | Keep | |
| `skills-local\pdlf-init\SKILL.md` | Adjust | Faults 34, 35 and 38 |
| `specifications-local\spec-gate-procedure.md` | Adjust | Fault 27 |
| `specifications-local\spec-postgres-ledger.md` | Adjust | Faults 28 and 29 |
| `specifications-local\spec-execution-discipline.md` | Adjust | Faults 26, 27 and 30 |
| `specifications-local\spec-artifact-handover.md` | Adjust | Fault 26. Its pinned skill versions match what is installed |
| `specifications-local\spec-pdlf-process-tests.md` | Adjust | Fault 37 |
| `specifications-local\spec-skill-context-pack.md` | Keep | Every file it names exists |
| `specifications-local\spec-bft.md` | Keep | |
| `templates-local\step-receipt-template.md` | Adjust | Fault 31 |
| `templates-local\isa-template.md` | Remove (Q6, agreed) | Fault 25 |
| `templates-local\chk-pdlf-self-test.md` | Adjust | Fault 36 |
| `templates-local\pre-project\` (three files) | Keep | Used by Steps 11 and 12 |
| `adr-local\artifact-saving-convention.md`, `skill-use-principle.md` | Adjust | Fault 41 |
| `adr-local\postgres-ledger.md` | Adjust | Line 18 names the `isc` table (Q6, agreed) |
| `adr-local\global-content-discovery-and-application-discipline.md` | Keep | Its rule is right; the steps do not meet it (fault 32) |
| `adr-local\no-staging-environment-five-app-isolation.md` | Keep | P7 checks it against the Phase G design |
| `policy-local\pol-INDEX.md`, `pol-bft-discipline.md` | Keep | |
| `policy-local\pol-anvil-platform.md` | Adjust | Fault 35 |
| `policy-local\pol-memory-and-knowledge.md` | Adjust | Faults 25 and 38 |
| `policy-local\pol-sequential-enforcement-and-deviation.md` | Adjust | Fault 36 |
| `policy-local\pol-skill-invocation.md` | Adjust | Faults 34 and 38 |
| `policy-local\pol-step-conditional-state.md` | Adjust | Fault 33 |
| `policy-local\pol-testing-and-quality.md` | Adjust | Fault 26 |
| `operating-procedures\sop-health-check.md` | Keep | |
| `docs-local\app-factory-docs-update-method.md` | Adjust | Fault 40 |
| `docs-local\config.md` | Adjust | Fault 29, and line 22 lists a BFT checkpoint template that does not exist |
| `docs-local\matt-pocock-skills-local-reference.md` | Adjust | Faults 34 and 36 |
| `docs-local\pdlf-built-report.md` | Remove (Q8, agreed) | Its own line 16: deleted when PDLF is finished |
| `docs-local\pdlf-skills-scoping-strategy.md` | Adjust | Fault 42 |
| `docs-local\pdlf-user-manual.md` | Adjust | Fault 43 |
| `planned-work\` (seven files besides `rebuild-pdlf.md`) | See fault 44 | |

### Faults that break the chain

25. **The definition of done (ISA) is never made.** `isa-template.md` line 8 and `pol-memory-and-knowledge.md` line 85 say Step 16 creates it and Steps 26, 35, 39 and 46 update it. No step document names it (script check of all of `app-factory\`). The live `isc` table is empty, although Step 16 has run. The template also names a section 12 it does not have (line 12). Fix (Q6, agreed): drop the ISA. The approved concept, the test plan and the seven gates already define done.
26. **The shared rules do not know about tickets.** Steps 35 to 40B run once per ticket, and their configurations name every file with `{ticket}`. These lines leave it out, so by the rule as written each ticket would overwrite the last: `spec-artifact-handover.md` lines 132 and 142; `spec-execution-discipline.md` line 38; `step-receipt-template.md` line 16; `pol-memory-and-knowledge.md` line 84; BP line 240. `spec-execution-discipline.md` lines 43, 44 and 149 speak of feature cycles inside Step 35, and `pol-testing-and-quality.md` lines 18 and 38 of a loop per feature. Fix: state the ticket once in the handover specification, and use "ticket" everywhere.
27. **Gate wording.** `spec-gate-procedure.md` lines 46 and 79 leave out the ticket that `pdlf-gate.sh` requires for `build-verified`. Line 61 puts `released` at Steps 45 and 46 jointly; only Step 46 records it. Line 39 asks "Proceed to next phase?", but the gates at Steps 21, 39 and 44 do not end a phase. `spec-execution-discipline.md` line 37 lists the runs without `mgmt`. Fix: add the ticket and `mgmt`, say Step 46, and ask "Pass this gate?".
28. **The ledger specification differs from the live ledger.** Checked by a read-only query. The `gates` table also has `reopened_at` and `reopen_reason`, which lines 122 to 132 leave out. Line 69 says `pdlf_agent` owns the tables; `pdlf_owner` does. Line 131 is a broken sentence that splits the table. Line 200 checks one `step_id`, but a ticket's findings sit on the rows of Steps 35A to 38A. Fix: match the live ledger, and check every step row of the run and ticket.
29. **Two homes for the ledger password.** `spec-postgres-ledger.md` line 23 says Windows holds it and no agent reads it. `docs-local\config.md` line 14 says it is in `.env`. Fix: the specification is right for agents; `config.md` points to it. The `.env` file was not opened.
30. **A trial that waits for a later decision.** `spec-execution-discipline.md` line 34 (item 5a) lets the agent work through a step without stopping. `rebuild-steps-17-to-46.md` line 14 calls it a trial to be judged after Phase C. `pdlf-user-manual.md` line 59 still has a stop after every section. Fix (Q4, agreed): make the rule permanent, remove the word trial, and correct the manual.
31. **The Step Receipt template lacks what other rules demand.** It has no list of the canonical files read (`pol-memory-and-knowledge.md` line 38) and no INPUT NOTICE (`spec-execution-discipline.md` line 135). Its worked example shows a gate but gives the type as `skill` (line 118); the live value at Step 16 is `gate`. Fix: add both sections and correct the example.
32. **40 of the 43 step configurations have no Canonical folders table.** Only Steps 12, 14 and 15 have one. The rule that every step has one is `global-content-discovery-and-application-discipline.md` line 45. Without the table a step must read whole libraries (`spec-execution-discipline.md` line 25). Fix: each step gets its table.
33. **`test` mode does nothing.** Steps 2, 3 and 8 ask David for `full` or `test`. No step has a shortened form; `b12-config.md` line 24 says "None". `pol-step-conditional-state.md` lines 24, 32 and 41 describe one at Step 20 that does not exist. Fix (Q7, agreed): drop the question and the mode. The `synthesized` flag stays for Step 12, and the policy names Steps 12, 40 and 40B.

### Faults of conflict

34. **Who starts a typed-only skill.** `pol-skill-invocation.md` line 17 and `matt-pocock-skills-local-reference.md` line 47 say the agent asks David to start it. `pdlf-init\SKILL.md` line 15 says the agent reads the skill and follows it, and never asks David. Fix: `pdlf-init` is right, because it spares David and is what a run does.
35. **What the agent may change in `anvil.yaml`.** `pdlf-init\SKILL.md` line 20: a table change only. `pdlf-user-manual.md` line 86: a table or the sign-in settings. `b11-config.md` line 197 has the agent set the sign-in settings. `pol-anvil-platform.md` line 16 sets no such limit. Fix: "a table or the sign-in settings", stated once in `pol-anvil-platform.md`; the other two link to it.
36. **Links to build plans that are due for deletion.** `pol-sequential-enforcement-and-deviation.md` line 16, `chk-pdlf-self-test.md` line 55 and `app-factory\README.md` line 38 send the reader to `a01-build-plan.md` for the run order. `matt-pocock-skills-local-reference.md` line 27 links `b11-build-plan.md`. Fix: link `a01-config.md` and `b11-config.md`.
37. **Process tests name a guard that is not there.** `spec-pdlf-process-tests.md` lines 21 and 22 rest on Cupcake rules. Cupcake governs OpenCode only; Claude Code uses its own permission rules (`claude-code-explainer.md` line 12, in `C:\mybizz\mybizz-config-docs\claude-code\`). The tests still work. Fix: name Claude Code's rules as the basis.

### Faults of outdated wording

38. **Module files still named (Q2, agreed to drop):** `C:\pdlf\AGENTS.md` lines 18 and 24; `C:\pdlf\README.md` lines 8, 24 and 25; `app-factory\README.md` lines 8, 25 and 31; `pdlf-init\SKILL.md` line 13; `pol-memory-and-knowledge.md` line 66; `pol-skill-invocation.md` line 20; `a01-reference.md` line 36. Fix: remove; the "set of seven" becomes six.
39. **READMEs.** `README.md` line 22 lists a to-do list that does not exist. `app-factory\README.md` line 8 links the duplicate explainer that Q3 deletes. Fix: correct both.
40. **`app-factory-docs-update-method.md`.** Lines 14 to 33, 57 to 60, 63, 64 and 68 set an order of work, a proving run on `mb-3-cs` and a modules stage. `rebuild-pdlf.md` replaces all three. Lines 37 to 52, how a step's documents are written and scanned, are sound and the building sessions use them. Fix: keep the method, remove the rest.
41. **Magdoub's wireframe skill, which no step uses:** `artifact-saving-convention.md` line 18; `skill-use-principle.md` line 15; `pdlf-skills-scoping-strategy.md` lines 89 and 102. Fix as fault 13.
42. **`pdlf-skills-scoping-strategy.md`.** Line 37 names Claude's web interface (fault 11). Lines 70 to 75 call PDLF unfinished in design. Lines 88, 89 and 169 cite a to-do E5 that does not exist. Line 98 says Anvil's Material 3 theme; every application uses `m3-custom-theme`. Lines 129 to 134 have Claude read GitHub; Claude Code reads the files on the computer. Lines 144 to 165 repeat the stages of fault 40 and name products. Fix: keep sections 2, 3, 5, 7, 8 and 11, corrected; cut the rest.
43. **`pdlf-user-manual.md`.** Line 59 has David carry each report between two Claude sessions. It does not tell him that a product waits after Step 41 (Q1). Fix: match Q4 and Q5, and add the wait.
44. **Planned-work files:**

| File | Verdict | Why |
|---|---|---|
| `finish-pdlf.md` | Remove (Q8, agreed) | `rebuild-pdlf.md` replaces it; its Step 16 findings are closed |
| `rebuild-steps-17-to-46.md` | Remove (Q8, agreed) | `rebuild-pdlf.md` replaces it. Its lines 10 to 13 are carried by the rules below |
| `phase-e-streamlining.md` | Closed by Q5, agreed | Its decision is made: one ticket runs from Step 35 to Step 38A in one go |
| `design-help-and-video-documentation.md` | Closed by fault 45 | The design exists |
| `prove-test-suite-and-memory-pipeline.md` | Becomes a building session | The local test runtime (PR-09) can be proven before a product enters. P8 lists it |
| `install-mb-3-cs-skills.md` | Move to the `mb-3-cs` project library's `planned-work\` | It is that project's matter, not PDLF's |
| `anvil-app-testing-skill.md` | Keep | It waits for Anvil, not for a PDLF decision |

### Faults for the step sessions

45. **Nobody checks the help videos exist.** The design is settled: tooltips and short videos (`shared-f-006\scope.md` lines 35 to 41), recorded from the real app by the marketing film pipeline (marketing plan line 174). Its rule 11, on line 40, wants every listed video to exist in English before the page is released. Step 22 names the videos and Step 36 checks the menu. No step hands the list over or checks the videos exist. Fix: Step 41 hands over the list; the check comes before Step 44. P7 places it.
46. **15 configurations say "with the skills below" and list none:** c20, d31, d32, d34, e35, e35a, e37, e38, e40, e40b, f41, f42a, f43, f45 and f46. BP line 224 puts a step's skills in its configuration, and only 8 of 43 have the table. This also explains part of fault 23. Fix: each gets the "Skill or tool, Used for" table, as `b12-config.md` line 123 has.
47. **The last gate has no receipt check.** PR-05 is in the test specification of six of the seven gate steps; `f46-test-spec.md` lacks it. Fix: add it (P7).

### Rules the later sessions need

11. The seven gates are fixed, as in the table above. No session reopens them. Phase G is P7's.
12. Every step configuration has a Canonical folders table (fault 32) and, where it uses a skill, a skill table (fault 46). Note for each step which one is missing.
13. In Steps 35 to 40B every output, receipt, gate and ledger row carries the ticket. Elsewhere none does.
14. A run is `app1`, `app2`, `app3`, `mgmt` or a feature's short name.
15. No step mentions the ISA, `test` mode, a module or Cupcake.
16. A step links to configurations and references, never to a build plan.
17. A typed-only skill is read and followed by the agent; David is never asked to type it.
18. The live ledger, not its specification, is the truth about columns. Read-only queries go through `pdlf-sql.sh`.
19. The shared rules (faults 26 to 33) are corrected before any step that relies on them. P8 puts them in B1.

### Left for later sessions

- **P3:** the mode question at Steps 2, 3 and 8 (fault 33); the module wording in `a01-reference.md` (fault 38).
- **P3 to P7:** the missing tables of faults 32 and 46, step by step.
- **P7:** faults 45 and 47; whether App 3 or Mgmt needs its own gate.
- **P8:** B1 for the shared rules; a building session that proves the local test runtime; the list of removals and the one move.

## P3 — Phase A (Steps 1 to 10) and the three OS explainers

Phase A files are in `C:\pdlf\app-factory\phase-a-init\`. The three explainers are in `C:\mybizz\mybizz-os-docs\os-reference-docs\`. Fault numbers continue from P2.

### Points P1 and P2 left for P3, closed

| Point | Result |
|---|---|
| Step 8's entry condition (fault 1) | Settled in fault 49 |
| `diagnosing-bugs` at Steps 5 and 10 | The catalogue is right. The skill goes into both configurations (fault 66), and Step 35 reads its result (fault 53) |
| The mode question (fault 33) | It is also in Step 1. Every line is in fault 62 |
| Module wording in `a01-reference.md` (fault 38) | Line 36 confirmed. `a01-build-plan.md` line 26 says the same. No other Phase A configuration or reference names a module file |
| Missing tables (faults 32 and 46) | Fault 66 |

### Verdicts

No step needs a rebuild. Each one's core (questions, entry record, checks, outputs) is sound.

| Step or document | Verdict | Main reason |
|---|---|---|
| 1, Orchestrator | Adjust, the largest | The routes and dependencies: faults 48, 50 to 52, 54, 55, 57 to 63 |
| 2, New application, no context | Adjust | Faults 62 and 64 |
| 3, New application with context | Adjust | Faults 62, 64 and 65 |
| 4, Feature for App 1 | Adjust | Faults 53, 57 and 58 |
| 5, Update to App 1 | Adjust | Faults 52, 53, 57 and 58 |
| 6, Release into App 2 | Adjust | Faults 54 and 55 |
| 7, Create App 3 | Adjust | Fault 56 |
| 8, Create Mgmt | Adjust | Faults 49 and 62 |
| 9, Feature for App 3 or App 5 | Adjust | Faults 50, 51, 53, 57 and 58. It becomes "Feature for Mgmt" |
| 10, Update to App 3 or App 5 | Adjust | Faults 50 to 53, 57 and 58. It becomes "Update to Mgmt" |
| `system-integrity-explainer.md` | Adjust | Faults 68 and 69 |
| `memory-master-explainer.md` | Adjust | Faults 72 and 73 |
| `mybizz-os-explainer.md` | Adjust | Faults 70 to 72 |

### The routes, checked for every entry point

"Waits" means the run stops after Step 41 until Mgmt is built (Q1, agreed).

| Entry | Route today | Does it work? | Route after the fixes |
|---|---|---|---|
| 02, 03 | 11 to 46 | No wait before Step 42 (fault 48) | 11 to 41, waits, 42 to 46 |
| 04 | 12 to 46 | No wait (fault 48) | 12 to 41, waits, 42 to 46 |
| 05, as a feature | 12 to 46 | No wait (fault 48) | As entry 04 |
| 05, as a correction | From the step David names | No. The first step is refused (fault 52) | 35 to 41 with one ticket, waits, 42 to 46 (Q10) |
| 06 | 41 to 46 | No. Step 41 refuses it, and it works once only (fault 54) | 41, waits, 42 to 46 |
| 07, App 3 | 11, then Phase G | No. Phase G is not designed (fault 2), and nothing says when to take the entry (fault 56) | Taken after the product's Step 41: 11, then Phase G (P7) |
| 08, Mgmt | 11 to 46, with 42 to 43 skipped | The order is right. The entry condition is not checked (fault 49) | The same, never waits |
| 09, Mgmt | 12 to 46 | No. Steps 42 to 43 are not skipped, and Step 12 looks for a run `app5` (fault 51) | As entry 08, from Step 12 |
| 10, Mgmt | As 09, or from the step David names | No (faults 51 and 52) | As entry 09; a correction starts at Step 35 (Q10) |
| 09 and 10, App 3 | As Mgmt | No. Step 12 never runs for App 3 (fault 50) | Removed |

### Faults that break the chain

48. **Nothing makes a product wait for Mgmt.** `a01-config.md` line 114 lets Step 42 run as soon as Step 41 is done. The resume check (lines 139 to 145) has no waiting state, and `a01-reference.md` line 37 sends the run straight on. Fix: Step 42 of any run on App 1 or App 2 also depends on the gate `production-released` passed for the run `mgmt` of `mb-5-mgmt`, read from the ledger. The resume check gains one state: "Waiting for Mgmt: report it, do not offer it". P7 confirms that gate is the right moment.
49. **Step 8 does not check when Mgmt may enter.** `a08-build-plan.md` line 14 sets a condition, but `a08-config.md` and `a08-reference.md` (items on lines 10 to 12) never check it. Fix: first check in the ledger that the `app1` run of each of the four products has Step 41 `complete`; then ask David to confirm the standards audit is done and Mgmt's scope is adjusted (`enter-pdlf.md` line 10 in the `mb-5-mgmt` project library; SD section 3). If either is missing, stop.
50. **App 3 is offered features and updates it cannot have.** `a01-config.md` lines 61 and 62, `a09-config.md` line 17, `a10-config.md` line 17 and BP lines 154 and 155 allow them. `b12-config.md` line 17 never runs for App 3, and `a01-config.md` line 88 needs a gate App 3 never passes. `spec-client-app-and-deploy.md` line 62 settles it: App 3 changes only at a release, in Step 42. Fix: entries 09 and 10 serve Mgmt only, and the question "which app" is dropped. Both entries' names already say `management-app`.
51. **A feature or update of Mgmt follows App 1's route.** `a01-config.md` lines 77 and 78 send it through Steps 42 to 43 on client instances Mgmt does not have. Line 88 of `a01-config.md` and line 12 of `a09-reference.md` look for a run `app{n}`, but Mgmt's run is `mgmt`. Fix: every run with `app_number` 5 skips Steps 42 to 43; those steps test `app_number`, not the words "an Mgmt run" (`f42-reference.md` line 12). Write "the app's own run: `app1` or `mgmt`".
52. **A correction cannot start.** `a01-config.md` line 83 needs every earlier step of the run done and every earlier gate passed. A correction that starts at Step 35 has no Step 34 row and no gates, so it is refused. It also has no ticket, which Step 35 needs (`e35-config.md` line 29). `a05-reference.md` line 11 and `a10-reference.md` line 12 ask David, who is not a programmer, to name the step. Fix (Q10): every correction starts at Step 35. The entry writes one ticket from David's words and the diagnosis. For what lies before Step 35, the run relies on the app's own finished run. A correction that needs a new table, a new screen or a change in what the app does is a feature.
53. **Two outputs of Phase A are read by no later step** (script check of Steps 11 to 46). The diagnosis: `a05-config.md` line 54, `a10-config.md` line 55. The baseline suite results: `a04-config.md` line 50, `a05-config.md` line 53, `a09-config.md` line 51, `a10-config.md` line 54. Fix: Step 35 reads the diagnosis (P6). Step 41 compares its whole-suite run with the baseline (P7).
54. **The release entry fails at Step 41, and works once only.** `f41-reference.md` lines 10 and 12 need a Step 39 row and passed tickets, which a Release run never has; `a01-config.md` line 113 does allow the entry instead. The run is always named `app2` (`a06-config.md` line 18), and the ledger refuses a second row with the same name (`spec-postgres-ledger.md` line 115). Fix: Step 41 accepts the entry row for a Release run (P7). Release runs are named `app2-1`, `app2-2` and so on.
55. **Unfinished work could be released.** `a06-reference.md` lines 10 and 11 check David's yes and the test suite, not whether another run of App 1 is half built. `a01-reference.md` line 19 allows a new entry while another run is unfinished. Fix: an app has one run at a time between its entry and Step 41. A waiting run does not count. Step 1 refuses a second one.
56. **Nothing says when App 3 enters.** `a07-config.md` lines 26 to 30 and `a07-reference.md` line 10 set no condition. App 3 holds App 1's tables (`a07-build-plan.md` line 14), so App 1 must be finished. Step 42 needs App 3. Fix: take entry 07 once the product's `app1` run has Step 41 `complete`, while the product waits. Step 7 checks this. P7 places it with Phase G.

### Faults in how an entry is taken

57. **Files are named before the name exists.** `a01-reference.md` line 24 saves the health check under the run's name; line 25 then asks for that name and runs the baseline suite; only line 26 checks the name is free. A name used twice would overwrite another run's evidence. The check also allows the names `mgmt` and `app2-1`. Fix: ask for the name and check it first. Refuse `mgmt`, any name that starts with `app` and a digit, and any name that holds `-retired-`.
58. **A feature or correction may enter before the app is finished.** `a04-reference.md` line 12 asks only for `domain-locked`, the first of seven gates. `a05-reference.md` and `a10-reference.md` ask for nothing. Fix: entries 04, 05, 09 and 10 all check that the app's own run has Step 41 `complete`.
59. **An entry is marked complete too early.** `a01-reference.md` line 28 writes the row as `complete` (`a01-config.md` line 184) before the receipt (line 29) and before David sees it (line 30). If the session stops there, the resume check treats the entry as done. Fix: write the row as `in_progress`, and set it `complete` after the receipt is shown. Entries 02 and 03 do the same, although Step 11 writes their receipt. The resume check offers an unfinished entry again.
60. **Mgmt cannot start again as a new run.** `a01-reference.md` line 63 and `a01-build-plan.md` line 29 send every restarted project to entry 03, which is App 1's. Fix: Mgmt takes entry 08 again, and line 27 allows it.
61. **Two answers to "does the next step run in this session?"** `a01-config.md` line 31 and `spec-execution-discipline.md` line 41 say a new session for each step. `a01-reference.md` lines 30 and 37 carry on in the same one. Fix: a new session for each step, except that one ticket runs from Step 35 to Step 38A in one session (Q5, agreed).
62. **The mode question is also in Step 1** (adds to fault 33): `a01-config.md` lines 66 and 175; `a01-reference.md` line 27; `a02-config.md` line 31; `a02-reference.md` line 10; `a03-config.md` line 31; `a03-reference.md` line 10; `a08-config.md` line 30; `a08-reference.md` line 10; BP line 161. Fix (Q7, agreed): remove. Steps 2, 3 and 8 then ask only for the project's name. The ledger column cannot be empty, so PDLF always writes `full`.
63. **The "built phases" switch has no use once PDLF is finished.** `a01-config.md` lines 37 to 48, 70 and 143; `a01-reference.md` line 34; `a01-build-plan.md` lines 30 and 32. Fix: remove. The wait for Mgmt (fault 48) is the only pause. Test PR-11 then proves that wait.
64. **Entry 02 and entry 03 can send a project in a circle.** `a02-reference.md` line 11 accepts only a folder holding App 1 and nothing else, but `a02-explainer.md` line 14 and `b11-config.md` line 59 have David make every standard folder first. `a03-reference.md` line 12 sends a project without a library to entry 02, which refuses it. Fix: entry 02 needs App 1 empty and the library's folders empty. Entry 03 without a library stops and asks David to make it. None of the five projects is affected: all have their library.

### Smaller faults

65. **Wrong statements.** `a01-config.md` line 195 and `a03-config.md` line 45 say entry 03 has no library yet, but `a03-reference.md` line 12 requires it. The real reason is that Step 11 has not checked it yet. `a01-config.md` line 191 leaves out Mgmt's first entry, which has no health check report. `a01-reference.md` line 8 names the PowerShell bridge; the one way is `pdlf-sql.sh` (`a01-config.md` line 35).
66. **Missing tables.** None of the ten configurations has a Canonical folders table. By `spec-execution-discipline.md` line 25, an entry would then read whole libraries just to ask a few questions. Fix: one table in `a01-config.md` for all entries: the project's `planned-work\`, its concept document, and nothing more. Steps 5 and 10 also lack a skill table for `diagnosing-bugs`, and Step 3 one for its GBrain search.
67. **The same facts in many places.** The baseline commands stand in five configurations (`a04-config.md` line 42, `a05-config.md` line 45, `a06-config.md` line 41, `a09-config.md` line 43, `a10-config.md` line 46), and the output names in all nine, although `a01-config.md` lines 189 to 193 hold them. Fix: state both once, in `a01-config.md`.

### Faults in the OS documents

Only what affects PDLF is listed.

68. **`system-integrity-explainer.md` lines 46, 80 and 95:** Cupcake checks every agent action. It governs OpenCode only; Claude Code, which runs PDLF, has its own permission rules and sandbox (`claude-code-explainer.md` line 12). Fix: say so.
69. **Mgmt's close-out would stop.** `mb-close-out.md` line 33 runs `mb-project-docs` for `mb-5-mgmt`, but that skill's project table (`mb-project-docs.md` lines 39 to 45) has no `mb-5-mgmt`, and the skill stops for a folder not in its table. Every PDLF step ends with a close-out. `system-integrity-explainer.md` line 387 lists three projects and line 456 says four. Fix: add `mb-5-mgmt` to the skill, before Mgmt enters; the explainer points to `repo-organization.md`.
70. **`mybizz-os-explainer.md` lines 32, 102, 193, 194 and 274:** OpenCode does the work and Claude only advises in chat. Claude Code designs and runs PDLF (fault 11). Line 105 names Cupcake as what holds PDLF's rules. Fix: Claude Code, its permission rules and the ledger's gates.
71. **`mybizz-os-explainer.md`, PDLF as it was.** Lines 82 and 96: 46 steps, and ideal-state criteria (dropped, Q6). Lines 109 and 237: Magdoub (fault 13). Line 120: one module per step, and a link to the explainer Q3 deletes. Line 122: `mb-3-cs` proves PDLF (fault 5). Line 131: Anvil's Material 3, not `m3-custom-theme`. Lines 225 and 476: two of the five projects. Fix: a short description that points to `pdlf-explainer.md`. `mybizz-structure.md`, in the same folder, also names the deleted explainer.
72. **PDLF's own memory writer.** `memory-master-explainer.md` lines 56 and 105 and `mybizz-os-explainer.md` line 290 say PDLF will send facts by itself. PDLF does not use it: `pol-memory-and-knowledge.md` line 59 allows only close-out and `mb-submit-memory`, with David's approval. Fix: say that.
73. **`memory-master-explainer.md`, two wrong facts.** Lines 91 and 153: both database servers listen on the same port. The ledger's is 5433 (`postgresql-config.md` line 38). Line 119: Cupcake lets actions through when it breaks. It blocks them (`cupcake-config.md` line 32). Fix: correct both.

### Inputs and outputs, for P8's chain check

Every entry also writes its `steps` row holding the entry record, a Light BFT record, a checks file and a Step Receipt. The entry record is read by Step 11 (entries 02, 03, 07, 08) or Step 12 (04, 05, 09, 10), and then by every step.

| Step | Inputs, and who makes them | Outputs, and who reads them |
|---|---|---|
| 1 | The workspace and project folder (David); the ledger | The open run and its next step → every step. Evidence in `pdlf-outputs\a01\` → PR-01, PR-03 and PR-11 |
| 2 | App 1's empty repository (David); David's answers | `projects` row and entry record → 11, route A. Its receipt is written by 11 |
| 3 | The project library and apps (scoping); David's answers | `projects` row; existing apps, library documents, reference platform → 11, route B, then 12. Its receipt is written by 11 |
| 4 | The app's finished run; David's statement | Health check → the entry itself. Statement → 12, route C. Baseline suite → no reader (fault 53) |
| 5 | As 4 | As 4, or a correction → 35. Diagnosis and baseline suite → no reader (fault 53) |
| 6 | App 1 with a passing suite; David's yes | Health check and suite → the entry itself. Entry record → 41, which refuses it today (fault 54) |
| 7 | App 1's finished run (fault 56); David's answer | Health check → 11, route C. App 3 set up by 11 → 42 |
| 8 | Four finished products and the audit (fault 49); Mgmt's concept and features (scoping) | `projects` row at the first entry; health check at a later one → 11, route C, then 12, route B |
| 9 | Mgmt's finished run; David's statement | As 4, for Mgmt |
| 10 | As 9 | As 5, for Mgmt |

### Rules the later sessions need

20. Step 1's configuration is the one home of routes, dependencies, the wait for Mgmt and the names of runs. Other steps link to it.
21. Entries 04, 05, 06, 09 and 10 need the app's own run finished to Step 41. An app has one run at a time between its entry and Step 41.
22. App 3 has no features or updates. It changes only in Step 42.
23. Mgmt is recognised by `app_number` 5, never by the run's name alone.
24. Rule 14 gains the release runs: `app2-1`, `app2-2` and so on, in place of `app2`.
25. A correction starts at Step 35 with one ticket, if David says yes to Q10. If not, each step a correction may start from needs its own rule for the missing earlier rows.
26. The agent works through a step without stopping, except for the reasons in Q4. Every step still ends with a stop.
27. One ticket runs from Step 35 to Step 38A in one go and stops for David at the gate in Step 39. P6 writes this into Phase E and names what it changes in Step 1.
28. Each step's decision tree stays the web page it is now (Q9). Archify is for the applications' own diagrams only.

### Left for later sessions

- **P4:** `b12-config.md` line 162 names a feature's earlier rows `app{n}`; for Mgmt it is `mgmt`. `b11-reference.md` line 42 handles an app that already exists only for Mgmt, but App 3 already exists in all four products. Nothing says who creates App 2 for a brand-new project; `b11-config.md` line 230 calls it a clone of App 1.
- **P6:** Step 35 reads the diagnosis (fault 53) and accepts a correction's first row (fault 52). `e35-reference.md` line 12 looks for a Step 34 row "for this ticket", but Step 34 has no ticket.
- **P7:** faults 48, 51, 53, 54 and 56. Also: several runs of one app may be waiting when Mgmt is built. Recommended: only the last one is released, because its Step 41 tested all the work before it, and the others are recorded as released with it.
- **P8:** the routes table above is the base for the whole-chain check. The fix to `mb-project-docs` (fault 69) must land before Mgmt enters.
