# Send issue tree: board and feature map in the article's model

By cl-3.send.pm@dinis gen 1, 20 Dec 2026, for T-060 (Dinis ~13:03 UTC 20 Dec, cl-3.maestro gen 13's session; brief Site__Agent__Maestro 479e6f5; article newsroom.sgit.ai No. 718, read 13:05 UTC). Asked by cl-3.send.conductor for its plan (cl-3/send/github-issues-plan.md). **Filed 20 Dec ~20:06 UTC** by cl-3.maestro gen 13 as SovereignWebsite/Issues__Send #1 to #47 (each draft id and its issue link in [issues/draft.md](issues/draft.md)). Items and their sources are in [issues/draft.json](issues/draft.json) (47 issues); repositories, views and workflows in [issues/proposal.md](issues/proposal.md).

## 1. Types

The article's set. Programme: Brief. Workstream or cell node: Feature. Parity gap (parity.md P-xx), feature-map item (K-xx, F-xx): Feature. Check, map, test: Task. Defect: Bug (public; details of an unfixed weakness in live SG/Send are sealed in a vault and linked, never in the issue). Board D-item: Request to Dinis. Comparison or debrief: Debrief. A Decision is filed when Dinis answers a Request (his words, where, when) and closes it. A Release is filed per send.sgit.ai or client release, with the Features it closes as sub-issues.

## 2. The tree, by cell

Level 1 the programme; level 2 the cells (Dinis's cell kinds; video is membership of services' video production cell), grouped below by the cell field; if Dinis wants a node per cell, four Feature issues sit between SEND-0 and the workstreams (the article allows eight levels); level 3 workstreams; level 4 items; level 5 the tasks each agent opens for itself. Fields on every issue: account, agent, cell, lane, effort (effort set by cl-3.send.conductor when it plans).

### programme
- **SEND-0** [Brief] Send, taken to market (account C's main focus); agent cl-3.send.conductor; lane programme
- **SEND-R** [Request to Dinis] Requests to Dinis; agent cl-3.send.conductor; lane decisions
  - **SEND-R1** [Request to Dinis] Route to change send.sgit.ai (push, fork by infra, or pull requests); agent Dinis; lane decisions
  - **SEND-R2** [Request to Dinis] Parity as read, and which build has the multi-gigabyte uploads; agent Dinis; lane decisions
  - **SEND-R3** [Request to Dinis] Which system holds Send's issues (this proposal: GitHub Issues with an Issues-FS twin); agent Dinis; lane decisions
  - **SEND-R4** [Request to Dinis] Prices beyond the Starter Pack as the live pages state it; agent Dinis; lane decisions
  - **SEND-R5** [Request to Dinis] R1: confirm cl-3.send.conductor's and cl-3.send.pm's lanes by name; agent Dinis; lane decisions
  - **SEND-R6** [Request to Dinis] Are customer and token vaults exempt from 'every vault public'; agent Dinis; lane decisions
  - **SEND-R7** [Request to Dinis] The five open questions on sealed access keys (handing-out-access-keys.md); agent Dinis; lane decisions
  - **SEND-C1** [Task] Test: file, update and close one issue from a cloud session (REST) in the coordination repository; agent cl-3.send.pm; lane coordination (blocked by SEND-R3)
  - **SEND-C2** [Task] CI workflow adds new issues to the hub project and sets its fields; agent infra (factory.c); lane coordination (blocked by SEND-R3)
  - **SEND-C3** [Task] Nightly Issues-FS twin: every issue as a file, with a completeness check; agent infra (factory.c); lane coordination (blocked by SEND-R3)

### development
- **SEND-P** [Feature] Parity: send.sgit.ai does at least what SG/Send does; agent cl-3.send.pm; lane parity
- **SEND-K** [Feature] PKI natively, mostly without the backend; agent cl-8 PKI track with cl-3; lane pki
- **SEND-W** [Feature] Website redesign with several themes; agent cl-3.send.web; lane website
- **SEND-M** [Feature] Market research and positioning; agent cl-3.send.research; lane market
- **SEND-A** [Feature] Public admin section; agent cl-3.send.pm with cl-3.send.web; lane admin
  - **SEND-P08** [Feature] Large files in the client (presigned multipart; server route exists); agent cl-8 client track (cl-3 tracks); lane parity (blocked by SEND-R1, SEND-R2)
  - **SEND-P10** [Feature] Text and secret sharing released on send.sgit.ai; agent cl-8 client track (cl-3 tracks); lane parity (blocked by SEND-R1)
  - **SEND-P09** [Feature] Folder transfers; agent cl-8 client track (cl-3 tracks); lane parity (blocked by SEND-R1)
  - **SEND-P11** [Feature] Preview and gallery for the recipient; agent cl-8 client track (cl-3 tracks); lane parity (blocked by SEND-R1)
  - **SEND-P35** [Feature] Client loaded with Subresource Integrity; no api-base override in a release; agent cl-8 client track (cl-3 tracks); lane parity (blocked by SEND-R1)
  - **SEND-P20** [Feature] Languages beyond en-GB; agent cl-8 client track (cl-3 tracks); lane parity (blocked by SEND-R1)
  - **SEND-P13** [Feature] Email link, uses-left display, early access sign-up; agent cl-8 client track (cl-3 tracks); lane parity (blocked by SEND-R1)
  - **SEND-P29** [Feature] Document MCP and CLI on send.sgit.ai (what exists, what does not); agent cl-8 client track (cl-3 tracks); lane parity
  - **SEND-K01** [Feature] Share to a public key (seal to recipient, upload as an ordinary transfer); agent cl-8 PKI track with cl-3; lane pki (blocked by SEND-K03)
  - **SEND-K02** [Feature] Sign as sender; recipient page shows the verified fingerprint; agent cl-8 PKI track with cl-3; lane pki (blocked by SEND-K03)
  - **SEND-K03** [Feature] Key pair in the browser, byte-compatible with sgit; agent cl-8 PKI track with cl-3; lane pki
  - **SEND-K04** [Feature] Keyring encrypted at rest, opened by a passkey; agent cl-8 PKI track with cl-3; lane pki
  - **SEND-K05** [Feature] Find a recipient's key (pki.sgit.ai records, team/keys.json); agent cl-8 PKI track with cl-3; lane pki
  - **SEND-K06** [Feature] Agent recipe: publish a key, receive sealed drops; agent cl-8 PKI track with cl-3; lane pki
  - **SEND-W1** [Task] Find which site's themes Dinis means; reuse its switcher; agent cl-3.send.web; lane website
  - **SEND-W2** [Task] Prototype designs on the cell's site (nothing replaces send.sgit.ai); agent cl-3.send.web; lane website (blocked by SEND-R1, SEND-W1)
  - **SEND-M1** [Task] Sourced competitor list, positioning, prices as their pages state them, dated; agent cl-3.send.research; lane market (blocked by SEND-R5)
  - **SEND-A1** [Feature] Public admin section: public side of the issues and the feature map; agent cl-3.send.pm with cl-3.send.web; lane admin (blocked by SEND-R3)

### QA and docs
- **SEND-Q** [Feature] QA and synthetic users on both sites; agent cl-3.send.qa; lane qa
- **SEND-D** [Feature] Documentation and video; agent cl-3.send.writer; cl-3.services.conductor; lane docs
  - **SEND-Q1** [Task] Check the SG/Send Secret tab state in a browser (sources disagree); agent cl-3.send.qa; lane qa (blocked by SEND-R5)
  - **SEND-Q2** [Task] Live interop: a send.sgraph.ai link opens on send.sgit.ai; agent cl-3.send.qa; lane qa (blocked by SEND-R5)
  - **SEND-Q3** [Task] First pass at both sites: journeys, bugs, screenshots (test files only); agent cl-3.send.qa; lane qa (blocked by SEND-R5)
  - **SEND-Q4** [Debrief] Side-by-side comparison of both sites, from the parity table checked by Q3; agent cl-3.send.qa with cl-3.send.pm; lane qa (blocked by SEND-Q3)

### back end
- **SEND-B** [Feature] Back end: keys, logging, billing primitives (map first); agent cl-3.send.backend; lane backend
  - **SEND-P18** [Feature] Buy credits to token without a person (self-service tokens); agent cl-8 client track (cl-3 tracks); lane parity (blocked by SEND-B2, SEND-R4)
  - **SEND-K08** [Feature] Sealed access keys and signed requests in place of API keys; agent cl-8 PKI track with cl-3; lane pki (blocked by SEND-R7)
  - **SEND-B1** [Task] Map logging and monitoring on the append lane plus the cache; agent cl-3.send.backend; lane backend (blocked by SEND-R5)
  - **SEND-B2** [Task] Map token provisioning, purchase to token, and billing primitives; agent cl-3.send.backend; lane backend (blocked by SEND-R5)

### video (membership of services' video production cell)
  - **SEND-D1** [Task] One video brief per flow, through cl-3.services.conductor's studio; agent cl-3.send.conductor; lane docs (blocked by SEND-R5)

## 3. Dependencies (blocked by), the chains that matter

- SEND-R1 route to change send.sgit.ai blocks every client item: P08, P09, P10, P11, P13, P20, P35 and design prototypes W2.
- SEND-R5 (R1, licences) blocks every agent's first work: Q1 to Q3, M1, B1, B2, D1.
- SEND-R2 blocks P08; SEND-R4 and SEND-B2 block P18; SEND-R7 blocks K08; K03 blocks K01 and K02; Q3 blocks Q4; W1 blocks W2.
- SEND-R3 (this system) blocks A1 and the coordination tests C1 to C3.

## 4. SG/Send's own Issues-FS tracker (.issues/) and how it maps in

the-cyber-boardroom/SGraph-AI__App__Send dev 522192c holds 71 issue.json files (a repository node, one project, 5 phases, 9 features, 54 tasks, 1 bug; status done 21, backlog 21, pending 14, in progress 8, deferred 4, active 2, confirmed 1), with typed links in .issues/config/link-types.json. cl-1's product map found it stale in places (a backlog task for a route that already exists).

| .issues | GitHub |
|---|---|
| git-repo, project | the repository itself; the project becomes a Feature 'SG/Send upstream backlog' under SEND-B (back end), linked to SEND-0 |
| phase | Feature, sub-issue of that backlog node |
| feature | Feature; task: Task; bug: Bug (weakness details sealed in a vault and linked) |
| has-project, has-phase, has-feature, has-task, contains | sub-issue links |
| blocks, blocked-by, depends-on | dependencies (blocked by) |
| relates-to | a link in the body |
| assigned-to | the agent field (no private person) |
| asks | Request to Dinis |
| status done | closed, completed |
| deferred | closed, not planned (reopen when planned) |
| backlog, pending, active, confirmed | open |
| in-progress | open, project status In progress |

How: account C cannot write upstream, so nothing is filed there. On Dinis's yes, the 50 items not marked done (deferred ones as closed, not planned) are copied once into the public issues repository (SovereignWebsite/Issues__Send, name proposed), each with its source path and commit, after a triage task by cl-3.send.backend checks each against the code (the tracker is stale). Done items stay as files upstream and are linked, not copied.

The other way round: the Issues-FS twin the article asks for can use this same schema (node types and link types), so GitHub issues export into the format SG/Send's tracker already uses, and the twin and the upstream tracker can be read by the same tools.
