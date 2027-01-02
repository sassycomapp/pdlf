---
title: "b11-reference"
doc-id: "mb-71ad6f4f"
updated: "2027-01-02"
type: step
aliases: ["mb-71ad6f4f"]
---
# Step 11 — Init: Reference

What the agent does at Step 11, in order. Agent-facing. Fixed values: [[[pdlf:app-factory/phase-b-discover-and-define/b11-config|Step 11 Configuration]]](C:/pdlf/app-factory/phase-b-discover-and-define/b11-config.md). The pattern every step follows (search, read, verify, BFT, ledger row, receipt, close, step report) is in [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) and is not repeated here.

## 1. Start

1. Read the entry record and the `projects` row. Choose the route: **A** for entry 02, **B** for entry 03, **C** for entries 07 and 08.
2. Run the foundation checks in the configuration. If any fails: stop and raise a deviation. Nothing is created before all pass.

## 2. Route A — a new project (entry 02)

3. Take the slug and the project's name from the `projects` row. Ask David for the project's domain.
4. Check that the project folder `C:\dev\dev-{slug}\`, which David made, and its project library hold every folder listed under Standard folders in the configuration. If any is missing: name each one to David, stop, and check again when he confirms he has made it. Create none of them. Check the library's `.gitignore` as the configuration sets out under The `.gitignore` files.
5. Do section 5 for App 1 (items 27 to 36).
6. Ask David's permission to create the public GitHub repository `sassycomapp/{slug}-project-library`. If he refuses: stop; there is no project without it. On approval: create it and link `{slug}-project-library` to it.
7. Copy the three blank pre-project files into `pre-project\`, replacing `{project-name}` and removing any `doc-id` line. Ask David to fill them in.
8. Continue at section 6.

## 3. Route B — an application with material (entry 03)

9. Only the app this run works on is set up; the project's other apps are set up in their own runs. From the entry record, take the apps that exist, the documents already in the project library and the reference platform. Ask David for the GitHub address of every existing app repository.
10. Check each app repository is linked to its GitHub address, its folder holds `anvil.yaml`, and that `anvil.yaml` lists `m3-custom-theme` (`UGGJBAZUZ74XZ7VU`, `master`) and Anvil Routing (`3PIDO5P3H4VPEMPL`, `v0.7.0`); both are added in Anvil before an app reaches its local folder. Report every broken link and every missing dependency. A missing dependency means Anvil and GitHub are out of step: David checks the app in Anvil, and the app is pulled again. Correct anything only with David's permission.
11. Check the project library: `{slug}-project-library` is a Git repository linked to `https://github.com/sassycomapp/{slug}-project-library`; it is the federated GBrain source `{slug}-project-library`; it is on the `commit-all` list and in `mb-doc-check.sources`. Report every failure; correct one only with David's permission. Its `AGENTS.md` holds the library's standing rules and applies in every step; where it and a PDLF step disagree, the step wins.
12. Check that the project library holds every folder listed under Standard folders in the configuration. If any is missing: name each one to David, stop, and check again when he confirms he has made it. Create none of them. Check its `.gitignore` as the configuration sets out under The `.gitignore` files. Change nothing else that exists.
13. Leave every existing document where it is until section 7 refiles it.
14. Check that the project folder holds every folder listed under Standard folders in the configuration. If any is missing: name each one to David, stop, and check again when he confirms he has made it. Create none of them. Check the `.gitignore` of every app folder that is a Git repository, and of `{slug}-deploy`, as the configuration sets out, and save each change with the command there. Change nothing else that exists. If a reference platform's material is held anywhere other than the library's `reference-platform-local\`, report it; move it there, into `source\`, `reference\` and `notes\`, only with David's permission.
15. For the app this run works on (the entry record's app), do only what is missing or wrong. First, where the Users service, its `role` column, the spec sheets' folder or the app's web address is missing, give David the `wizard` instructions for that part of item 27. Then do section 5 from item 28 on. Items 30 and 32 run in full, changing only what differs, each change with David's permission. Overwrite nothing else. Items 34 to 36 always run.
16. Run `graphify` on the app this run works on, on its code files only, to build its code graph. Forms, tables and services are not taken from the graph: Step 12 reads them directly from `anvil.yaml` and the form files.
17. Run GStack `/cso` as a static scan of every existing public repository of the project for secrets. A secret found: present it to David; it is removed and rotated before the step ends.
18. If the project or a repository still uses an old name, report it. Never rename anything without David's permission.
19. Ask David to confirm the data in each repository is sound.
20. Continue at section 6.

## 4. Route C — a new app in an existing project (entries 07 and 08)

Route C does only what is missing or wrong, for any app or repository that already exists.

21. Check the entry's health check report, in `pdlf-outputs\a07\` or `pdlf-outputs\a08\`, ends `ALL PASS`. If it does not: stop. Mgmt's first entry has no report: continue.
22. Check the project folder and the project library hold every folder listed under Standard folders in the configuration. If any is missing: name each one to David, stop, and check again when he confirms he has made it. Create none of them. Change nothing else in the project library, except at Mgmt's first entry: there, do items 11 and 12 as well.
23. Entry 07: check App 2 exists: the folder `{slug}-app2` holds `anvil.yaml` and is linked to `sassycomapp/{slug}-app2`. If it does not, use the `wizard` skill to have David do what is missing: create the app `{slug}-app2` in Anvil and connect it to GitHub. Then bring its repository into the folder with the commands in the configuration. Write nothing in App 2: it receives its contents and dependencies with App 1's release.
24. Do section 5 for the app: App 3 for entry 07, Mgmt for entry 08. Where the app already exists, first read its `anvil.yaml`, give David the `wizard` instructions of item 27 only for the parts that are missing or wrong, and wait until he confirms. Then continue at item 28.
25. The release repository. Each is created by David on GitHub with `wizard` instructions, only if it does not exist, as the configuration sets out under Release repositories; never in Anvil. The agent brings it into its folder with the commands in the configuration, unless the folder is already linked to it, writes its `.gitignore` if it has none or adds the lines it lacks with David's permission, and gives David the command that sends it.
    - Entry 07: `{slug}-deploy`.
    - Mgmt's first entry: `mb-5-mgmt-deploy`. The repository stays private. Where GitHub does not offer or enforce the tag ruleset on it, record in the Step Receipt that the repository has no tag protection, and continue. Check Repo organization holds the repository's row; if it does not, give David the row.
26. Entry 07: record `app2_path`, `app3_path` and `app3_address` in the `projects` row, and continue at section 8. Mgmt's first entry: do items 37 to 41, then continue at section 8.

## 5. Setting up one app

27. Use the `wizard` skill to give David exact numbered instructions, as steps in the conversation, never as a script, each web page by its full address:
    - every app: create the app `{app}` in his Anvil account; connect it to GitHub as `sassycomapp/{app}`; switch on the Users service, allowing authenticator apps and security keys (FIDO2), with two-factor reset by email off;
    - App 1 and Mgmt: add the theme dependency and Anvil Routing as the configuration sets out (Settings → Dependencies; remove Anvil's Material 3 Theme if it is listed); add the text column `role` to the Users table in the Data Tables view; set the web address in Anvil (Publish, custom domain) and in Cloudflare (an `A` record to the address Anvil shows, proxied);
    - App 1 and Mgmt: make the folder for the forms' spec sheets, as the configuration sets out under The spec sheets' folder;
    - App 3: in Settings → Dependencies, remove every dependency listed and add `{slug}-app2`, as the configuration sets out under App 3's dependency;
    - give the agent the repository's address, and for App 3 the app's address in the Anvil editor. Wait for them.
28. In `{app}`, bring in the repository with the commands in the configuration; where the folder already holds it, pull it instead. If the checkout reports a file in the way: stop and raise a deviation. Check the clone holds `anvil.yaml` with the Users service; for App 1 and Mgmt, the theme dependency of the configuration and no other theme, and `theme\assets\docs\app{n}\pilot-doc.txt`; for App 3, App 2 as its only direct dependency (test ST-10). If not: stop and raise a deviation. Write nothing in `anvil.yaml` here.
29. Run `anvil --json validate .` in the app folder and save its output in `pdlf-outputs\b11\` (test ST-01). For App 1 and Mgmt, check the web address in the configuration answers `200`, and record it in the `projects` row. If it does not answer, give David the `wizard` instructions of item 27 for the web address and check again.
30. Check the app folder's `.gitignore` as the configuration sets out. Set every sign-in setting that differs from the configuration with the `anvil-yaml` skill, and give every package its exact version, each with David's permission. Run `anvil --json validate .` again, then `ts_scan.py`:
    - App 1 and Mgmt: `python3 /mnt/c/dev/project-library-global/test-suite/tools/ts_scan.py {app folder}`. ST-12 and the ST-10 checks of dependencies, packages and `.gitignore` pass.
    - App 3: `python3 /mnt/c/dev/project-library-global/test-suite/tools/ts_scan.py {app folder} --role app3 --config {App 1 folder}/tests/ts-config.yaml --junit {project library}/pdlf-outputs/b11/{slug}-b11-{run}-scan.xml`. The ST-10 checks of code held, dependencies, packages and `.gitignore` pass; every other finding is left to Phase G. The scanner does not check App 3's sign-in settings and accepts more than one dependency, so the agent compares both with the configuration itself (tests ST-12 and ST-10).

    Save the changes with the command of the configuration.
31. App 3: section 5 ends here; return to item 25. It holds no code and gets no test setup; its tables, startup module, scheduled tasks and README are Step 47's. App 1 and Mgmt: continue. The `.gitignore` is in place before `.env` exists.
32. Check `tests\logic\`, `tests\integration\` and `tests\security\` exist, and create any that is missing. Copy `conftest.py`, `pytest.ini` and `ts-config.yaml` from the test templates into `tests\`, and set `role: app1` in `ts-config.yaml`. A copy that exists and differs from its template is replaced as the configuration sets out. Copy the theme's `component-inventory.yaml` into `tests\`. Copy `test_pr09_environment.py` into `tests\integration\`.
33. Give David the command for `.env` in the configuration, with the app folder filled in. Wait until he confirms. Never read or write `.env`. Where `.env` exists, ask for no new one.
    - Where the app's hosted App 1 exists: give David the `init-hosted` command of [[[default:test-suite/ts-method|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md) section 3 too, with the app folder filled in, and wait until he confirms. Never read that keys file. Where it exists, ask for nothing.
34. Start the local runtime: `bash /mnt/c/dev/project-library-global/test-suite/tools/ts_local.sh {app folder} start`. If it does not start: stop and raise a deviation.
35. Run test PR-09: `bash /mnt/c/dev/project-library-global/test-suite/tools/ts_local.sh {app folder} run pytest tests/integration/test_pr09_environment.py -m local --junitxml={project library}/pdlf-outputs/b11/{slug}-b11-{run}-pr09.xml`.
36. Stop the local runtime with `ts_local.sh {app folder} stop`. If PR-09 failed: stop and raise a deviation. The method is in [[[default:test-suite/ts-method|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md) section 3. Return to the route's next item.

## 6. Common to routes A and B, and Mgmt's first entry

37. Run `setup-matt-pocock-skills` in the project library, giving it the fixed answers in the configuration. Pass the context pack. David confirms. Never create a `CLAUDE.md`. Run it only if `docs\agents\` is empty or differs from the fixed answers.
38. Register the project library in GBrain as the federated source `{slug}-project-library`, unless it is already registered.
39. Where the library is not yet in `mb-doc-check.sources`, in `commit-all.sh` or under the commit hook, give David the exact lines that add `{slug}-project-library` to the first two, and the command that installs the hook. Where the project is not in the project table of the skill `mb-project-docs` (`C:\mybizz\mb-project-docs\mb-project-docs.md`, Section 1, Step 1) or in the project list of the skill `mb-close-out` (`C:\mybizz\mb-close-out\mb-close-out.md`, Step 3), give David the exact lines that add it to both: without them the step's close-out stops. Wait until he confirms they are done.
40. Update the `projects` row: `library_path`, `gbrain_source_docs` and the path and Anvil address of every app known so far.
41. Where the library's GBrain source is new, give David the prompt in the configuration, for Claude Code, that refreshes the system documents of GBrain and `mb-doc-check`, because each lists every source. Wait until he confirms it ran.

## 7. Route B — refiling the project library in place

42. Routes A and C: continue at section 8. Route B: continue here.
43. If no file needs moving, write no map and continue at section 8. Otherwise write the refile map `wip\context-migration-map.md` in the project library: a table with two columns, the current path and the new path, each written in backticks, relative to the library, and one row for every tracked file that is not in the folder these rules give it. Place each file by what belongs in each folder, as the configuration states under Standard folders, and by these rules: a document about one feature goes to that feature's folder in `features\` under the file name `docstd-feature-organisation` gives it; a document modelled on a standard document takes that document's place in `docs-standard-local\`, replacing a placeholder where one stands; a decision goes to `adr-local\` as `adr-{name}.md`; a policy to `policy-local\` as `pol-{name}.md`; a specification to `specifications-local\` as `spec-{name}.md`; a procedure to `standard-operating-procedures-local\` as `sop-{name}.md`; every other working document to `docs-local\`. The library's own `AGENTS.md`, `README.md` and `.gitignore` stay where they are and get no row. Present the map to David row by row. Wait until he approves it.
44. Run refiling commands 1 and 2 in the configuration, one at a time: save the map, then check it. If the check reports a problem: correct the map and run both again; a row that then gives a file another place than David approved is shown to him first. Continue only when the check ends `Check passed`.
45. Run refiling commands 3 and 4, one at a time: the run, then the save. It ends `SAVED`. If it says `STOPPED`: find the cause and correct it.
46. Run refiling command 5, the link check of the project library. If any link points to nothing: find what it meant and correct it.
47. Check that every file the map named is at its new path and nothing remains at its old one. If not: stop and raise a deviation.
48. Continue at section 8.

## 8. The end, for every route

49. For entries 02 and 03: write the entry point's checks file and Step Receipt into `pdlf-outputs\a02\` or `pdlf-outputs\a03\`, generated from its entry row, under the names in [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md).
50. Run `mb-sentinel-review` for Step 11 at High scrutiny on what this step created. On Flag or Escalate: stop and present it to David. Check the review's `triage_findings` row exists.
51. Run [[[pdlf:pdlf-library/operating-procedures/sop-health-check|SOP: Health Check]]](C:/pdlf/pdlf-library/operating-procedures/sop-health-check.md) as the self-audit. Report every failure. Fix nothing without David's permission.
52. Check every test in the test specification has passed. Record each result whose tool writes no JUnit XML (PR-01, ST-01, PR-06, PR-04, PR-02) in `pdlf-outputs\b11\{slug}-b11-{run}-checks.xml`, naming its evidence; save the `anvil --json validate` output and the gitleaks report beside it.
53. Complete the Step 11 `steps` row with the ledger values in the configuration, and write the Step Receipt and the Full BFT record.
54. Explain what was done and why. Close the step and end with the step report, as Closing a Step of [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) sets out.
