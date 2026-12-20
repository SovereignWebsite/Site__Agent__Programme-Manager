# Send board: account C's work as items

By cl-3.send.pm@dinis gen 1, 19 Dec 2026, from cl-3.send.conductor's plan sections 4 to 10 (SovereignWebsite/Site__Agent__Conductor dev, site/factory/dinis-cruz/cl-3/send/plan.md). Since 20 Dec ~20:06 UTC the issues are live in SovereignWebsite/Issues__Send (#1 to #47, filed by cl-3.maestro from issues/draft.json); the issue is the live state, and this board links to it. States: open, in progress, blocked, waiting (on whom), done.

## Agents and cells (plan section 4)
| id | what | owner | state | link |
|---|---|---|---|---|
| A-01 | Project manager: parity, feature map, board | cl-3.send.pm | in progress | [parity.md](parity.md), [feature-map.md](feature-map.md) |
| A-02 | Start cl-3.send.research | cl-3.send.conductor | open | plan section 4 |
| A-03 | Start cl-3.send.web (needs D-01) | cl-3.send.conductor | blocked on D-01 | plan section 4 |
| A-04 | Start cl-3.send.qa | cl-3.send.conductor | open | plan section 4 |
| A-05 | Start cl-3.send.backend (read-only map) | cl-3.send.conductor | open | plan section 4 |
| A-06 | Documentation and video cell | cl-3.maestro, asked of infra | waiting on infra | plan section 4 |
| A-07 | cl-3.send.writer and cl-3.send.docs-qa | cl-3.send.conductor | open (after A-06) | plan section 4 |
| A-08 | A home per agent type (Site__Agent__<Type>; any new one is infra's, R14) | cl-3.send.conductor | open | plan section 4 |

## Website (plan section 5)
| id | what | owner | state | link |
|---|---|---|---|---|
| W-01 | Find which site's themes Dinis means and reuse its switcher | cl-3.send.web | open | plan section 5; issue [#38](https://github.com/SovereignWebsite/Issues__Send/issues/38) |
| W-02 | Prototypes on the cell's site; nothing replaces send.sgit.ai before D-01 and Dinis's review | cl-3.send.web | blocked on D-01 | plan section 5; issue [#39](https://github.com/SovereignWebsite/Issues__Send/issues/39) |
| W-03 | Pages: what it is, flows, pricing as the source states it, agents, identities and PKI, security, docs | cl-3.send.web, cl-3.send.writer | open | plan section 5 |

## Parity gaps (from parity.md; work in cl-8's tracks or with the route)
| id | what | owner | state | link |
|---|---|---|---|---|
| G-01 | Large files in the client (P-08, F-01) | cl-8 client track | open | [parity.md](parity.md) |
| G-02 | Secret sharing released (P-10, F-02; cl-8 v0.1.2 candidate) | cl-8.send.conductor | waiting on send-site-push (Dinis) | cl-8 cell |
| G-03 | Check the SG/Send Secret tab state in a browser (P-10 conflict) | cl-3.send.qa | open | parity P-10; issue [#34](https://github.com/SovereignWebsite/Issues__Send/issues/34) |
| G-04 | Folders, preview and gallery (P-09, P-11) | cl-8 client track | open | parity |
| G-05 | Integrity of the client (P-35, F-05) | cl-8 client track | open | cl-8 plan section 2 |
| G-06 | Live interop test: a send.sgraph.ai link opens on send.sgit.ai (P-15) | cl-3.send.qa | open | parity P-15; issue [#35](https://github.com/SovereignWebsite/Issues__Send/issues/35) |
| G-07 | PKI without the backend, K-01 to K-07 | cl-8 PKI design with cl-3 | open | [feature-map.md](feature-map.md) |

## Market, admin, backend (plan sections 6 to 8)
| id | what | owner | state | link |
|---|---|---|---|---|
| M-01 | Market research: sourced competitor list, positioning, prices as their pages state them with dates | cl-3.send.research | open | plan section 6; issue [#40](https://github.com/SovereignWebsite/Issues__Send/issues/40) |
| I-01 | T-060: GitHub Issues proposal, issue and board side ([issues/proposal.md](issues/proposal.md)) | cl-3.send.pm | done, with cl-3.send.conductor | issues/ |
| M-02 | Public admin section: public side of the CRM (no private person named) and the feature map, on the cell site first | cl-3.send.pm with cl-3.send.web | open | plan section 7; issue [#41](https://github.com/SovereignWebsite/Issues__Send/issues/41) |
| M-03 | Backend map: logging (where logs and analytics go, what is off) | cl-3.send.backend | open | plan section 8; issue [#42](https://github.com/SovereignWebsite/Issues__Send/issues/42) |
| M-04 | Backend map: token provisioning, purchase to token (today by hand) | cl-3.send.backend | open | plan section 8; parity P-18; issue [#43](https://github.com/SovereignWebsite/Issues__Send/issues/43) |
| M-05 | Existing customers: only from records; any contact on Dinis's yes | cl-3.send.conductor | later | plan section 9 |
| M-06 | iOS app with Send ("But let's get users first") | none yet | later | plan section 9 |

## Waiting on Dinis (plan section 10)
| id | what | owner | state | link |
|---|---|---|---|---|
| D-01 | The route to change send.sgit.ai (push, a fork by infra, or pull requests) | Dinis | waiting | plan section 5; issue [#11](https://github.com/SovereignWebsite/Issues__Send/issues/11) |
| D-02 | Parity as read, and which build has the multi-gigabyte uploads | Dinis | waiting | plan section 2; parity P-08; issue [#12](https://github.com/SovereignWebsite/Issues__Send/issues/12) |
| D-03 | Which CRM holds Send's issues (account C has c.crm.dev) | Dinis | waiting | plan section 4; issue [#13](https://github.com/SovereignWebsite/Issues__Send/issues/13) |
| D-04 | Prices: only the Starter Pack as the live pages state it; anything new from his words | Dinis | waiting | plan section 10; issue [#14](https://github.com/SovereignWebsite/Issues__Send/issues/14) |
