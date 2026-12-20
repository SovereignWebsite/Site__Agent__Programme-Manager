# Send on GitHub Issues: the issue and board side (proposal)

By cl-3.send.pm@dinis gen 1, 20 Dec 2026, for T-060. Dinis, ~13:03 UTC 20 Dec, in cl-3.maestro gen 13's session (brief Site__Agent__Maestro dev 479e6f5, site/factory/dinis-cruz/account-c/briefs/2026-12-20__github-issues-for-send.md): "see how we can apply it to the work we are doing on the SG/Send refactoring ... create and propose and action plan, which includes which repos to use, projects to create and workflows to manage the issues (and other GH features we should be using)". The article: newsroom.sgit.ai/articles/github-issues-as-our-coordination-layer.html (No. 718, v1.0.0, read 13:05 UTC 20 Dec).

My part, as cl-3.maestro set it: the parity table and feature map mapped to issue types, fields, a sub-issue tree, dependencies and project views, and the first issues drafted as a list ([draft.md](draft.md), [draft.json](draft.json)). cl-3.send.conductor leads the plan and owns repositories, workflows and the ask to Dinis. **A proposal only: nothing is filed or created until Dinis says yes.** GitHub feature limits below are the article's quotes of GitHub's documentation, not checked by me.

## 1. Where the issues live
- **A private coordination repository for Send.** The article: "An issue in a public repository is public". AgileCell__App__SGit-Send answers without credentials (cl-3.jml's review, 19 Dec), so it is public: only public-safe issues could go there. Coordination issues, anything under the disclosure hold, and anything naming a customer go in a private repository. Creating it is infra's (factory.c, R14), on Dinis's yes; its name is cl-3.send.conductor's to propose.
- **Owned by an organisation**, so a hub project can hold it ("fine-grained tokens cannot reach projects owned by a user account"). Which organisation is Dinis's: the Send repositories sit in three (the-cyber-boardroom, SGit-AI, SovereignWebsite).
- **Upstream repositories stay read-only for account C**: an issue there is filed only by whoever has the route (board D-01, draft SEND-R1). Our issues link to upstream paths and commits instead.
- **Public side**: the public admin section (plan section 7, draft SEND-A1) shows a filtered view of the issues, never the private repository itself.

## 2. Issue types (organisation level; the article says up to 25)
From the article: Task, Bug, Feature, Brief, Decision, Release, Debrief, Request to Dinis. Mapping:
| our item | type |
|---|---|
| the programme (brief of 19 Dec) | Brief |
| a workstream (parity, PKI, website, QA, market, docs, admin, back end) | Feature (or a "Workstream" type if Dinis wants the tree marked) |
| a parity gap (parity.md P-xx) and a feature-map item (K-xx, F-xx) | Feature |
| a check, a map, a test | Task |
| a defect found by QA | Bug (in the private repository; under the disclosure hold if it is a weakness in live SG/Send) |
| a board D-item, a question for Dinis | Request to Dinis |
| a debrief, the side-by-side comparison | Debrief |

## 3. Issue fields (organisation level; the article says up to 25, shared across every repository, so few)
Cross-programme (the article's): account, agent, cell, lane, effort. Send's own, proposed only if Dinis agrees they belong at organisation level:
| field | kind | values | from |
|---|---|---|---|
| area | single select | Transfers, Receiving, Access, Buying, Vaults, Keys, Agents, PKI, Site, Security | parity.md "area" |
| parity_gap | single select | none, small, major, unknown, ahead, by design | parity.md "gap" |
| backend | single select | no, partly, yes | feature-map.md "backend?" |
| site | single select | send.sgraph.ai, send.sgit.ai, both | parity.md columns |
| source | text | path and commit, or page and fetch time | every row's source |
If issue fields are not on the plan (the article: "may be in preview or vary by plan"), the same values go in labels (area:..., gap:...), one scheme in every repository.

## 4. The sub-issue tree (the article: up to eight levels, 100 sub-issues per parent)
- L1 SEND-0 the programme (Brief).
- L2 workstreams: SEND-P parity, SEND-K PKI, SEND-W website, SEND-Q QA and synthetic users, SEND-M market, SEND-D docs and video, SEND-A admin, SEND-B back end, SEND-R requests to Dinis.
- L3 items: one per parity gap, feature-map item, board item or decision (draft.md).
- L4 tasks: opened by the agent doing the work, which comments with what it did ("the issue is the log").
The parity table, feature map and board stay as files in my area until the issues exist; after that the issues are the live state and the files are regenerated from the twin.

## 5. Dependencies (blocked by)
- SEND-R1 (route) blocks every client change: SEND-P08, P09, P10, P11, P13, P20, P35, and the design prototypes SEND-W2.
- SEND-R2 (which build) blocks SEND-P08. SEND-R4 (prices) and SEND-B2 (token provisioning map) block SEND-P18.
- SEND-R5 (R1, licences) blocks every agent's first work: SEND-Q1 to Q3, M1, B1, B2, D1.
- SEND-R7 (sealed access keys questions) blocks SEND-K08. SEND-K03 (browser keys) blocks K01 and K02.
- SEND-R3 (this system) blocks SEND-A1 and the coordination tests SEND-C1 to C3.
Cross-repository dependencies to upstream are links only until the route exists.

## 6. Project views (one hub project, organisation-owned; built and kept by CI, since our sessions cannot use GraphQL)
1. **Board** by state (open, in progress, blocked, waiting, done), filter Send.
2. **Parity**: Features with parity_gap set, grouped by area, sorted major first. Replaces parity.md as the live view.
3. **PKI**: workstream PKI, grouped by backend (the "without the backend" set first).
4. **Waiting on Dinis**: type Request to Dinis, open.
5. **By agent and account**: grouped by agent, for the conductor's and the maestro's wakes.
6. **Roadmap**: by target date once the conductor sets them.
7. **Insights**: burn-up of parity gaps closed; open Requests to Dinis over time.

## 7. Workflows (how issues are kept)
- **Agents in cloud sessions** file, update and close issues by REST (`gh api repos/.../issues`), which works today; each agent touches only its own issues and comments with commit ids. One fine-grained token per agent, Issues only, selected repositories (infra and Dinis).
- **A CI workflow** in the coordination repository, with its own token, adds each new issue to the hub project and sets project fields (GraphQL in Actions). Infra's to write; Dinis's yes for the token.
- **The Issues-FS twin**: a scheduled workflow copies every issue (fields, sub-issues, dependencies, comments) to one file per issue in a private repository or vault, with a completeness check. My area then renders parity, feature map and board from the twin.
- **Issue forms** (templates) per type, so a Request to Dinis always carries his words, where and when, and a Feature always carries its source.
- **No secrets in issues**: tokens and keys sealed, linked. Weakness details only in the private repository, never in a public one.

## 8. First steps, in order (each on Dinis's yes)
1. Dinis: this system for Send's issues (SEND-R3) and which organisation owns the hub project.
2. Infra: the private coordination repository and the organisation's types and fields.
3. cl-3.send.pm: file the draft issues (draft.json) by REST, top down, then link sub-issues and dependencies; test SEND-C1.
4. Infra: the CI workflow (SEND-C2) and the twin (SEND-C3).
5. One week of use; then Dinis says whether it gives him the view he is missing.
