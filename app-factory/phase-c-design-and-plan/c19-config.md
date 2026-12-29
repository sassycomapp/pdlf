---
title: "c19-config"
doc-id: "mb-5e1eb893"
updated: "2026-12-28"
type: step
tags: ["PDLF", "screens", "testing"]
aliases: ["mb-5e1eb893"]
---
# Step 19 — Tickets: Configuration

The fixed values of Step 19. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-c-design-and-plan/c19-reference|Step 19 Reference]]](C:/pdlf/app-factory/phase-c-design-and-plan/c19-reference.md). What the step is and why: [[[pdlf:app-factory/phase-c-design-and-plan/c19-explainer|Step 19 Explainer]]](C:/pdlf/app-factory/phase-c-design-and-plan/c19-explainer.md). What it must prove: [[[pdlf:app-factory/phase-c-design-and-plan/c19-test-spec|Step 19 Test Specification]]](C:/pdlf/app-factory/phase-c-design-and-plan/c19-test-spec.md).

## Identity

| Item | Value |
|---|---|
| Step | 19, Tickets |
| Phase | C, Design and Plan |
| Carried out by | Claude Code, with the skills below; David approves the Scope Cards and the ticket list |
| Runs for | Every run whose route holds it |
| Length | May take several sessions; works one feature at a time and ends with one stop |
| Previous step | 18 |
| Next step | 20 |
| Gate | None |
| BFT level | Full |
| Sentinel scrutiny | Medium |
| Conditional | No |

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `shared-features\` (the application's features), `docs-platform\` (authoritative schema, feature register, UI production method), `specifications-global\`, `adr-global\`, `docs-standard-global\`, `test-suite\` |
| The project | `docs-local\`, `adr-local\`, `features\`, `docs\agents\`, `pdlf-tickets\{run}\`, `pdlf-outputs\b15\`, `pdlf-outputs\c19\` |

## Inputs

`{app-run}` (the app's own run) is as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) defines it, and so are the app's documents.

| Input | Where |
|---|---|
| Reviewed plan, with the data design, Data Inventory, Client Exit and Security Decisions | `{slug}-project-library\docs-local\design\{run}\design-doc.md`, and the plan among the app's documents |
| Test plan | `{slug}-project-library\docs-local\design\{run}\test-plan.md`, and the test plans among the app's documents |
| Glossary and ADRs | `{slug}-project-library\docs-local\GLOSSARY.md`; `adr-local\` |
| Access matrix and threat model | `{slug}-project-library\docs-local\design\{app-run}\` |
| Application schema | `{slug}-project-library\docs-local\application-schema.md` |
| Feature folders | `scope.md`, `specification.md` and `tests.md` of each ticket's feature, with its adaptation: `project-library-global\shared-features\shared-f-nnn\` and `{slug}-project-library\features\{slug}-f-nnn\` and `-a\` |
| Feature register | [[[default:docs-platform/project-suite-scope/mybizz-feature-register]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-feature-register.md) |
| Packages | `project-library-global\specifications-global\spec-ui-standards.md`, section 4 |
| Feature order | `project-library-global\docs-platform\mo-ui-production.md`, section 3 |
| Ticket format and labels | `{slug}-project-library\docs\agents\issue-tracker.md`; `triage-labels.md` |
| Context pack | [[[pdlf:pdlf-library/specifications-local/spec-skill-context-pack\|Spec: Skill Context Pack]]](C:/pdlf/pdlf-library/specifications-local/spec-skill-context-pack.md) |

## Outputs

| Output | Where |
|---|---|
| Tickets | `pdlf-tickets\{run}\{ticket}.md` |
| Ticket list | `pdlf-tickets\{run}\ticket-list.md`: every ticket in build order, with its feature, its forms and whether it is finished; and under `## Groups` the groups of tickets. It is not a ticket. A copy: `pdlf-outputs\c19\{slug}-c19-{run}-ticket-list.md` |
| User flows | `docs-local\user-flows.md`: written from the features; a feature run adds to it |
| Flow diagrams | `pdlf-outputs\c19\{slug}-c19-{run}-flow-{name}.*`, written by `archify` |
| Test results | `pdlf-outputs\c19\{slug}-c19-{run}-checks.xml` |
| Step Receipt | `pdlf-outputs\c19\{slug}-c19-{run}-receipt.md` |
| Ledger | the Step 19 `steps` row; its BFT record; its `triage_findings` row |

