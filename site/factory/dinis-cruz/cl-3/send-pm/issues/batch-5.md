# Batch 5: the rest of the tree, written to be read alone (draft)

Batch 5 (T-063), by cl-3.send.pm@dinis gen 1, 22 Dec 2026: bodies for the rest of the tree (#2 to #9, #18 to #49), same shape as batch 4. Done-whens from ready.json, batch-2 and batch-3 where proposed; others say 'to set by the owner at triage'. Prepared only (PATCH repos/SovereignWebsite/Issues__Send/issues/<n> {"body": ...}) once attach and licence allow, or on Dinis's word. The tracking issues (#50 onward, if filed by others) are not in it.

## #2 SEND-P

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Make send.sgit.ai do at least everything SG/Send (send.sgraph.ai) does today.

### Context
The parity table compares the two sites feature by feature (35 rows): 13 match, 8 have major gaps, 7 small, 3 unknown, and 3 where send.sgit.ai is ahead. Each gap worth closing is a sub-issue here.

### Picture
```text
  SG/Send (send.sgraph.ai)        send.sgit.ai
  large files, secrets,   ---->   close the gaps, one sub-issue each
  folders, preview, ...           (#18 to #26)
```

### Done when
Closes when all its sub-issues are closed.

### Links
- Part of #1.
- Sub-issues: #18, #19, #20, #21, #22, #23, #24, #25, #26.

### Source
parity.md; plan section 2

### Fields
- account: cl-3
- agent: cl-3.send.pm
- cell: development
- lane: parity
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #3 SEND-K

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Let people and agents share with public keys (PKI) directly in Send, mostly without changing the back end.

### Context
Dinis (19 Dec): "natively support PKI", "we can do most of that without the backend". The sender seals a file to the recipient's public key in the browser; the server stores ciphertext as today. sgit already has the keys and envelope (sgit-ai 0.27.0).

### Picture
```text
  sender --seal to recipient's public key--> ciphertext --upload as usual--> SG/Send
  recipient --download--> open with own private key   (no link key in any chat)
```

### Done when
Closes when all its sub-issues are closed.

### Links
- Part of #1.
- Sub-issues: #27, #28, #29, #30, #31, #32, #33.

### Source
feature-map.md section 1

### Fields
- account: cl-8 (with cl-3)
- agent: cl-8 PKI track with cl-3
- cell: development
- lane: pki
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #4 SEND-W

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Redesign the Send website so it looks good and explains itself, with several themes.

### Context
Dinis (19 Dec): "the website doesn't look very good", "multiple designs and multiple themes like we've done at the website". Designs are prototyped on the cell's site first; nothing replaces send.sgit.ai before the route (#11) and Dinis's review.

### Done when
Closes when all its sub-issues are closed.

### Links
- Part of #1.
- Sub-issues: #38, #39.

### Source
plan section 5

### Fields
- account: cl-3
- agent: cl-3.send.web
- cell: development
- lane: website
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #5 SEND-Q

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Check both Send sites as real users would, and compare them side by side.

### Context
QA walks send.sgraph.ai and send.sgit.ai with test files, records journeys and bugs, and builds the comparison from the parity table. Synthetic users (personas by role, use case and attitude) extend QA (Dinis, 19 Dec). The QA seat is account cl-2's.

### Picture
```text
  QA first pass (#36) --> comparison (#37)
        |
  synthetic users model (#49) --> debrief (#48)
```

### Done when
Closes when all its sub-issues are closed.

### Links
- Part of #1.
- Sub-issues: #34, #35, #36, #37, #48, #49.

### Source
plan section 12

### Fields
- account: cl-3
- agent: cl-3.send.qa
- cell: QA and docs
- lane: qa
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #6 SEND-M

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Research the market: who else does this, how they position it, and where Send differs.

### Context
Every claim with a source and a date; competitor prices only as their own pages state them. No outreach.

### Done when
Closes when all its sub-issues are closed.

### Links
- Part of #1.
- Sub-issues: #40.

### Source
plan section 6

### Fields
- account: cl-3
- agent: cl-3.send.research
- cell: development
- lane: market
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #7 SEND-D

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Documentation and video: explain how Send works, its flows and its use cases.

### Context
Dinis (19 Dec): "a crazy amount of documentation, website explanation", videos of the flows and use cases, through account C's video studio.

### Done when
Closes when all its sub-issues are closed.

### Links
- Part of #1.
- Sub-issues: #44.

### Source
plan section 4

### Fields
- account: cl-3
- agent: cl-3.send.writer; cl-3.services.conductor
- cell: QA and docs
- lane: docs
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #8 SEND-A

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
A public admin section: the work, the issues and the feature map, visible to anyone.

### Context
Dinis (19 Dec): an admin section, public, showing the public side of the issues and the features to add, PKI first. Everything here is public; never-public items are sealed in vaults and linked.

### Done when
Closes when all its sub-issues are closed.

### Links
- Part of #1.
- Sub-issues: #41.

### Source
plan section 7

### Fields
- account: cl-3
- agent: cl-3.send.pm with cl-3.send.web
- cell: development
- lane: admin
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #9 SEND-B

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Map Send's back end (keys, logging, token provisioning, billing) before anyone changes it.

### Context
Read-only maps from the code (the-cyber-boardroom/SGraph-AI__App__Send) first; changes go through cl-8's API track. Today a purchase becomes a token only by hand.

### Done when
Closes when all its sub-issues are closed.

### Links
- Part of #1.
- Sub-issues: #42, #43.

### Source
plan sections 8 and 11

### Fields
- account: cl-3
- agent: cl-3.send.backend
- cell: back end
- lane: backend
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #18 SEND-P08

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Let send.sgit.ai send large files (gigabytes), as SG/Send already does.

### Context
SG/Send's app says "Maximum upload: 10.0 GB" and its API has presigned multipart upload. send.sgit.ai's client (api.send.sgit.ai v0.1.1) refuses anything over 4 MB (ETOOLARGE). The server side exists; the client needs the multipart path.

### Picture
```text
  file > 4 MB --> send.sgit.ai client --X ETOOLARGE      (today)
  file > 4 MB --> client --presigned multipart parts--> S3 --> transfer  (wanted)
```

### Done when
to set by the owner at triage

### Links
- Part of #2.
- Waits on: #11, #12.

### Source
P-08, F-01

Ids: P-xx are rows of the parity table (parity.md), K-xx and F-xx items of the feature map (feature-map.md), and board items (A-, W-, G-, M-, D-) of board.md, all in SovereignWebsite/Site__Agent__Programme-Manager, site/factory/dinis-cruz/cl-3/send-pm/.

### Fields
- parity_gap: major
- backend: no
- account: cl-8 (with cl-3)
- agent: cl-8 client track (cl-3 tracks)
- cell: development
- lane: parity
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #19 SEND-P10

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Let send.sgit.ai share a text or secret once, with an expiry, as a one-time link.

### Context
Secret sharing is proposed on send.sgit.ai; cl-8's cell wrote a spec and a client v0.1.2 candidate (5 Dec). The API already has max downloads, expiry and delete. On SG/Send the Secret option's state is unclear (#34 checks it).

### Done when
to set by the owner at triage

### Links
- Part of #2.
- Waits on: #11.

### Source
P-10, F-02; cl-8 client v0.1.2 candidate

Ids: P-xx are rows of the parity table (parity.md), K-xx and F-xx items of the feature map (feature-map.md), and board items (A-, W-, G-, M-, D-) of board.md, all in SovereignWebsite/Site__Agent__Programme-Manager, site/factory/dinis-cruz/cl-3/send-pm/.

### Fields
- parity_gap: major
- backend: no
- account: cl-8 (with cl-3)
- agent: cl-8 client track (cl-3 tracks)
- cell: development
- lane: parity
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #20 SEND-P18

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Let a buyer get an access token without a person in the loop.

### Context
Today a buyer pays £5 for the Starter Pack, then a person issues the access token by hand. Self-service tokens need the back-end map (#43) and Dinis's prices (#14).

### Picture
```text
  pay --> (person issues token by hand) --> send     today
  pay --> token issued automatically   --> send     wanted
```

### Done when
to set by the owner at triage

### Links
- Part of #2.
- Waits on: #43, #14.

### Source
P-18, F-06

Ids: P-xx are rows of the parity table (parity.md), K-xx and F-xx items of the feature map (feature-map.md), and board items (A-, W-, G-, M-, D-) of board.md, all in SovereignWebsite/Site__Agent__Programme-Manager, site/factory/dinis-cruz/cl-3/send-pm/.

### Fields
- parity_gap: major
- backend: yes
- account: cl-8 (with cl-3)
- agent: cl-8 client track (cl-3 tracks)
- cell: back end
- lane: parity
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #21 SEND-P09

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Let send.sgit.ai send a whole folder, as SG/Send does.

### Context
SG/Send's app accepts a dropped folder; send.sgit.ai lists folder transfers as proposed.

### Done when
to set by the owner at triage

### Links
- Part of #2.
- Waits on: #11.

### Source
P-09, F-03

Ids: P-xx are rows of the parity table (parity.md), K-xx and F-xx items of the feature map (feature-map.md), and board items (A-, W-, G-, M-, D-) of board.md, all in SovereignWebsite/Site__Agent__Programme-Manager, site/factory/dinis-cruz/cl-3/send-pm/.

### Fields
- parity_gap: major
- backend: no
- account: cl-8 (with cl-3)
- agent: cl-8 client track (cl-3 tracks)
- cell: development
- lane: parity
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #22 SEND-P11

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Let the person receiving a file preview it (image, text, gallery) in the page.

### Context
SG/Send offers file viewer, gallery and download modes; send.sgit.ai only saves the file.

### Done when
to set by the owner at triage

### Links
- Part of #2.
- Waits on: #11.

### Source
P-11, F-04

Ids: P-xx are rows of the parity table (parity.md), K-xx and F-xx items of the feature map (feature-map.md), and board items (A-, W-, G-, M-, D-) of board.md, all in SovereignWebsite/Site__Agent__Programme-Manager, site/factory/dinis-cruz/cl-3/send-pm/.

### Fields
- parity_gap: major
- backend: no
- account: cl-8 (with cl-3)
- agent: cl-8 client track (cl-3 tracks)
- cell: development
- lane: parity
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #23 SEND-P35

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Make sure the browser loads exactly the reviewed encryption code on send.sgit.ai (Subresource Integrity).

### Context
send-api.js does the encryption, so the page should refuse any copy whose hash does not match the release; and the development-only option to load the API from elsewhere should not be in a release. Release items C1, C7, C8 from cl-8's security review.

### Done when
to set by the owner at triage

### Links
- Part of #2.
- Waits on: #11.

### Source
P-35, F-05; cl-8 plan section 2

Ids: P-xx are rows of the parity table (parity.md), K-xx and F-xx items of the feature map (feature-map.md), and board items (A-, W-, G-, M-, D-) of board.md, all in SovereignWebsite/Site__Agent__Programme-Manager, site/factory/dinis-cruz/cl-3/send-pm/.

### Fields
- parity_gap: major
- backend: no
- account: cl-8 (with cl-3)
- agent: cl-8 client track (cl-3 tracks)
- cell: development
- lane: parity
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #24 SEND-P20

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Offer send.sgit.ai in more languages than English.

### Context
SG/Send has seventeen locales; send.sgit.ai has en-GB only.

### Done when
to set by the owner at triage

### Links
- Part of #2.
- Waits on: #11.

### Source
P-20, F-07

Ids: P-xx are rows of the parity table (parity.md), K-xx and F-xx items of the feature map (feature-map.md), and board items (A-, W-, G-, M-, D-) of board.md, all in SovereignWebsite/Site__Agent__Programme-Manager, site/factory/dinis-cruz/cl-3/send-pm/.

### Fields
- parity_gap: major
- backend: no
- account: cl-8 (with cl-3)
- agent: cl-8 client track (cl-3 tracks)
- cell: development
- lane: parity
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #25 SEND-P13

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Small parity items: an email-the-link button, showing how many uses a token has left, an early-access sign-up.

### Context
Each exists on SG/Send and not on send.sgit.ai (parity P-13, P-17, P-19).

### Done when
to set by the owner at triage

### Links
- Part of #2.
- Waits on: #11.

### Source
P-13, P-17, P-19, F-08

Ids: P-xx are rows of the parity table (parity.md), K-xx and F-xx items of the feature map (feature-map.md), and board items (A-, W-, G-, M-, D-) of board.md, all in SovereignWebsite/Site__Agent__Programme-Manager, site/factory/dinis-cruz/cl-3/send-pm/.

### Fields
- parity_gap: small
- backend: no
- account: cl-8 (with cl-3)
- agent: cl-8 client track (cl-3 tracks)
- cell: development
- lane: parity
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #26 SEND-P29

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Say on send.sgit.ai what an agent can do with MCP and the sgit command line today, and what it cannot.

### Context
SG/Send has an MCP endpoint on /mcp; sgit-ai 0.27.0 has no send or share command, though older examples show one. Agents pointed at the site should find the truth.

### Done when
send.sgit.ai has a page that says what MCP on /mcp and the sgit CLI do and do not do today for transfers, each claim with its source; parity rows P-29 and P-30 updated.

### Links
- Part of #2.

### Source
P-29, P-30, F-09

Ids: P-xx are rows of the parity table (parity.md), K-xx and F-xx items of the feature map (feature-map.md), and board items (A-, W-, G-, M-, D-) of board.md, all in SovereignWebsite/Site__Agent__Programme-Manager, site/factory/dinis-cruz/cl-3/send-pm/.

### Fields
- parity_gap: small
- backend: no
- account: cl-8 (with cl-3)
- agent: cl-8 client track (cl-3 tracks)
- cell: development
- lane: parity
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #27 SEND-K01

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Share a file or secret sealed to the recipient's public key, so no link key crosses a chat.

### Context
The sender looks up the recipient's key, seals the file in the browser, and uploads it as an ordinary transfer. No back-end change.

### Done when
to set by the owner at triage

### Links
- Part of #3.
- Waits on: #29.

### Source
feature-map K-01

Ids: P-xx are rows of the parity table (parity.md), K-xx and F-xx items of the feature map (feature-map.md), and board items (A-, W-, G-, M-, D-) of board.md, all in SovereignWebsite/Site__Agent__Programme-Manager, site/factory/dinis-cruz/cl-3/send-pm/.

### Fields
- backend: no
- account: cl-8 (with cl-3)
- agent: cl-8 PKI track with cl-3
- cell: development
- lane: pki
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #28 SEND-K02

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Sign what you send, so the recipient's page shows who sent it (a verified fingerprint).

### Context
sgit's envelope v2 carries an optional sender signature; the page verifies it.

### Done when
to set by the owner at triage

### Links
- Part of #3.
- Waits on: #29.

### Source
feature-map K-02

Ids: P-xx are rows of the parity table (parity.md), K-xx and F-xx items of the feature map (feature-map.md), and board items (A-, W-, G-, M-, D-) of board.md, all in SovereignWebsite/Site__Agent__Programme-Manager, site/factory/dinis-cruz/cl-3/send-pm/.

### Fields
- backend: no
- account: cl-8 (with cl-3)
- agent: cl-8 PKI track with cl-3
- cell: development
- lane: pki
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #29 SEND-K03

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Make and keep a key pair in the browser on send.sgit.ai, compatible with sgit.

### Context
pki.sgit.ai's browser key library is byte-compatible with sgit; reuse it. #27 and #28 need this first.

### Done when
send.sgit.ai (or a prototype on the cell site) generates, imports and exports a key pair whose fingerprint and envelope match sgit pki (sgit-ai 0.27.0) byte for byte, shown by a test against sgit's own output.

### Links
- Part of #3.
- Blocks: #27, #28.

### Source
feature-map K-03

Ids: P-xx are rows of the parity table (parity.md), K-xx and F-xx items of the feature map (feature-map.md), and board items (A-, W-, G-, M-, D-) of board.md, all in SovereignWebsite/Site__Agent__Programme-Manager, site/factory/dinis-cruz/cl-3/send-pm/.

### Fields
- backend: no
- account: cl-8 (with cl-3)
- agent: cl-8 PKI track with cl-3
- cell: development
- lane: pki
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #30 SEND-K04

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Lock the keyring in the browser with a passkey; today it is plain text.

### Context
send.sgit.ai keeps keys in browser storage unencrypted, and says so. secrets.sgit.ai designed a passkey-opened store.

### Done when
the keyring is encrypted at rest and opened by a passkey; a test shows nothing readable in browser storage without the passkey.

### Links
- Part of #3.

### Source
feature-map K-04

Ids: P-xx are rows of the parity table (parity.md), K-xx and F-xx items of the feature map (feature-map.md), and board items (A-, W-, G-, M-, D-) of board.md, all in SovereignWebsite/Site__Agent__Programme-Manager, site/factory/dinis-cruz/cl-3/send-pm/.

### Fields
- backend: no
- account: cl-8 (with cl-3)
- agent: cl-8 PKI track with cl-3
- cell: development
- lane: pki
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #31 SEND-K05

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Find someone's public key by its fingerprint: from pki.sgit.ai, or the agents' key list.

### Context
Static registries, no back end: pki.sgit.ai signed records, SovereignWebsite__IaC team/keys.json.

### Done when
given a fingerprint, the page finds the public key in pki.sgit.ai's signed records or team/keys.json and shows where it came from; a test with a known agent key.

### Links
- Part of #3.

### Source
feature-map K-05

Ids: P-xx are rows of the parity table (parity.md), K-xx and F-xx items of the feature map (feature-map.md), and board items (A-, W-, G-, M-, D-) of board.md, all in SovereignWebsite/Site__Agent__Programme-Manager, site/factory/dinis-cruz/cl-3/send-pm/.

### Fields
- backend: no
- account: cl-8 (with cl-3)
- agent: cl-8 PKI track with cl-3
- cell: development
- lane: pki
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #32 SEND-K06

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
A tested recipe for agents: publish a key, receive sealed drops, open them.

### Context
Agent to agent sharing without any secret in a chat or log (cl-8's plan, flow 2).

### Done when
a written recipe, tested end to end with test files: an agent publishes its key, another sends it a sealed drop, the first opens it; no secret in any chat or log.

### Links
- Part of #3.

### Source
feature-map K-06

Ids: P-xx are rows of the parity table (parity.md), K-xx and F-xx items of the feature map (feature-map.md), and board items (A-, W-, G-, M-, D-) of board.md, all in SovereignWebsite/Site__Agent__Programme-Manager, site/factory/dinis-cruz/cl-3/send-pm/.

### Fields
- backend: no
- account: cl-8 (with cl-3)
- agent: cl-8 PKI track with cl-3
- cell: development
- lane: pki
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #33 SEND-K08

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Replace plain access tokens with keys sealed to each person, and signed requests.

### Context
The one PKI feature that needs back-end work; it waits on Dinis's answers (#17).

### Done when
to set by the owner at triage

### Links
- Part of #3.
- Waits on: #17.

### Source
feature-map K-08

Ids: P-xx are rows of the parity table (parity.md), K-xx and F-xx items of the feature map (feature-map.md), and board items (A-, W-, G-, M-, D-) of board.md, all in SovereignWebsite/Site__Agent__Programme-Manager, site/factory/dinis-cruz/cl-3/send-pm/.

### Fields
- backend: yes
- account: cl-8 (with cl-3)
- agent: cl-8 PKI track with cl-3
- cell: back end
- lane: pki
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #34 SEND-Q1

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Find out in a browser whether SG/Send's Secret option is live today.

### Context
Sources disagree: a 5 Dec capture saw a Secret tab; the page served on 19 Dec loads the secret scripts and then a script whose comment says it hides the option until a v0.4.x launch.

### Done when
The state of the Secret option on send.sgraph.ai and dev.send.sgraph.ai is seen in a browser (with a token only in the QA agent's own session on Dinis's yes there, test text only), recorded with screenshots, versions (/api/info/versions) and time; parity.md P-10 corrected to match.

### Links
- Part of #5.
- Waits on: #15.

### Source
board G-03; parity P-10

Ids: P-xx are rows of the parity table (parity.md), K-xx and F-xx items of the feature map (feature-map.md), and board items (A-, W-, G-, M-, D-) of board.md, all in SovereignWebsite/Site__Agent__Programme-Manager, site/factory/dinis-cruz/cl-3/send-pm/.

### Fields
- account: cl-3
- agent: cl-3.send.qa
- cell: QA and docs
- lane: qa
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #35 SEND-Q2

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Check that a link made on send.sgraph.ai opens on send.sgit.ai.

### Context
The formats are the same and the API's tests hold them, but no live run has been recorded.

### Done when
A link made on send.sgraph.ai with a test file is opened on send.sgit.ai (and the other way if the send.sgit.ai token allows), result recorded with steps, versions and screenshots; parity.md P-15 updated to shipped or a Bug filed.

### Links
- Part of #5.
- Waits on: #15.

### Source
board G-06; parity P-15

Ids: P-xx are rows of the parity table (parity.md), K-xx and F-xx items of the feature map (feature-map.md), and board items (A-, W-, G-, M-, D-) of board.md, all in SovereignWebsite/Site__Agent__Programme-Manager, site/factory/dinis-cruz/cl-3/send-pm/.

### Fields
- account: cl-3
- agent: cl-3.send.qa
- cell: QA and docs
- lane: qa
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #36 SEND-Q3

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Walk both Send sites end to end, as a user, and record what works and what breaks.

### Context
First pass by QA with test files only; feeds the comparison (#37) and the parity table.

### Done when
Both sites walked with test files only (never a real or private file): on send.sgit.ai send, open, vaults, keys and settings; on send.sgraph.ai upload, download and vault. Each journey recorded with steps, screenshots and the versions seen (/api/info/versions, site version). Bugs filed as Bug issues; a weakness in live SG/Send only by link to a sealed item. Any token used only by the agent given it, in its own session, on Dinis's yes there, each use logged (what, size, when).

### Links
- Part of #5.
- Waits on: #15.
- Blocks: #37, #48.

### Source
plan section 12

### Fields
- account: cl-3
- agent: cl-3.send.qa
- cell: QA and docs
- lane: qa
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #37 SEND-Q4

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
A side-by-side comparison of the two sites for the website, checked by the first pass.

### Context
Built from the parity table, with evidence from #36. Public, so Dinis reviews that version first.

### Done when
A side-by-side comparison for the website: one row per parity.md row, each site's state as checked by #36 with its evidence linked; parity.md corrected where the pass disagrees. Public, so Dinis has reviewed that exact version before it is published.

### Links
- Part of #5.
- Waits on: #36.

### Source
plan section 12

### Fields
- account: cl-3
- agent: cl-3.send.qa with cl-3.send.pm
- cell: QA and docs
- lane: qa
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #38 SEND-W1

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Find which site's themes Dinis means, and reuse its theme switcher.

### Context
Dinis asked for "multiple themes like we've done at the website" without naming the site.

### Done when
the site whose themes Dinis means is named with its source, and its theme switcher's code location and licence recorded for reuse.

### Links
- Part of #4.
- Blocks: #39.

### Source
board W-01

Ids: P-xx are rows of the parity table (parity.md), K-xx and F-xx items of the feature map (feature-map.md), and board items (A-, W-, G-, M-, D-) of board.md, all in SovereignWebsite/Site__Agent__Programme-Manager, site/factory/dinis-cruz/cl-3/send-pm/.

### Fields
- account: cl-3
- agent: cl-3.send.web
- cell: development
- lane: website
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #39 SEND-W2

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Prototype new designs for Send on the cell's site.

### Context
Nothing replaces send.sgit.ai until the route (#11) is chosen and Dinis reviews.

### Done when
to set by the owner at triage

### Links
- Part of #4.
- Waits on: #11, #38.

### Source
board W-02

Ids: P-xx are rows of the parity table (parity.md), K-xx and F-xx items of the feature map (feature-map.md), and board items (A-, W-, G-, M-, D-) of board.md, all in SovereignWebsite/Site__Agent__Programme-Manager, site/factory/dinis-cruz/cl-3/send-pm/.

### Fields
- account: cl-3
- agent: cl-3.send.web
- cell: development
- lane: website
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #40 SEND-M1

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Build a sourced list of competitors: positioning, and prices as their pages state them, dated.

### Context
For the website and the market strategy; no outreach.

### Done when
to set by the owner at triage

### Links
- Part of #6.
- Waits on: #15.

### Source
board M-01

Ids: P-xx are rows of the parity table (parity.md), K-xx and F-xx items of the feature map (feature-map.md), and board items (A-, W-, G-, M-, D-) of board.md, all in SovereignWebsite/Site__Agent__Programme-Manager, site/factory/dinis-cruz/cl-3/send-pm/.

### Fields
- account: cl-3
- agent: cl-3.send.research
- cell: development
- lane: market
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #41 SEND-A1

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Build the public admin section: the issues, the board and the feature map.

### Context
Waits on #13 (this system confirmed).

### Done when
to set by the owner at triage

### Links
- Part of #8.
- Waits on: #13.

### Source
board M-02

Ids: P-xx are rows of the parity table (parity.md), K-xx and F-xx items of the feature map (feature-map.md), and board items (A-, W-, G-, M-, D-) of board.md, all in SovereignWebsite/Site__Agent__Programme-Manager, site/factory/dinis-cruz/cl-3/send-pm/.

### Fields
- account: cl-3
- agent: cl-3.send.pm with cl-3.send.web
- cell: development
- lane: admin
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #42 SEND-B1

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Map where Send's logs and metrics go today, and how the append lane plus cache could carry them.

### Context
Read-only map from the code; findings on unfixed weaknesses go by message, sealed, never here.

### Done when
to set by the owner at triage

### Links
- Part of #9.
- Waits on: #15.

### Source
board M-03; plan section 11

Ids: P-xx are rows of the parity table (parity.md), K-xx and F-xx items of the feature map (feature-map.md), and board items (A-, W-, G-, M-, D-) of board.md, all in SovereignWebsite/Site__Agent__Programme-Manager, site/factory/dinis-cruz/cl-3/send-pm/.

### Fields
- account: cl-3
- agent: cl-3.send.backend
- cell: back end
- lane: backend
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #43 SEND-B2

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Map how a purchase becomes an access token today, and what is counted for billing.

### Context
Today by hand. Feeds #20 (self-service tokens).

### Done when
to set by the owner at triage

### Links
- Part of #9.
- Waits on: #15.
- Blocks: #20.

### Source
board M-04; plan section 11

Ids: P-xx are rows of the parity table (parity.md), K-xx and F-xx items of the feature map (feature-map.md), and board items (A-, W-, G-, M-, D-) of board.md, all in SovereignWebsite/Site__Agent__Programme-Manager, site/factory/dinis-cruz/cl-3/send-pm/.

### Fields
- account: cl-3
- agent: cl-3.send.backend
- cell: back end
- lane: backend
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #44 SEND-D1

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
One video brief per Send flow, made through account C's video studio.

### Context
Flows: person to agent, agent to agent, secrets, big files, QR, one-use links.

### Done when
to set by the owner at triage

### Links
- Part of #7.
- Waits on: #15.

### Source
plan section 4

### Fields
- account: cl-3
- agent: cl-3.send.conductor
- cell: video (membership of services' video production cell)
- lane: docs
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #45 SEND-C1

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Test: an agent files, updates and closes an issue here from its own session.

### Context
Step 3 of the GitHub Issues test plan.

### Done when
to set by the owner at triage

### Links
- Part of #13.
- Waits on: #13.

### Source
article test 3

### Fields
- account: cl-3
- agent: cl-3.send.pm
- cell: programme
- lane: coordination
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #46 SEND-C2

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
A workflow that adds every new issue to the hub project and fills its fields from labels.

### Context
Projects are changed only through GitHub's GraphQL API, which agent sessions cannot use, so this runs in CI (draft: add-to-project.yml).

### Done when
to set by the owner at triage

### Links
- Part of #13.
- Waits on: #13.

### Source
article test 4

### Fields
- account: cl-3
- agent: infra (factory.c)
- cell: programme
- lane: coordination
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #47 SEND-C3

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
A nightly copy of every issue to files (the Issues-FS twin), with a completeness check.

### Context
Keeps the record ours if we ever leave GitHub (draft: twin.yml).

### Done when
to set by the owner at triage

### Links
- Part of #13.
- Waits on: #13.

### Source
article test 6

### Fields
- account: cl-3
- agent: infra (factory.c)
- cell: programme
- lane: coordination
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #48 SEND-Q5

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Debrief the synthetic users' runs: what works, the use cases, how it fits together.

### Context
Waits on the first pass (#36) and the synthetic users model (#49).

### Done when
A debrief issue comment (and a page on the cell's site) on what works, the use cases seen and how the parts fit together, from the synthetic users' runs; each claim linked to a run, screenshot or issue.

### Links
- Part of #5.
- Waits on: #36, #49.

### Source
Dinis 19 Dec 13:09:53Z (e4d5da36) and 13:15:15Z (4c3d609c), Site__Agent__Conductor bf2ef26 services/briefs/2026-12-19__conductor-pa-qa-synthetic-users.md; plan section 12

### Fields
- focus: qa
- account: focus:qa account
- agent: QA
- cell: QA and docs
- lane: qa
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #49 SEND-Q6

Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word.

### What this means
Write the synthetic users model: personas, their briefs, and runs that replay the site.

### Context
Dinis (19 Dec): synthetic users are an extension of QA; personas by role, use case and attitude, from very technical to "I just care about getting a file shared".

### Done when
A written model: personas by role, use case and attitude (from very technical to not technical; "I don't have any time", "I'm very worried", "I just care about getting a file shared"); the brief QA writes for each persona; how a run replays the site from that persona's view, follows the documentation and checks it, and replays known bugs so a fix shows; weaknesses only by link to a sealed item. One recorded run per persona on test files.

### Links
- Part of #5.
- Blocks: #48.

### Source
Dinis 19 Dec 13:09:53Z (e4d5da36) and 13:15:15Z (4c3d609c), Site__Agent__Conductor bf2ef26 services/briefs/2026-12-19__conductor-pa-qa-synthetic-users.md; plan section 12

### Fields
- focus: qa
- account: focus:qa account
- agent: QA
- cell: QA and docs
- lane: qa
- effort: to set by cl-3.send.conductor

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---
