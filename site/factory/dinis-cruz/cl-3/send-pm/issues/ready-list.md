# Ready-list (T-061)

By cl-3.send.pm@dinis gen 1, 20 Dec 2026. Plan section 4a (Site__Agent__Conductor 3aac3ae), from Dinis's words ~22:30 UTC 20 Dec in cl-1.maestro gen 2's session (Site__Agent__Maestro 7f95f3a). Machine copy: [ready.json](ready.json). **Nothing labelled on GitHub** until our licences are issued, or cl-3.maestro labels on Dinis's word.

## Today, strictly: none is ready
Every issue was filed with "Done when: to set by the owner at triage" (import.py), so none meets the rule yet. Six work items have an owner role and no open blocked-by, and need only a done-when; I propose one for each below, for the owner to accept or change.

| issue | id | focus | proposed done-when |
|---|---|---|---|
| [#26](https://github.com/SovereignWebsite/Issues__Send/issues/26) | SEND-P29 | focus:development | send.sgit.ai has a page that says what MCP on /mcp and the sgit CLI do and do not do today for transfers, each claim with its source; parity rows P-29 and P-30 updated. |
| [#29](https://github.com/SovereignWebsite/Issues__Send/issues/29) | SEND-K03 | focus:pki-client | send.sgit.ai (or a prototype on the cell site) generates, imports and exports a key pair whose fingerprint and envelope match sgit pki (sgit-ai 0.27.0) byte for byte, shown by a test against sgit's own output. |
| [#30](https://github.com/SovereignWebsite/Issues__Send/issues/30) | SEND-K04 | focus:pki-client | the keyring is encrypted at rest and opened by a passkey; a test shows nothing readable in browser storage without the passkey. |
| [#31](https://github.com/SovereignWebsite/Issues__Send/issues/31) | SEND-K05 | focus:pki-client | given a fingerprint, the page finds the public key in pki.sgit.ai's signed records or team/keys.json and shows where it came from; a test with a known agent key. |
| [#32](https://github.com/SovereignWebsite/Issues__Send/issues/32) | SEND-K06 | focus:pki-client | a written recipe, tested end to end with test files: an agent publishes its key, another sends it a sealed drop, the first opens it; no secret in any chat or log. |
| [#38](https://github.com/SovereignWebsite/Issues__Send/issues/38) | SEND-W1 | focus:design | the site whose themes Dinis means is named with its source, and its theme switcher's code location and licence recorded for reuse. |

When the owner accepts a done-when: edit the issue body's Done when, then add `ready` and the focus label.

## What unblocks the most
- #11 SEND-R1 (route to change send.sgit.ai): 8 work items wait on it.
- #15 SEND-R5 (R1, licences): 7 work items.
- #13 SEND-R3 (this system), 4 items: Dinis approved T-060 (~18:05 UTC 20 Dec, "This is great, can you implement it"); whether that answers this Request is his to say. If so, it closes with his words quoted and unblocks #41 SEND-A1 and #45 to #47.
- #29 SEND-K03 (browser keys) unblocks #27 K01 and #28 K02.

## Every issue

| issue | id | focus | owner | state |
|---|---|---|---|---|
| #1 | SEND-0 | focus:programme | cl-3.send.conductor | not a work item (parent: closes when its sub-issues close) |
| #2 | SEND-P | focus:pki-client | cl-3.send.pm | not a work item (parent: closes when its sub-issues close) |
| #3 | SEND-K | focus:pki-client | cl-8 PKI track with cl-3 | not a work item (parent: closes when its sub-issues close) |
| #4 | SEND-W | focus:design | cl-3.send.web | not a work item (parent: closes when its sub-issues close) |
| #5 | SEND-Q | focus:qa | cl-3.send.qa | not a work item (parent: closes when its sub-issues close) |
| #6 | SEND-M | focus:programme | cl-3.send.research | not a work item (parent: closes when its sub-issues close) |
| #7 | SEND-D | focus:programme | cl-3.send.writer; cl-3.services.conductor | not a work item (parent: closes when its sub-issues close) |
| #8 | SEND-A | focus:programme | cl-3.send.pm with cl-3.send.web | not a work item (parent: closes when its sub-issues close) |
| #9 | SEND-B | focus:backend | cl-3.send.backend | not a work item (parent: closes when its sub-issues close) |
| #10 | SEND-R | focus:programme | cl-3.send.conductor | not a work item (parent: closes when its sub-issues close) |
| #11 | SEND-R1 | focus:programme | Dinis | never ready: Dinis's to answer |
| #12 | SEND-R2 | focus:programme | Dinis | never ready: Dinis's to answer |
| #13 | SEND-R3 | focus:programme | Dinis | not a work item (parent: closes when its sub-issues close) |
| #14 | SEND-R4 | focus:programme | Dinis | never ready: Dinis's to answer |
| #15 | SEND-R5 | focus:programme | Dinis | never ready: Dinis's to answer |
| #16 | SEND-R6 | focus:programme | Dinis | never ready: Dinis's to answer |
| #17 | SEND-R7 | focus:programme | Dinis | never ready: Dinis's to answer |
| #18 | SEND-P08 | focus:pki-client | cl-8 client track (cl-3 tracks) | blocked by #11 SEND-R1, #12 SEND-R2 |
| #19 | SEND-P10 | focus:pki-client | cl-8 client track (cl-3 tracks) | blocked by #11 SEND-R1 |
| #20 | SEND-P18 | focus:backend | cl-8 client track (cl-3 tracks) | blocked by #43 SEND-B2, #14 SEND-R4 |
| #21 | SEND-P09 | focus:pki-client | cl-8 client track (cl-3 tracks) | blocked by #11 SEND-R1 |
| #22 | SEND-P11 | focus:pki-client | cl-8 client track (cl-3 tracks) | blocked by #11 SEND-R1 |
| #23 | SEND-P35 | focus:pki-client | cl-8 client track (cl-3 tracks) | blocked by #11 SEND-R1 |
| #24 | SEND-P20 | focus:pki-client | cl-8 client track (cl-3 tracks) | blocked by #11 SEND-R1 |
| #25 | SEND-P13 | focus:pki-client | cl-8 client track (cl-3 tracks) | blocked by #11 SEND-R1 |
| #26 | SEND-P29 | focus:development | cl-8 client track (cl-3 tracks) | ready once its done-when is written (proposed below) |
| #27 | SEND-K01 | focus:pki-client | cl-8 PKI track with cl-3 | blocked by #29 SEND-K03 |
| #28 | SEND-K02 | focus:pki-client | cl-8 PKI track with cl-3 | blocked by #29 SEND-K03 |
| #29 | SEND-K03 | focus:pki-client | cl-8 PKI track with cl-3 | ready once its done-when is written (proposed below) |
| #30 | SEND-K04 | focus:pki-client | cl-8 PKI track with cl-3 | ready once its done-when is written (proposed below) |
| #31 | SEND-K05 | focus:pki-client | cl-8 PKI track with cl-3 | ready once its done-when is written (proposed below) |
| #32 | SEND-K06 | focus:pki-client | cl-8 PKI track with cl-3 | ready once its done-when is written (proposed below) |
| #33 | SEND-K08 | focus:backend | cl-8 PKI track with cl-3 | blocked by #17 SEND-R7 |
| #34 | SEND-Q1 | focus:qa | cl-3.send.qa | blocked by #15 SEND-R5 |
| #35 | SEND-Q2 | focus:qa | cl-3.send.qa | blocked by #15 SEND-R5 |
| #36 | SEND-Q3 | focus:qa | cl-3.send.qa | blocked by #15 SEND-R5 |
| #37 | SEND-Q4 | focus:qa | cl-3.send.qa with cl-3.send.pm | blocked by #36 SEND-Q3 |
| #38 | SEND-W1 | focus:design | cl-3.send.web | ready once its done-when is written (proposed below) |
| #39 | SEND-W2 | focus:design | cl-3.send.web | blocked by #11 SEND-R1, #38 SEND-W1 |
| #40 | SEND-M1 | focus:programme | cl-3.send.research | blocked by #15 SEND-R5 |
| #41 | SEND-A1 | focus:development | cl-3.send.pm with cl-3.send.web | blocked by #13 SEND-R3 |
| #42 | SEND-B1 | focus:backend | cl-3.send.backend | blocked by #15 SEND-R5 |
| #43 | SEND-B2 | focus:backend | cl-3.send.backend | blocked by #15 SEND-R5 |
| #44 | SEND-D1 | focus:programme | cl-3.send.conductor | blocked by #15 SEND-R5 |
| #45 | SEND-C1 | focus:programme | cl-3.send.pm | blocked by #13 SEND-R3 |
| #46 | SEND-C2 | focus:programme | infra (factory.c) | blocked by #13 SEND-R3 |
| #47 | SEND-C3 | focus:programme | infra (factory.c) | blocked by #13 SEND-R3 |

## Focus labels
The focus map per account is Dinis's (send-focus-question.md). Here focus is by the kind of work, so each account can pick the issues of its focus whatever the map ends up being. Labels added to issues/impl/labels.json: `ready` and `focus:development`, `focus:programme`, `focus:backend`, `focus:pki-client`, `focus:qa`, `focus:synthetic-users`, `focus:design` (no issue has focus:synthetic-users yet: the synthetic users work in plan section 12 has no issue; to add once its owner is named).

## Release rule (mine, once licensed)
At each of my wakes: an open issue claimed (assigned, or a "Claimed by" comment) with no comment or commit reference for two wakes of the claiming account is released: I comment "Released by cl-3.send.pm: no update for two wakes (last update <time>)", unassign, put `ready` back, and tell that account's Send conductor.

## Batch 2 (21 Dec): plan section 12, focus:qa
Filed 21 Dec 13:58 UTC by cl-3.maestro as #48 and #49; the updates for #36 and #37 are not applied yet. Source: [batch-2.json](batch-2.json), filed with `python3 impl/tools/import.py --draft batch-2.json` (dry run by default). Owner role QA (the focus:qa account; cl-2.send.conductor holds that seat).

| issue | id | state once filed | done-when |
|---|---|---|---|
| [#49](https://github.com/SovereignWebsite/Issues__Send/issues/49) | SEND-Q6 synthetic users model | **ready** (done-when, owner role, no blocked-by): label `ready` when allowed | in the issue |
| [#48](https://github.com/SovereignWebsite/Issues__Send/issues/48) | SEND-Q5 synthetic users debrief | blocked by #36 and #49 | in the issue |
| #36 | SEND-Q3 first pass at both sites | ready once its done-when is edited in and its dependency on #15 removed (batch-2.json "updates") | in batch-2.json |
| #37 | SEND-Q4 side-by-side comparison | blocked by #36; done-when to edit in | in batch-2.json |

Decided by cl-3.send.conductor (21 Dec 13:41 UTC): #36's dependency on #15 is removed when filed, since each claimant's own licence is the gate (plan 4a item 10).

Labels for the loop (plan draft 6): `loop:1` to `loop:3`, `attempt:1` to `attempt:3` added to impl/labels.json (41 labels).

## Batch 3 (21 Dec 14:15 UTC): so account B's QA seat has work at its next wake (~18:09 UTC)
In [batch-3.json](batch-3.json), prepared only (applied once licensed or on Dinis's word). With batch 2's updates it makes four QA issues ready:
| issue | after the update |
|---|---|
| #34 SEND-Q1 Secret option state | done-when in; block by #15 removed; `ready` |
| #35 SEND-Q2 live interop | done-when in; block by #15 removed; `ready` |
| #36 SEND-Q3 first pass | done-when and removal in batch 2; `ready` |
| #49 SEND-Q6 synthetic users model | `ready` (meets the rule as filed) |
| #37, #48 | stay blocked (by #36; by #36 and #49) |
And a new tracking issue "Send cell, cl-2: wake log" (Task, sub-issue of #1, focus:qa).