All paths without a repository name are inside `{slug}-project-library\`.

## Ticket names and size

| Item | Value |
|---|---|
| Name | `{nn}-f-nnn-{name}.md`, or for a piece of a feature `{nn}-f-nnn-{part}-{name}.md`: `{nn}` the build order, `f-nnn` the feature's register number, `{name}` in kebab-case. Only small letters, digits and hyphens: part `f-003.1` is written `{nn}-f-003-1-{name}` |
| What a ticket is | A feature, or a group of its parts, small enough to be built from Step 35 to Step 38A in one session: about eight forms at most |
| A larger feature | Split along its parts, each piece testable alone. A group of parts takes the number of its first part |
| Layouts and shared components | The `layouts` package and the shared components that no other feature describes belong to f-010, the design system. A component that one feature describes belongs to that feature. Each shared component is its own ticket |
| A group of tickets | About six tickets that follow each other in build order, from four to eight, holding what David can try together: a group ends where a feature is finished, never in the middle of one that David could only half try. The first group holds the layouts, the shared components and the sign-in, however many tickets they need. In `ticket-list.md`: `## Groups`, a table `\| Group \| Tickets \| What David can try \|`, the group a number and the tickets their numbers `{nn}` from first to last, as `01 to 06` |

## Ticket contents

| Section | Holds |
|---|---|
| Feature | The feature the ticket builds: its register number, its parts where it is a piece, and its folder (`shared-features\shared-f-nnn\` or `features\{slug}-f-nnn\`, and the adaptation folder `{slug}-f-nnn-a\` where there is one) |
| Forms | Each form, by module path `<package path>.<FormName>` |
| Server functions | Each server function, by name |
| Tables | Each table read or written, by its name in `application-schema.md` |
| Acceptance tests | The IDs from the feature's `tests.md` and from the test plan |
| Security criteria | From Step 15's threat model |
| From the plan | Each security decision, retention rule and export duty the ticket builds, and the mark common or trade |
| Depends on | The tickets that must be built first, each a link |
| Links | The ticket's Links section, before `## Comments`, in the form of [[[default:adr-global/adr-document-frontmatter-and-identity]]](C:/dev/project-library-global/adr-global/adr-document-frontmatter-and-identity.md). **Governs:** the threat model, the architecture reference, the design system, and each decision or specification that binds this ticket. **Built from:** the feature's `scope.md`, `specification.md` and schema, with the adaptation. **Uses:** `application-schema.md`, and each Anvil manual page the ticket relies on. **Tested by:** the feature's `tests.md` and the test plan. **Topics** |

## Build order

| Order | Tickets |
|---|---|
| 1 | The `layouts` package and the shared components |
| 2 | `auth` |
| 3 | Every other feature, in the order its dependencies allow |

## Skills and tools

| Skill or tool | Used for |
|---|---|
| `to-tickets` | The tickets in dependency order |
| `secure-software-engineering` | Security acceptance criteria |
| `mb-archify-scope`, then `archify` | The user flows and the multi-form feature flows |
| `gitleaks` | The secret scan |
| `mb-sentinel-review` | Security review, Medium scrutiny |

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `19` |
| `step_type` | `skill` |
| `skill_family` | `matt-skills` |
| `run` | From the entry record |
| `app_number` | From the entry record |
| `status` | `complete` after David approves the ticket list |
| `synthesized` | `false` |
| `artifact_path` | `pdlf-tickets\{run}\` |
| `inputs_used` | Steps 16 and 17 |

## Links

- **Governs:** [[[default:adr-global/adr-document-frontmatter-and-identity]]](C:/dev/project-library-global/adr-global/adr-document-frontmatter-and-identity.md) (the Links section of a ticket); [[[pdlf:pdlf-library/specifications-local/spec-skill-context-pack]]](C:/pdlf/pdlf-library/specifications-local/spec-skill-context-pack.md) (context pack); [[[default:specifications-global/spec-ui-standards]]](C:/dev/project-library-global/specifications-global/spec-ui-standards.md) (packages); [[[default:docs-platform/mo-ui-production]]](C:/dev/project-library-global/docs-platform/mo-ui-production.md) (feature order); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (the app's documents); [[[pdlf:app-factory/phase-b-discover-and-define/b15-config]]](C:/pdlf/app-factory/phase-b-discover-and-define/b15-config.md) (plan, test plan and threat model); [[[pdlf:app-factory/phase-b-discover-and-define/b16-config]]](C:/pdlf/app-factory/phase-b-discover-and-define/b16-config.md) (glossary); [[[pdlf:app-factory/phase-c-design-and-plan/c17-config]]](C:/pdlf/app-factory/phase-c-design-and-plan/c17-config.md) (application schema); [[[default:docs-platform/project-suite-scope/mybizz-feature-register]]](C:/dev/project-library-global/docs-platform/project-suite-scope/mybizz-feature-register.md) (which product has which feature); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how tests are run); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-c-design-and-plan/c19-test-spec]]](C:/pdlf/app-factory/phase-c-design-and-plan/c19-test-spec.md).
- **Topics:** PDLF; screens; testing.
