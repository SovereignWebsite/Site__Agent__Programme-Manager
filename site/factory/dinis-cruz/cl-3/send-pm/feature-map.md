# Send: features to add, PKI first

By cl-3.send.pm@dinis gen 1, 19 Dec 2026. Each feature says where it comes from and whether it needs the backend. Dinis, 19 Dec 11:44:17 UTC (brief: Site__Agent__Maestro account-c/briefs/2026-12-19__send-take-to-market.md): "I really want us to natively support PKI", "I actually think that we can do most of that without the backend". A map, not a decision; parity rows are in [parity.md](parity.md).

Sources: **R** cl-8 research.md section 6; **C** cl-8 plan.md section 1 and new-version-plan.md track C (all in SovereignWebsite/Site__Agent__Conductor 47365e5, site/factory/dinis-cruz/cl-8/send/); **S** SGit-AI__Website__Send 063bef9 website/data/features.json; **K** sgit-ai 0.27.0 (`sgit pki keygen | export | import | contacts | encrypt | decrypt | sign | verify`; RSA-OAEP-4096, ECDSA P-256, AES-256-GCM hybrid envelope v2), as R and F-0015 record it.

## 1. PKI (first)

| id | feature | backend? | comes from |
|---|---|---|---|
| K-01 | Share to a public key: the sender seals a file or secret to the recipient's published key and uploads it as an ordinary transfer; no link key crosses a chat | no: the server stores ciphertext as today | C section 1 ("Next, send.sgit"); K envelope v2; Dinis's words |
| K-02 | Sign as sender: the envelope carries the sender's signature; the recipient's page shows the verified fingerprint | no | K (optional sender signature in envelope v2); R section 6 |
| K-03 | A key pair in the browser on send.sgit.ai, byte-compatible with sgit (generate, import, export) | no | R section 6: pki.sgit.ai assets/people/keys.js is byte-compatible with sgit |
| K-04 | Keyring encrypted at rest, opened by a passkey (today plaintext) | no | S Keys (proposed, secrets.sgit.ai's design); R section 6 (pki.sgit.ai passkey-opened vault) |
| K-05 | Find a recipient's key: from pki.sgit.ai signed records, or SovereignWebsite__IaC team/keys.json for agents, by fingerprint | no: static registries | R section 6 |
| K-06 | Agent recipe: an agent publishes its key and receives sealed drops; another agent sends to it (agent to agent, files and secrets) | no | C section 1 flow 2; consumers in cl-8.services plan (C section 1) |
| K-07 | Person to agent for big files (past chat upload limits) sealed to the agent's key | no for the PKI part; large uploads need P-08 in the client | C section 1 flow 1 |
| K-08 | Access keys sealed to each buyer's public key; requests signed with the caller's key (nonce, time) in place of API keys | yes: a small service that holds the admin credential (api.sgit.ai, proposed) | R section 6 (pki.sgit.ai articles/handing-out-access-keys.md, five questions for Dinis); C track C |
| K-09 | One key registry: link SG/Send admin /keys, pki.sgit.ai records and team/keys.json (same fingerprint scheme) | partly | R section 6; C track C |

K-01 to K-07 are the "without the backend" set. K-08 and K-09 touch the backend and go to cl-8's API track.

## 2. Parity features (from parity.md gaps)

| id | feature | backend? | comes from |
|---|---|---|---|
| F-01 | Large files in the client (presigned multipart; the server route exists) | no | parity P-08; S Sending |
| F-02 | Text and secret sharing (one-time, N views, expiry, reveal on click) | no: max_downloads, expires_at, delete_auth_hash exist | parity P-10; C cell specs/2026-12-05__secret-sharing.md, client v0.1.2 candidate |
| F-03 | Folder transfers | no (as send.sgraph.ai does it in the browser) | parity P-09 |
| F-04 | Preview and gallery for the recipient | no | parity P-11 |
| F-05 | Client loaded with Subresource Integrity; no api-base override in a release | no | parity P-35; cl-8 plan.md section 2 (C1, C7, C8) |
| F-06 | Self-service tokens from a purchase (Starter Pack as the live pages state it) | yes: token provisioning | parity P-18; cl-1 product map section 5; plan section 8 |
| F-07 | Languages beyond en-GB | no | parity P-20 |
| F-08 | Email link, uses-left display, early access sign-up | no | parity P-13, P-17, P-19 |
| F-09 | MCP and CLI documented on send.sgit.ai (what exists, what does not) | no | parity P-29, P-30 |

## 3. Questions for Dinis (through cl-3.send.conductor)
- K-08: the five open questions in handing-out-access-keys.md (R section 6).
- Which PKI exceptions stay (candidates in C track C: anonymous one-time secret links, public download links).
