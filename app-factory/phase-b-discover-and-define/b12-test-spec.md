---
title: "b12-test-spec"
updated: "2026-12-26"
doc-id: "mb-8ab64548"
type: test
aliases: ["mb-8ab64548"]
---
# Step 12: Office hours — Test Specification

**Proves:** The design doc of the run is complete, measurable, bound by the platform's facts and the common aspects, approved by David and free of anything secret.

Tests are defined in [[[default:test-suite/ts-catalogue]]](C:/dev/project-library-global/test-suite/ts-catalogue.md) and, for the PR tests, in [[[pdlf:pdlf-library/specifications-local/spec-pdlf-process-tests]]](C:/pdlf/pdlf-library/specifications-local/spec-pdlf-process-tests.md). Evidence is saved in `{slug}-project-library\pdlf-outputs\b12\`; every result is recorded in `{slug}-b12-{run}-checks.xml`, naming its evidence, as `ts-method` section 5 sets out.

| Test | Applied here |
|---|---|
| PR-01 | The entry record is complete, and every step and gate Step 12 depends on is complete or passed. |
| DC-01 | Every success criterion has a metric, a threshold and a method; no requirement uses a vague term or bundles two needs. |
| DC-02 | Every section of the fixed structure is present, in order; the Constraints section states one app and one database per client, server authority, public client code, each client instance in its own container with its own database, and the UK GDPR; for route B, the Specification section names every feature, rule and decision of the project's documents with its source, and none is missing; every feature and decision is marked common or trade; every feature that has no feature folder states which products use it and its home; the Canonical Sources section lists every canonical file read; the 14 common aspects are each listed as shared or deviating with its reason; when a reference platform is used, its analysis is checked against its primary sources and only its domain and workflows are taken. For Mgmt, the client-instance constraints are not required, and aspects 2, 3, 8 and 9 are marked "client instance only". |
| PR-04 | Sentinel ran at Medium. |
| PR-06 | No secret is in the design docs, the research file or any copy in `pdlf-outputs\b12\` (gitleaks on the project library's working tree). |

**On failure:** The design doc is corrected with David and checked again; a secret found is removed before the step ends.
