---
title: "sign-in-proof"
doc-id: "mb-a59984b0"
updated: "2027-01-02"
type: system
tags: ["PDLF"]
aliases: ["mb-a59984b0"]
---
# Sign-in proof before ticket 05 (f-001 specification 1.10 item 5)

Read before ticket 05 of Mybizz-FDA is built. Tested on 2 January 2027 on the practice app `C:\temp\pdlf-fixture\app`, on the local runtime.

| Point | State |
|---|---|
| Server code can replace the `mfa` column | Proved: the removed device is refused, the kept device signs in |
| Sign-in works with either of two FIDO2 devices | Proved, for an Owner made by `ts_signin.py` and for an invited Owner |
| The app can tell which device signed in | Open |

## The open point

1. Anvil's sign-in answer (`get_fido_mfa_login`) holds no device number, and the stored `attestation-object` is not readable.
2. The application's own browser code can sign in and also read the number of the answering device (`rawId`, 32 bytes). This works.
3. To test next: the server calls `anvil.private.users.begin_fido_assertion` after the sign-in and finds that number in `allowCredentials`. Its place in the list is expected to be the place in the `mfa` column; not tested.
4. The practice app holds this code already. Start it with `ts_local.sh APP start`, then run `C:\temp\two-devices\proof.py` through `ts_local.sh APP run`, with `QUICK=1` for the short form.
5. If it fails: store the device number beside the factor at registration.

## Links

- **Uses:** [[[pdlf:pdlf-library/claudes-workshop/mb-1-fda-build-plan]]](C:/pdlf/pdlf-library/claudes-workshop/mb-1-fda-build-plan.md) (the build plan).
- **Topics:** PDLF.
