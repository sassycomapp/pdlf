---
title: "rebuild-pdlf-findings"
updated: "2026-12-26"
doc-id: "mb-06df98cf"
type: record
aliases: ["mb-06df98cf"]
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

Q1 to Q16: David answered yes to each, 2026-12-25. The decisions are in `rebuild-pdlf.md`.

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
| Q13 | In the build phase, may David try each feature in the browser and sign it off once, at the gate in Step 39, instead of at Step 35 and then again at the gate? | Yes. The agent tests every action itself first. David then tries a feature that is finished, tested and corrected, and his yes at the gate is his sign-off. He still looks at each form in Anvil at Step 35, before it is wired (Q12, agreed). | Searched GBrain, BP, `ts-method.md`, `mo-ui-production.md` and Steps 35 and 39. BP line 123 has David sign off each feature but not when. `e35-reference.md` lines 35 and 36 ask him before the reviews, and `e39-reference.md` line 30 asks again after them. Only David can change how he approves. |
| Q14 | May Claude make the technical choices of the build phase itself, and show David a short plain list at the next gate? They are: the plan of the code (Step 31), which weak tests to strengthen or remove (Step 35A), and which code improvements to make (Step 40). | Yes. Anything that removes something made before PDLF, or changes what the app does, still waits for David's yes. No test is ever made easier to pass. | Searched GBrain, `spec-execution-discipline.md`, `ts-method.md` and Steps 31, 35A and 40. `rebuild-pdlf.md` line 74 has Claude decide technical matters. `d31-reference.md` line 31, `e35a-reference.md` line 13 and `e40-reference.md` lines 12 and 14 ask David, and `ts-method.md` line 48 wants his approval for a changed test. The documents disagree. |
| Q15 | May the test clients use one low-cost domain, bought once, and one free Cloudflare account that belongs to Mybizz and is used for nothing else, plus a second free account for the rehearsal client? | Yes. A test client must be set up exactly like a real one, and every real client has its own Cloudflare account. The rehearsal client needs its own account because it leaves at the end. `mb-1-fda` needs no domain, so the domain is only bought before `mb-2-subs` is released. Cloudflare asks for a payment method before it switches storage on, in each account. | Searched GBrain, the hosting and activation specifications, Mgmt's features and the business setup document. They want the test client set up as a client, but none names its domain or its account. A purchase and a payment method are David's to decide. |
| Q16 | May the outside security test be one paid test of all five apps together, done once before Mybizz opens for sale, with a price asked for while Mgmt is being built? | Yes. It is one purchase instead of five, and it checks the apps as they work together. Until it is passed, no product opens for registration. Its cost must be added to the budget by David. | Searched GBrain, the test catalogue, the business documents and the budget. SC-16 (`ts-catalogue.md` line 136) requires the test before the first public launch and every year. The budget has no line for it. Only David can approve the cost. |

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

107. **David would approve about 140 technical documents one by one.** `c26-reference.md` line 25 presents each screen requirement on its own, and `c26-build-plan.md` line 54 refuses batches. `c26-reference.md` line 19 adds a question for every medium or low finding. Fix (Q12, agreed):
    - Step 26 shows one short list for each feature, in build order: each screen, what it is for, who may use it, and what the design review changed. The full document stays there to open.
    - David says yes to the feature's list, or names the screens to change. Those are corrected and shown again. On his yes the feature's screens become `approved`.
    - Claude decides medium and low findings itself, and shows them in the list. A finding that changes what a screen does, or who may use it, is still David's.
    - The list is saved in Step 26's output folder with his answers. `c26-build-plan.md` line 54 no longer applies, and `spec-gate-procedure.md` line 57 says "approved by David, feature by feature".
    - His look at the real screen comes at Step 35 (fault 143).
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

## P6 — Phases D and E (Steps 31 to 34, and 35 to 40B)

