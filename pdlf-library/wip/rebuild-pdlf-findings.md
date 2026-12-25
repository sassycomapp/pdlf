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

Q1 to Q11: David answered yes to each, 2026-12-25. The decisions are in `rebuild-pdlf.md`. Q12 (from P5) is open; it does not hold up P6.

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
| Q11 | For an application whose features are already scoped and approved, do Steps 12 and 14 keep that scope, instead of asking David again how far it goes? | Yes. Step 12 does not offer `/office-hours`, and Step 14 runs in its "hold scope" mode. Both still look for gaps, conflicts, risks and legal points. A brand-new application and a new feature keep the full challenge. | Searched GBrain, SD, DEC, the feature register and `scoping-operation.md`. SD section 3 has the products designed before they are built. `b12-reference.md` line 54 and `b14-reference.md` line 25 still offer to reopen the scope. No document says which one wins. |
| Q12 | At Step 26, may David approve the screens one feature at a time, from a short plain list (each screen, what it is for, who may use it, and what the design review changed), instead of each technical document on its own? | Yes. Claude decides small design findings itself and shows them in that list. The full document stays there to open. David sees each real screen in Anvil at Step 35, before the feature is signed off. | Searched GBrain, `mo-ui-production.md` and the earlier run. `c26-build-plan.md` line 54 wants each screen approved on its own. The earlier run had 143 screens, which nobody had counted when that rule was written. Only David can change how he approves. |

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
| 05, as a correction | From the step David names | No. The first step is refused (fault 52) | 35 to 41 with one ticket, waits, 42 to 46 (Q10, agreed) |
| 06 | 41 to 46 | No. Step 41 refuses it, and it works once only (fault 54) | 41, waits, 42 to 46 |
| 07, App 3 | 11, then Phase G | No. Phase G is not designed (fault 2), and nothing says when to take the entry (fault 56) | Taken after the product's Step 41: 11, then Phase G (P7) |
| 08, Mgmt | 11 to 46, with 42 to 43 skipped | The order is right. The entry condition is not checked (fault 49) | The same, never waits |
| 09, Mgmt | 12 to 46 | No. Steps 42 to 43 are not skipped, and Step 12 looks for a run `app5` (fault 51) | As entry 08, from Step 12 |
| 10, Mgmt | As 09, or from the step David names | No (faults 51 and 52) | As entry 09; a correction starts at Step 35 (Q10, agreed) |
| 09 and 10, App 3 | As Mgmt | No. Step 12 never runs for App 3 (fault 50) | Removed |

### Faults that break the chain

48. **Nothing makes a product wait for Mgmt.** `a01-config.md` line 114 lets Step 42 run as soon as Step 41 is done. The resume check (lines 139 to 145) has no waiting state, and `a01-reference.md` line 37 sends the run straight on. Fix: Step 42 of any run on App 1 or App 2 also depends on the gate `production-released` passed for the run `mgmt` of `mb-5-mgmt`, read from the ledger. The resume check gains one state: "Waiting for Mgmt: report it, do not offer it". P7 confirms that gate is the right moment.
49. **Step 8 does not check when Mgmt may enter.** `a08-build-plan.md` line 14 sets a condition, but `a08-config.md` and `a08-reference.md` (items on lines 10 to 12) never check it. Fix: first check in the ledger that the `app1` run of each of the four products has Step 41 `complete`; then ask David to confirm the standards audit is done and Mgmt's scope is adjusted (`enter-pdlf.md` line 10 in the `mb-5-mgmt` project library; SD section 3). If either is missing, stop.
50. **App 3 is offered features and updates it cannot have.** `a01-config.md` lines 61 and 62, `a09-config.md` line 17, `a10-config.md` line 17 and BP lines 154 and 155 allow them. `b12-config.md` line 17 never runs for App 3, and `a01-config.md` line 88 needs a gate App 3 never passes. `spec-client-app-and-deploy.md` line 62 settles it: App 3 changes only at a release, in Step 42. Fix: entries 09 and 10 serve Mgmt only, and the question "which app" is dropped. Both entries' names already say `management-app`.
51. **A feature or update of Mgmt follows App 1's route.** `a01-config.md` lines 77 and 78 send it through Steps 42 to 43 on client instances Mgmt does not have. Line 88 of `a01-config.md` and line 12 of `a09-reference.md` look for a run `app{n}`, but Mgmt's run is `mgmt`. Fix: every run with `app_number` 5 skips Steps 42 to 43; those steps test `app_number`, not the words "an Mgmt run" (`f42-reference.md` line 12). Write "the app's own run: `app1` or `mgmt`".
52. **A correction cannot start.** `a01-config.md` line 83 needs every earlier step of the run done and every earlier gate passed. A correction that starts at Step 35 has no Step 34 row and no gates, so it is refused. It also has no ticket, which Step 35 needs (`e35-config.md` line 29). `a05-reference.md` line 11 and `a10-reference.md` line 12 ask David, who is not a programmer, to name the step. Fix (Q10, agreed): every correction starts at Step 35. The entry writes one ticket from David's words and the diagnosis. For what lies before Step 35, the run relies on the app's own finished run. A correction that needs a new table, a new screen or a change in what the app does is a feature.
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
25. A correction to a finished app starts at Step 35 with one ticket (Q10, agreed). A change that needs a new table, a new screen or a change in what the app does is a feature and starts at Step 12.
26. The agent works through a step without stopping, except for the reasons in Q4. Every step still ends with a stop.
27. One ticket runs from Step 35 to Step 38A in one go and stops for David at the gate in Step 39. P6 writes this into Phase E and names what it changes in Step 1.
28. Each step's decision tree stays the web page it is now (Q9). Archify is for the applications' own diagrams only.

### Left for later sessions

