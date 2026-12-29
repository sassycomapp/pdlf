---
title: "adr-no-staging-environment-five-app-isolation"
doc-id: "mb-5b1e8fd8"
updated: "2026-12-28"
type: decision
tags: ["PDLF", "hosting", "testing"]
aliases: ["mb-5b1e8fd8"]
---
# ADR — PDLF Has No Staging/Production Environment Split

**Status:** Accepted

---

## Context

Anvil supports Deployment Environments: one app with several environments (for example Development, Staging and Production), each tracking a different branch or commit, each with its own URL and Data Tables. Each app has one environment and one database. Mybizz is not built as one app with several environments; it is five separate apps with a dependency chain between them.

## The Five-App Structure — the part that matters here

| App | Role | Seen by real users? |
|---|---|---|
| App 1 — `{slug}-app1` | Development workspace. All feature development happens here. It is never a dependency of any client instance. | **No.** |
| App 2 — `master_template` | The sole source of server logic and UI for every client. Receives App 1's tagged releases, committed into its repository by the developer at Step 42. `master_template` is its role; its package name is its own. | No: it is built into the release image, but it is never given to a client. |
| App 3 — `blank_client_template` | The client app every client instance runs, inside the release image. | No. |
| App 4 — `[client-name]-{vertical}` | One per paying client: a container running the release image, on a Mybizz Hetzner application server, with its own database in Mybizz's Ubicloud service. The only app real users touch. | **Yes: this is production.** |
| Mgmt — `mb-5-mgmt` | The Mybizz management app, shared by every project. | No (operator only). |

Every build step works inside App 1, and every push a build step makes lands in App 1's repository. App 1 is structurally never a dependency of a client instance; this is how the apps are wired, not a policy PDLF must enforce.

## Why there is no staging environment

Real users see only App 4. App 4 changes only when Mgmt's Release action moves it to a new release image, after the developer approves the release at Step 44; the release image is built only from App 1's approved, tagged release, committed into App 2's repository by the developer at Step 42. No agent performs either action.

So the risk a staging environment exists to prevent — a broken push reaching a live user before anyone reviews it — cannot arise through PDLF's pipeline, whether or not the application already has paying clients. This is structural isolation, permanent for as long as only the developer releases into App 2 and approves the Release action.

The risk PDLF's build process does carry is that something goes wrong locally and work is lost or hard to recover. That is covered by:

1. Anvil's synchronisation of App 1 with GitHub, and every commit pushed.
2. Backups of App 1 around every test run against hosted App 1 (the testing policy).
3. Backups of every client instance before a release (test RL-02).

A staging environment would add complexity against a risk this architecture does not have, which fails the credo: simple, secure, robust, fit for purpose.

## Decision

PDLF has no staging/production environment split. Build steps work only in App 1 and never publish to anything a real user can reach. The release reaches clients at Step 44, when Mgmt's Release action moves every client instance to the release image built at Step 42. Only Mgmt creates, moves, rolls back or removes a client instance, the test client included. Testing before release runs on the Anvil App Server on the developer's computer, on the release image and on the test client instance.

## The one exception: Mgmt after launch

Mgmt is one app with one database, so App 1's isolation does not hold for it: a test on hosted Mgmt would reach the live client records. Once the gate `production-released` has passed for the run `mgmt`, Mgmt is tested only on the local runtime, as [[[default:test-suite/ts-method|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md) section 3 sets out. This adds no staging environment.

## Consequences

- Steps 42, 51, 42A, 43, 52 and 44 are built around the release image: Step 42 releases into App 2 and App 3 and builds and checks the release image, Step 51 has Mgmt create or move the test client instance to it, Step 42A tests every feature on the test client instance, Step 43 checks the test client instance and records its baseline, Step 52 proves the launch conditions, and at Step 44 the developer confirms the release on those results (the `production-released` gate), after which Mgmt's Release action moves every client instance.

## Links

- **Uses:** [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how testing is done); [[[default:specifications-global/spec-five-app-architecture-model]]](C:/dev/project-library-global/specifications-global/spec-five-app-architecture-model.md) (the five apps); [[[default:anvil-docs/deployment/environments/_index]]](C:/dev/project-library-global/anvil-docs/deployment/environments/_index.md) (Anvil environments not used this way).
- **Topics:** PDLF; hosting; testing.
