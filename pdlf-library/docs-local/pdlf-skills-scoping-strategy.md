---
title: "pdlf-skills-scoping-strategy"
doc-id: "mb-bf8e49f0"
updated: "2026-12-31"
type: system
tags: ["PDLF"]
aliases: ["mb-bf8e49f0"]
---

# PDLF Skills Scoping Strategy

This document is the strategy by which PDLF's skills are scoped. Which skills each step uses is recorded in the step's configuration and in the skills catalog (section 6), never here. Where this document and the [[[pdlf:app-factory/pdlf-build-plan|PDLF Build Plan]]](C:/pdlf/app-factory/pdlf-build-plan.md) disagree about what PDLF is, the build plan is right; where they disagree about how skills are scoped, this document is right.

## 1. What PDLF is, and why its skills matter

MyBizz builds many applications. Every one of them is an Anvil.works web application, and every one is its own Mybizz project, with its own five-app set.

PDLF is the system that builds them. It consists of two things:

- **the orchestrator**, which runs the steps in order and stops at every gate for David's approval;
- **the skill set**, which the steps use to do their work.

Building Anvil.works applications in this way is the whole function of PDLF and nothing else.

PDLF is built and run by two members:

| Member | Role |
|---|---|
| David | Project manager and developer. Decides intent and gives the approvals reserved for David. Reads code but is not a programmer |
| Claude Code and its model | Architect, engineer and worker. Designs PDLF, resolves its technical questions and carries out the steps, inside the WSL terminal |

Because David does not judge code himself, PDLF carries the responsibility for correct code. The steps do the work, and the skills are what make a step's work good. A step that uses the wrong skill, or misses a skill that does its job better, builds a worse application with no one placed to notice. That is why skill scoping is done deliberately, step by step, against the whole catalog.

PDLF's credo applies to the skill set as to everything else: **simple, secure, robust, fit for purpose.** PDLF consists only of the skills that best serve its objectives: nothing superfluous and nothing lacking.

## 2. The order of reasoning

Skills are scoped from the outcome down, never from the skills up. Each level serves the level above it:

1. **Outcome.** Working, secure Anvil.works web applications, built well, for each Mybizz project.
2. **Objectives.** What PDLF must achieve to deliver that outcome.
3. **Intent.** The declared statement of what PDLF is and does, held in the build plan.
4. **Steps.** The intent turned into a sequence of steps, each with documented obligations.
5. **Skill mapping.** Each step is given the skills it needs to meet its obligations.
6. **Skills catalog.** The catalog's PDLF Steps column records the mapping. It mirrors the steps and never leads them.

Each level is checked against the level above it. The skills work makes four checks, in this order:

1. **Is the intent accurate?** Does it truly serve the outcome of building Anvil.works applications?
2. **Do the documented obligations fulfil the intent?** Is any needed step missing, and does any step serve nothing?
3. **Does each step actually fulfil its obligations?**
4. **Does each step use the right skills?** No needed skill missing, no wrong skill, and nothing superfluous.

A finding at any level is resolved at that level, at its source, before the levels below it are relied on.

## 3. The layers every step is scoped across

For each layer, a step either names the skills that serve it, with the reason, or states that the layer does not apply to that step and why.

| Layer | What it covers | Principal sources |
|---|---|---|
| Development | Building the Anvil application itself: schema, data flow, forms, client modules, server modules, the manifest | Anvil's `anvil-agent-references` skills: `data-models`, `anvil-yaml`, `client-forms`, `client-modules`, `server-code` |
| Foundation and workflow | The structured stages of product work: interrogating the idea, plan reviews, design, QA, shipping, monitoring | GStack |
| Engineering support | Domain modelling, tickets, triage, test-first building, debugging, architecture health, walkthroughs for steps only David can perform, writing for agents | Matt Pocock's skills |
| Security | Prevention in design and build, step-triggered review and assessment | `mb-sentinel-review`; Magnus919's `secure-software-engineering` and `security-audit-methodology`; GStack's `/cso` |
| Testing | What the step must prove, in its test specification (`{step}-test-spec.md`) | The test suite in `C:\dev\project-library-global\test-suite\` and PDLF's process tests |
| Documentation | Documents the step produces for the application, for its developers and users | GStack's documentation skills, MiniMax's document skills, `mb-project-docs` |
| Display and diagrams | Screens, decision trees, workflows, user flows and feature flows | `mb-archify-scope` and Archify for the applications' own diagrams |
| Memory and learning | What the step looks up before it acts, and what it teaches the next build | GBrain, `mb-submit-memory` with the memory governor, Graphify, GStack's `learn` |

The layers exist so that no kind of skill is forgotten. A step is scoped only when every layer has been considered.

## 4. How a skill is chosen

1. **The catalog is considered as a whole.** For each step, every skill in [[[mybizz-os-docs:os-reference-docs/skills-catalog|Skills Catalog]]](C:/mybizz/mybizz-os-docs/os-reference-docs/skills-catalog.md) is considered against every layer.
2. **A skill is read before it is chosen.** A skill's name does not reliably say what it does. Its own installed `SKILL.md` and canonical documentation are read, and what it really does is recorded in the step's configuration.
3. **A skill earns its place.** A skill is preferred over the agent working without one. Once chosen for a task, it is always used for that task, and the agent never improvises a task a skill covers.
4. **Overlapping skills are compared, not assumed duplicates.** Skills that look alike often serve different purposes. Each is used where it best serves the function required, or both where both add value.
5. **The reason is stated.** Every skill named in a step carries the reason it is there, and every layer a step leaves without a skill carries the reason it needs none.
6. **A skill used by no step stays in the catalog.** Its PDLF Steps cell is blank.

## 5. Conflicts and rules

1. **Conflicts are resolved to the known source of truth.** Where two documents, two skills or a skill and a rule disagree, the disagreement is resolved by going to the source that governs the matter, never by letting one silently win. Where two Anvil sources conflict, the conflict is raised to David, who resolves it.
2. **`anvil.yaml`.** An agent changes `anvil.yaml` only as [[[pdlf:pdlf-library/policy-local/pol-anvil-platform|Policy: Anvil Platform]]](C:/pdlf/pdlf-library/policy-local/pol-anvil-platform.md) allows.
3. **Rules are editable.** When a rule no longer serves PDLF, Claude brings it to David with a proposal, and David decides.

## 6. Where the results are recorded

Every result has one home, and a fact lives in only one of them.

| Result | Recorded in |
|---|---|
| A skill decision that applies to PDLF as a whole | `C:\pdlf\app-factory\pdlf-build-plan.md` |
| A skill decision for one step | That step's configuration, for example `b11-config.md` |
| Which steps use each skill | The PDLF Steps column of `skills-catalog.md` |
| How the skills are scoped | This document |

**The PDLF Steps column** lists, for each skill, the app-factory codes of the steps that use it, separated by commas, for example `b11, c17, e35a`. The column only mirrors the step configurations. Where the two differ, the configuration is right and the column is corrected.

## Links

- **Uses:** [[[mybizz-os-docs:os-reference-docs/skills-catalog]]](C:/mybizz/mybizz-os-docs/os-reference-docs/skills-catalog.md) (the skills); [[[pdlf:app-factory/pdlf-build-plan]]](C:/pdlf/app-factory/pdlf-build-plan.md) (the steps); [[[pdlf:pdlf-library/policy-local/pol-anvil-platform]]](C:/pdlf/pdlf-library/policy-local/pol-anvil-platform.md) (Anvil rules).
- **Topics:** PDLF.