Phase D files are in `C:\pdlf\app-factory\phase-d-scaffold-and-assemble\`, Phase E files in `C:\pdlf\app-factory\phase-e-build-and-verify\`. Steps 29 and 30 are not used. Fault numbers continue from P5. No run has reached Step 31 under the present design, so these findings rest on the documents, the skills and the tools, not on a run.

### Points P1 to P5 left for P6, closed

| Point | Result |
|---|---|
| Skill gap at Step 35 (fault 23) | The catalogue is right. `mb-form-builder` follows `client-forms`, and `codebase-design` stands only in `e35-build-plan.md` lines 27 and 52. Both go into Step 35's skill table |
| Skill gap at Step 40B (fault 23) | The catalogue is right. `e40b-reference.md` line 13 says "the Anvil skill" without naming one, and `tdd` stands only in `e40b-build-plan.md` line 39. All five go into Step 40B's skill table |
| Faults 1 to 3 | They do not touch Phases D and E |
| Step 35 reads the diagnosis (fault 53) and takes a correction's first row (fault 52) | Fault 117 |
| `e35-reference.md` line 12 looks for a Step 34 row for the ticket | Fault 117 |
| Fault 74's patterns in Phases D and E | Every line is in fault 142 |
| Common and trade check (faults 86 and 98) | Fault 130 |
| Data-flow diagram (fault 90) | Step 34 gains it as an input, for its trust boundary check (`d34-config.md` line 48) |
| Fault 77 at Steps 34 and 39 | Not present. Both ask first and complete the row afterwards (`d34-reference.md` lines 31 to 37; `e39-reference.md` lines 30 to 36). Step 39 closes the ticket too early (fault 132) |
| Size of a ticket (fault 93) | About eight forms is confirmed, provided the reviews run in helpers (fault 122). Counted by script: a feature's three documents hold 2,400 words at the median and 5,400 at most; eight screens about 6,000; the standards and test method 15,500; the building skills about 8,200. The review skills add 23,000 and `graphify` 5,000, which would not fit beside the work |
| Step 35's inputs, `mb-form-builder` and the access matrix | Faults 117, 124 and 141 |
| Steps 31 to 34 for a feature with no new structure (rule 37) | Fault 128 |
| Missing tables (faults 32 and 46) | Fault 138 |

### Verdicts

No step needs a rebuild. The order of the steps, the split between building and reviewing, the two gates and the tests are sound. What fails is the way the steps join: commits, sign-in, stops and the fix round.

| Step | Verdict | Main reason |
|---|---|---|
| 31, Scaffold plan | Adjust | Faults 125, 129, 130, 135, 141 |
| 32, Create the scaffold | Adjust | Faults 119, 125, 128, 130 |
| 33, Pull to local | Adjust, small | Faults 119 and 128 |
| 34, Architecture audit | Adjust | Faults 130 to 134, 141 |
| 35, Build | Adjust, the largest | Faults 117, 118, 122 to 124, 131, 135, 136, 143 |
| 35A, Testing | Adjust | Faults 118, 121, 123, 133, 134 |
| 40, Architecture scan | Adjust | Faults 123 and 134 |
| 40B, Approved fixes | Adjust | Faults 118, 123, 137, 141 |
| 36, Design review | Adjust | Faults 120, 122, 127 |
| 37, Code review | Adjust | Faults 119, 122, 130 |
| 38, Quality testing | Adjust | Faults 120, 122, 126 |
| 38A, Package check | Adjust, small | It stops for David only when the ticket changed the app's server packages |
| 39, Triage | Adjust | Faults 119, 121, 132, 140, 143 |

One new tool is needed: the test sign-in (fault 120). Verdict: **New**.

### The routes, checked for every use of Phases D and E

| Route | Steps | Does it work? | After the fixes |
|---|---|---|---|
| New product (entries 02 and 03) | 31 to 34, then each ticket | No. The first ticket is refused (fault 117), the browser steps cannot sign in (fault 120), and code is reviewed before it is committed (fault 118) | The same steps |
| Feature for App 1 (entry 04, and 05 as a feature) | The same | No, for the same reasons. Also: Phase D has no way through without new structure (fault 128), and earlier features are not tested again (fault 126) | The same steps; a step with nothing to do says so and completes |
| Correction (entries 05 and 10) | One ticket, 35 to 39 | No. It has no Step 34 row, no rework list and no test plan (fault 117) | Works from the app's own finished run |
| Mgmt, first entry (entry 08) | 31 to 34, then each ticket | No. Wrong paths (fault 142); client-only checks (fault 133) | The same steps |
| Feature for Mgmt (entry 09, and 10 as a feature) | The same | No, for the reasons in the rows above | The same steps |
| App 3 (entry 07) and Release (entry 06) | None | Phases D and E do not run | No change |

### What Phase C hands over, checked against what Phase D and E read

| Item, as P5 records it | Read by | Result |
|---|---|---|
| Tickets | 31, 35, 35A, 37, 39 | Good. P5 also names Step 34, but `d34-config.md` lines 29 to 37 leave them out, although its rework list needs them. Add |
| Approved screens | 31, 34, 35, 36, 37 | Good |
| Requirement index | 31, 34 | Read in Step 22's output folder (`d31-config.md` line 34, `d34-config.md` line 36). Read it in `docs-local\design\{run}\` (fault 101) |
| `application-schema.md` | 31, 34, 35 | Not named yet (fault 104): `d31-config.md` lines 35 and 36, `d34-config.md` lines 32 and 33, `e35-config.md` line 32. All three read that one file |
| Access matrix, threat model | 31, 34, 35 | Good, but the wrong path for Mgmt (fault 142) |
| `DESIGN.md` | 36 | P5 names Step 31 as a reader too. Step 31 only points to it (`d31-config.md` line 49), so it needs no input |
| User flows | `mb-form-builder` at 35; the browser flows at 35 and 38 | Not in either configuration. Add |
| "From the plan" on the ticket (fault 98) | 35 | `e35-reference.md` line 19 builds "each behaviour the ticket names". Add the section by name |
| `core_tables` | 32 | Step 17 fills it first (fault 103). Step 32 keeps it and adds the rest |
| Gate `screens-approved` | 31 | Good |

### One ticket, from Step 35 to the gate

This is the run David agreed (Q4 and Q5). It also shows Step 39, where it ends. It assumes yes to Q13 and Q14; a no to either adds stops and changes nothing else.

**What the agent does, and what each step writes**

| Step | Work, in order | Writes | Stop for David |
|---|---|---|---|
| 35 | 1. Start: read the ticket, its feature folder, its screens, `application-schema.md`, the matrix, and the diagnosis of a correction. Check they agree. Open the row | Row `in_progress` | Only on a disagreement he must decide |
| | 2. Confirm each function's rule in the access matrix. Start the local runtime. Build the server code test-first. Levels 0, 1 and 2 | Code and tests in the app; matrix | None |
| | 3. Run `mb-form-builder` for the ticket's forms. Clear the ticket's rework items and removals. Levels 0 to 2 again | Forms, spec sheets, phrase keys | None |
| | 4. Helper reviews the server code and the forms. Correct its findings. Secret scan | Review notes | **Stop 1** |
| | Stop 1 is one numbered list: commit the app; look at each form in Anvil and answer for each one (fault 143); when all are right, give Anvil's agent the wiring task; run `/review-commit`; pull | David's look, in the review notes | |
| | 5. Check that only handler bodies changed. Levels 0 to 2. Level 3 in the browser on hosted App 1, by the agent. Sentinel. Test results and Step Receipt. Row `complete` | `e35\` files; `triage_findings` row | None |
| 35A | Added tests, test audit, package check. A failure is corrected at once | Tests; `e35a\` files | None |
| 40 | Architecture scan, when the ticket added or changed a module | `e40\` scan report | None |
| 40B | Clear improvements inside the planned modules. Whole suite. Secret scan. Row `complete`, or `skipped` | `e40b\` files | **Stop 2:** one commit, for everything since Stop 1 |
| 36 | Helper: design review in the browser | `e36\` findings and pictures | None |
| 37 | Three helpers: `code-review`, `/cso --diff`, Sentinel | `e37\` findings; `triage_findings` row | None |
| 38 | Helper: every action, the flows, speed. Sentinel | `e38\` findings; `triage_findings` row | None |
| 38A | Only when the server packages changed | `e38a\` report, or `skipped` | Only then: copy Anvil's report |
| 39 | Triage. Fix round if needed (fault 121). Whole suite. Receipts check | `e39\` triage record; `triage_findings` decided | One commit for each fix round |
| | The gate: David sees again each form changed since his look, tries the feature in the browser, answers yes or no, and runs the gate command | `gates` row, by David; ticket closed; commit recorded; row `complete` | **The gate**, then `/mb-close-out` |

So a ticket without trouble has two stops and the gate. Today's text has at least twelve (fault 123).

**The other stops**, as Q4 allows: a check that fails again after one correction; a disagreement between approved documents; a new table, screen or module (fault 131); a decision about what the app does.

**Where a stopped run resumes**

| Stopped | Resumes |
|---|---|
| Inside a step | At the item after the last one recorded. After each numbered item, and at each stop, the agent writes the item into the row's `notes_for_next_session`. Files already there are checked, not made again |
| Waiting at Stop 1 or 2 | The agent asks which part of the list is done, checks it in Git, and goes on from there |
| Between two steps | At the first step of the ticket that is not `complete` or `skipped`, as `a01-config.md` line 144 has it |
| During a review | That review starts again. A helper keeps nothing, and its findings file is written only when it ends |
| In a fix round | At the first step set back to `pending`. Step 39's row stays `in_progress` and names the round |
| At the gate | Step 39 shows the gate block again. A no leaves the row `blocked` with the reason |

`a01-config.md` line 141 starts an unfinished step from its beginning. For Steps 35 to 39 the table above replaces that.

**How it reaches the gate**

1. Steps 35 to 38A are `complete` or `skipped`, each with its receipt.
2. Every row of `triage_findings` for the ticket is resolved, or declined with a reason.
3. The whole suite passes, and `ts_report.py --check` passes on every receipt.
4. Step 39's own row is `in_progress` (rule 30). `pdlf-gate.sh` line 83 needs that row to exist.
5. The gate block shows: findings fixed and declined, functions added to the plan, tests changed, each form with David's look, and what to try in the browser.
6. After yes: ticket closed, rework items cleared, the app's commit recorded, receipt, close-out. The next ticket starts in a new session.

### Faults that break the chain

117. **The first ticket is refused, and a correction has nothing to start from.** `e35-reference.md` line 12 wants a Step 34 row "for this ticket"; Step 34 has no ticket. A correction has no Step 34 row at all. `e35-config.md` lines 29 to 36 then name files a correction does not have. Fix:
    - The start check becomes: Step 34 of the run and its gate, or Step 39 of the previous ticket and its gate; for a correction, its entry row `complete` and the app's own run finished to Step 41.
    - One more table in `e35-config.md`, "For a correction":

| Input | Where a correction finds it |
|---|---|
| Ticket and diagnosis | The entry writes both (faults 52 and 53): `pdlf-tickets\{run}\` and `a05-config.md` line 54 or `a10-config.md` line 55 |
| Screens, `application-schema.md`, `scaffold-spec.md`, access matrix, threat model | The app's current ones |
| Test plan | The app's own: `docs-local\design\{app-run}\test-plan.md`, or that of the feature the fault is in. The same for Steps 35A, 37 and 38 |
| Rework and disposition lists | None |
| First commit to compare with | The app's commit when the entry was taken. The entry records it |

    - The first test of a correction is one that shows the fault (LG-07).
    - If it needs a new table or screen, Step 35 stops: it becomes a feature. If it changes an existing screen, that `screens.md` is corrected with David's yes.
118. **Code is tested and reviewed that was never committed.**
    - `e35-reference.md` line 34 clears rework items after the last commit (line 30 only pulls). Line 35 then tests hosted App 1, which does not hold them.
    - Step 35A adds tests and gives no commit. Step 40B gives one only when it made a fix (`e40b-reference.md` lines 12 and 15).
    - `code-review` compares commits only (its `SKILL.md`, step 1: `git diff <fixed-point>...HEAD`), so those changes are not reviewed.
    - Fix: rework items are cleared before Stop 1. Stop 2 always comes at the end of Step 40B, also when it is `skipped`, when anything is uncommitted. Steps 36 to 38 begin by checking that the app is clean and level with GitHub. Each commit message is the ticket's name: `gcp "{ticket}"`.
119. **No step records the commit the next one compares with.** `e37-config.md` line 29 needs "the previous ticket's gate commit"; `e39-config.md` lines 50 to 56 do not record one. `d33-config.md` line 29 uses Step 18's check against a recorded commit (`c18-config.md` line 47); `d32-config.md` line 56 records none. Fix: the receipts of Steps 32 and 39 record the app's commit. The first ticket of a run compares with the one in Step 33's receipt (`d33-config.md` line 37).
120. **Nobody can sign in for the browser tests.** `e36-config.md` line 32 and `e38-config.md` line 32 expect a `TEST_` user for each role on hosted App 1. No step makes them, and `e35-reference.md` line 35 removes the test data before Step 36. Every sign-in needs a second factor. GStack's browser skill never types passwords or codes, and otherwise needs David to sign in by hand (its `SKILL.md` line 240). Its first choice of browser, Aside, is not installed here. Its own hidden browser is installed, but did not start when tried inside Claude Code's sandbox on 2026-12-25: the browser needs a sandbox of its own, which cannot run inside another. Fix:
    - One new tool in the test suite, `ts_signin.py`, run with `ts_local.sh ... run`, which loads the keys without showing them. It makes the `TEST_` users, signs each role in, and saves each signed-in session for the browser (`state save` and `state load`, `command-list.md` line 174). It also removes the users.
    - Step 35 makes the users before Level 3. Step 38 removes them, and Step 39 checks they are gone (IN-18).
    - The Owner signs in with a security key only. The tool uses the browser's own test key. The building session proves two things first, because they are the parts most likely to fail: that the hidden browser starts outside Claude Code's sandbox, with David's approval of the command, and this Owner sign-in.
    - Until the sign-in ticket is built, Steps 36 and 38 look at the first tickets signed out. The sign-in ticket then checks the layouts for every role.
121. **A finding cannot be fixed without starting over.**
    - `e39-reference.md` line 18 makes every fix a deviation, which David must decide (BP line 239), and runs Steps 35A to 38A again in full, the question at Step 40 included. The rows are already `complete`; nothing sets them back.
    - `e35a-reference.md` line 12 returns a failure to Step 35 at once; `ts-method.md` line 50 has it wait for Step 39.
    - Fix, one rule:
        - Steps 35, 35A and 40B come before the reviews. A failure there is corrected at once, with its cause found first, and recorded as resolved. `ts-method.md` line 50 changes to match.
        - From Step 36 on, a finding is recorded and waits. All are fixed together in one **fix round** at Step 39. A fix round is part of the step, not a deviation.
        - A fix round: rows 35, 35A, 36, 37, 38 and 38A go back to `pending`; each fix gets a test that fails first; one commit; then Step 36 looks only at the forms changed, Step 37 only at the changes since the last review, Step 38 at the ticket's actions and flows. Steps 40 and 40B do not run again.
        - In a fix round Claude Code also corrects handler bodies itself, so Anvil's agent wires only once.
        - Each findings file gains a section for each round. Nothing of an earlier round is overwritten.
        - A finding still there after the second round stops for David.
122. **David carries reviews between two Claudes.** `e35-config.md` lines 44, 47 and 51 and `e35-reference.md` lines 21, 27 and 30 have Claude Code write a package that David takes to Claude. Claude Code is both (fault 11). `e37-config.md` line 16 wants each review "in its own session", which one run cannot do. The rule behind it asks for reviewers who did not write the change (`sec-testing-independent-review.md` line 26). Fix: each review runs in a helper: a separate agent with an empty memory, given only the change, the ticket, the screens and the standards. It writes its findings file and ends. `code-review` already works this way. Steps 36, 37 and 38 and the two reviews in Step 35 use helpers, which also keeps a ticket inside one session. `sec-testing-independent-review.md` lines 14, 18, 26 and 30, SC-15 and `mo-ui-production.md` lines 39, 41, 44 and 50 say so.
123. **At least twelve stops for each ticket.**
    - In `e35-reference.md`: the local runtime (line 15), a review package (line 21), a commit (line 22), a review package (line 27), a commit and the forms (line 28), the wiring (line 29), a pull and a review package (line 30), the browser check (line 35) and the sign-off (line 36).
    - After it: `e35a-reference.md` line 13 (every weak or duplicate test), `e40-reference.md` line 12 (whether the scan runs) and line 14 (every finding of it), and the gate. Every step also ends with "Present the Step Receipt and stop", for example `e35-reference.md` line 46.
    - Sentinel stops on every Flag (`e35-reference.md` line 41, `e37-reference.md` line 16, `e38-reference.md` line 16), although Step 39 is where findings are decided.
    - Fix: the run above. Steps 35 to 38A write their receipt and go on. A Flag or Escalate is recorded with its label, corrected in Step 35 or carried to Step 39, and shown on the gate block. Step 34 still stops for one, because its gate allows no open finding. The sign-off moves to the gate (Q13). Technical choices are Claude's (Q14). `spec-execution-discipline.md` lines 31, 40 and 41 gain the exception for Steps 35 to 38A.
    - The two commits before wiring become one: `mb-form-builder` needs the server module in the folder, not on GitHub (its section 3). This changes `mo-ui-production.md` lines 42 and 45.
124. **The access tests run before the access rules are written.** `e35-reference.md` line 20 runs Level 2, whose access tests are made from the access matrix (`ts-method.md` line 89). `e35-reference.md` line 21 adds the functions to the matrix afterwards. Fix: item 2 of the run confirms each function in the matrix before its first test. A function that is missing is a finding, shown at the gate, never added silently (fault 99).
125. **Step 32 cannot pass its own check.** `d31-reference.md` line 24 plans every shared custom component as a module, and the specification names layouts and forms (`d31-config.md` lines 46, 47 and 50). `d32-reference.md` line 18 creates no form, and line 25 then wants everything planned to exist. The stub form (`d32-config.md` lines 38 to 40) covers server functions only, not client modules, model classes or pure modules. Fix: `scaffold-spec.md` marks each entry "stub" or "form, built at Step 35". Step 32 creates and checks stubs only. The stub form gains a row for each other kind.
126. **Earlier features are tested too little and too much.** `e38-config.md` line 31 counts only the tickets of this run, so a feature or a correction never tests the finished app again. For a whole product, `e38-reference.md` line 13 runs every flow of every earlier feature in the browser for every ticket: with the 52 tickets of the earlier run, more than 1,300 repeats. Fix: at each ticket, the whole suite at Levels 0 to 2, and in the browser the flows of every feature this ticket changes or depends on, in any run, plus the test plan's critical flows. Step 41 runs every flow once before release (P7). BR-07 in the catalogue says the same.
127. **Too many pictures.** `e36-config.md` line 38 takes two widths, two colour modes and every role: up to 160 pictures for eight forms and five roles, all kept in the project library (line 44). Fix: the four views once, in the role with the most on screen. For each other role, one check that it sees only what it may, with a picture only where the screen differs or a finding needs it.
128. **Phase D has no way through when nothing is new (rule 37).** A feature that adds no module still gets the commit command (`d32-config.md` line 46), which fails with nothing to commit, and Step 33 expects a change (`d33-config.md` line 30). Fix: Step 31 says "no new structure" and lists what the feature touches. Step 32 then gives no command. Step 33 checks only that the app is level with GitHub. Step 34 runs in full and asks its gate.
129. **Every feature would list the whole app again.** `d31-reference.md` line 26 gives every existing module, function, form and theme file a verdict, in every run on an existing app. After the first run PDLF built them itself. Fix: the full list is made once, for code PDLF did not build. A feature run lists only what it changes or removes. `graphify` runs only where the app holds code beyond the files Anvil made (`d31-config.md` line 23); four of the five apps hold only starter files today.
130. **Nothing proves the common part stands alone.** `adr-common-and-trade-modules.md` lines 23 and 24 forbid a common package to import a trade one, and a common table to link to a trade table. The scanner checks only tables, from two fixed lists of names (`ts_scan.py` lines 910 to 913). Fix: Step 31 puts the ticket's mark (fault 98) on each package in `scaffold-spec.md`. The scanner settings gain two lists, common and trade packages, and take the tables' marks from `application-schema.md`. ST-15 checks imports and links from them, at Steps 34 and 37.
131. **Nothing says what a late change to the plan needs.** `d34-reference.md` line 19 corrects a fault "at its step", which may lie behind three passed gates. `e35-reference.md` line 19 sends a missing table back to Step 17. Only `d34-build-plan.md` line 36 says the structure is locked. Fix, one table in `spec-gate-procedure.md`:

| Change | What happens |
|---|---|
| The app is brought into line with an approved document | A repair. No gate is reopened. That step's checks run again, and the receipt records it |
| A private helper function inside a planned module | Free |
| A new server function in a planned module, for this ticket | Added to `scaffold-spec.md` and the access matrix, with its test. Listed on the gate block |
| A new module, table or screen, or a change to an approved document | Stop. David decides. The gates behind it are reopened by Step 1's re-run (`a01-reference.md` section 6). In a correction it becomes a feature |

132. **Evidence is changed, and the ticket is closed too soon.** `e39-reference.md` line 24 marks items cleared on Step 34's rework list, which lies in Step 34's output folder (`e39-config.md` line 32); BP line 244 forbids that. The same line closes the ticket before David answers, so a no leaves a closed ticket that did not pass. Fix: the rework and disposition lists live in `docs-local\design\{run}\`, with copies in the step folders. The ticket is closed and its items cleared after the gate.

### Faults of conflict

133. **Mgmt is held to checks for client instances.** Fix: a short "For Mgmt" table in the configurations of Steps 31, 34 and 35A:

| Item | For Mgmt |
|---|---|
| App 3 needs no code (`d34-config.md` line 50) | Not applicable. For the products it reads "no code beyond its startup module" (BP line 159) |
| Heartbeat and management token (`e35a-test-spec.md` line 20) | Tested on the receiving side |
| Exit export and data rights (`e35a-test-spec.md` line 22) | Mgmt's own daily copy (f-070) and its own retention rules |
| Client isolation (`e35a-test-spec.md` line 35) | Each instance's token reaches only its own record |
| Roles in the browser | Owner, Staff and signed out |
| Language | English screens only: `screens_english_only: true` (`ts-config.yaml` line 65) |

134. **The skills would ask, wander or change things.** By rule 44 each needs its fixed answers, in its step's skill table:

| Skill | Step | Fixed answers |
|---|---|---|
| `/cso` | 34, 35A, 37 | No second AI, no upgrade. At Step 37, compare with the recorded commit |
| `test-audit` | 35A | The ticket's tests only. Report; change nothing itself |
| `browse`, `/qa-only`, `benchmark` | 35, 36, 38 | GStack's own browser, not Aside. Actions on hosted App 1 with `TEST_` data are allowed. Reports go to the step's folder |
| `improve-codebase-architecture` | 40 | A plain Markdown report, not a web page. The ticket's code only. It does not ask which one to explore |
| `triage` | 39 | The findings files and `triage_findings` are its list. No GitHub issue is made |

135. **Checks at the wrong moment (rule 31).** `d31-reference.md` presents the plan to David (line 31) before it checks it (line 35). In Step 35, Sentinel (line 41) comes after his sign-off (line 36). No configuration or reference in Phases D and E names a secret scan (script check); only `d32-test-spec.md` line 18 counts on one. Fix: rule 31 in every step, and a secret scan before every commit command.
136. **David is asked to run what the agent runs.** `e35-config.md` line 60 and `e35-reference.md` line 15 have David start the local runtime. `ts-method.md` line 74 lets the agent run it outside its sandbox, with David's approval of the command. Fix: the agent starts and stops it. Also, `wizard` writes a program for long set-ups (its `SKILL.md`), not for one command. Fix: a plain numbered list at Stops 1 and 2; `wizard` leaves Step 35.

### Smaller faults

137. **The catalogue.** `diagnosing-bugs` is used at Step 40B (`e40b-reference.md` line 14), and SC line 102 leaves it out. `graphify` is used at Step 31 (`d31-reference.md` line 18), and SC line 34 leaves it out. `browse` is used at Step 35 after fault 123, and SC line 41 names only e36. `wizard` leaves e35 (SC line 130). Fix: correct the four lines.
138. **Missing tables.** None of the 13 configurations has a Canonical folders table or a skill table (script check). Steps 33 and 38A use no skill. The write check on `~/.gstack` is spelled out in `e36-reference.md` line 12, `e37-reference.md` line 12 and `e38-reference.md` line 12; Steps 34 and 35A use GStack skills without it. Fix as fault 89: link to `spec-artifact-handover.md` section 2.8 in all five.
139. **Rules that stand only in a build plan (rule 34).** Move each before the build plan is deleted:
    - `e35-build-plan.md` line 29: webhooks store their raw content and act once; outbound calls try again when refused for speed; each change of state has its test. Line 58: `implement` is not used, because it commits.
    - `e36-build-plan.md` line 44 (`/design-review`), `e37-build-plan.md` line 44 (`/review`) and `e38-build-plan.md` line 44 (`/qa`): not used, because they change or commit code.
    - `e36-build-plan.md` line 28: the five parts of the accessibility check.
    - `d34-build-plan.md` line 36: the structure is locked after the gate (now in the table of fault 131).
140. **Gate wording (fault 27).** `d34-config.md` line 83 and `d34-reference.md` line 31 ask "Proceed to the build loop?"; `e39-config.md` line 44 and `e39-reference.md` line 30 ask "Lock this feature and start the next?". Fix: "Pass this gate?".
141. **Wrong or missing statements.**
    - `mb-form-builder.md` line 25 takes a whole feature (fault 93), line 17 names the wrong folder for the UI production method (it is in `docs-platform\`), and line 30 wants the SRS, which no step makes. Fix: a ticket's forms; the right folder; the feature folder.
    - `e35-config.md` lines 32, 42 and 44 and `e35-reference.md` line 14 name the SRS. Fix: the feature folder (rule 39).
    - `d34-config.md` lines 89 to 96 hand over no disposition list, access matrix, threat model, test plan or `application-schema.md`, all of which Step 35 reads. Add them.
    - `e40-build-plan.md` line 18 starts from Step 34's code graph, which no output table names. The graph is made again whenever it is needed and is never kept (`b11-config.md` line 320 leaves it out of Git). Say so.
    - The ledger's `source_step` (`spec-postgres-ledger.md` line 185) does not allow `40B`. A failure there is recorded under Step 40.
142. **Fault 74's patterns in Phases D and E.**
    - The app folder: `d31-config.md` line 38; `d32-config.md` lines 32, 46, 52, 53 and 72; `d33-config.md` line 53; `d34-config.md` lines 29 and 91; `e35-config.md` lines 36, 58, 60, 66, 67 and 87; `e35a-config.md` lines 31, 37 and 57; `e36-config.md` line 31; `e37-config.md` line 29; `e38-config.md` line 29; `e40-config.md` line 30; `e40b-config.md` lines 30, 36, 42 and 61.
    - The design folder: `d31-config.md` line 32; `d34-config.md` line 35; `e35-config.md` lines 33 and 67.
    - The spec sheets' folder, `theme\assets\docs\app{n}\` (`e35-config.md` line 66, `e38-config.md` line 29), is right as it is: the number is the app's own, 5 for Mgmt.
    - Fix as fault 74.

### David's look at each screen (Q12, agreed)

143. **The look is there, but nothing holds it.** `e35-reference.md` line 28 has David open each form in Anvil. His answer is recorded nowhere, nothing says what happens when a form is not right, and a form changed later is never shown to him again. Test BR-04 (`ts-catalogue.md` line 149) already compares with "the form David approved in Anvil". Fix:
    - At Stop 1 the list names every form of the ticket, with one line on what it is for. David answers "right" or "change" for each. A shared screen reused from an earlier product is on the list too.
    - The form is not wired yet, so he judges how it looks, not what it does. He tries what it does at the gate.
    - All right: he goes on with the wiring in the same stop. Any "change": he stops there, before the wiring. The agent corrects `screens.md` and the form, and shows that form again. A shared screen follows fault 91; a new table or screen follows fault 131.
    - The answers go into the review notes (`e35-config.md` line 68), with the commit he looked at.
    - A form whose look changes later, at Step 40B or in a fix round, is marked "see again". The gate block lists it, with its picture from Step 36, and David opens it before he answers.
    - Step 39 does not offer the gate while a form of the ticket has no "right", or is marked "see again" and not listed.
    - The same holds for a correction that touches a form. A ticket without forms has no look.
    - This does not depend on Q13. If Q13 is no, his sign-off at Step 35 comes after the look.

### Inputs and outputs, for P8's chain check

As the steps stand after the fixes. Every step also writes its `steps` row, checks file and Step Receipt, and every step except 33 and 38A its BFT record. In Phase E each carries the ticket. Steps 34, 35, 37 and 38 write a `triage_findings` row. Step 34 checks the receipts of Steps 31 to 33; Step 39 those of Steps 35 to 38A.

| Step | Inputs, and who makes them | Outputs, and who reads them |
|---|---|---|
| 31 | Plan, test plan, access matrix, threat model (15, 16, 22); glossary, ADRs (16); tickets (19); screens, index (22, 26); `application-schema.md` (17); the app (18); settings template (test suite) | `scaffold-spec.md` → 32, 34, 35, 37, 40, `mb-form-builder`. Scanner settings → 32. Disposition list → 32, 34, 35 |
| 32 | `scaffold-spec.md`, settings, disposition list (31); the app | Stubs → 33, 34, 35. `tests\ts-config.yaml` → every scan. Stub list → 33, 34. Recorded commit → 33 |
| 33 | Stub list, recorded commit (32); procedure (18) | The app, level with GitHub → 34. Recorded commit → 37, for the first ticket |
| 34 | The app (33); everything from 31 and 32; `application-schema.md` (17); plan, both diagrams, access matrix, threat model (15, 16); screens, index (22, 26); tickets (19) | Audit report → David at the gate. Rework list → 35, 39. Gate `architecture-verified` → 35 |
| 35 | Ticket (19, or the entry for a correction); feature folder (scoping); `scaffold-spec.md` (31); screens (26); `application-schema.md` (17); access matrix, threat model, test plan (15, 22); user flows (19); rework and disposition lists (34, 31); diagnosis (5, 10); the app (34, or 39 of the last ticket) | Code, forms, spec sheets, tests → 35A, 40, 36, 37, 38, then 41. Access matrix, confirmed → 36, 38, 41. Review notes, with David's look → 36, 39. `TEST_` users → 36, 38 |
| 35A | Ticket, test plan, the app (35) | Added tests → 39, 41. Test audit → 39, at the gate. `pip-audit` result → 38A. Findings → 39 |
| 40 | `scaffold-spec.md` (31); the app (35A) | Scan report → 40B, and 39 for what was not done |
| 40B | Scan report (40); the app | The app, committed → 36, 37, 38 |
| 36 | The hosted app (40B); screens (26); `DESIGN.md` (20); inventory (11); access matrix; `TEST_` users (35) | Findings → 39. Pictures → 39, for a finding |
| 37 | The changes since the recorded commit (33, 39, or the entry); ticket, test plan, `scaffold-spec.md`, screens | Findings → 39 |
| 38 | The hosted app; spec sheets (35); test plan (15); user flows (19); earlier tickets of the app; `TEST_` users (35) | Findings → 39. Speed results → 39; Step 41 measures its own |
| 38A | Anvil's package report (David); `pip-audit` result (35A) | Package report → 39 |
| 39 | Every finding of 35 to 38A; label words (11); ticket; rework list (34) | Triage record → David at the gate. Closed ticket → 41. Recorded commit → 37 of the next ticket. Gate `build-verified` → 35 of the next ticket, or 41 |

### Rules the later sessions need

45. One ticket runs in one session from Step 35 to the gate in Step 39, as laid out above. Only Step 39 ends with a stop and a close-out.
46. A review runs in a helper with an empty memory. The agent that wrote the code never reviews it.
47. Nothing is reviewed or tested on hosted App 1 before it is committed.
48. A failure before the reviews (35, 35A, 40B) is corrected at once. A finding from Step 36 on waits for one fix round at Step 39.
49. The receipts of Steps 17, 18, 32, 33 and 39 record the app's commit. A correction's entry does too.
50. A long step records its last finished item in `notes_for_next_session`, and resumes after it.
51. The agent signs in to hosted App 1 only through `ts_signin.py`, and never sees a password or code.
52. The table of fault 131 decides what a change after a gate needs.
53. A correction reads the app's own documents, never those of a run it does not have.
54. No feature passes its gate until David has seen each of its screens in Anvil, as it now stands.

### Left for later sessions

- **P7:**
    - Step 41 runs every flow of every feature once in the browser (fault 126), and needs the test sign-in.
    - `f41-reference.md` lines 13 and 14 return a failure to Step 35, after every ticket is closed. Recommended: Step 41 writes one correction ticket in the same run, which goes through Steps 35 to 39.
    - `f41-config.md` line 31 reads the threat model in `design\app{n}\` (fault 74).
    - `f41-reference.md` line 10 wants one Step 39 row; there is one for each ticket.
    - A correction has no migration log entry and no test plan of its own (fault 117).
- **P8:**
    - B1 gains rules 45 to 54, the change table (fault 131) and the resume rule.
    - One building session makes and proves `ts_signin.py` before Phase E is rebuilt. If the Owner's sign-in cannot be done this way, David signs in as the Owner once for each ticket.
    - Changes outside PDLF for its list: `mo-ui-production.md`, `mb-form-builder.md`, `ts-method.md`, `ts_scan.py` and `ts-config.yaml` (fault 130), `sec-testing-independent-review.md`, tests BR-07, BR-09, SC-15 and ST-15, the skills catalogue (fault 137).

## P7 — Phase F (Steps 41 to 46) and the design of Phase G

Phase F files are in `C:\pdlf\app-factory\phase-f-ship-and-monitor\`. Fault numbers continue from P6. No run has reached Step 41, so these findings rest on the documents, the tools and the state of the apps, checked by script.

**State today:** all four App 2s and App 3s exist and hold only Anvil's starter content. All four `{slug}-deploy` repositories are empty. `mb-5-mgmt` holds only a starter form. Docker is not installed in WSL.

### Points P1 to P6 left for P7, closed

| Point | Result |
|---|---|
| Phase G is not designed (fault 2) | Designed below: Steps 47 to 52 |
| Step 41 uses the test client instance too early (fault 3) | Fault 146. The checks move to Step 52, not to 42A or 43 |
| Help videos (faults 45 and 114) | Step 41 hands the list over; Step 52 checks that each exists in English (fault 172) |
| The last gate has no receipt check (fault 47) | Fault 165 |
| The wait for Mgmt (fault 48) | The gate `production-released` alone is too early: Mgmt's platform must stand too. The wait ends when Mgmt's Step 49 is `complete`, which comes after that gate |
| Mgmt's routes (fault 51) | Fault 154. Mgmt's route leaves the client steps out |
| The baseline suite is never read (fault 53) | Fault 172. Step 41 compares with it |
| The release entry fails (fault 54) | Fault 144 |
| When App 3 enters (fault 56) | After the product's Step 41, while the product waits: Step 11 Route C, then Steps 47 and 48 |
| App 2 is never created (fault 76) | Confirmed as P4 fixed it: the App 3 run checks App 2 first. All four exist today |
| The one name of App 2 (from P4) | Fault 149. App 2 keeps its own name, for example `mb_1_fda_app2` |
| Whether App 3 or Mgmt needs its own gate | No. App 3 reaches nobody before the product's gate at Step 44. Mgmt uses the seven gates |
| Several waiting runs of one app | Fault 155 |
| Fault 74's patterns in Phase F | Fault 171 |
| Fault 77 at Steps 44 and 46 | Not present. Both ask first and complete the row afterwards (`f44-reference.md` lines 14 to 20; `f46-reference.md` lines 17 to 20). The row must be `in_progress` before David's command, because `pdlf-gate.sh` looks for it |
| Every flow once at Step 41 (fault 126) | Fault 147 |
| A failure at Step 41 (from P6) | Fault 145 |
| No migration log entry and no test plan for a correction (fault 117) | Fault 172 |
| `adr-no-staging-environment-five-app-isolation.md` against Phase G (from P2) | Keep. Phase G adds no staging environment. One wording: App 2 is named there `master_template`, which is its role, not its package name |

### Verdicts

No step needs a rebuild. The order, the two gates, the staged release and the rollback are sound. What fails is the first release, and the way back after a failure.

| Step | Verdict | Main reason |
|---|---|---|
| 41, Release readiness | Adjust, the largest | Faults 144 to 147, 160, 162, 163, 172 |
| 42, Release to App 2 | Adjust, large | Faults 148 to 152, 154 |
| 42A, Release regression | Adjust | Faults 153, 154, 157, 160, 161 |
| 43, Client instance check | Adjust | Faults 154, 157 |
| 44, Release | Adjust | Faults 154, 158, 166 |
| 45, Production check | Adjust | Faults 156, 164, 167 |
| 46, Learning | Adjust, small | Faults 165, 166, 168 |

### Faults that break the chain

144. **Step 41 refuses a Release run and miscounts a normal one (fault 54).** `f41-reference.md` line 10 reads one Step 39 row, but there is one for each ticket. Line 12 wants every ticket passed; a Release run has none. Fix: for a run with tickets, check Step 39 and the gate `build-verified` of every ticket. For a Release run (`app2-1`, `app2-2`), check that its entry row is `complete`.
145. **A failure has no way back.** `f41-reference.md` lines 13 and 14 return a failure to Step 35, after every ticket is closed. Steps 42 to 43 only stop. Fix, one rule for Steps 41 to 52:
    - Step 41 writes one correction ticket in the same run. It goes through Steps 35 to 39 and its gate. Then Step 41 runs again.
    - A failure after Step 41 does the same. The rows of Step 41 and every later step already done go back to `in_progress`, and those steps run again in order.
    - A tag is never moved. The corrected release gets the next patch number.
    - In Mgmt, David first presses `stop_release` on the failed release, because Mgmt allows one release under way for each product (`mb-5-mgmt-f-072`, `specification.md` line 22). The image is then never released again (`scope.md` line 40).
    - A Release run has no approved plan of its own. Its ticket reads the app's own documents, as a correction does (rule 53).
    - A failure in the platform or in Mgmt, not in the product: rule 62.
146. **Step 41 needs a client instance that does not exist (fault 3).** `f41-config.md` lines 40 and 41 prove the exit export and the legal documents there. `f41-test-spec.md` lines 17 to 20 want the restore drill (RL-02), rollback (RL-07), the exit (RL-08) and the outside penetration test (SC-16). Fix: all of these go to Step 52.
147. **Step 41 never opens the app.** Nothing in `f41-reference.md` runs a feature in the browser, so a later ticket can break an earlier feature unseen (fault 126). Fix: `/qa-only` runs every flow of every feature once on hosted App 1, signed in with `ts_signin.py`. It works one feature at a time and can resume (rule 38). The app is backed up before and after, as at Step 38.
148. **The backup before a release has no actor.** `f42-config.md` line 37 has every client instance back up at Step 42. Mgmt already does this for each instance as it moves it (`spec-deployment.md` line 48). Fix: remove item 1 from Step 42. RL-02's evidence comes from Step 52, and from Mgmt's record at Step 44.
149. **App 2 cannot equal App 1's tag.** `f42-config.md` line 38 pushes the tag into App 2. The two repositories have separate histories, and App 1's files carry App 1's own name. `spec-client-app-and-deploy.md` line 53 has App 3 import from `master_template`; no app has that package name. Fix:
    - The tag's complete file tree is copied over App 2's, as one new commit. Nothing is force-pushed.
    - Two lines of App 2's `anvil.yaml` keep App 2's own values: `name` and `package_name`.
    - App 3 imports from App 2's real package name, written `{app2_package}`.
    - The check: the two trees are equal except for those two lines. RL-04 and ST-10 say so.
    - The app's own code imports its own modules relatively, never by package name. The scanner checks this at Step 35 and Step 41.
    - The agent prepares the copy and the check; David commits it.
150. **App 3 receives tables only.** `f42-config.md` line 39. `spec-client-app-and-deploy.md` line 62 adds new scheduled tasks and sign-in settings. Fix: Step 42 brings all three level with App 1's tag, then the packages in `{slug}-deploy` (`requirements.txt`, the pinned `m3` and Anvil Routing). App 2, App 3 and `{slug}-deploy` each carry the release's tag. At a first release Steps 47 and 48 did this work; Step 42 only brings in what changed while the product waited.
151. **The suite cannot run on the image.** `f42-config.md` line 41 wants PR-08. `ts_local.sh` has no way to start an image, and Docker is not in WSL. Fix: a building session installs Docker Engine in WSL, with David's yes, and adds an image mode to `ts_local.sh`: it starts the image by digest with a throw-away database and test settings.
152. **At a first release there is no test client instance to move.** `f42-config.md` line 42. Mgmt refuses with `no_test_client` (`mb-5-mgmt-f-072`, `specification.md` line 68). Fix: Step 42 ends with the signed image, reported to Mgmt. New Step 51 creates or moves the test client instance.
153. **Nobody makes the test users.** `f42a-config.md` line 29 expects a `TEST_` user for each role on the test client instance. Fix: Step 51 makes them once, through the app's own invitations. `ts_signin.py` signs in there too.
154. **Mgmt's skipped steps are tested by name (fault 51).** `f42-reference.md` line 12 and `f43-reference.md` line 12 look for "an Mgmt run"; `f42-config.md` line 17, `f42a-config.md` line 17 and `f43-config.md` line 17 say "App 1 and App 5 runs". Fix: Mgmt's route does not contain Steps 42, 42A, 43 and 50 to 52. No row is written for a step outside the route. Each step depends on the step before it in the run's own route. The skip lines leave these three steps.
155. **Several finished runs may wait for one app.** Fix: only the newest is released, because its Step 41 tested everything before it. Step 1 shows the others as "released with {run}". When that run's gate `production-released` is passed, Step 44 completes their remaining rows as `skipped`, naming the release. A run with an open finding is not covered: it is finished first.
156. **The periodic checks have no owner.** `f45-reference.md` line 14 has the agent "schedule" them and names no place. RL-11 is monthly, quarterly and yearly work. Fix: Step 45 writes them into the app's security calendar in its project library, one line each with the next date. Checks that Mgmt runs by itself (restore drill, backup check) are named as Mgmt's. The rest are reminders in Mgmt (rule 63).
157. **A first release has nothing to go back to.** `f43-reference.md` line 17 gives rollback instructions and RL-07 moves to "the previous release image". Fix: at a first release Step 42 also builds two rehearsal versions, used only on the test clients (see "The first release, in order").
158. **Step 44 repeats the test stage.** `f44-config.md` line 50 moves the test client instance again. Fix: the stages at Step 44 are 10% of clients, then all. At a first release there may be no clients; the release then completes and becomes the product's current release, which New client needs.
159. **No step brings a release to the demo app.** The rule stands in `project-library-global\shared-features\shared-f-014\scope.md`, rule 9: each release reaches the demo apps at the test client stage. Fix: Step 51.

### Faults of conflict

160. **The dynamic scan is asked for twice.** `ts-catalogue.md` line 138 wants one ZAP scan of hosted App 1 for each release. `f42a-build-plan.md` line 26 and `f42a-test-spec.md` line 16 scan the image instead. Fix: ZAP at Step 41 only. Step 42A checks headers and TLS (SC-09) and runs the release part of the assessment plan.
161. **Three browsers for everything.** `f42a-reference.md` line 14 runs every feature in Chrome, Firefox and Safari. RL-06 (`ts-catalogue.md` line 166) asks that only for public pages and checkout, and `/qa-only` drives one browser. Fix: every flow in Chrome; public pages and checkout also in Firefox and in WebKit, Safari's engine, through Playwright. Mgmt has no Step 42A, so its registration pages are tested this way at Step 41.
162. **Two ways to number a release.** `f41-build-plan.md` line 25 says V1, V2. `spec-client-app-and-deploy.md` line 88 says `vMAJOR.MINOR.PATCH`. Fix: the second. The first public release is `v1.0.0`. The number follows a rule: a feature raises the middle number, a correction the last. David is not asked.
163. **Release notes in one language.** `f41-reference.md` line 17 writes them once. Mgmt refuses a release without all five (`mb-5-mgmt-f-072`, `scope.md` line 26). Fix: Step 41 writes English, French, German, Spanish and Italian, in plain text, ready for David to paste into Mgmt.
164. **The watch period is not set.** `f45-config.md` line 62 completes "when the watch period passes"; no document gives its length. Lines 38 and 39 point elsewhere for the rollback triggers. Fix: 24 hours. The table states the figures of `spec-deployment.md` section 9. The step stays `in_progress` meanwhile; David comes back the next day and the step resumes.
165. **PR-05 is missing at the last gate (fault 47).** `f46-test-spec.md` lines 12 to 17. Fix: `ts_report.py --check` on the receipts of Steps 44 and 45 before the gate.
166. **Gate wording (fault 27).** `f44-config.md` line 42 and `f44-reference.md` line 14 ask "Release to every client?", which is also wrong for Mgmt. `f46-config.md` line 51 and `f46-reference.md` line 17 ask "Close this build cycle?". Fix: "Pass this gate?", with one plain line above it saying what a yes does.
167. **Step 45 assumes clients.** Mgmt has none, and a first release has only test clients. Fix: for Mgmt, watch its status endpoint, its own error list and its scheduled tasks; RL-05 and RL-12 do not apply. For a first release, watch the test client instance.
168. **Lessons one at a time.** `f46-reference.md` line 14 presents each lesson singly. Fix: one numbered list with where each goes; David answers once, naming any he does not want.

### Smaller faults

169. **Missing tables and checks.** None of the seven configurations has a Canonical folders table. Six of the seven use skills without a skill table; Step 42's `wizard` needs one too. None scans its output for secrets. Step 41 uses GStack skills (`/cso`, `benchmark`) without the write check on `~/.gstack`. Fix as faults 32, 46 and 89.
170. **Rules that stand only in a build plan (rule 34).** Move before deletion: `/ship` is not used (`f41-build-plan.md` line 48); `/qa` is not used (`f42a-build-plan.md` line 42); `/context-save` is not used (`f46-build-plan.md` line 43).
171. **Fault 74's patterns in Phase F.** The app folder: `f41-config.md` lines 33 and 48. The design folder: `f41-config.md` line 31, `f42a-config.md` line 31, `f45-config.md` line 31. Fix as fault 74.
172. **Missing work at Step 41.** Fix, each as a line of its reference:
    - Compare the whole suite with the baseline the entry recorded (fault 53). A test that passed then and fails now is a failure of this run.
    - Hand over the list of help videos from the requirement index (fault 114) as an output file. The film pipeline makes the videos from the finished app.
    - A run with no table change writes one line in the migration log saying so. Step 42 reads it.
    - A correction uses the app's own test plan (fault 117).
    - The performance baseline of an app without public pages is its sign-in page.
    - Mgmt runs its own release tests here, against simulated suppliers: RL-13, RL-14, RL-20, RL-21 and RL-23.
173. **Wrong statements.**
    - BP line 171 moves Step 46 "to the end". It keeps its number and runs last by the route.
    - BP line 288 puts "each runner's Uplink key" in Mgmt's Vault. `spec-client-instance-hosting.md` line 152 has no Uplink key on any server; each runner has its own token.
    - `f45-build-plan.md` line 26 is a broken sentence. It goes with the build plan.
    - `f44-build-plan.md` line 30 sends the client notice. Mgmt sends it itself.
    - `f41-config.md` line 48 uses `gcp` before the tag. The app must already be clean; the command is `git pull`, the tag, and the push of the tag. The receipt records the tag and its commit.

### Phase G — the design

Folder: `C:\pdlf\app-factory\phase-g-platform-and-launch\`. File letter `g`. Six new steps, each with a configuration, a reference, a test specification, an explainer and a decision tree, as every other step.

A step's number is its name, not its place. Step 1's routes set the order.

| Step | Name | Run | How often it has work | BFT | Sentinel |
|---|---|---|---|---|---|
| 47 | Client app (App 3) | `app3` | Once per product | Light | None |
| 48 | Release image definition | `app3` | Once per product | Light | High |
| 49 | Platform of Mybizz | `mgmt`, and every later Mgmt run | Once; later only when the provisioning runner changed | Full | High |
| 50 | Platform of the product | The product's run | Once per product | Light | None |
| 51 | Test client instance | The product's run | Every release | Light | None |
| 52 | Launch conditions | The product's run | First release; small parts later | Full | None |

**No new gate.** The seven gates stay. Steps 47 to 52 end with a stop for David, as every step does.

### The order from Step 41 to launch

| Run | Steps, in order |
|---|---|
| Product, first release | 41, waits, 50, 42, 51, 42A, 43, 52, 44, 45, 46 |
| Product: feature, correction, Release run | The same. Steps 50 and 52 say "nothing to do" where that is so |
| App 3 | 11 (Route C), 47, 48. Finished |
| Mgmt: first build, feature, correction | 41, 44, 49, 45, 46 |

**The order across the suite** (SD section 3):

1. The four products are built, in number order, each to Step 41. Each then waits.
2. While a product waits, its App 3 run is done.
3. The standards audit, then Mgmt is built, published at its Step 44, and given its platform at Step 49.
4. The waiting products are released one at a time, in number order. `mb-1-fda` is first, so it proves the platform.
5. When all four are released, Mybizz opens for sale. That moment is David's.

**Step 1's dependency table, new and changed rows:**

| Step | Depends on |
|---|---|
| 47 | Step 11 of the `app3` run, and Step 41 `complete` in the product's `app1` run |
| 48 | Step 47 |
| 50 | Step 41 of the run; Step 49 `complete` in the run `mgmt` of `mb-5-mgmt`; Step 48 `complete` in the product's `app3` run |
| 42 | Step 50 |
| 51 | Step 42 |
| 42A | Step 51 |
| 43 | Step 42A |
| 52 | Step 43 |
| 44 | Step 52; for Mgmt, Step 41. No open finding for the run |
| 49 | Step 44 and the gate `production-released`, in the same Mgmt run |
| 45 | Step 44 and the gate `production-released`; for Mgmt, Step 49 |
| 46 | Step 45 |

**The wait.** Two states join the resume check. "Waiting for Mgmt": Mgmt's Step 49 is not `complete`. "Waiting for App 3": the product's Step 48 is not `complete`; Step 1 offers entry 07. Both are reported, neither is a fault.

### Step 47 — Client app (App 3)

- **Must achieve:** App 3 is exactly what every client runs: tables, one startup module, schedules and sign-in settings, with no form, no server module and no data.
- **Work, in order:**
    1. Check that App 3 depends only on App 2 (Step 11 did this) and that the sign-in settings still equal App 1's.
    2. Write App 1's table definitions, at the tag of Step 41, into App 3's `anvil.yaml`.
    3. Write the startup module. It imports the startup form from `{app2_package}` and opens it.
    4. Write the scheduled tasks: those every App 3 holds and the product's own. Each calls a background task in App 2.
    5. Write the README with the one rule: no form and no server module here.
    6. Validate the file, then David does the Resolve step in Anvil and confirms Anvil shows no fault.
- **App 2 is still empty here.** Anvil shows the missing form as a warning until Step 42. The configuration says so. The proof is the local trial image of Step 48.
- **Skills:** `anvil-yaml`, `client-modules`, `wizard`.
- **Tests:** RL-03 (tables equal App 1's), ST-10 (no code in App 3), ST-12 (sign-in settings).
- **David by hand:** the commit; the Resolve step in Anvil.

### Step 48 — Release image definition

- **Must achieve:** `{slug}-deploy` can build, check, sign and scan the product's release image, proved on this computer before anything is published.
- **It holds:**
    - `Dockerfile`, from Anvil's official App Server image, at Mybizz's one pinned version and its digest.
    - `requirements.txt`, equal to App 1's packages.
    - The start script: writes the two container keys, caps Java's memory, starts the App Server.
    - The release checks: no form or server module in App 3; no table or column removed, renamed or retyped. At a first release there is no earlier one, so the second check records "first release".
    - `release-pins.yaml`: the exact commit of `m3` and of Anvil Routing.
    - The build workflow (on a release tag) and the weekly scan workflow. Both sign or check the image, scan it, list software past its end of life, report to Mgmt and clean the registry.
    - The README: no application code, no key and no client's settings here.
- **What goes into the image:** only `anvil.yaml`, `client_code`, `server_code`, `theme` and `__init__.py` of each app. No tests, no documents, no `.git`.
- **The trial:** a local image is built with App 1's tag in App 2's place, under App 2's package name. The suite runs on it through the image mode of `ts_local.sh`. It is never published and is deleted afterwards.
- **Skills:** `tdd` for the release checks, `secure-software-engineering` for the workflow, `mb-sentinel-review`.
- **Tests:** PR-08 on the trial image; each release check is shown to stop a bad example; `gitleaks` finds no secret; every GitHub action is pinned by commit.
- **David by hand:** the commit. The report token is not needed yet: the workflow first runs at Step 42.

### Step 49 — Platform of Mybizz

- **Must achieve:** everything Mgmt needs to create and run client instances, once, for all products.
- **Work, in order.** Each is a hand action for David with `wizard` instructions; the agent checks each before the next:
    1. The provisioning runner's first version is published: David puts the version tag on `mb-5-mgmt-deploy`; its workflow signs the package.
    2. The Ubicloud database service: Germany, `standard-2`, one standby, Sunday 06:00 UK maintenance, a firewall that lets nobody in yet, and the provisioning role that can only create databases and users.
    3. The Ubicloud key and the role's password go into Mgmt's Vault.
    4. Mybizz's R2 bucket for Mgmt, with its key in the Vault.
    5. The addresses `mybizz.live/register/{product}`, `mybizz.live/r/{code}` and `connect.mybizz.live`.
    6. Paddle in its sandbox: one product and its prices for each Mybizz product.
    7. Amazon SES for Mybizz with its two alarms; Groq and Polly, with the spend limit and its alerts.
    8. UptimeRobot on Mgmt's status endpoint.
    9. The backup key pair. The private half goes into David's password manager and nowhere else.
- **Paddle's approval takes time outside Mybizz's control.** Step 41 of Mgmt reminds David to apply for it.
- **Later Mgmt runs:** if the runner changed, a new version is published and Mgmt's job "update runner" moves the servers, one at a time. Otherwise "nothing to do".
- **Skills:** `wizard`, `security-audit-methodology`, `mb-sentinel-review`.
- **Tests:** RL-16 (service, standby, maintenance window); RL-17, first part (a connection from this computer is refused); the runner package's signature verifies; each supplier answers Mgmt's own connection check; Mgmt's status endpoint is up.
- **Cost begins here:** the database service, £116.22 a month in the budget.

### Step 50 — Platform of the product

- **Must achieve:** a place for the product's client instances, joined to Mgmt.
- **Work, in order:**
    1. David creates the product's Hetzner project, its firewall and one key for that project only. The key goes into Mgmt's Vault.
    2. In Mgmt David makes the product's report token (`new_build_token`) and enters it in GitHub as the secret of `{slug}-deploy`.
    3. David presses **Add server** in Mgmt. Mgmt orders the first `CPX42`, installs it, joins it and adds its address to the database firewall.
    4. The agent checks in Mgmt that the server has joined and shows free places.
- **Later runs:** the agent checks that the server answers and has at least 2 free places. Otherwise "nothing to do".
- **Skills:** `wizard`.
- **Tests:** the server joined; its firewall allows only what the hosting specification lists; the database accepts the server and refuses this computer (RL-17).
- **Cost begins here:** one server, £69.96 a month in the budget.

### Step 51 — Test client instance

- **Must achieve:** a client instance like any client's runs the release, ready to be tested; the demo shows the same release.
- **First release:**
    1. In Mgmt David creates the test client with `create_test_client`. Mgmt's own **New client** work then makes the database, bucket, keys, address and container.
    2. David names it with `set_test_client`.
    3. The agent goes through the activation runbook line by line.
    4. `TEST_` users for every role are invited through the app itself. David registers the test Owner's second factor.
    5. The rehearsal ("The first release, in order", below).
    6. The demo app: David creates it in Anvil as a copy of App 3, sets the demo switch, its token and its address, and the sample business is loaded. For `mb-1-fda` it is Mybizz's own front desk instead: a client instance of its own, made the same way and marked as Mybizz's own.
- **Every release:** David pastes the five release notes into Mgmt and confirms the suite passed. He presses `start_test_release`. Mgmt moves the test client instance. The demo app's dependency on App 2 is set to the release's tag.
- **It is never moved by hand.** Only Mgmt creates, moves or rolls back a client instance.
- **Skills:** `wizard`, `browse`.
- **Tests:** RL-04 and RL-19 (right image, signed, by digest), RL-05; at a first release also RL-10, RL-16 (the three limits), RL-18 (locked backups) and the address behind Cloudflare.

### Step 52 — Launch conditions

- **Must achieve:** proof that a real client could be served, restored, rolled back and released from Mybizz. These are the six conditions of `spec-client-instance-hosting.md` lines 209 to 214, and the checks Step 41 could not do.
- **Work, in order.** Each ends with a smoke test:

| # | Work | Test | When |
|---|---|---|---|
| 1 | Realistic load; memory and connections recorded | Condition 2 | First release |
| 2 | The database connection is cut; the app reconnects by itself | RL-15 | First release |
| 3 | A Ubicloud failover | RL-15, condition 5 | First product only |
| 4 | A backup restored completely in a drill | RL-02 | First release |
| 5 | The exit export, complete and usable | RL-08 | First release, and each table change |
| 6 | The legal documents system, `shared-f-026` section 12 | Its acceptance tests | First release, and when a legal document changed |
| 7 | The incident drill | RL-22 | First release |
| 8 | **Rebuild server** | Condition 3 | First release |
| 9 | **Rebuild** into a second database service | Condition 3 | First product only |
| 10 | The rehearsal client leaves: export, then removal of everything | RL-08, and Mgmt's removal test | First product only |
| 11 | Every video on Step 41's list exists in English | Fault 45 | Every release |
| 12 | The opening list, below | SC-16 | Last of the four products |

- **Rollback (RL-07, condition 4)** was proved at Step 51. Step 52 checks its record.
- **Item 9 costs a second database service for a few days.** The step tells David before it starts, and reminds him to remove the old one after.
- **Items 3 and 9 touch every client of Mybizz,** so they run only while no client pays (rule 66).
- **After items 8 and 9** the agent runs the quick smoke test and checks the heartbeat again, so that Step 43's result still holds at the gate.
- **Skills:** `wizard`, `security-audit-methodology`, `/qa-only`, `diagnosing-bugs` on a failure.
- **David by hand:** every action in Mgmt and Ubicloud. The backup private key at item 8, typed by David into Mgmt only.

**The opening list** (once, in the fourth product's Step 52):

1. The outside penetration test covers Mgmt and all four products, with no critical or high issue open (SC-16; Q16).
2. Paddle moves from its sandbox to live. David makes one real payment and refunds it.
3. The registration switch of each product is ready. David opens it when he wants to start selling.

Items 2 and 3 may be done after Step 44 of the fourth product. Step 46 of that run does not close until both are done or David has put a date on them in Mgmt's `planned-work` folder.

### The first release, in order

This settles how a first release is moved, tested and rolled back when nothing came before it. **Step 42** builds three images from the same commits. Only the version number in them differs.

1. **Step 42:** `v1.0.0` is built, scanned, signed and passes the whole suite. Then `v0.9.1`, then `v0.9.0`. The last one reported is the one Mgmt uses for the test client.
2. **Step 51:** Mgmt creates the test client instance from `v0.9.0`.
3. **Step 51:** David runs `v0.9.0` through Mgmt's release stages. It completes and is now the current release.
4. **Step 51, first product only:** the **rehearsal client** registers through the real registration page and pays in Paddle's sandbox. Mgmt creates its instance by itself.
5. **Step 51:** David releases `v0.9.1`: test client, then 10%, then all. He rolls it back. Every instance is on `v0.9.0` again, with no data lost (RL-07).
6. **Step 51:** David presses `start_test_release` for `v1.0.0`. The test client instance runs it.
7. **Steps 42A, 43 and 52** test `v1.0.0`.
8. **Step 44:** the gate. David presses `start_rollout`. `v1.0.0` completes and becomes the current release.

- Mgmt asks for release notes and a confirmed suite for every release. A rehearsal version's note is one line in each language. The suite's result on `v1.0.0` stands for it, because the commits are the same.
- The rehearsal versions reach only the test client and the rehearsal client. No public registration is open, so the gate at Step 44 still stands before every real client.
- `v0.9.1` is rolled back for good. Mgmt never releases it again, which is right.
- A second or later product does the same without the rehearsal client.

### What Mgmt's scope must gain

The design needs six things that no Mgmt feature holds. They go into Mgmt's scope at SD stage 6, before Mgmt enters PDLF. No Mgmt file was changed.

174. **The provisioning runner has no home.** `mb-5-mgmt-f-074` designs it, but no document names a repository for its code, the server's start-up script or the Caddy settings. Fix: a new repository, `mb-5-mgmt-deploy`, created by David at Mgmt's Step 11. A ticket of f-074 builds it in Mgmt's Phase E, tested with Docker in WSL. Its workflow publishes a signed package, which the start-up script checks before it installs. The runner's list of jobs gains "update runner".
175. **A client can only be made by a payment.** `mb-5-mgmt-f-070`, `specification.md` line 14: `create_client` runs on Paddle's `subscription.activated`. Fix: `create_test_client(product, kind)`, for the Mgmt Owner with a fresh second factor. The kind is `test` or `own` (Mybizz's own front desk). It has no Paddle customer. Billing and `reconcile_billing` leave it out. Then the normal New client work runs.
176. **Registration cannot be closed.** Fix: a switch for each product in f-003: closed, rehearsal (only through a private link) or open. It starts closed.
177. **The first release's edge cases.** Fix in f-072: "latest" means the last image reported; a stage with no client instance passes at once.
178. **Several test clients share one domain (Q15).** Mgmt must find the Cloudflare zone of an address such as `test-subs.{domain}`. Fix: f-071 takes the zone from the longest matching name.
179. **Nobody reminds David of the periodic checks (fault 156).** Fix: Mgmt's reminders (f-081) take RL-11's dates for each product.

### Settled faults

| Fault | How it is settled |
|---|---|
| 1, 2 | Phase G is designed: Steps 47 to 52, none of which waits for a later decision |
| 3 | Step 41 uses no client instance. Everything that needs one is at Step 51 or later |
| 48 | A product waits after Step 41 until Mgmt's Step 49 is `complete` |
| 54 | A Release run starts at Step 41 from its entry row, and can be repeated |
| 76 | The App 3 run makes sure App 2 exists. Step 42 fills it |
| The first test client instance | Created by Mgmt from `v0.9.0` at Step 51, and moved to `v1.0.0` by Mgmt's `start_test_release` |

### Inputs and outputs, for P8's chain check

As the steps stand after the fixes. Every step also writes its `steps` row, checks file, BFT record and Step Receipt. The Sentinel steps write a `triage_findings` row. Step 44 checks the receipts of every step from 41 on; Step 46 those of 44 and 45 (and 49 for Mgmt).

| Step | Inputs, and who makes them | Outputs, and who reads them |
|---|---|---|
| 41 | Closed tickets and gates (39), or the entry row (Release run); the app (39); test plan, access matrix, threat model (15, 22; 35); user flows (19); requirement index with videos (22); baseline suite (entries 04, 05, 09, 10); migration log (17); package list (38A); `ts_signin.py` and `TEST_` users (test suite; 35) | Readiness report → David, 44. Tag and commit → 42, 47, 48; for Mgmt 44. Release notes, five languages → 51; for Mgmt 44. Performance baseline → 45. Migration plan → 42. Video list → 52 and the film pipeline. Correction ticket, on a failure → 35 |
| 47 | App 1 at its tag (41); App 3 with its settings (11); App 2 (exists, 11); architecture reference (project library); specification of App 3 | App 3 → 48, 42. `{app2_package}` in the startup module → 42 |
| 48 | App 3 (47); App 1 at its tag (41); image mode of `ts_local.sh` and Docker (test suite); the empty repository (11) | `{slug}-deploy` → 42. Trial results → David |
| 49 | Mgmt, published (44); the runner's code (Mgmt's 35 to 39); Mgmt's `planned-work` notes | Runner package → 50. Database service, keys, Paddle sandbox, addresses → 50, 51, 52. Platform record → 45, and each product's 50. Step 49 `complete` → ends the wait |
| 50 | Platform record (49); Mgmt | Server → 51. Report token → 42. Product platform record → 51, 52 |
| 42 | Tag, migration plan (41); App 3 (47); `{slug}-deploy` (48); report token (50) | App 2, App 3 and `{slug}-deploy`, tagged. Image record: versions, digests, scan, signature, suite on the image → 51, 44. Image report → Mgmt |
| 51 | Image record (42); release notes (41); server (50); runbook | Test client instance and its `TEST_` users → 42A, 43, 52. Client record: address, runbook results, rehearsal results → 52, 44. Demo app → prospects |
| 42A | Test client instance and users (51); test plan, user flows (15, 19); release part of the assessment plan (15) | Regression findings → 44; a failure → 41 |
| 43 | Test client instance (51); its heartbeat (Mgmt) | Smoke result → 44, where David confirms it in Mgmt. Health baseline → 45 |
| 52 | Test client instance (51); client record (51); video list (41); platform records (49, 50) | Launch record → 44, and the opening list → 46 of the last product |
| 44 | Receipts and results of 41 to 52 in the route; open findings | Gate `production-released` → 45, 49. Release record → 45. Current release → New client in Mgmt. For Mgmt: the published version |
| 45 | Release record (44); baselines (41, 43); assessment plan (15); for Mgmt the platform record (49) | Production report → 46. Periodic check dates → Mgmt's reminders |
| 46 | The run's ledger rows and receipts; production report (45); for a first release also the receipts of the `app3` run | Lessons → their sources, GBrain. Gate `released` → closes the run |

### Rules the later sessions need

55. A step outside a run's route gets no row. Mgmt's route has no Step 42, 42A, 43, 50, 51 or 52.
56. A step's number is its name. Only the routes in Step 1's configuration set the order.
57. A product waits after Step 41 until Mgmt's Step 49 and its own App 3 run are complete.
58. App 2 equals App 1's tag except for its own `name` and `package_name`. App 3 always imports from `{app2_package}`.
59. Only Mgmt creates, moves, rolls back or removes a client instance, the test client included.
60. Work that belongs only to a first release completes later with "nothing to do" (rule 37).
61. Release numbers are `vMAJOR.MINOR.PATCH`. A tag is never moved or used twice. `v0.9.x` is for rehearsal only.
62. A fault found in Mgmt or the platform during a product's release is a correction of Mgmt (entry 10). The product's row is `blocked` and names that run. It resumes when that run's Step 45 is complete.
63. Periodic checks live in Mgmt's reminders. PDLF hands over the dates and does not wait for them.
64. An image is proved on this computer before one is published.
65. Every key and password is typed by David, straight into Mgmt's Vault, GitHub or his password manager. The agent never sees one and never asks for one.
66. No test that touches every client of Mybizz (failover, Rebuild) runs once a client pays, except to deal with a real emergency.
67. "Released" means a product may be sold. "Open" means its registration is open. Only David opens it.
68. Every step that costs money says so, in pounds, before it starts.

### Left for P8

- **The chain:** the table above joins those of P3 to P6. P7 checked the order of Steps 41 to 52 for a product and for Mgmt from this table; P8 checks it against the real step files. Two outputs leave PDLF on purpose: the video list (film pipeline) and the check dates (Mgmt).
- **B1 gains** rules 55 to 68, the routes and dependency rows above, the two waiting states and the failure rule of fault 145.
- **A building session for the tools, before Phase F and G are built:** Docker Engine, the signing and scanning tools and the Firefox and WebKit browsers in WSL, each with David's yes; the image mode of `ts_local.sh`.
- **Ledger and Sentinel, one change together:** `source_step` gains `42`, `47`, `48`, `49`, `50`, `51` and `52`. Sentinel's table gains 48 and 49 at High.
- **The skills catalogue:** the PDLF steps of `anvil-yaml`, `client-modules`, `wizard`, `tdd`, `browse`, `secure-software-engineering`, `security-audit-methodology`, `diagnosing-bugs` and `mb-sentinel-review` gain the new steps.
- **Changes outside PDLF:**
    - `spec-client-app-and-deploy.md` line 53 and `adr-client-instance-architecture.md` line 44: `{app2_package}` in place of `master_template`.
    - `spec-deployment.md` lines 48 to 55: the order of Steps 42 and 51, and the rehearsal versions.
    - `spec-client-activation-runbook.md`: the test client is created without a payment.
    - `ts-catalogue.md`: RL-04 and ST-10 (the two lines of App 2), RL-07 (the rehearsal versions).
- **BP:** the Phase G entry (lines 281 to 290) takes this design; lines 171 and 288 as fault 173.
- **Mgmt's scope:** faults 174 to 179, at SD stage 6. The building list must name them, because Mgmt cannot enter PDLF without them.
- **Q13 to Q16** are agreed. Their decisions are in `rebuild-pdlf.md`.

## P8 — The whole chain, and what it still lacked

Fault numbers continue from P7. The chain was checked by a script that holds every step's inputs and outputs as P3 to P7 corrected them, compared with the 43 real configurations, and walks each route from its entry to its last step. The live ledger was read with read-only queries.

### Result of the chain check

"Missing" counts an input that no earlier step of the route, no finished run of the app and no named outside source makes, once the faults below are fixed.

| Route | Steps | Missing before P8 | Missing after |
|---|---|---|---|
| New product, no context (02) | 11 to 34, tickets, 41, 50, 42, 51, 42A, 43, 52, 44 to 46 | Feature folders (fault 182) | None |
| Product with context (03): the four products | The same | `TEST_` users at Step 41 (fault 184) | None |
| Feature or update as a feature, App 1 (04, 05) | 12 to 34, tickets, then as above | Feature folders (182); the plans of features added earlier (180); `TEST_` users (184) | None |
| Correction, App 1 (05) | Tickets, 41, then as above | The app's requirement index and test plans at Steps 38 to 42A (180); `TEST_` users (184) | None |
| Release run (06) | 41, then as above | The same as a correction, and a commit to compare with (180) | None |
| App 3 (07) | 11, 47, 48 | None | None |
| Mgmt, first entry (08) | 11 to 34, tickets, 41, 44, 49, 45, 46 | A step that can build code outside the app (186); `TEST_` users (184) | None |
| Feature or correction for Mgmt (09, 10) | As App 1's, with Mgmt's last steps | As App 1's; a safe place to test (198) | None |

**Outputs no later step of the route reads, each with its purpose:** the checks file, BFT record and Step Receipt of every step (Step 46 and the gate steps read them); gate rows (the next step's start check); the `projects` row, health check and PR-09 evidence (the entry's or step's own proof); the concept check, finding outcomes, audit report, triage record and trial results (David, at the gate or stop); the schema difference list (David's instructions); the global-move proposal (David, fault 83); added tests (the whole suite, run at 39 and 41); App 2 (inside the release image); the demo app (prospects); the periodic check dates (Mgmt's reminders); the video list (the film pipeline, and Step 52 or 44); lessons (their sources and GBrain).

### Contradictions between sessions, settled

| Point | Said by | Settled |
|---|---|---|
| When the wait for Mgmt ends | Fault 48: gate `production-released` of Mgmt. Rule 57: Mgmt's Step 49 | Rule 57. Step 50, not Step 42, is the first step that waits |
| Where the client instance checks of Step 41 go | Fault 3: Step 42A or 43. Fault 146: Step 52 | Step 52 |
| Mgmt's client steps | Fault 51: recorded `skipped`. Fault 154 and rule 55: not in the route, no row | Rule 55 |
| Name of the correction route | Step 1: `update`. Fault 52: a correction starts at 35 | The route is named `correction`. An update that changes what the app does takes the route `feature`. The fields `start_step` and `fault` of the entry record go |
| Rows set back after a failure | Fault 121: `pending`. Fault 145: `in_progress` | `pending`, everywhere. Only the step now being worked on is `in_progress` |
| Who ends with a stop | Rule 26: every step. Rule 45: Steps 35 to 38A go on | Rule 45 is the one exception |
| A failure at Step 40B | Fault 141: recorded under Step 40, because the ledger refuses `40B` | The ledger gains `40B` (fault 190). It is recorded under 40B |
| Release number | "The First Release" names `v1.0.0` | "The release's tag", as Step 41 set it (fault 193) |
| Where shared rules on failure live | Fault 145 gives the rule for Steps 41 to 52, but no home | `spec-execution-discipline.md`. The steps link to it |

### Faults that break the chain

180. **A later run cannot find the plans of features added after launch.** The plan, test plan and requirement index are written per run (`design\{run}\`). A later run reads only those of the app's first run (`b12-config.md` line 48, `b14-config.md` line 42, `b15-config.md` line 42; faults 117 and 172 for a correction). Everything added by an earlier feature run is missed. A Release run also has no commit to compare a ticket with. Fix: Step 1's configuration defines **the app's documents** once, and every step that reads "the app's plan", "test plan" or "index" links to it:
    - Single files, always current: access matrix and threat model in `design\{app-run}\`; `scaffold-spec.md`, `application-schema.md`, `user-flows.md`, `DESIGN.md`, `GLOSSARY.md`, the ADRs, the migration log.
    - Files per run: `design-doc.md`, `test-plan.md` and `requirement-index.md` in `design\{app-run}\` and in `design\{run}\` of every feature run of the app that is finished to Step 41, read in the order those runs were finished. Where two disagree, the later one is right.
    - Steps 12, 14, 15, 38, 41 and 42A read them all. A correction's ticket reads the one of the feature the fault is in.
    - Every entry on an app that has code (04, 05, 06, 09, 10) records the app's commit in the entry record, as `start_commit`.
181. **Two runs could change one app while it is being released.** Fault 55 lets a new run start once the first one waits. When the waiting run is released and fails, its correction ticket is built on an app that already holds half of the next feature. Fix: a run is **active** from its entry to Step 41, and again from the start of Step 50 (for Mgmt, Step 44) to the end of Step 46. An app has one active run at a time. Only a waiting run is not active. Step 1 refuses a new entry while a run is active, and does not start Step 50 while another run of the app is active. The App 3 run and the runs of other apps do not count.
182. **Nobody writes the feature folder of a new feature.** Steps 17, 19, 22, 35 and 41 read the feature folders (rule 39). For the five applications the scoping operation wrote them. For a brand-new application (02) or a feature added later (04, 05, 09, 10), no step does: `docstd-feature-scoping.md` section 2 leaves only `screens.md` and tickets to PDLF. Fix:
    - Step 12 asks David one thing: which products use the feature. That settles its home: shared, this project's own, or an adaptation (`docstd-feature-organisation.md` section 2).
    - Step 15, once the plan is reviewed and before Sentinel, gives the feature its row and number in the feature register and writes `readme.md`, `scope.md`, `specification.md` and `tests.md` from the reviewed plan, to `docstd-feature-scoping.md` section 4. Step 17 writes `schema.md`, as it does today.
    - Where the folder already exists, Step 15 only corrects it to agree with the plan.
    - David approves the folder with the plan at Step 15. Step 16 brings its words into line with the glossary, with the other documents (fault 81).
    - DC-08 gains: every feature in the plan has a register row and a complete folder.
    - `docstd-feature-scoping.md` section 2 says that PDLF Step 15 does this for a feature that enters PDLF unscoped.
183. **The tone of shared screens has no home.** Fault 91 has Step 20 of a later product take over "the tone already recorded". No input names where. Fix: `shared-features\shared-f-010\specification.md` gains a section "Tone of text on shared screens". The first product's Step 20 writes it, with David's yes to `DESIGN.md`. Every later Step 20 reads it as an input and repeats it in its own `DESIGN.md`.
184. **Step 41 and a fix round have no test users.** Step 38 removes the `TEST_` users (fault 120), but Step 41 signs in, and a fix round at Step 39 runs Steps 36 and 38 again. Fix: Step 41 makes its own users with `ts_signin.py` and removes them at its end. A fix round makes them again before Step 36, and Step 38 removes them again. Both are proved by IN-18.
185. **David cannot sign in at the gate.** At Step 39 David tries the feature in the browser (Q13). The `TEST_` users are gone by then, their passwords are never shown, and every sign-in needs a second factor. No step gives him a user. Fix:
    - When the sign-in ticket reaches its gate, Step 39 gives David a numbered list to make his own accounts on hosted App 1: first an Owner with his own passkey, then one account for each other role, invited through the app itself.
    - These are his, are never named `TEST_`, and stay. `ts_signin.py`, IN-18 and every clean-up leave them alone. They never reach App 2, App 3 or a client, because a release carries no data.
    - The gate block says as which role he tries each action. Until the sign-in ticket has passed, he tries signed out.
186. **No step can build code outside the app.** Fault 174 has a ticket of f-074 build the provisioning runner, the server's start-up script and the Caddy settings in the repository `mb-5-mgmt-deploy`. Steps 31 to 39 know only the Anvil app: its folder, its forms, its hosted address. Fix, one short table, "A ticket outside the app", in the configuration of each step it changes:

| Step | For a ticket of `mb-5-mgmt-deploy` |
|---|---|
| 11 | Mgmt's first entry: David creates the empty repository, and it is registered beside the others |
| 31 | `scaffold-spec.md` names each file of the repository under its own heading, marked "outside the app" |
| 32, 33, 34 | No stub. Step 34 checks that the files named cover f-074's design |
| 35 | Works in that repository. Levels 0 and 1 as usual; in place of Levels 2 and 3, the runner's jobs run against Docker on this computer. No form, no wiring. Stop 1 is the commit only |
| 35A, 40, 40B, 37 | As usual, on that repository |
| 36, 38A | `skipped`: no screen, no Anvil package |
| 38 | Every job of the runner, its refusals included, runs once more from the committed code. No browser |
| 39 | As usual. David's part at the gate is the list of jobs and their results |
| 41 | The whole suite includes that repository's tests. It gets no tag here: Step 49 publishes its first version |

187. **A failure after the release has no way back.** Fault 145 sets the rows of Step 41 and later back, but at Step 45 or 46 the gate `production-released` is already passed, and `pdlf-gate.sh` refuses to pass a gate twice. Fix: the rule of fault 145 gains two lines:
    - A failure found after the gate: first the rollback (for clients through Mgmt; for Mgmt itself, David publishes the earlier tag in Anvil). Then David reopens the gate with `bash /mnt/c/mybizz/scripts/pdlf-gate.sh reopen {slug} production-released {run} "{reason}"`, and the correction ticket runs. Step 44 asks the gate again.
    - Work that belongs only to a first release and has passed (the rehearsal of Step 51, items of Step 52) is not repeated, unless the correction touched it.
188. **Two outputs of Mgmt's Step 41 have no reader.** Mgmt's route has no Step 42 or 52, so nobody reads its migration plan, and nobody checks that its help videos exist. Mgmt does have help videos (register, f-006.3, adapted). Fix: for Mgmt, Step 44 reads both before the gate: every video on the list exists in English, and every table change is an addition.
189. **No tool makes a realistic load.** Step 52 item 1 (condition 2 of `spec-client-instance-hosting.md` section 10) needs one; none of the installed tools or the test suite has it. Fix: one small tool, `ts_load.py`, built on Playwright: it opens a set number of signed-in browser sessions on the test client instance, runs the app's critical flows for a set time, and writes response times and errors as JUnit XML. It refuses any address that is not the test client instance or the local runtime. Memory and connections are read in Mgmt. The hosting specification's figures decide the pass.
190. **The ledger refuses findings of the new steps.** The live check allows `11, 12, 14 to 17, 19 to 21, 34 to 40, 41, 42A, 43 to 46`. Fix, one change by David: add `40B`, `42`, `47`, `48`, `49`, `50`, `51` and `52`. `spec-postgres-ledger.md` lists them once it is done. The command is in `for-david.md`. No other column or table changes: `mode` always receives `full`, and the empty `isc` table stays unused.
191. **A brand-new project is unknown to the close-out.** `mb-project-docs.md` lines 39 to 45 and `mb-close-out.md` line 33 name the projects one by one, and `mb-project-docs` stops for any other. `b11-reference.md` line 62 has a new library added to `mb-doc-check.sources` and `commit-all.sh`, but not to these two. Fix: the same item gives the lines for both skills as well. None of the five projects is affected once fault 69 is closed.
198. **Once Mgmt is live, PDLF would test on the live system.** The reason PDLF has no staging is that App 1 reaches no user (`no-staging-environment-five-app-isolation.md` lines 28 to 32). Mgmt is one app with one database, so this does not hold for it. A feature or correction for Mgmt after launch would make `TEST_` users in the live client records, and Step 38 would press every button, among them **Release**, **Rebuild** and **Remove**, against real clients. Fix, without a staging environment:
    - Once the gate `production-released` has passed for the run `mgmt`, everything Steps 35, 36, 38, 39 and 41 do "on hosted App 1" is done for Mgmt on the local runtime: the whole app in the browser at `http://localhost:3030`, on an empty database, with simulated suppliers and a simulated runner. David tries the feature there too, and the agent starts it for him.
    - Hosted Mgmt then gets only what Step 44 and Step 45 do: publish, then watch, and a smoke test that reads and changes nothing.
    - A commit to `master` does not reach the live Mgmt, because Anvil serves the version David publishes at Step 44. Step 44's instructions set Mgmt's environment to a published version, not to `master`.
    - Tables: additions only (rule 43). An added table or column does not disturb the version that is live.
    - For Mgmt's first build nothing changes: hosted Mgmt is not live before that gate.
    - One home: `ts-method.md` section 3. The ADR names it as the one exception to "App 1 only".

