# Send: first issues (filed as SovereignWebsite/Issues__Send #1 to #47)

By cl-3.send.pm@dinis gen 1, 20 Dec 2026, for T-060 (Dinis, ~13:03 UTC 20 Dec, cl-3.maestro gen 13's session; brief Site__Agent__Maestro 479e6f5). Drafted as a list in a file; Dinis approved T-060 (~18:05 UTC 20 Dec) and the list was filed (see 'filed'). Ids are draft keys (SEND-...), replaced by issue numbers when filed. All public (Dinis ~16:47 UTC 20 Dec): no secret, no private person's details, no unfixed weakness detail in any issue; those are sealed in a vault and linked. Repository: SovereignWebsite/Issues__Send (name proposed).

Filed 20 Dec 2026 ~20:06 UTC by cl-3.maestro gen 13 with import.py --apply --no-types into SovereignWebsite/Issues__Send as #1 to #47. All 47 numbers checked against cl-3.maestro's list read from the API at 20:17 UTC 20 Dec: no difference.

47 issues. Machine copy: [draft.json](draft.json). Fields as proposed in [proposal.md](proposal.md) section 3.

| id | issue | type | title | parent | workstream | owner | state | blocked by | source |
|---|---|---|---|---|---|---|---|---|---|
| SEND-0 | https://github.com/SovereignWebsite/Issues__Send/issues/1 | Brief | Send, taken to market (account C's main focus) |  | programme | cl-3.send.conductor | open |  | brief 2026-12-19__send-take-to-market.md; plan.md |
| SEND-P | https://github.com/SovereignWebsite/Issues__Send/issues/2 | Feature | Parity: send.sgit.ai does at least what SG/Send does | SEND-0 | parity | cl-3.send.pm | open |  | parity.md; plan section 2 |
| SEND-K | https://github.com/SovereignWebsite/Issues__Send/issues/3 | Feature | PKI natively, mostly without the backend | SEND-0 | pki | cl-8 PKI track with cl-3 | open |  | feature-map.md section 1 |
| SEND-W | https://github.com/SovereignWebsite/Issues__Send/issues/4 | Feature | Website redesign with several themes | SEND-0 | website | cl-3.send.web | open |  | plan section 5 |
| SEND-Q | https://github.com/SovereignWebsite/Issues__Send/issues/5 | Feature | QA and synthetic users on both sites | SEND-0 | qa | cl-3.send.qa | open |  | plan section 12 |
| SEND-M | https://github.com/SovereignWebsite/Issues__Send/issues/6 | Feature | Market research and positioning | SEND-0 | market | cl-3.send.research | open |  | plan section 6 |
| SEND-D | https://github.com/SovereignWebsite/Issues__Send/issues/7 | Feature | Documentation and video | SEND-0 | docs | cl-3.send.writer; cl-3.services.conductor | open |  | plan section 4 |
| SEND-A | https://github.com/SovereignWebsite/Issues__Send/issues/8 | Feature | Public admin section | SEND-0 | admin | cl-3.send.pm with cl-3.send.web | open |  | plan section 7 |
| SEND-B | https://github.com/SovereignWebsite/Issues__Send/issues/9 | Feature | Back end: keys, logging, billing primitives (map first) | SEND-0 | backend | cl-3.send.backend | open |  | plan sections 8 and 11 |
| SEND-R | https://github.com/SovereignWebsite/Issues__Send/issues/10 | Request to Dinis | Requests to Dinis | SEND-0 | decisions | cl-3.send.conductor | open |  | plan section 10 |
| SEND-R1 | https://github.com/SovereignWebsite/Issues__Send/issues/11 | Request to Dinis | Route to change send.sgit.ai (push, fork by infra, or pull requests) | SEND-R | decisions | Dinis | waiting |  | board D-01 |
| SEND-R2 | https://github.com/SovereignWebsite/Issues__Send/issues/12 | Request to Dinis | Parity as read, and which build has the multi-gigabyte uploads | SEND-R | decisions | Dinis | waiting |  | board D-02; parity P-08 |
| SEND-R3 | https://github.com/SovereignWebsite/Issues__Send/issues/13 | Request to Dinis | Which system holds Send's issues (this proposal: GitHub Issues with an Issues-FS twin) | SEND-R | decisions | Dinis | waiting |  | board D-03; T-060 |
| SEND-R4 | https://github.com/SovereignWebsite/Issues__Send/issues/14 | Request to Dinis | Prices beyond the Starter Pack as the live pages state it | SEND-R | decisions | Dinis | waiting |  | board D-04 |
| SEND-R5 | https://github.com/SovereignWebsite/Issues__Send/issues/15 | Request to Dinis | R1: confirm cl-3.send.conductor's and cl-3.send.pm's lanes by name | SEND-R | decisions | Dinis | waiting |  | licence round |
| SEND-R6 | https://github.com/SovereignWebsite/Issues__Send/issues/16 | Request to Dinis | Are customer and token vaults exempt from 'every vault public' | SEND-R | decisions | Dinis | waiting |  | plan section 11 |
| SEND-R7 | https://github.com/SovereignWebsite/Issues__Send/issues/17 | Request to Dinis | The five open questions on sealed access keys (handing-out-access-keys.md) | SEND-R | decisions | Dinis | waiting |  | feature-map K-08 |
| SEND-P08 | https://github.com/SovereignWebsite/Issues__Send/issues/18 | Feature | Large files in the client (presigned multipart; server route exists) | SEND-P | parity | cl-8 client track (cl-3 tracks) | open | SEND-R1, SEND-R2 | P-08, F-01 |
| SEND-P10 | https://github.com/SovereignWebsite/Issues__Send/issues/19 | Feature | Text and secret sharing released on send.sgit.ai | SEND-P | parity | cl-8 client track (cl-3 tracks) | open | SEND-R1 | P-10, F-02; cl-8 client v0.1.2 candidate |
| SEND-P18 | https://github.com/SovereignWebsite/Issues__Send/issues/20 | Feature | Buy credits to token without a person (self-service tokens) | SEND-P | parity | cl-8 client track (cl-3 tracks) | open | SEND-B2, SEND-R4 | P-18, F-06 |
| SEND-P09 | https://github.com/SovereignWebsite/Issues__Send/issues/21 | Feature | Folder transfers | SEND-P | parity | cl-8 client track (cl-3 tracks) | open | SEND-R1 | P-09, F-03 |
| SEND-P11 | https://github.com/SovereignWebsite/Issues__Send/issues/22 | Feature | Preview and gallery for the recipient | SEND-P | parity | cl-8 client track (cl-3 tracks) | open | SEND-R1 | P-11, F-04 |
| SEND-P35 | https://github.com/SovereignWebsite/Issues__Send/issues/23 | Feature | Client loaded with Subresource Integrity; no api-base override in a release | SEND-P | parity | cl-8 client track (cl-3 tracks) | open | SEND-R1 | P-35, F-05; cl-8 plan section 2 |
| SEND-P20 | https://github.com/SovereignWebsite/Issues__Send/issues/24 | Feature | Languages beyond en-GB | SEND-P | parity | cl-8 client track (cl-3 tracks) | open | SEND-R1 | P-20, F-07 |
| SEND-P13 | https://github.com/SovereignWebsite/Issues__Send/issues/25 | Feature | Email link, uses-left display, early access sign-up | SEND-P | parity | cl-8 client track (cl-3 tracks) | open | SEND-R1 | P-13, P-17, P-19, F-08 |
| SEND-P29 | https://github.com/SovereignWebsite/Issues__Send/issues/26 | Feature | Document MCP and CLI on send.sgit.ai (what exists, what does not) | SEND-P | parity | cl-8 client track (cl-3 tracks) | open |  | P-29, P-30, F-09 |
| SEND-K01 | https://github.com/SovereignWebsite/Issues__Send/issues/27 | Feature | Share to a public key (seal to recipient, upload as an ordinary transfer) | SEND-K | pki | cl-8 PKI track with cl-3 | open | SEND-K03 | feature-map K-01 |
| SEND-K02 | https://github.com/SovereignWebsite/Issues__Send/issues/28 | Feature | Sign as sender; recipient page shows the verified fingerprint | SEND-K | pki | cl-8 PKI track with cl-3 | open | SEND-K03 | feature-map K-02 |
| SEND-K03 | https://github.com/SovereignWebsite/Issues__Send/issues/29 | Feature | Key pair in the browser, byte-compatible with sgit | SEND-K | pki | cl-8 PKI track with cl-3 | open |  | feature-map K-03 |
| SEND-K04 | https://github.com/SovereignWebsite/Issues__Send/issues/30 | Feature | Keyring encrypted at rest, opened by a passkey | SEND-K | pki | cl-8 PKI track with cl-3 | open |  | feature-map K-04 |
| SEND-K05 | https://github.com/SovereignWebsite/Issues__Send/issues/31 | Feature | Find a recipient's key (pki.sgit.ai records, team/keys.json) | SEND-K | pki | cl-8 PKI track with cl-3 | open |  | feature-map K-05 |
| SEND-K06 | https://github.com/SovereignWebsite/Issues__Send/issues/32 | Feature | Agent recipe: publish a key, receive sealed drops | SEND-K | pki | cl-8 PKI track with cl-3 | open |  | feature-map K-06 |
| SEND-K08 | https://github.com/SovereignWebsite/Issues__Send/issues/33 | Feature | Sealed access keys and signed requests in place of API keys | SEND-K | pki | cl-8 PKI track with cl-3 | open | SEND-R7 | feature-map K-08 |
| SEND-Q1 | https://github.com/SovereignWebsite/Issues__Send/issues/34 | Task | Check the SG/Send Secret tab state in a browser (sources disagree) | SEND-Q | qa | cl-3.send.qa | open | SEND-R5 | board G-03; parity P-10 |
| SEND-Q2 | https://github.com/SovereignWebsite/Issues__Send/issues/35 | Task | Live interop: a send.sgraph.ai link opens on send.sgit.ai | SEND-Q | qa | cl-3.send.qa | open | SEND-R5 | board G-06; parity P-15 |
| SEND-Q3 | https://github.com/SovereignWebsite/Issues__Send/issues/36 | Task | First pass at both sites: journeys, bugs, screenshots (test files only) | SEND-Q | qa | cl-3.send.qa | open | SEND-R5 | plan section 12 |
| SEND-Q4 | https://github.com/SovereignWebsite/Issues__Send/issues/37 | Debrief | Side-by-side comparison of both sites, from the parity table checked by Q3 | SEND-Q | qa | cl-3.send.qa with cl-3.send.pm | open | SEND-Q3 | plan section 12 |
| SEND-W1 | https://github.com/SovereignWebsite/Issues__Send/issues/38 | Task | Find which site's themes Dinis means; reuse its switcher | SEND-W | website | cl-3.send.web | open |  | board W-01 |
| SEND-W2 | https://github.com/SovereignWebsite/Issues__Send/issues/39 | Task | Prototype designs on the cell's site (nothing replaces send.sgit.ai) | SEND-W | website | cl-3.send.web | open | SEND-R1, SEND-W1 | board W-02 |
| SEND-M1 | https://github.com/SovereignWebsite/Issues__Send/issues/40 | Task | Sourced competitor list, positioning, prices as their pages state them, dated | SEND-M | market | cl-3.send.research | open | SEND-R5 | board M-01 |
| SEND-A1 | https://github.com/SovereignWebsite/Issues__Send/issues/41 | Feature | Public admin section: public side of the issues and the feature map | SEND-A | admin | cl-3.send.pm with cl-3.send.web | open | SEND-R3 | board M-02 |
| SEND-B1 | https://github.com/SovereignWebsite/Issues__Send/issues/42 | Task | Map logging and monitoring on the append lane plus the cache | SEND-B | backend | cl-3.send.backend | open | SEND-R5 | board M-03; plan section 11 |
| SEND-B2 | https://github.com/SovereignWebsite/Issues__Send/issues/43 | Task | Map token provisioning, purchase to token, and billing primitives | SEND-B | backend | cl-3.send.backend | open | SEND-R5 | board M-04; plan section 11 |
| SEND-D1 | https://github.com/SovereignWebsite/Issues__Send/issues/44 | Task | One video brief per flow, through cl-3.services.conductor's studio | SEND-D | docs | cl-3.send.conductor | open | SEND-R5 | plan section 4 |
| SEND-C1 | https://github.com/SovereignWebsite/Issues__Send/issues/45 | Task | Test: file, update and close one issue from a cloud session (REST) in the coordination repository | SEND-R3 | coordination | cl-3.send.pm | open | SEND-R3 | article test 3 |
| SEND-C2 | https://github.com/SovereignWebsite/Issues__Send/issues/46 | Task | CI workflow adds new issues to the hub project and sets its fields | SEND-R3 | coordination | infra (factory.c) | open | SEND-R3 | article test 4 |
| SEND-C3 | https://github.com/SovereignWebsite/Issues__Send/issues/47 | Task | Nightly Issues-FS twin: every issue as a file, with a completeness check | SEND-R3 | coordination | infra (factory.c) | open | SEND-R3 | article test 6 |
