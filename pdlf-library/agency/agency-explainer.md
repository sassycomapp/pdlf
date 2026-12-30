---
title: "agency-explainer"
updated: "2026-12-30"
doc-id: "mb-fc7b152a"
type: system
tags: ["PDLF", "documents"]
aliases: ["mb-fc7b152a"]
---
# Agency: Explainer

## What it is

The Agency is the team of four agents that carries Mybizz development work through the PDLF. The Controller directs, the Librarian supplies knowledge, the Orchestrator has the work done, and the QC releases it. Two controls stand outside the agents: Cupcake refuses forbidden actions, and the lock in the PDLF ledger refuses to close work that the QC has not passed.

It solves one problem. Mybizz keeps its rules in a few thousand linked documents. An agent's memory holds a small part of them and loses that part when it fills. An agent that relies on what it read earlier misses rules without noticing, and then reports that all is well.

## What it can do

- Divide a PDLF step into tasks that each fit one agent.
- Supply every rule that governs a task, word for word, with its address, or state that no source exists.
- State before the work starts what the finished work must meet.
- Give each task to a separate agent, and return faults to that agent until none is open.
- Refuse a forbidden action before it happens.
- Refuse to close a task or a step that has not been inspected.
- Go on with a run in a new session, from the ledger.

## Suitability

| Use | Suited |
|---|---|
| The steps of a PDLF run, from one planned stop to the next | Best |
| Work governed by more rules than one agent can hold | Best |
| A small correction with one known rule | Poor: several agents cost more than the work. The developer's own session does it |
| A question, or a discussion of intent | Not suited: the developer speaks with Claude directly |

## How it works

1. The Controller divides a PDLF step into tasks.
2. The Librarian supplies the rules that govern the task.
3. The QC writes what the finished work must meet.
4. The Orchestrator gives the task, the rules and the criteria to a subagent, which does the work.
5. A program compares the work with the evidence, and the QC inspects it.
6. The QC closes the lock, or returns the work with its findings.

Cupcake judges every action of every agent throughout. The order in full is in [[[pdlf:pdlf-library/agency/agency-reference]]](C:/pdlf/pdlf-library/agency/agency-reference.md).

## Why it works this way

- **It brings the rule to the work.** The exact text arrives with the task, so that no worker has to find it or remember it.
- **Four agents, not one with four instructions.** One agent that changes its role carries its opinions and its errors from one role into the next. A separate agent starts with an empty memory and sees only what it is given.
- **One agent keeps the knowledge.** One complete catalogue gives everyone the same answer. Four agents that each search for themselves find four different sets of rules.
- **The controls stand outside the agents.** An instruction can be ignored; a refusal cannot.
- **Cupcake and the lock hold different things.** Cupcake judges one action at the moment it is tried, and knows which agent tries it. The lock judges a record, whatever command was used to make it. What neither can judge, quality and sense, belongs to the QC.
- **Cupcake holds the division of duties.** Without it, the limits of the four agents would be instructions only: the QC could change the work it inspects, and the Orchestrator could do the task itself.
- **Cupcake stops everything when it fails.** An action that cannot be judged is refused, so that a broken control is noticed at once.
- **The proof comes from evidence.** A program reads from Claude Code's own record who did what. No agent's word counts.
- **When a check cannot run, the task stays open.** Only the developer can release it by hand, and the release is recorded with its reason.
- **It names no product.** The same agents and programs serve every project.

## What it does not prove

It proves that the rules reached the work, that the tests hold and that an agent who did not do the work has inspected it. Whether the sense is right rests on that inspection. It protects against mistakes and shortcuts of agents, not against an attack.

## What has to happen

- The developer gives intent and approvals, and runs the commands that change the controls. No agent changes the controls that govern it.
- Every document keeps its links and topics, because the Librarian finds rules through them.
- A rule that blocks right work is corrected at its source, and is then compiled, tested and installed again.
- A change of an agent, a skill, a rule or a program is made at its source and installed. An installed copy is never edited.

## Links

- **Uses:** [[[pdlf:pdlf-library/agency/agency-scope]]](C:/pdlf/pdlf-library/agency/agency-scope.md) (intent and design); [[[pdlf:pdlf-library/agency/agency-config]]](C:/pdlf/pdlf-library/agency/agency-config.md); [[[pdlf:pdlf-library/agency/agency-reference]]](C:/pdlf/pdlf-library/agency/agency-reference.md); [[[pdlf:pdlf-library/adr-local/global-content-discovery-and-application-discipline]]](C:/pdlf/pdlf-library/adr-local/global-content-discovery-and-application-discipline.md) (the fault it answers); [[[mybizz-os-docs:os-reference-docs/documentation-linking-explainer]]](C:/mybizz/mybizz-os-docs/os-reference-docs/documentation-linking-explainer.md).
- **Topics:** PDLF; documents.
