---
title: "pdlf-step-list"
doc-id: "mb-7c3e91b5"
updated: "2026-12-28"
type: system
tags: ["PDLF"]
aliases: ["mb-7c3e91b5"]
---

# PDLF — Step List

PDLF has 49 steps in seven phases. This list says what each step is principally about. Each step's own explainer, in `C:\pdlf\app-factory\`, gives the full detail. A step's number is its name: the order a run takes is set by its route, in Step 1's configuration.

## Phase A — Init

| Step | Name | What it does |
|---|---|---|
| 1 | Orchestrator | Finds where a project's work stands, starts or resumes a run, and runs its steps one at a time |
| 2 | New application, no context | Enters a new project that has no earlier material |
| 3 | New application with context | Enters a project that already has material but has never run through PDLF |
| 4 | Feature for App 1 | Enters a new feature for App 1 |
| 5 | Update to App 1 | Enters a change or a correction to App 1 |
| 6 | Release into App 2 | Enters a release of App 1's approved code into App 2 |
| 7 | Create App 3 | Enters App 3, the client app every client instance runs |
| 8 | Create Mgmt | Enters Mgmt, the management app, as the project `mb-5-mgmt` |
| 9 | Feature for Mgmt | Enters a new feature for Mgmt |
| 10 | Update to Mgmt | Enters a change or a correction to Mgmt |

## Phase B — Discover and Define

| Step | Name | What it does |
|---|---|---|
| 11 | Init | Sets up the project's folders, repositories, project library and tools |
| 12 | Office hours | Writes the design doc: what is built, for whom and why |
| 14 | CEO review | Settles how far the scope goes, and the data, law and exit that follow from it |
| 15 | Engineering review | Turns the scope into an architecture and writes the test plan, access matrix and threat model |
| 16 | Domain modeling | Writes the glossary and locks the data design; closes Phase B |

## Phase C — Design and Plan

| Step | Name | What it does |
|---|---|---|
| 17 | Create Anvil Data Tables | Applies the authoritative schema to the app's tables in Anvil |
| 18 | Pull to local | Brings the local copy of the app level with Anvil |
| 19 | Tickets | Breaks the plan into tickets, in build order |
| 20 | Design system | Writes `DESIGN.md`, the app's one design |
| 21 | Concept check | Checks the concept documents against each other; locks the concept |
| 22 | Screen requirements | Writes the full design of every form, in words and tables |
| 23 | Design review | Reviews every screen requirement and `DESIGN.md`, and records the findings |
| 26 | Screens approved | David approves the screens feature by feature; closes Phase C |

## Phase D — Scaffold and Assemble

| Step | Name | What it does |
|---|---|---|
| 31 | Scaffold plan | Plans every module and function of the app before any code is written |
| 32 | Create the scaffold | Creates every planned module and function as an empty stub |
| 33 | Pull to local | Brings the local copy of the app level with Anvil after the scaffold |
| 34 | Architecture audit | Checks the skeleton against every locked decision; closes Phase D |

## Phase E — Build and Verify

Steps 35 to 39 run once for every ticket, in this order: 35, 35A, 40, 40B, 36, 37, 38, 38A, 39.

| Step | Name | What it does |
|---|---|---|
| 35 | Build | Builds one ticket, its server code and its forms, and proves it works |
| 35A | Testing | Tests the ticket more widely, and checks the packages it brings in |
| 36 | Design review | Checks the ticket's forms against the approved designs |
| 37 | Code review | Reviews everything the ticket changed |
| 38 | Quality testing | Tests the ticket as people use it, checks nothing earlier broke, measures speed |
| 38A | Package check | Records Anvil's security check of changed server packages |
| 39 | Triage | Decides every finding, runs the fix round and closes the ticket at its gate |
| 40 | Architecture scan | Looks for places where the code's structure could be cleaner, when a module was added or changed |
| 40B | Improvements | Applies the clear improvements inside the planned modules |

## Phase F — Ship and Monitor

| Step | Name | What it does |
|---|---|---|
| 41 | Release readiness | Proves the app is ready to release |
| 42 | Release to App 2 | Puts the release into App 2 and builds the signed release image |
| 42A | Release regression | Tests every feature of the release on the test client instance |
| 43 | Client instance check | Proves the test client instance is healthy on the release |
| 44 | Release | David decides to release, and the release is carried out |
| 45 | Production check | Watches the released app in real use and finishes the security checks |
| 46 | Learning | Puts each lesson of the build where the next build reads it; closes the run |

## Phase G — Platform and Launch

| Step | Name | What it does |
|---|---|---|
| 47 | Client app (App 3) | Builds App 3 for a product, once the product's build is complete |
| 48 | Release image definition | Writes the definition of the image every client instance of the product runs |
| 49 | Platform of Mybizz | Sets up Mgmt's database service, servers' joining and monitoring |
| 50 | Platform of the product | Sets up the product's server project and joins it to Mgmt |
| 51 | Test client instance | Creates or moves the test client instance on the release, and updates the demo |
| 52 | Launch conditions | Proves a real client could be served, restored, rolled back and released |

Steps 13, 24, 25, 27, 28, 29 and 30 are not used.

## Links

- **Uses:** [[[pdlf:app-factory/pdlf-build-plan]]](C:/pdlf/app-factory/pdlf-build-plan.md) (the plan); [[[pdlf:pdlf-library/pdlf-explainer-docs/pdlf-explainer]]](C:/pdlf/pdlf-library/pdlf-explainer-docs/pdlf-explainer.md) (how PDLF works); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how each step runs).
- **Topics:** PDLF.