- **P4:** `b12-config.md` line 162 names a feature's earlier rows `app{n}`; for Mgmt it is `mgmt`. `b11-reference.md` line 42 handles an app that already exists only for Mgmt, but App 3 already exists in all four products. Nothing says who creates App 2 for a brand-new project; `b11-config.md` line 230 calls it a clone of App 1.
- **P6:** Step 35 reads the diagnosis (fault 53) and accepts a correction's first row (fault 52). `e35-reference.md` line 12 looks for a Step 34 row "for this ticket", but Step 34 has no ticket.
- **P7:** faults 48, 51, 53, 54 and 56. Also: several runs of one app may be waiting when Mgmt is built. Recommended: only the last one is released, because its Step 41 tested all the work before it, and the others are recorded as released with it.
- **P8:** the routes table above is the base for the whole-chain check. The fix to `mb-project-docs` (fault 69) must land before Mgmt enters.

## P4 — Phase B (Steps 11, 12, 14, 15 and 16)

Phase B files are in `C:\pdlf\app-factory\phase-b-discover-and-define\`. Step 13 is not used. Fault numbers continue from P3.

### Points P1 to P3 left for P4, closed

| Point | Result |
|---|---|
| `b12-config.md` line 162 names a feature's earlier rows `app{n}` | Confirmed, and wider: the same fault is in file paths across Phases B to F (fault 74) |
| `b11-reference.md` line 42 handles an app that already exists only for Mgmt | Confirmed. App 3 exists in all four products, and Step 11 would stop on each one (fault 75) |
| Nobody creates App 2 for a brand-new project | Settled in fault 76. App 2 exists in all four products today |
| Missing tables (faults 32 and 46) | Steps 11 and 16 lack the Canonical folders table (fault 89). All five have their skill table |
| The mode question (fault 33) | Four more lines, in fault 88 |
| Gate wording (fault 27) | `b16-config.md` line 106 and `b16-reference.md` line 53 ask "Proceed to Phase C?". Fix as fault 27 |

### Verdicts

No step needs a rebuild. The order of work, the skills, the outputs and the tests are sound.

| Step | Verdict | Main reason |
|---|---|---|
| 11, Init | Adjust, the largest | App 3 and App 2: faults 74 to 76, 88 and 89 |
| 12, Office hours | Adjust | Faults 74, 78, 80, 84 to 88 |
| 14, CEO review | Adjust | Faults 74, 78, 80, 85, 87 and 88 |
| 15, Engineering review | Adjust | Faults 74, 78 to 80, 83, 86 to 88 and 90 |
| 16, Domain modeling | Adjust | Faults 74, 77, 81, 86, 87 and 89 |

### The routes, checked for every use of Phase B

| Route | Steps | Does it work? | After the fixes |
|---|---|---|---|
| New product, no context (entry 02) | 11 A, 12 A, 14, 15, 16 | No. App 2 is never made (fault 76); the gate cannot be offered (fault 77) | The same steps |
| Product with context (entry 03): all four products | 11 B, 12 B, 14, 15, 16 | No. The reading does not fit one session (fault 78); fault 77 | The same steps, scope held (Q11, agreed) |
| Feature for App 1 (entry 04, and 05 as a feature) | 12 C, 14, 15, 16 | No, for fault 77. A reference platform is researched again each time (fault 84) | The same steps |
| Correction (entries 05 and 10) | None | Phase B does not run | Starts at Step 35 (Q10, agreed) |
| App 3 (entry 07) | 11 C only | No. Step 11 stops on every App 3 that exists (fault 75) | 11 C, then Phase G |
| Mgmt, first entry (entry 08) | 11 C, 12 B, 14, 15, 16 | No. Wrong paths (fault 74), client-only rules (fault 80), fault 77 | The same steps |
| Feature for Mgmt (entry 09, and 10 as a feature) | 12 C, 14, 15, 16 | No. It looks for Mgmt's plan in a folder that does not exist (fault 74) | The same steps |
| Release into App 2 (entry 06) | None | Phase B does not run | No change |

### Faults that break the chain

74. **Mgmt's files are looked for in places that do not exist.** Two patterns are wrong for Mgmt:
    - **The app folder.** Steps write `{slug}-app{n}`, which gives `mb-5-mgmt-app5`. The real folder is `mb-5-mgmt` (`b11-config.md` line 43). Places: `b11-config.md` lines 45, 222, 261 and 265; `b11-reference.md` lines 47 and 48; `b15-config.md` line 43. Line 47 also gives Mgmt the wrong web address; line 49 has the right one.
    - **The app's own design folder.** Mgmt's run is `mgmt`, so its plan is written to `design\mgmt\`. A Mgmt feature looks for it in `design\app5\`: `b12-config.md` line 48, `b14-config.md` line 42, `b15-config.md` line 42. The access matrix and threat model go to `design\app5\` too: `b15-config.md` lines 59, 60, 146 and 147; `b15-reference.md` lines 41 and 44; `b16-config.md` lines 31, 132 and 133.
    - The same two patterns stand on about 50 lines of Phases C to F.
    - Fix: `a01-config.md` defines two names once. `{app}` is the app's folder and repository: `{slug}-app1`, `{slug}-app3` or `mb-5-mgmt`. `{app-run}` is the app's own run: `app1` or `mgmt`. Every step uses `{app}` and `design\{app-run}\`. `b12-config.md` line 162 becomes "the `{app-run}` rows".
75. **App 3 stops at Step 11, and nobody sets its sign-in rules.**
    - `b11-reference.md` line 48 stops when `anvil.yaml` has no Users service. All four App 3s exist and none has it. Line 42 allows "do only what is missing" for Mgmt alone.
    - `b11-config.md` line 197 and `b11-reference.md` line 50 set the sign-in settings only on "an app that holds code", so never on App 3. But every client instance runs App 3, and `spec-client-app-and-deploy.md` line 41 puts the Users service settings there. A client could then run without the required second factor.
    - All four App 3s depend directly on `m3` and Anvil Routing. BP line 285 wants App 2 only. Step 11 never checks it.
    - Fix: Route C does only what is missing, for any app that exists. Step 11 sets and checks the sign-in settings on App 3 as on App 1. The same `wizard` instructions have David make App 2 the only dependency of App 3. ST-10 and ST-12 cover App 3 too. Tables, startup module, scheduled tasks and README stay with Phase G.
76. **App 2 is never created.** `b11-config.md` line 230 calls it a clone of App 1, but no step clones it, and Step 42 needs its repository (`f42-config.md` line 31). BP line 92 says a release of App 1 is pushed into it. Fix: the App 3 run (entry 07) first checks App 2. If it does not exist, the `wizard` instructions have David create it in Anvil, connect it to GitHub and put its repository in place, because App 3 depends on it. Correct line 230: App 2 receives its dependencies with App 1's release.
77. **Step 16 can never offer its own gate.** `b16-config.md` line 85 wants Step 16's row `complete` before the gate. Line 146 sets it `complete` only after the gate. `b16-reference.md` line 48 forbids offering the gate while a check fails. `b16-build-plan.md` line 37 also wants Step 16's receipt, which is written last. Fix: before the gate, the earlier Phase B steps are `complete` and Step 16 is `in_progress`, with every other output present. P5, P6 and P7 check the other six gate steps for the same fault.
78. **The reading list does not fit in one session.** Counted by script, in words:
    - `b15-config.md` line 30 names six folders of `project-library-global`, 313,000 words. `anvil-docs\` alone is 227,000.
    - `b12-config.md` line 39 names three, 63,000. `b14-config.md` line 30 names four, 81,000.
    - All three add shared features (173,000 in all) and the project's documents (11,000 to 79,000).
    - `pol-memory-and-knowledge.md` line 37 then gives every skill the full text again.
    - An agent that overruns its space loses the start of what it read, which defeats the rule.
    - Fix, in three parts. (a) `anvil-docs\` is searched, never read whole. (b) The project's documents are read in full. Of the global folders, the agent lists every file and reads in full each one that bears on the step, as `spec-execution-discipline.md` line 23 already says. (c) Features are read one at a time, and each one's part of the Specification section is written before the next is read. A skill run in the same session is told what has been read, not given it twice. For a feature run, only the application's plan, that feature's folder and the files that bear on it are read.
79. **Step 15 depends on its build plan.** `b15-reference.md` lines 21 and 22 say "as the build plan lists it". The build plans are deleted, and rule 16 forbids the link. The full list is only in `b15-build-plan.md` lines 25 to 37. Fix: move that list into `b15-config.md` before any build plan is deleted.
80. **Mgmt is judged as if it were a client instance.** Mgmt runs on Mybizz's Anvil Business account (`mb-5-mgmt-concept.md` line 149). It is in none of f-008, f-011 and f-012 in the feature register. These would be required of it anyway: Client Exit and Plan Fit (`b14-config.md` lines 71 and 72), the client container limits (line 47), and the management endpoints and heartbeat (`b15-reference.md` line 21). Fix: one short table, "For Mgmt", in each of the three configurations:

| Item | For Mgmt |
|---|---|
| Client Exit | Not applicable. Mgmt's own daily copy to Mybizz's R2 bucket (f-070) takes its place |
| Plan Fit | Against the limits of Mybizz's Anvil Business account, not a client container |
| Management endpoints and heartbeat | Mgmt is the receiving side: it takes in heartbeats and calls the endpoints |
| Legal position | Mybizz's own duties for the client records it holds |
| Common aspects that describe a client instance (2, 3, 8 and 9) | Marked "client instance only", with no ADR for each |

Tests DC-02, DC-03 and DC-08 accept those answers for Mgmt.

81. **Phase B is locked with documents that may disagree.** `b16-reference.md` line 32 brings only `design-doc.md` into line with the glossary, and lists only documents "outside the hand-over". The test plan, access matrix and threat model are in the hand-over, so they are neither corrected nor listed. The plan as locked is also not copied: `b16-config.md` line 52 copies the glossary and ADRs only. Fix: align all four documents. Copy all four, as locked, into `pdlf-outputs\b16\`.

### Outputs nobody uses, and work done twice

82. **The first concept is never compared.** `b12-build-plan.md` line 20 keeps it to check for concept drift. No step of Phases C to F names it (script check). Fix: Step 21, which locks the concept, compares the plan with it and shows David what changed. P5 writes it.
83. **Proposals to move a global decision go nowhere.** `b15-reference.md` line 47 writes the file "for David to approve moving", and nothing follows. Fix: David answers each proposal at Step 15. On his yes, the step makes the move, as SD line 43 has global changes made by the build that finds them, and the receipt records it.
84. **A reference platform is researched again for every feature.** `b12-reference.md` line 15 runs the research whenever the application has a reference platform, and line 44 writes one file for the whole project, so a feature would overwrite it. Fix: the research runs with the whole application. A feature reads it, and adds to it only for what the file does not cover.
85. **The scope of a scoped product is opened again.** `b12-reference.md` line 54 recommends `/office-hours`, and `b14-reference.md` line 25 asks David to choose how far the scope goes. The products' features are already designed (SD section 3). Fix (Q11, agreed): where the features are already scoped and approved, Step 12 does not offer `/office-hours`, and Step 14 runs in its "hold scope" mode. Both still look for gaps, conflicts, risks and legal points. A brand-new application and a new feature keep the full challenge.
86. **"Common" and "trade" marks are not in the settings or the tests.** `adr-common-and-trade-modules.md` line 25 has Steps 12, 15 and 16 mark every feature, table, term and decision. The three references do it (`b12-reference.md` line 49, `b15-reference.md` line 19, `b16-reference.md` lines 21 and 24). No configuration or test mentions it, and no later step reads it. Fix: add it to the three configurations and to DC-02, DC-08 and DC-09. P6 has a build check prove that no common part uses a trade part.

### Order of work inside the steps

87. **Two checks run at the wrong moment, in four steps.**
    - The secret scan runs before the copies it must cover are made. Scan, then copy: `b12-reference.md` lines 68 and 72; `b14-reference.md` lines 42 and 46; `b15-reference.md` lines 58 and 62; `b16-reference.md` lines 42 and 43.
    - Sentinel runs after David approves, so a finding changes what he approved: `b12-reference.md` lines 66 and 67; `b14-reference.md` lines 40 and 41; `b15-reference.md` lines 56 and 57.
    - Fix, the same everywhere: document checks, Sentinel, David's approval, copies, secret scan, receipt.

### Smaller faults

88. **Wrong or outdated statements.**
    - The mode (fault 33): `b11-config.md` line 28, `b11-build-plan.md` line 27, `b11-reference.md` line 17, `b12-config.md` line 24. Remove.
    - `b15-reference.md` line 21: "within the Hobby plan". The limit is the client container's memory (`b15-build-plan.md` line 31).
    - `b14-config.md` line 39 looks for the `/office-hours` document on a receipt; `b12-config.md` line 145 hands it over in `pdlf-outputs\b12\`. Use the second.
    - `b11-reference.md` line 32 gives David instructions for a missing Users service or `role` column, but not for a missing web address, which line 49 then needs. Add it.
    - `b12-reference.md` line 28 puts every place the code contradicts the documents to David, one by one. Where the code is from an earlier, retired run, show one list with one recommendation: the documents win.
    - `b16-config.md` line 130 says Step 17 reads the GStack copy of the plan. No later configuration or reference names it. Only GStack's own reviews find it. Say so.
    - `mb-sentinel-review.md` line 104 names `CONTEXT.md`. The file is `GLOSSARY.md`.
89. **Missing tables and repeated rules.** Steps 11 and 16 have no Canonical folders table. Step 11 needs only f-001, the test method and the hosting documents. Step 16 needs the project's `docs-local\`, `adr-local\` and `features\`, `spec-nomenclature.md` and the common glossary. The write check on `~/.gstack` is spelled out in four references (line 12 of each: `b12`, `b14`, `b15`, `b16`), though `spec-artifact-handover.md` section 2.8 holds it. Fix: link to it. The unused step folders in `b11-config.md` (lines 88, 99, 100 and 102 to 105) are fault 8.
90. **The data-flow diagram has no reader.** Step 15 draws two diagrams (`b15-config.md` line 63). Step 34 reads only the architecture one (`d34-config.md` line 34). Fix: Step 34 checks trust boundaries against the data-flow diagram (P6).

### Inputs and outputs, for P8's chain check

Every step also writes its `steps` row, BFT record, `triage_findings` row, checks file, secret-scan report and Step Receipt. The next step reads the row and receipt; Step 16 checks all of them.

| Step | Inputs, and who makes them | Outputs, and who reads them |
|---|---|---|
| 11 | Entry record and `projects` row (1 to 3, 7, 8); the project folders (David); test templates and `ts_local.sh` (test suite) | App in its folder, with sign-in settings and test setup → 12, 15, 17 and every build step. `component-inventory.yaml` → 17, 36. Project library, registered → every step. `docs\agents\` → 16, 19, 39. Refile map → itself. PR-09 evidence → 16. App 3 and `{slug}-deploy` → Phase G, 42. App 2 → 42 (fault 76). Receipts of entries 02 and 03 → the record |
| 12 | 11 (or, for a feature, the app's finished run); the project's documents (scoping); pre-project files (David); for Mgmt, the four products' plans (their Steps 12 to 16) | `design-doc.md` → 14, 15, 16, 17, 19, 20, 21, 31, 34. First concept → 14, 15, then 21 (fault 82). Reference research → 14, 15. `/office-hours` document → 14. GStack copy → GStack's own reviews, which find it themselves |
| 14 | Everything 12 hands over; the app's plan, for a feature | `design-doc.md` with seven new sections → 15 and on. CEO summary → 15. Deviation ADRs → 15, 16, 17 |
| 15 | Everything 14 hands over; `anvil.yaml` (11); test method and access-matrix template (test suite) | Architecture and Security Decisions in `design-doc.md` → 16, 17, 31, 34. `test-plan.md` → 16, 19, 21, 31, 35, 35A, 37, 38, 41, 42A. Access matrix → 16, 17, 19, 21, 22, 26, 31, 34, 35. Threat model → 16, 17, 19, 21, 31, 34, 35, 41, 42A, 45. Architecture diagram → 34. Data-flow diagram → no reader (fault 90). Global proposals → no reader (fault 83). GStack's test plan → itself |
| 16 | Everything 15 hands over; glossary and ADRs, when they exist; every Phase B receipt | `GLOSSARY.md` and ADRs → 17, 19 and on, and every later feature run. The four documents as locked → Phase C. Domain map → 17. Close-out check → David at the gate. Gate `domain-locked` → 17 |

### Rules the later sessions need

29. Every step names the app's folder `{app}` and the app's own run `{app-run}`, as `a01-config.md` defines them (fault 74). No step writes `{slug}-app{n}` or `design\app{n}\`.
30. A gate step's own row is `in_progress` when its gate is offered, never `complete`.
31. Order at the end of every step: document checks, Sentinel, David's approval, copies, secret scan, receipt.
32. A Canonical folders table names only what the step needs. `anvil-docs\` is searched, never read whole.
33. A rule for client instances is not applied to Mgmt. Each step that has one says what Mgmt does instead.
34. What a step's build plan alone holds is moved into its configuration or reference before the build plan is deleted. Each session checks its steps for this.
35. A step that changes a word or a decision changes it in every locked document that holds it.

### Left for later sessions

- **P5:** fault 74's patterns in Phase C; Step 21 compares the plan with the first concept (fault 82); fault 77 at Steps 21 and 26. Data Inventory, Security Decisions and Client Exit are named by no later step. Check that Steps 17 and 19 carry them into tables and tickets, because Step 35 does not read `design-doc.md`.
- **P6:** fault 74's patterns in Phases D and E; the common and trade check (fault 86); the data-flow diagram (fault 90); fault 77 at Steps 34 and 39.
- **P7:** fault 74's patterns in Phase F; fault 77 at Steps 44 and 46; App 2 and App 3 as set up in faults 75 and 76. Also: `f42-config.md` line 38 makes App 2 equal App 1's release, which carries App 1's own app name and package name, while App 3's startup module imports from `master_template` (`spec-client-app-and-deploy.md` line 53). No App 1 or App 2 has that package name today. P7 settles the one name.
- **P8:** B1 gains the two names (fault 74), the reading rule (fault 78) and the order of rule 31. The correction to `mb-sentinel-review` joins the one to `mb-project-docs`.

## P5 — Phase C (Steps 17 to 23 and 26)

Phase C files are in `C:\pdlf\app-factory\phase-c-design-and-plan\`. Steps 24, 25, 27 and 28 are not used. Fault numbers continue from P4. The `mb-3-cs` run of November 2026 went through Steps 17 to 22; its session pages (`C:\mybizz\mybizz-config-docs\sessions\`) and Git history are used here as evidence of how the steps behave.

### Points P1 to P4 left for P5, closed

| Point | Result |
|---|---|
| Skill gap at Step 20 (fault 23) | The catalogue is wrong, not the step. Fault 113 |
| Concept comparison at Step 21 (fault 82) | Designed in fault 100 |
| Fault 74's patterns in Phase C | Every line is in fault 116 |
| Fault 77 at Steps 21 and 26 | Not present. Both ask at the gate first and complete the row afterwards (`c21-reference.md` lines 30 to 37; `c26-reference.md` lines 35 to 43), and neither demands its own row or receipt before the gate |
| Data Inventory, Security Decisions and Client Exit | Confirmed: no configuration or reference of Phases C to F names them (script check). Fault 98 |
| Missing tables (faults 32 and 46) | Fault 112 |
| `test` mode (fault 33) | Every line is in fault 111 |
| Gate wording (fault 27) | Every line is in fault 110 |
| Faults 1 to 3 | They do not touch Phase C |

### Verdicts

No step needs a rebuild. The order of work, the two gates and the way each screen is described are sound. The earlier run proves it: Step 21 found 12 real contradictions, and Step 22 wrote 143 complete screens.

| Step | Verdict | Main reason |
|---|---|---|
| 17, Data tables | Adjust | Faults 96 to 98, 102 to 104, 106, 109 |
| 18, Pull to local | Adjust, small | Faults 104 and 108 |
| 19, Tickets | Adjust | Faults 92 to 96, 98, 108, 109 |
| 20, Design system | Adjust | Faults 91, 97, 105, 111 to 113 |
| 21, Concept check | Adjust | Faults 95, 100, 101, 104 |
| 22, Screen requirements | Adjust, the largest | Faults 91, 94, 95, 99, 104, 114 |
| 23, Design review | Adjust | Faults 95, 105, 110, 112 |
| 26, Screens approved | Adjust | Faults 91, 95, 101, 107 |

### The routes, checked for every use of Phase C

| Route | Steps | Does it work? | After the fixes |
|---|---|---|---|
| New product (entries 02 and 03) | 17 to 23, 26 | The first product, nearly. Later products redesign the shared screens (fault 91). User flows are missing in four of the five projects (fault 96) | The same steps; an approved shared screen is reused |
| Feature for App 1 (entry 04, and 05 as a feature) | The same | No. A feature without tables, screens or design changes has no stated way through (fault 97). Removals are allowed after go-live (fault 102) | The same steps; a step with nothing to do says so and completes |
| Mgmt, first entry (entry 08) | The same | No. Wrong paths (fault 116); its `clients` link is forbidden (fault 106) | The same steps |
| Feature for Mgmt (entry 09, and 10 as a feature) | The same | No, for the reasons in the two rows above | The same steps |
| Correction (entries 05 and 10) | None | Phase C does not run | Starts at Step 35 (Q10, agreed) |
| App 3 (entry 07) and Release (entry 06) | None | Phase C does not run | No change. App 3 gets its tables in Phase G |

### What Phase B hands over, checked against what Phase C reads

The hand-over table is `b16-config.md` lines 125 to 135.

| Item | Read by | Result |
|---|---|---|
| Glossary, ADRs | 17, 19, 21, 22 (glossary only) | Good |
| Reviewed plan | 17, 19, 20, 21 | Good, but three of its sections are carried no further (fault 98) |
| Test plan | 19, 21 | Good |
| Access matrix | 17, 19, 21, 22 | Wrong path for Mgmt (fault 116) |
| Threat model | 17, 19, 21 | Wrong path for Mgmt (fault 116) |
| Domain map, receipt | 17 | Good |
| GStack copy of the plan | Nobody in PDLF | As fault 88 |
| First concept | Not on the table | Add it, for Step 21 (fault 100) |
| "Common" and "trade" marks (fault 86) | Nobody | Step 19 puts the mark on each ticket (fault 98), so that P6's build check can read it |

### Faults that break the chain

91. **Every product would design the shared screens again.** `docstd-feature-organisation.md` line 94: a shared feature's forms are designed once, in its shared folder. `c22-config.md` line 53 and `c22-reference.md` line 19 write every form as `status: draft`, whether or not it exists. The second product would overwrite the first one's approved screens, and every form would go to David again. Fix:
    - Step 22 first looks for the form in the shared `screens.md`. If it is there and approved, it is reused as it is. Step 22 adds it to this product's index and access matrix, and writes nothing else.
    - A screen the product needs differently goes into its own adaptation folder.
    - A change to a shared screen is a global change (SD line 43). Only the changed form goes back to David, and the receipt lists the products already built with it.
    - Steps 23 and 26 handle only new and changed forms.
    - Shared screens need one tone of text, but `c20-config.md` line 47 lets each product choose. Step 20 in a later product takes over the tone already recorded.
92. **Layouts and shared components belong to no feature.** `c19-config.md` line 44 puts a feature number in every ticket's file name, and `c22-config.md` line 53 needs a feature that owns each form. The build order starts with `layouts` and `shared` (`c19-config.md` line 69), and `c19-build-plan.md` line 26 gives every shared component its own ticket. No shared feature's scope, specification or schema names the `layouts` package (script check). Fix: the feature register gives them to f-010, the design system. A component that one feature describes belongs to that feature. Their tickets carry the owner's number.
93. **A ticket can be too big for one go.** `c19-config.md` line 44 sets one ticket per feature. Q5 has one ticket built from Step 35 to Step 38A in one session. The skill itself wants each ticket to fit one session (`to-tickets`, `SKILL.md` line 33). Feature f-023 alone has 44 parts. Fix: a ticket is a feature, or a group of its parts. A feature with more than about eight forms is split along its parts, and each piece can be tested alone. The file name gains the part. P6 confirms the size and has `mb-form-builder` take a ticket's forms, not a whole feature's.
94. **Steps 19 and 22 do not read the features.** Their inputs (`c19-config.md` lines 29 to 38; `c22-config.md` lines 29 to 39) name the feature folders for their tables only. `docstd-feature-organisation.md` line 89 says the folder is the complete requirement. The screens would be written from a summary. Fix: for each ticket, both steps read `scope.md` and `specification.md` of its feature, with the adaptation. Step 19 also reads `tests.md` and names its acceptance tests on the ticket.
95. **Five steps do not fit in one session, and a stop starts them again.** The earlier run, counted by script: the reviewed plan 27,000 words, 52 tickets 12,500, the screens 108,500. The theme's documents are 32,000 and the shared features 98,000. Step 22 took more than one session. `a01-config.md` line 141 restarts an unfinished step from its beginning. Fix, for Steps 19, 21, 22, 23 and 26:
    - They work one feature at a time. The ticket list, the requirement index or the report shows what is finished.
    - The resume check offers such a step at the first feature that is not finished. The step may take several sessions and still ends with one stop.
    - Step 21 checks each feature's documents together, then the documents of the whole application against each other.
    - Of the theme, `base-inventory.md` and `usage-guide.md` are read once in full. A component's own file is read when that component is chosen or compared. This changes `c22-reference.md` line 14 and `c23-reference.md` line 14.
96. **Files the steps need are made by nobody.** Only `mb-3-cs` has `user-flows.md` and `schema-migration-log.md`. `c19-config.md` line 35 reads the first "when they exist", but `mb-form-builder.md` line 30 requires it. `c17-config.md` line 37 and Steps 41 and 42 read the second. Fix: Step 19 writes `docs-local\user-flows.md` from the features before it draws any flow, and a feature run adds to it. Step 17 creates the migration log if it is missing.
97. **A feature with nothing to do at a step is not provided for.** `c17-config.md` line 17, `c20-config.md` line 17 and `c22-config.md` line 17 leave such features out. But the route includes every step, and each next step wants the one before it `complete` or `skipped` (`a01-config.md` line 83). Nothing sets that state. Step 17 also brings the theme copies up to date (`c17-reference.md` line 37), and a feature without tables would miss it. Fix: every step runs for every run. When there is nothing to do, it says so on its receipt and completes. Both gates are still asked.
98. **Three parts of the plan reach nobody who builds.** Data Inventory and Client Exit (`b14-config.md` lines 68 and 71) and Security Decisions (`b15-config.md` line 79) are in the plan, which Step 35 does not read. Retention periods, session rules, secret ages and the exit export could be left unbuilt. Fix:
    - Step 17 checks that every kind of data in the Data Inventory has its table, and that each retention period can be carried out from a date the table holds.
    - Tickets gain one section, "From the plan": each security decision, retention rule and export duty that the ticket builds, and the common or trade mark.
    - Step 19 fails while any row of the three sections has no ticket. DC-10 gains that check.
99. **Server functions missing from the access matrix are never added.** `c21-config.md` line 47 lists them "for Step 22 to add". Step 22 does not read that report and adds forms only (`c22-reference.md` line 30). DC-05 covers functions, forms and settings tabs. Fix: Step 22 adds all three, from the tickets. Step 35 then confirms each function and adds nothing silently (P6).
100. **The concept comparison (fault 82).** Step 21 gains:
    - One more input: `docs-local\design\{run}\design-doc-first-concept.md` (`b12-config.md` line 61).
    - One more fixed check, "Changed since the first concept": goals, users, features, what is left out, and business rules, compared section by section.
    - For each difference, the step and the decision that made it. A difference with no recorded decision is treated as a contradiction and goes to David.
    - The report shows David a short list in plain words. The gate block gains one line: "Changed since the first concept: {n}, each decided by you".
    - DC-11 proves it. A feature run compares with its own first concept.
    - Where the scope is held (Q11, agreed), the features must also be exactly those the feature register gives the application. One added or dropped is a contradiction.
101. **What is locked is changed afterwards, with no rule for it.** Step 21 locks the access matrix and `DESIGN.md` (`c21-config.md` lines 70 and 71). Step 22 then adds to the matrix (`c22-config.md` line 54), and Step 26 corrects `DESIGN.md` (`c26-reference.md` line 18) without showing David. The ticket list and the requirement index exist only in a step's output folder, so a correction changes that step's evidence, which BP line 244 forbids. Fix:
    - The gate text says that entries for forms and functions already on the tickets may still be added to the matrix.
    - A correction of `DESIGN.md` at Step 26 needs David's yes and goes on the receipt.
    - The ticket list lives in `pdlf-tickets\{run}\` and the requirement index in `docs-local\design\{run}\`. The step folders hold copies.
    - After its corrections Step 26 runs DC-05 again, not only DC-16 (`c26-reference.md` line 21).
102. **A feature could delete live clients' data.** `c17-reference.md` line 28 and `c17-build-plan.md` line 36 allow a rename, removal or type change in a feature run with David's yes. SD line 50 and `spec-deployment.md` line 104 forbid all three after go-live. Fix: once the gate `production-released` has passed for any run of the application, Step 17 accepts additions only, and stops on anything else.
103. **The metadata check never runs at Step 17.** `c17-test-spec.md` line 18 counts on it. The scanner skips it while `core_tables` is empty (`ts_scan.py` line 884), and only Step 32 fills that list (`d32-reference.md` line 19). The earlier run recorded the skip. Fix: Step 17 fills `core_tables` with every table whose `schema.md` gives it `metadata`, before it runs the scanner.
104. **"Authoritative schema" means two things.** `authoritative-schema.md` holds the rules and only the eight tables no feature owns. The rest are in the features' `schema.md` files. These lines compare or copy "the authoritative schema" as if it held them all: `c17-config.md` lines 23, 54 and 88; `c17-reference.md` lines 37 and 39; `c18-config.md` line 46; `c21-config.md` line 46; `c22-reference.md` line 22. A check done as written would fail or prove nothing. Fix: Step 17 writes one file, `docs-local\application-schema.md`, that gathers every table the application applies. It is made from the sources, never edited by hand, and written again by each run. Steps 18, 19, 21, 22, 31, 34 and 35 read that one file.

### Faults of conflict

105. **The two GStack skills would do things PDLF does not want.** `c20-config.md` lines 73 to 75 and `c23-config.md` lines 67 and 68 answer only three and two of their questions. `/plan-design-review` makes paid mock-up pictures without asking (its `SKILL.md` line 748) and calls a second AI (line 1055). `/design-consultation` offers web research and a preview. Fix: both tables gain the answers `b12-config.md` already gives for a web search, a second opinion, sketches, upgrades and `CLAUDE.md`: decline each. Also: review the screens, not a branch; keep `DESIGN.md` in PDLF's form; text only. Both skills stay, because the earlier run of Step 20 worked with fixed answers.
106. **Mgmt is held to rules for client instances.** Fix: a short "For Mgmt" table in the configurations of Steps 17 and 22:

| Item | For Mgmt |
|---|---|
| `client_id` (`c17-config.md` line 68 forbids it) | Allowed, as a link to Mgmt's own `clients` table. Test ST-06 already says so (`ts-catalogue.md` line 58) |
| Roles (six in `docstd-screens-model.md` lines 62 to 67) | Owner and Staff only (`mb-5-mgmt-f-001-a\scope.md` line 22), and signed out. Other roles are "none" |
| App language | English only; the register does not give Mgmt f-006.4. Texts still use phrase keys |
| Exit export and retention (fault 98) | Mgmt's own daily copy (f-070) and its own retention rules |

107. **David would approve about 140 technical documents one by one.** `c26-reference.md` line 25 presents each screen requirement on its own, and `c26-build-plan.md` line 54 refuses batches. Line 19 of the reference adds a question for every medium or low finding. Fix (Q12).
108. **Lessons of the earlier run are not in the steps.**
    - Scope Cards: `c19-reference.md` line 27 has David approve each one. There were 28. He approved them in one numbered list, stopping only for a card that needs his decision. Write that rule in.
    - `c18-config.md` line 44 wants no uncommitted file. The run failed on the project configuration that Step 17's own close-out had just written. Fix: David commits after the close-out, and that file is an expected change.
    - `c18-config.md` line 47 compares with "the receipt's recorded commit", but Step 17 never records one. Fix: Step 17's receipt records it after David's push.
109. **Checks at the wrong moment (as fault 87).**
    - Sentinel reviews the schema (`c17-reference.md` line 50) after David has applied it to the live tables (line 45). It reviews the tickets (`c19-reference.md` line 36) after his approval (line 31).
    - No configuration, reference or test specification in Phase C has a secret scan (script check), although every step writes documents that are committed.
    - Fix: the order of rule 31 in every step. At Step 17, Sentinel comes before the commit command.

### Smaller faults

110. **Wrong statements.** `c23-config.md` line 22 and `c26-config.md` line 22 say Step 22's Sentinel review covers their documents. Step 22 has none (`c22-config.md` line 22). Fix: "None; access is checked by DC-05, and the server code by Sentinel at Step 35". `c21-config.md` line 40 says every path is inside the project library; lines 35 and 36 are not. The gate question is worded in its own way in `c21-config.md` line 73, `c21-reference.md` line 31, `c26-config.md` line 66 and `c26-reference.md` line 37. Fix as fault 27.
111. **`test` mode (fault 33).** `c20-config.md` lines 23 and 86; `c20-reference.md` line 13; `c20-build-plan.md` line 31; `c21-config.md` line 51; `c21-reference.md` line 12; `c21-test-spec.md` line 14. Remove.
112. **Missing tables.** None of the eight configurations has a Canonical folders table. The skill table is missing at Steps 20, 21 and 23 (`c20-config.md` line 16 says "the skills below"). Steps 18, 22 and 26 use no skill. The write check on `~/.gstack` is spelled out in `c20-reference.md` line 14 and `c23-reference.md` line 13. Fix as fault 89. Step 23's inputs also lack the context pack its skill is given.
113. **The catalogue is wrong about Step 20 (fault 23).** SC line 143 lists `mb-sentinel-review` at c20. The skill's own table (`mb-sentinel-review.md` lines 45 to 62) has no Step 20, and `c20-config.md` line 22 gives the reason: the design system holds no data, access rule or secret. Fix: remove c20 from SC line 143.
114. **The help videos have no list (fault 45).** `c22-reference.md` line 27 names a video for each process, inside about 140 screens. The index (`c22-config.md` line 55) leaves them out. Fix: the index gains the video names. Step 41 hands that list to the film pipeline (P7).
115. **Rules that stand only in a build plan (rule 34).** Move each into its step's configuration before the build plan is deleted: `c17-build-plan.md` line 35 (Anvil's agent is not used); `c18-build-plan.md` line 30 (`anvil watch` is not used); `c19-build-plan.md` line 26 (each shared component is its own ticket); `c21-build-plan.md` line 30 and `c26-build-plan.md` line 32 (what may change after the gate); `c22-build-plan.md` line 34 (every page sits on a layout).
116. **Fault 74's patterns in Phase C.** The app folder: `c17-config.md` lines 38, 39, 51, 52, 100, 101, 107 and 124; `c18-config.md` lines 32, 38 and 71; `c22-config.md` line 38. The design folder: `c17-config.md` line 32; `c19-config.md` line 32; `c21-config.md` lines 31 and 32; `c22-config.md` lines 34 and 54; `c26-config.md` line 76. Fix as fault 74. The scanner's setting for the kind of app also has no value for Mgmt (`ts-config.yaml` line 5; `ts_scan.py` line 1202). Mgmt uses `app1`; Step 11 says so.

### Inputs and outputs, for P8's chain check

As the steps stand after the fixes. Every step also writes its `steps` row, checks file and Step Receipt, and every step except 18 its BFT record. Steps 17, 19 and 21 write a `triage_findings` row. The next step reads the row; Steps 21 and 26 check the receipts of Steps 17 to 20 and 21 to 23.

| Step | Inputs, and who makes them | Outputs, and who reads them |
|---|---|---|
| 17 | Plan, access matrix, threat model (15, 16); glossary, ADRs, domain map (16); feature `schema.md` files and `authoritative-schema.md` (scoping); `anvil.yaml` and test copies (11); theme inventory (`m3-custom-theme`) | Missing `schema.md` files → itself. `application-schema.md` → 18, 19, 21, 22, 31, 34, 35 (fault 104). `anvil.yaml` with its tables → 18, 34, and every build step. Test copies and `core_tables` → 22, 32, 36. Migration log → 41, 42. Difference list and instructions → David. Recorded commit → 18 |
| 18 | `anvil.yaml`, recorded commit, `application-schema.md` (17) | The app's folder, level with GitHub → 19 and on. Procedure → 33 |
| 19 | Plan, test plan, threat model, access matrix (15, 16); glossary, ADRs (16); `application-schema.md` (17); feature folders (scoping); ticket format (11) | Tickets → 21, 22, 23, 31, 34, 35, 35A, 37, 39, 41. Ticket list → 20, 21, 22. User flows → 22, `mb-form-builder` at 35 (fault 96). Flow diagrams → 21, 22, 23 |
| 20 | Plan, glossary, ticket list; brand material (David); theme documents; `DESIGN.md`, when there is one | `DESIGN.md` → 21, 22, 23, 26, 31, 36 |
| 21 | Everything from 15 to 20 that describes the concept; the first concept (12) | Corrected documents → 22 and on. Concept check report → David at the gate. Gate `concept-locked` → 22 |
| 22 | Tickets, list, user flows and diagrams (19); `DESIGN.md` (20); `application-schema.md` (17); access matrix (15); glossary (16); feature folders (scoping); theme documents; `approved_components` (17) | `screens.md` files → 23, 26, 31, 34, 35, 36, 37. Access matrix, extended → 26, 31, 34, 35. Requirement index → 23, 26, 31, 34; its video list → 41 (fault 114) |
| 23 | Screens, index (22); `DESIGN.md` (20); tickets and flows (19); theme documents | Design review → 26 |
| 26 | Screens, index (22); design review (23); `DESIGN.md` (20) | Approved screens → 31, 34, 35, 36, 37. Finding outcomes → David at the gate. Gate `screens-approved` → 31 |

### Rules the later sessions need

36. A shared screen is designed and approved once. A later product reuses it; its own differences go into its adaptation folder.
37. Every step of a route runs for every run. A step with nothing to do says so on its receipt and completes.
38. A long step works one feature at a time, records its progress, and resumes at the first unfinished feature.
39. The feature folder is the complete requirement. A step that designs, builds or tests a feature reads its `scope.md`, `specification.md` and `tests.md`.
40. `application-schema.md` is the one file later steps read for tables. "Authoritative schema" means only the global rules and the tables no feature owns.
41. A ticket is a feature or a group of its parts, small enough to go from Step 35 to Step 38A in one session.
42. A document that a later step may correct lives in the project library proper. A step's output folder holds only copies.
43. After `production-released`, tables only grow.
44. Every GStack skill has a complete table of fixed answers: no web search, no pictures, no second AI, no upgrades.

### Left for later sessions

- **P6:**
    - A correction passes no Phase C step (Q10, agreed), so Step 35 relies on the finished run's approved screens and `application-schema.md`. If a correction turns out to need a new table or screen, Step 35 stops and David is told it becomes a feature. If it changes an existing screen, Step 35 corrects that `screens.md` with David's yes.
    - Step 35 reads the ticket's feature folder, "From the plan" section and `application-schema.md`. `e35-config.md` line 32 looks for the schema in a folder that does not hold it, and for a requirements document (SRS) that only `mb-3-cs` has and no step makes. The feature folder takes its place, in `mb-form-builder` too.
    - `mb-form-builder` takes a ticket's forms (fault 93). Step 35 confirms the access matrix (fault 99). The build check reads the common or trade mark (fault 98).
    - Steps 31 to 34 for a feature with no new code structure (rule 37).
- **P7:** the video list at Step 41 (fault 114); the migration log for a run with no table changes.
- **P8:** B1 gains the resume rule (fault 95) and rules 37 and 42. These changes outside PDLF go on its list: `mo-ui-production.md`, `mb-form-builder`, the feature register's owner for layouts and shared components (fault 92), tests DC-05, DC-10 and DC-11, and the skills catalogue (fault 113).