### Smaller faults

192. **A stray folder.** `app-factory\phase-c-design-and-plan\app-factory\` holds empty folders and no file. No decision names its removal, so David is asked (`for-david.md`).
193. **The first public release is not always `v1.0.0`.** A feature finished while the product waits raises the number, and a failure adds a correction. "The first release, in order" fixes the number. Fix: read `v1.0.0` there as "the release's tag". The rehearsal versions stay `v0.9.0` and `v0.9.1`.
194. **The test rules still ask David before a test is changed.** `ts-method.md` rule 6 and PR-07 want his recorded approval; Q14 lets Claude strengthen, merge or remove a weak or duplicate test. Fix: no test is ever made easier to pass. A test that is strengthened, merged or removed as a duplicate is listed on the gate block, and David's yes at that gate is the recorded approval.
195. **A second pass overwrites the first pass's evidence.** Steps 35 to 38A in a fix round, and Steps 41 to 52 after a failure, write files with the same names. BP line 244 forbids changing evidence, and `ts_report.py` counts every file with the step's prefix, in subfolders too (line 80), so an old failure would be counted again. Fix: before a second pass, the step's evidence files of the earlier pass, its receipt included, move to `round-{n}\` inside the step's output folder. `ts_report.py` leaves out every folder named `round-*`. A findings file is the exception: it stays and gains a section for each round (fault 121).
196. **A ticket named after a part would be refused at its gate.** Fault 93 puts the part in the file name, and parts are written with a point (`f-003.1`). `pdlf-gate.sh` allows only small letters, digits and hyphens. Fix: the part is written with a hyphen: `{nn}-f-003-1-{name}.md`.
197. **A corrected skill does not run until its installed copy is refreshed.** The skills run from `~/.config/opencode/skills/{name}/SKILL.md`. `commit-all.sh` (its part "Upkeep") puts the text of each `C:\mybizz\{name}\{name}.md` into the installed file and keeps that file's own front matter; it copies `pdlf-init` whole. So the text is refreshed when David runs it, but the front matter (`name`, `description`) never is, and a source must never be copied whole over an installed `mb-*` skill. Fix: a session changes the source. Where the `description` is no longer true, as for `mb-form-builder` ("one feature's forms"), it corrects the front matter of the installed file as well.

### Step 1 after all fixes

The one text for Step 1's configuration. Every other step relies on these names.

**Names**

| Name | Value |
|---|---|
| `{app}` | The app's folder and repository: `{slug}-app1`, `{slug}-app3`, or `mb-5-mgmt` |
| `{app-run}` | The app's own run: `app1`, or `mgmt` for Mgmt |
| `{run}` | `app1`, `app3`, `mgmt`, `app2-1`, `app2-2` and so on for Release runs, or the short name of a feature or correction |
| `{ticket}` | The ticket's file name without `.md`: `{nn}-f-nnn-{name}`, or `{nn}-f-nnn-{part}-{name}` |
| `{app2_package}` | App 2's own package name |
| The app's documents | As fault 180 defines them |

**Entries**

| Entry | Name | App | Run | Route |
|---|---|---|---|---|
| 02 | `new-app-no-context` | 1 | `app1` | `application` |
| 03 | `new-app-with-context` | 1 | `app1` | `application` |
| 04 | `add-feature-main-app` | 1 | Feature slug | `feature` |
| 05 | `update-main-app` | 1 | Update slug | `feature`, or `correction` |
| 06 | `compile-master-template` | 2 | `app2-{n}` | `release` |
| 07 | `create-client-template` | 3 | `app3` | `client-template` |
| 08 | `create-management-app` | 5 | `mgmt` | `management-app` |
| 09 | `add-feature-management-app` | 5 | Feature slug | `feature` |
| 10 | `update-management-app` | 5 | Update slug | `feature`, or `correction` |

**Routes**

| Part | Steps, in order |
|---|---|
| Design | 12, 14, 15, 16 (gate `domain-locked`), 17, 18, 19, 20, 21 (gate `concept-locked`), 22, 23, 26 (gate `screens-approved`), 31, 32, 33, 34 (gate `architecture-verified`) |
| Tickets | For each ticket in build order: 35, 35A, 40, 40B, 36, 37, 38, 38A, 39 (gate `build-verified`) |
| Product release | 41, the wait, 50, 42, 51, 42A, 43, 52, 44 (gate `production-released`), 45, 46 (gate `released`) |
| Mgmt release | 41, 44 (gate `production-released`), 49, 45, 46 (gate `released`) |

| Route | Its parts |
|---|---|
| `application` | 11, Design, Tickets, Product release |
| `management-app` | 11, Design, Tickets, Mgmt release |
| `feature` | Design, Tickets, then the release part of its app |
| `correction` | Tickets, with one ticket, then the release part of its app |
| `release` | Product release |
| `client-template` | 11, 47, 48 |

**Entry record.** The fields are `entry_point`, `route`, `app_number`, `run`, `statement`, `ticket` (a correction's), `start_commit` (entries 04, 05, 06, 09, 10), `existing_apps`, `library_documents` and `reference_platform`.

**Conditions of the entries, checked in the ledger**

| Entry | Condition |
|---|---|
| 04, 05, 06 | The run `app1` has Step 41 `complete`; no active run of App 1 |
| 07 | The run `app1` has Step 41 `complete` |
| 08, first | The `app1` run of each of the four products has Step 41 `complete`; David confirms the audit is done and Mgmt's scope adjusted |
| 09, 10 | The run `mgmt` has Step 41 `complete`; no active run of Mgmt |

**Dependencies.** Steps 12 to 40B as today, with the names above; Step 35 as fault 117; Steps 41 to 52 as "The order from Step 41 to launch". For a `correction`, Step 35 depends on the entry row. For a `release` run, Step 41 depends on the entry row.

**The resume check**

| State of a run | What Step 1 does |
|---|---|
| Its name holds `-retired-` | Never offered |
| Its entry row is not `complete` | Offers the entry again |
| Waiting for Mgmt: Step 41 `complete`, Mgmt's Step 49 not | Reports it, offers nothing |
| Waiting for App 3: Step 41 and Mgmt's Step 49 `complete`, the product's Step 48 not | Reports it, and offers entry 07 |
| Waiting, and a newer run of the same app also waits | Reports "released with {newer run}" (fault 155) |
| Waiting, and another run of the app is active | Reports which run must finish first (fault 181) |
| Between Steps 35 and 39 | Continues at the first ticket without `build-verified`, by the table "Where a stopped run resumes" |
| A step that works by feature (19, 21, 22, 23, 26, 41) is `in_progress` | Continues at the first unfinished feature |
| Another step is `in_progress` or `pending` | Offers that step from its beginning; files already there are checked, not made again |
| A step is `blocked` | Presents its blocker; David decides |
| Every step of the route is `complete` or `skipped` | Finished: not offered |

### Rules the building sessions need

69. "The app's documents" means the set fault 180 defines. No step reads only the first run's plan.
70. An app has one active run: from its entry to Step 41, and from Step 50 (Mgmt: Step 44) to Step 46.
71. No feature reaches Step 17 without a register row and a complete feature folder.
72. Rows set back for another pass are `pending`. The earlier pass's evidence moves to `round-{n}\`.
73. Once Mgmt is live, it is tested only on the local runtime.
74. A skill is changed at its source. `commit-all.sh` refreshes the installed text. An installed `mb-*` file's front matter is corrected by hand, and is never overwritten by the source's.
75. The agent makes and removes its own `TEST_` users in each step that signs in, and never touches David's own accounts.
