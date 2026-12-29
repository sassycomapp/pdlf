---
title: "app-factory-docs-update-method"
updated: "2026-12-28"
doc-id: "mb-567f5152"
type: system
tags: ["PDLF", "documents"]
aliases: ["mb-567f5152"]
---
# App Factory Docs Update Method

## What this method is

This method writes and checks each step's documents. A step has five files in its phase folder, named by its app-factory code (for example `a01`, `b12`, `c18`): configuration, reference, test specification, explainer and decision tree. The step's design is agreed first ([[[pdlf:app-factory/pdlf-build-plan|PDLF Build Plan]]](C:/pdlf/app-factory/pdlf-build-plan.md), section 10); the files are written to the design.

## How it works

For each step, in this order:

1. **Check the test specification** (`{suite}-test-spec.md`) against the design: every output the design names is proved by a test, every security review is proved by PR-04, and every test it names exists in the test suite.
2. **Write the config** (`{suite}-config.md`): the step's fixed values: inputs, outputs, file paths, skills, gate, BFT level and Sentinel scrutiny.
3. **Write the reference** (`{suite}-reference.md`): what the agent does, in order, with a link at each action to the system or source it uses.
4. **Write the explainer** (`{suite}-explainer.md`): what the step is, how it works, why it works that way and what has to happen.
5. **Write the decision tree** (`{suite}-decision-tree.html`), a web page, from the reference, so that it matches the reference and cannot drift from it.
6. **Scan the files.** Every file is scanned before it is sent. A file is rejected if it holds a dead link, a dependency on an application's files, a term from the banned list below, or wording about what came before. A rejected file is corrected and scanned again.
7. **Send the files** to the developer, each with the path of the file it replaces.

The config, reference and explainer are written afresh. Old text is source material only and is replaced completely. A fact lives in only one of the config, the reference and the explainer.

Each step's testing is its `{suite}-test-spec.md`, drawn from the test suite, which includes the testing and quality methodology.

**Banned terms:** `makepdlf`, `stepwise`, `mb-5-pdlf`, `mb5pdlf`, Daily Intentions Tracker, test application, staging, `develop` and `stable` branches, dev log, judgement trail, three levels of testing (the method is Levels 1, 2 and 3 of the test suite; use those names), `anvil db apply-schema` as an agent action.

## Links

- **Uses:** [[[pdlf:app-factory/pdlf-build-plan]]](C:/pdlf/app-factory/pdlf-build-plan.md) (the step plan).
- **Topics:** PDLF; documents.
