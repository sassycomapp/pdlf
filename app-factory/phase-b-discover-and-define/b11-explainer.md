---
title: "b11-explainer"
doc-id: "mb-afda1c7f"
updated: "2026-12-26"
---
# Step 11 — Init: Explainer

## What it is

Step 11 lays the foundation of a Mybizz project, or of a new app in one, before anything about the application is designed. It makes sure the project's folders and repositories exist and are linked to GitHub, that its project library has the standard structure, that GBrain and the commit tools know about it, that the ledger has its record, and that the app can be tested. Every later step relies on that foundation without checking it again.

## How it works

The orchestrator hands Step 11 the entry record, which says how the work entered PDLF. Step 11 first checks its tools: the ledger, GBrain, Anvil's skills and command-line tool, every skill Phase B uses, and the test tools. Then it takes one of three routes.

- **A new project** (entry 02). The orchestrator has already written the project's row with its slug and name. David gives its domain. The agent checks that `C:\dev\dev-{slug}\`, which David made by hand, holds every standard folder, and sets up App 1. With David's permission it creates the public project library on GitHub, places the blank pre-project files and asks David to fill them in.
- **An application with material** (entry 03). The project already has its apps and its project library, holding the material David wrote before development. The agent works in place: it checks that the project folder and the project library hold every standard folder, and stops for David to make any that is missing; it checks each app, builds the code graph of the app worked on and scans the public repositories for secrets. Reference-platform material kept anywhere other than `reference-platform-local` is reported and moved there with David's permission, because that folder is never committed. The agent then writes a refile map that places each existing document in the folder the filing rules give it, and David approves it. David runs the refiling script and `commit-all`; each document moves with its Git history and keeps its identity, so the commit hook rewrites every link to it.
- **A new app in an existing project** (entries 07 and 08). The agent checks the project is sound, then does only what is missing or wrong. For App 3 it first checks that App 2 exists, because App 3 depends on it; if App 2 is missing, David creates it in Anvil and the agent brings its repository into its folder. David makes App 2 the only dependency of App 3, the agent sets and checks App 3's sign-in settings, and David creates the release repository if there is none. At Mgmt's first entry there is no project in PDLF yet to check: the agent also sets up Mgmt's project library, David creates the repository for the provisioning runner, and the closing health check proves the whole.

Setting up an app follows one pattern. David creates the app in Anvil, which also creates its repository on GitHub, and switches on the Users service. The agent brings the app's repository into the app's folder, checks it validates, sets the sign-in settings every Mybizz app uses, gives every package its exact version and completes its `.gitignore`, each change with David's permission. An app that holds code (App 1 or Mgmt) also gets a `role` column in its Users table and the test suite's templates in its `tests` folders. David runs one command that writes the app's `.env` with new local keys. The agent starts the local runtime, the Anvil App Server on an empty database with a mail catcher beside it, and runs test PR-09. It proves the two Uplink connections, a `TEST_` user signing in with a second factor, and an email reaching the mail catcher. App 3 holds no code, so it gets no test setup.

For routes A and B, and at Mgmt's first entry, the agent then sets up the Matt Pocock skills with PDLF's answers fixed in advance, registers the project library in GBrain, and gives David the exact lines that bring it under the commit hook and `commit-all`. Every route ends the same way: Sentinel reviews what was created for security, the health check proves the setup is sound, and the step writes its ledger row and receipt, explains itself and asks David to run `/mb-close-out`.

## Why it works this way

- **One end for every route.** However a project enters PDLF, it leaves Step 11 having passed the same health check, so every later step can trust the same foundation.
- **The tools are checked first.** A missing skill or an unreachable ledger found at Step 11 costs nothing; found halfway through a review, it costs the review.
- **David makes the folders, and Step 11 checks them.** One list, in [[[pdlf:app-factory/phase-b-discover-and-define/b11-config|Step 11 Configuration]]](C:/pdlf/app-factory/phase-b-discover-and-define/b11-config.md), names the standard folders of every project. Step 11 checks each project against it and stops if a folder is missing, so no later step meets a gap. The agent creates none of them.
- **Anvil creates each app's repository.** An Anvil app's code repository must come from Anvil, or Anvil cannot keep it in step. So David creates the app, and the agent only clones it.
- **David switches on the Users service; the agent sets it.** A service is switched on in Anvil, and its settings are then written in `anvil.yaml` by the agent, as f-001 sets them; David adds the `role` column on the same visit. Every Mybizz app signs in the same way, so the settings are fixed from the start.
- **The test setup comes first.** Every test from Step 35 on depends on the local runtime and the two Uplink connections. PR-09 proves them once, at the start, so a broken test environment is never mistaken for broken code.
- **David writes `.env`.** It holds the keys. No agent reads or writes it; `ts_local.sh` passes the keys to the runtime and the tests without showing them.
- **Every repository has a `.gitignore`.** It keeps secrets and local files off GitHub. The agent writes one where it is missing, and adds the lines it lacks, from the text in the configuration.
- **Tickets stay in the project library.** Tickets are documentation, so they live with the project's documents, never in an app's code.
- **App 3 carries the sign-in settings.** Every client instance runs App 3, so a setting missing there would let a client run without the second factor.
- **App 3 depends on App 2 alone.** App 2 brings its own dependencies with it, so App 3 has one place to follow.
- **The runner has its own repository.** The software that creates client servers is no part of any app, so it is built and signed apart from them. It stays private. Its version tags are protected where the account's GitHub plan allows it. Without that protection a moved tag changes nothing on a server: a server installs only the package whose version and digest the Mgmt Owner names with a fresh second factor, after checking the digest and the signature (`mb-5-mgmt-f-074`).
- **Nothing existing is changed without permission.** An existing application's material is David's. Step 11 reports what is wrong; David decides.
- **Existing material is refiled in place.** A project's material is written straight into its project library. Step 11 moves each document to its proper folder inside the same repository, with its history and identity kept, so every later step reads one project library and no second copy exists.
- **Sentinel reviews Step 11.** The repositories are public, so a secret that slips in at the start would be published with everything after it.

## What has to happen

- David makes the project's folders by hand before the run, and makes any that Step 11 reports missing.
- David creates each app in Anvil, connects it to GitHub, switches on its Users service, sets its dependencies, uploads the folder for the forms' spec sheets, adds the `role` column and creates a release repository when asked.
- David runs the command that writes the app's `.env`, and confirms.
- David approves the creation of the project library on GitHub.
- For an application with material: David approves the refile map and runs the refiling commands the agent gives him.
- David adds the project library to the commit tools with the lines the agent gives him, and confirms.
- David gives Claude Code the prompt that refreshes the GBrain and `mb-doc-check` system documents.
- David fills in the three pre-project files before Step 12.
- Only David commits, with `commit-all`, after `/mb-close-out`.
