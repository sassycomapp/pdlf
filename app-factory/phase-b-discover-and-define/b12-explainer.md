---
title: "b12-explainer"
doc-id: "mb-634cedf5"
updated: "2026-12-26"
---
# Step 12 — Office Hours: Explainer

## What it is

Step 12 writes the concept of what is being built: the design doc. It says what problem the application or feature solves, for whom and how, inside the facts of the platform and the aspects every Mybizz application shares, with success stated so that it can be measured. David approves it, and every later step builds on it.

Step 12 runs once for each whole application (App 1, and Mgmt when it is created) and once for every feature. Each run has its own design folder, so no concept ever overwrites another.

## How it works

Step 12 first gathers the material the concept comes from. The route depends on what already exists.

- **A new application.** The agent reads the pre-project files and questions David with Matt Pocock's `grilling` skill, a round of numbered questions at a time, each with its recommended answer, until every branch of the concept is settled. It looks up facts itself and asks David only for decisions.
- **An existing application.** The agent reads the project's documents, the shared documents that bear on them and the code graph of the app. The documents are the application's specification, as David has set them. The design doc names every feature, rule and decision with the document that states it, and David confirms nothing is missing.
- **Mgmt.** Its design is already written, so it is treated as an existing application: nothing already written is asked again.
- **A feature.** The agent questions David from his description of the feature, and checks it against the app's own documents, that feature's folder and the code it touches.

When the application follows a reference platform, such as Medusa for `mb-4-ecom`, Matt Pocock's `research` skill checks the reference's analysis against the reference's own source code and documentation. This is done once, with the whole application; a later feature reads the findings and adds only what they miss.

For a feature nobody has scoped yet, David is asked one thing: which products use it. That settles where its documents live.

The agent then writes the design doc in one fixed structure. The first version is saved and never changed again; all later work is on a second, working copy.

For a new application or a feature, David is then asked whether to run GStack's `/office-hours` on the draft, and the recommendation is yes. It is given the whole draft as a fully formed plan, so it goes straight to challenging the premises and forcing alternatives. For an application whose features David has already scoped and approved, it is not offered.

Finally the agent checks the design doc, Sentinel reviews it for security, David approves it, and a secret scan makes sure nothing secret is in it.

## Why it works this way

- **The draft comes first.** The concept never depends on whether a skill runs, and the first concept is always on record.
- **The first concept is never changed.** Drift can only be seen against the concept as it was first agreed.
- **One fixed structure.** Every later step and every test reads the same sections in the same order.
- **The platform's facts are written into the concept.** A concept that assumes a shared database or code hidden in the browser is wrong from its first line.
- **An existing application's documents are its specification.** An agent that squeezes them into a summary replaces David's specification with its own reading.
- **An approved scope stays approved.** Challenging it again would reopen decisions David has made. Gaps, conflicts, risks and legal points are still looked for.
- **Common and trade parts are marked at the start,** so that what every Mybizz application shares is never tangled with what one kind of client needs.
- **A reference platform gives its domain, never its technology.** Its workflows are proven by real use; its technology does not run on Anvil.
- **`/office-hours` is told its answers,** so David is asked only what is his to decide.
- **Sentinel runs before David approves,** so what he approves is what has already passed.
- **David approves here; the gate locks at Step 21,** after the reviews that may change the concept.

## What has to happen

- David answers the interview questions and confirms the shared understanding.
- For an existing application, David decides each conflict and confirms the Specification section is complete.
- David says which products use each new feature.
- David approves each web read the research needs.
- David decides whether `/office-hours` runs, where it is offered, and answers its questions on premises and approach.
- David approves the design doc before the step ends.
- Only David commits, with `commit-all`, after `/mb-close-out`.
