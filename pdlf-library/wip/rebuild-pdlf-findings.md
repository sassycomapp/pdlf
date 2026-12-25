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

| No. | Question | Recommended answer | Why the documents do not settle it |
|---|---|---|---|
| Q1 | Does each product stop before release (Step 42) and wait until Mgmt is built? | Yes. Each product runs to the end of its build and its release readiness check. Once Mgmt is built, each product is released. | Searched GBrain, SD, DEC and `spec-deployment.md`. SD section 3 builds Mgmt after the four products. Steps 42 to 44 need Mgmt running. No document says what a product does in between. |
| Q2 | May the step "module" files be dropped? | Yes. All 43 are empty, and PDLF already runs from each step's settings and reference files. A module would be a second copy of the same facts. | BP line 181 wants modules. `finish-pdlf.md` says their design is still to be settled with David. |
| Q3 | May `app-factory-explainer.md` be deleted? | Yes. It is a word-for-word copy of `pdlf-explainer.md`. Nothing is lost. | Any removal needs David's own approval. |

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
| `app-factory-explainer.md` | Remove, if David agrees (Q3) | Identical to `pdlf-explainer.md` except its `doc-id` |
| `pdlf-step-list.md` | Adjust | Follows the order chosen under faults 1 and 2 |
| `pdlf-testing-explainer.md` | Adjust | Faults 18 and 19 |
| `skills-catalog.md` | Adjust | Faults 20 to 23 |
| `repo-organization.md` | Keep | No fault that affects PDLF |
| `projects-explainer.md` | Adjust | Fault 24 |
| `projects-config.md`, `projects-reference.md`, `projects-learnings.md` | Keep | No fault that affects PDLF |

### Faults that break the chain

1. **Release needs Mgmt before Mgmt exists.** `f42-config.md` line 42 has Mgmt move the test client instance; `f43-config.md` line 29 reads its heartbeat in Mgmt; `f44-reference.md` line 17 uses Mgmt's Release action. But BP line 153, `a08-build-plan.md` line 14 and SD lines 38 to 40 build Mgmt only after the four products. `a08-build-plan.md` also wants the four products "shown healthy" first, which only Mgmt can show. Fix follows Q1; Step 8's condition becomes "the four products are built".
2. **Phase G is not designed, and Step 42 needs what it builds.** BP lines 171 and 281 and EX line 82 build App 3, the release image definition and the test client instance in Phase G, after Step 46. App 3's own route is "11, then Phase G" (`a01-config.md` line 76). `f42-config.md` lines 31 to 42 already need all three. Verdict for Phase G: **New**. Fix: P7 designs its steps and places the set-up of all three ahead of Step 42. No planning session lists Phase G today, so it is added to P7.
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
15. **EX line 18:** says the modules are what runs. `pdlf-init` item 3 runs the config, reference and test specification. Fix follows Q2.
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
4. Every output of a step is named as an input by a later step or used at a gate. Every input names the step that makes it. Note both for each step, so that P7 can check the whole chain.
5. Gates in the current design, in EX line 66: `domain-locked`, `concept-locked`, `screens-approved`, `architecture-verified`, `build-verified` (each feature), `production-released`, `released`. BP line 249 still calls the gates unsettled. P2 confirms them in `spec-gate-procedure.md`.
6. Shared rules live once, in BP section 8 or a specification. A step that repeats one gets **Adjust**.
7. No step names a product as the proving product (fault 5).
8. Steps 42 to 44 are planned on the answer to Q1.
9. No build plan is deleted before P7 is done, because P7 checks the chain against them.

### Left for later sessions

- **P2:** gates (rule 5); `app-factory-docs-update-method.md` (fault 5); OpenCode or Cupcake mentions in `spec-postgres-ledger.md` and `pdlf-built-report.md`; two open Step 16 findings named in `finish-pdlf.md`.
- **P3:** Step 8's entry condition (fault 1). The catalogue and Steps 5 and 10 agree on `diagnosing-bugs`, which only their references name.
- **P5, P6, P7:** the skill gaps in fault 23; faults 1 to 3.
