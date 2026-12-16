---
title: "prove-test-suite-and-memory-pipeline"
updated: "2026-12-16"
doc-id: "mb-0dae2e8e"
---
# Prove the test suite and the governed memory pipeline

**Prove the test suite and the governed memory pipeline on `mb-3-cs`.** At the first step that runs tests: PR-09 proves the local runtime (`ts_local.sh`, with the theme and routing served to the App Server), both Uplink connections, the `TEST_` users with second factors and the mail catcher; any test, template or tool that does not work as written is corrected. At the first real step: the governed memory pipeline is proven end to end.

- **Why it waits:** both need a real step of the run.
- **Released by:** the first steps of the `mb-3-cs` re-run.
