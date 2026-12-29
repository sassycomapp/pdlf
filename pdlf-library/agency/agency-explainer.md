---
title: "agency-explainer"
updated: "2026-12-29"
doc-id: "mb-fc7b152a"
type: system
tags: ["PDLF", "documents"]
aliases: ["mb-fc7b152a"]
---
# Agency: Explainer

## What it is

The Agency is the team of four agents that carries Mybizz development work through the PDLF. The Controller directs, the Librarian supplies knowledge, the Orchestrator has the work done, and the QC releases it. Two controls stand outside the agents: Cupcake refuses forbidden actions, and the lock in the PDLF ledger refuses to close work that the QC has not passed.

## Why it exists

Mybizz keeps its rules in a few thousand linked documents. An agent's memory holds a small part of them and loses that part when it fills. An agent that relies on what it read earlier misses rules without noticing, and then reports that all is well.

Reading more does not cure this. The Agency does three things instead:

1. **It brings the rule to the work.** The exact text arrives with the task, so that no worker has to find it or remember it.
2. **It separates the duties.** The one who does the work does not choose the rules, and does not judge the result.
3. **It puts the controls outside the agents.** An instruction can be ignored; a refusal cannot.

## How it works

1. The Controller divides a PDLF step into tasks.
2. The Librarian supplies the rules that govern the task, word for word, each with its address.
3. The QC writes what the finished work must meet.
4. The Orchestrator gives the task, the rules and the criteria to a subagent, which does the work.
5. A program compares the work with the evidence, and the QC inspects it.
6. The QC closes the lock, or returns the work with its findings.

The order in full is in [[[pdlf:pdlf-library/agency/agency-reference]]](C:/pdlf/pdlf-library/agency/agency-reference.md).

## Why it is built this way

- **Four agents, not one with four instructions.** One agent that changes its role carries its opinions and its errors from one role into the next. A separate agent starts with an empty memory and sees only what it is given.
- **One agent keeps the knowledge.** One complete catalogue gives everyone the same answer. Four agents that each search for themselves find four different sets of rules.
- **The rule sits in the database.** The lock holds whatever command an agent uses.
- **The proof comes from evidence.** A program reads from Claude Code's own record who did what. No agent's word counts.
- **When a check cannot run, the task stays open.** Only the developer can release it by hand, and the release is recorded with its reason.
- **It names no product.** The same agents and programs serve every project.

## What it does not prove

It proves that the rules reached the work, that the tests hold and that an agent who did not do the work has inspected it. Whether the sense is right rests on that inspection. It protects against mistakes and shortcuts of agents, not against an attack.

## Not yet in place

The Agency is being built. The explanation above is the approved design. What exists today and the order of the work are in [[[pdlf:pdlf-library/agency/agency-scope]]](C:/pdlf/pdlf-library/agency/agency-scope.md).

## Links

- **Uses:** [[[pdlf:pdlf-library/agency/agency-scope]]](C:/pdlf/pdlf-library/agency/agency-scope.md) (intent and design); [[[pdlf:pdlf-library/agency/agency-config]]](C:/pdlf/pdlf-library/agency/agency-config.md); [[[pdlf:pdlf-library/agency/agency-reference]]](C:/pdlf/pdlf-library/agency/agency-reference.md); [[[pdlf:pdlf-library/adr-local/global-content-discovery-and-application-discipline]]](C:/pdlf/pdlf-library/adr-local/global-content-discovery-and-application-discipline.md) (the fault it answers); [[[mybizz-os-docs:os-reference-docs/documentation-linking-explainer]]](C:/mybizz/mybizz-os-docs/os-reference-docs/documentation-linking-explainer.md).
- **Topics:** PDLF; documents.
