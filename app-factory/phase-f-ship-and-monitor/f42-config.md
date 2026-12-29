---
title: "f42-config"
doc-id: "mb-ae23ef5b"
updated: "2026-12-28"
type: step
tags: ["PDLF", "hosting", "security"]
aliases: ["mb-ae23ef5b"]
---
# Step 42 — Release to App 2: Configuration

The fixed values of Step 42. Agent-facing. What the agent does, in order: [[[pdlf:app-factory/phase-f-ship-and-monitor/f42-reference|Step 42 Reference]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f42-reference.md). What the step is and why: [[[pdlf:app-factory/phase-f-ship-and-monitor/f42-explainer|Step 42 Explainer]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f42-explainer.md). What it must prove: [[[pdlf:app-factory/phase-f-ship-and-monitor/f42-test-spec|Step 42 Test Specification]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f42-test-spec.md).

`{run}` and `{app}` are as [[[pdlf:app-factory/phase-a-init/a01-config|Step 1 Configuration]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) defines them; `{app2_package}` is App 2's `package_name`, and `{app1_package}` App 1's at the tag. `{tag}` is the release's tag.

## Identity

| Item | Value |
|---|---|
| Step | 42, Release to App 2 |
| Phase | F, Ship and Monitor |
| Carried out by | Claude Code prepares, checks and saves App 3 and `{slug}-deploy`; David commits App 2, tags the three repositories and does the Resolve step |
| Runs for | A product's releases: its first run, each feature and correction run, each Release run. Not in Mgmt's route |
| Previous step | 50 |
| Next step | 51 |
| Stops for David | App 2's commit; each repository's tag; the Resolve step; making the image package public, the first time; the Mgmt release screen; the end |
| Gate | None |
| BFT level | Light |
| Sentinel scrutiny | None |
| Conditional | No. The rehearsal versions only at a first release |

A **first release** of a product is one where `{slug}-deploy` holds no tag `v0.9.0`.

## Canonical folders

| Body | Folders |
|---|---|
| `project-library-global` | `specifications-global\` (deployment; client app and deploy); `test-suite\` |
| The project | `docs-local\schema-migration-log.md`, `docs-local\platform-record.md`; `pdlf-outputs\f41\` |

## Skills and tools

| Skill or tool | Used for |
|---|---|
| The App 3 script | Bringing App 3's `anvil.yaml` level with App 1's at the tag, and checking it: [[[pdlf:app-factory/phase-g-platform-and-launch/g47-reference\|Step 47 Reference]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g47-reference.md), The App 3 script |
| `anvil-yaml` | A new scheduled task in App 3's `anvil.yaml`, which the script leaves to App 3. It ends with `anvil --json validate` |
| `wizard` | David's numbered hand actions, written as steps in the conversation, never a script that asks for a key |
| `ts_scan.py`, `ts_local.sh`, `ts_report.py` | As [[[default:test-suite/ts-method\|Test Suite — Method]]](C:/dev/project-library-global/test-suite/ts-method.md) sets out |
| `docker`, `trivy`, `cosign` | The image's digest, scan and signature; run outside the sandbox, with David's approval |
| `gitleaks` | The secret scan |

## Inputs

| Input | Where |
|---|---|
| Release tag and commit | Lines `Release tag:` and `Release commit:` of `pdlf-outputs\f41\{slug}-f41-{run}-receipt.md` |
| Migration plan | `docs-local\schema-migration-log.md`, section `## Release {tag}` |
| Server packages | `## Server packages` of `pdlf-outputs\f41\{slug}-f41-{run}-readiness.md` |
| App 1, App 2 | `C:\dev\dev-{slug}\{slug}-app1`, `{slug}-app2` |
| App 3 | `C:\dev\dev-{slug}\{slug}-app3`, from Step 47 |
| Deployment repository | `C:\dev\dev-{slug}\{slug}-deploy`, from Step 48: `requirements.txt`, `release-pins.yaml`, the build workflow `.github\workflows\build.yml` |
| Report token | A GitHub Actions secret of `{slug}-deploy`, set at Step 50; `docs-local\platform-record.md` records it. The agent never sees it |

## The three repositories

| Repository | Brought level with App 1's tag |
|---|---|
| App 2 | The tag's complete file tree, copied over App 2's as one new change. App 2 keeps its own `name` and `package_name`; form templates name `{app2_package}` where the tag names `{app1_package}`. Nothing is force-pushed |
| App 3 | Its `anvil.yaml` equals App 1's at the tag but for App 3's own keys, so tables and sign-in settings come across; new scheduled tasks added. No form, no server module, no data |
| `{slug}-deploy` | `requirements.txt` holds the server packages at the versions App 1 uses; `release-pins.yaml` (`m3`, `routing`) holds the commits the tag uses. The App Server version is not changed |

The copy, in `{slug}-app2`, after its own `name` and `package_name` lines are noted:

```bash
git rm -r -q --ignore-unmatch . && git -C ../{slug}-app1 archive {tag} | tar -x
find . -name form_template.html -exec sed -i -E 's/((layout|container|type|prop:item_template)=")({app1_package})\./\1{app2_package}./g' {} +
```

Then the two noted lines are put back in `anvil.yaml`.

## Order of the three tags

App 2, then App 3, then `{slug}-deploy`. The push of the `{slug}-deploy` tag starts the build workflow, so it is last.

App 3 and `{slug}-deploy`, where they changed, are first saved by the agent with `bash /mnt/c/mybizz/scripts/pdlf-commit.sh {slug} {repository} "{tag}"`, `{repository}` being `{slug}-app3` or `{slug}-deploy`.

| Repository | David's command |
|---|---|
| App 2 | `cd /mnt/c/dev/dev-{slug}/{slug}-app2 && git pull && gcp "{tag}" && git tag {tag} && git push origin {tag}` |
| App 3, `{slug}-deploy`, and App 2 unchanged | `cd /mnt/c/dev/dev-{slug}/{repository} && git pull && git tag {tag} && git push origin {tag}` |
| A rehearsal version | `cd /mnt/c/dev/dev-{slug}/{repository} && git tag {version} {tag}^{commit} && git push origin {version}` |

## The image

| Item | Value |
|---|---|
| Name | `ghcr.io/sassycomapp/{slug}:{tag}` |
| Public | The registry's first image is private. David makes the package public once: GitHub, **Packages**, `{slug}`, **Package settings**, **Change visibility**, **Public**. Without it Mgmt's servers cannot pull the image |
| Digest | `docker buildx imagetools inspect ghcr.io/sassycomapp/{slug}:{tag}` |
| Signature | `~/mybizz-test-tools/bin/cosign verify` on the image by digest, with the certificate identity and issuer of the build workflow at `{tag}`, as Step 48's configuration (`g48-config.md`) sets out |
| Scan | `~/mybizz-test-tools/bin/trivy image --severity HIGH,CRITICAL --exit-on-eol 1 --format json --output OUT.json ghcr.io/sassycomapp/{slug}@sha256:...`. The workflow's scan judges: no end-of-life software; no High or Critical finding whose fix is more than 14 days old |
| Suite on the image | `bash ts_local.sh APP1_FOLDER image-start ghcr.io/sassycomapp/{slug}@sha256:...`, then `... run pytest tests --junitxml=OUT.xml`, then `... image-stop` |
| Reported to Mgmt | The workflow reports it. David confirms Mgmt's release screen shows the tag and digest, with no finding past its date |

## The versions of a first release

After `{tag}` has passed every check, `v0.9.1` is built from the same commits, then `v0.9.0`. Each is checked for its digest, its signature and its report before the next is tagged; `v0.9.0` is reported last. The suite's result on `{tag}` stands for them. A version whose tag is already on GitHub is not built again.

## A failure

| Found | What happens |
|---|---|
| Before a tag is pushed, in what this step prepared | Corrected in this step, then checked again |
| A fault in the app's own code, its package name in Python included | [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline\|Spec: Execution Discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md), A Failure at Step 41 or Later |
| After a tag is pushed, in App 3 or `{slug}-deploy` only | No tag is moved. The rows of Step 41 and of this step go back to `pending`; Step 41 runs again and tags the next patch number; the fix is made here |
| The workflow failed for a reason outside the repositories | David re-runs the workflow on the same tag |
| A fault in Mgmt or the platform | The same rule, item 8 |

## Outputs

| Output | Where | Read by |
|---|---|---|
| App 2, App 3, `{slug}-deploy`, tagged `{tag}` | The three repositories | 48, 51 |
| Image record | `pdlf-outputs\f42\{slug}-f42-{run}-image.md`: table `Images` (version, digest, signature, scan, suite on the image, reported to Mgmt) and a line `Release image:` | 42A, 51, 44 |
| Image report | Mgmt | 51, 44 |
| Scan reports and suite results | `…-trivy.json`, `…-suite.xml` in the same folder | 44 |
| Test results | `…-checks.xml` | 44 |
| Step Receipt | `…-receipt.md` | 51 |
| Ledger | the Step 42 `steps` row; its BFT record | 51 |

All paths without a repository name are inside `{slug}-project-library\`.

## Ledger values

| Column | Value |
|---|---|
| `step_number` | `42` |
| `step_type` | `manual` |
| `skill_family` | `manual` |
| `run` | From the entry record |
| `ticket` | Empty |
| `app_number` | From the entry record |
| `status` | `complete` when the signed image of `{tag}` has passed the suite and is reported to Mgmt, and at a first release the rehearsal versions are reported |
| `notes_for_next_session` | The last finished item |
| `synthesized` | `false` |
| `artifact_path` | `pdlf-outputs\f42\{slug}-f42-{run}-image.md` |
| `inputs_used` | Steps 41 and 50 |

## Links

- **Governs:** [[[default:specifications-global/spec-deployment]]](C:/dev/project-library-global/specifications-global/spec-deployment.md) (releases); [[[default:specifications-global/spec-client-app-and-deploy]]](C:/dev/project-library-global/specifications-global/spec-client-app-and-deploy.md) (App 3 and release repository); [[[default:adr-global/adr-dependency-update-model]]](C:/dev/project-library-global/adr-global/adr-dependency-update-model.md) (how clients get updates); [[[pdlf:pdlf-library/specifications-local/spec-execution-discipline]]](C:/pdlf/pdlf-library/specifications-local/spec-execution-discipline.md) (how every step runs); [[[pdlf:pdlf-library/specifications-local/spec-artifact-handover]]](C:/pdlf/pdlf-library/specifications-local/spec-artifact-handover.md) (what every step hands over).
- **Uses:** [[[pdlf:app-factory/phase-a-init/a01-config]]](C:/pdlf/app-factory/phase-a-init/a01-config.md) (names, commands and the app's documents); [[[pdlf:app-factory/phase-f-ship-and-monitor/f41-config]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f41-config.md) (the release tag); [[[pdlf:app-factory/phase-g-platform-and-launch/g47-config]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g47-config.md) (App 3's script); [[[pdlf:app-factory/phase-g-platform-and-launch/g48-config]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g48-config.md) (the image and its signature); [[[pdlf:app-factory/phase-g-platform-and-launch/g50-config]]](C:/pdlf/app-factory/phase-g-platform-and-launch/g50-config.md) (the report token); [[[default:test-suite/ts-method]]](C:/dev/project-library-global/test-suite/ts-method.md) (how tests are run); [[[default:anvil-docs/deployment/dependencies]]](C:/dev/project-library-global/anvil-docs/deployment/dependencies.md) (dependency on App 2); [[[default:anvil-docs/deployment/runtime-repo-dependencies]]](C:/dev/project-library-global/anvil-docs/deployment/runtime-repo-dependencies.md) (dependency by repository); [[[default:anvil-docs/server/scheduled-tasks]]](C:/dev/project-library-global/anvil-docs/server/scheduled-tasks.md) (scheduled tasks); [[[pdlf:pdlf-library/templates-local/step-receipt-template]]](C:/pdlf/pdlf-library/templates-local/step-receipt-template.md) (the receipt).
- **Tested by:** [[[pdlf:app-factory/phase-f-ship-and-monitor/f42-test-spec]]](C:/pdlf/app-factory/phase-f-ship-and-monitor/f42-test-spec.md).
- **Topics:** PDLF; hosting; security.
