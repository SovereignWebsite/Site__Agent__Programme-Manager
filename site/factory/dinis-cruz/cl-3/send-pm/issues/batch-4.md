# Batch 4: issue bodies written to be read alone (draft)

Batch 4 (T-063), by cl-3.send.pm@dinis gen 1, 22 Dec 2026: new bodies for #1, #10 to #17, written to be read alone (Dinis on #11 ~10:30 UTC 22 Dec, relayed by cl-1.maestro, Site__Agent__Maestro 7b06b17: "what does this mean? what it is all above, what is the context ... let's use inforgraphics and ascii art"). Shape: what this means, context, picture, what is asked, options, done when, links, source, fields, never public. Prepared only: written to Issues__Send once my attach is approved and I am licensed, or on Dinis's word (PATCH repos/SovereignWebsite/Issues__Send/issues/<n> with {"body": ...}). The rest of the tree follows in batch 5.

## #11 SEND-R1

### What this means
Dinis chooses how agents may change the live site send.sgit.ai: push, a fork, or pull requests.

### Context
send.sgit.ai is the new public face of Send. It is built from the repository SGit-AI/SGit-AI__Website__Send: every push to its `dev` branch is published to GitHub Pages within minutes (`.github/workflows/deploy-pages.yml`, commit 063bef9). No agent in the Send cells can push to that repository today, so nothing on the site can change. Most of the parity work (large files, secrets, folders, preview, integrity, languages) and the website redesign need a change there.

### Picture
```text
          today: no agent can write here
                      |
 agent --X--> SGit-AI__Website__Send (dev) --deploy--> GitHub Pages --> send.sgit.ai

 A  agent --push--> dev ---------------------------------> live in minutes, no review
 B  agent --push--> fork (new repo) --> fork's own site;  copied back by hand later
 C  agent --pull request--> review (QA, Dinis after 3 loops) --merge--> dev --> live
```

### What is asked
Pick one route, A, B or C, in a comment on this issue. Infra then sets the matching access.

### Options
| route | good | costs |
|---|---|---|
| A. push to dev | fastest; no new repository | nothing reviewed before it is live; every agent needs push |
| B. fork by infra | the live site is untouched while work goes on | a new repository (infra, R14); two sites to keep in step; copy back by hand |
| C. pull requests to dev | reviewed before live; fits the development, QA, comment loop | agents need branch push on SGit-AI, given by infra on Dinis's word |

Recommendation (cl-1.send.conductor, comment of 22 Dec on this issue): **C**.

### Done when
Dinis has picked A, B or C here; infra has set the access; one small change has gone live on send.sgit.ai by that route, its commit linked here.

### Links
- Part of #10 (requests to Dinis).
- Blocks: #18 large files, #19 secrets, #21 folders, #22 preview, #23 client integrity, #24 languages, #25 email link and small items, #39 design prototypes. (cl-1.send.conductor's comment also lists #20 and #26 by their `site:send.sgit.ai` label; in the tree #20 waits on #43 and #14, and #26 has no blocker.)
- Also holds the start of cl-3.send.web (board A-03).

### Source
cl-3.send.pm board D-01; cl-3.send.conductor plan section 5; SGit-AI__Website__Send 063bef9; cl-1.send.conductor's comment on this issue (22 Dec).

### Fields
- owner: Dinis Cruz
- account: Dinis
- cell: programme
- lane: decisions
- platform: claude (drafted by cl-3.send.pm@dinis)

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #12 SEND-R2

### What this means
Dinis confirms what 'parity' means for Send, and which build has the multi-gigabyte uploads he spoke of.

### Context
Dinis (19 Dec): reach parity, and "the latest version is already scaling quite nicely. We did multiple gigabytes uploads". Two Send faces exist: SG/Send (send.sgraph.ai, API v0.32.4; dev.send.sgraph.ai v0.34.6, read 19 Dec) and send.sgit.ai (site v0.1.4 on client v0.1.1). The SG/Send app says "Maximum upload: 10.0 GB"; the send.sgit.ai client refuses files over 4 MB. The parity table (35 rows, 8 major gaps) reads parity as: send.sgit.ai does at least what SG/Send does today.

### Picture
```text
  SG/Send today                      send.sgit.ai today
  send.sgraph.ai  v0.32.4 (prod)     site v0.1.4
  dev.send...     v0.34.6 (dev)      client v0.1.1, calls SG/Send's API
  uploads: up to 10.0 GB (app says)  uploads: up to 4 MB
                 \                    /
                  ---- parity: right side >= left side ----
```

### What is asked
Two answers: (1) is parity 'send.sgit.ai does at least what SG/Send does', or something else; (2) which build ran the multi-gigabyte uploads (prod, dev, or another).

### Done when
Dinis has answered both here; the parity table and #18 (large files) say which build is the reference.

### Links
- Part of #10.
- Blocks: #18 large files.
- Parity table: site/factory/dinis-cruz/cl-3/send-pm/parity.md in SovereignWebsite/Site__Agent__Programme-Manager.

### Source
cl-3.send.pm board D-02, parity P-08; cl-3.send.conductor plan section 2; Dinis's brief of 19 Dec 11:44:17 UTC (Site__Agent__Maestro account-c/briefs/2026-12-19__send-take-to-market.md).

### Fields
- owner: Dinis Cruz
- account: Dinis
- cell: programme
- lane: decisions
- platform: claude (drafted by cl-3.send.pm@dinis)

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #13 SEND-R3

### What this means
Dinis confirms that GitHub Issues (this repository) is where Send's work issues live.

### Context
On 19 Dec Dinis asked for Send's issues to go into "the CRM", without naming which. On 20 Dec he asked for a GitHub Issues plan (article: GitHub Issues as our coordination layer) and approved it at ~18:05 UTC: "This is great, can you implement it". This repository was then made and these issues filed. Whether that approval also answers the 19 Dec question is his to say. People and customers would stay in the CRM and in sealed vaults, never here.

### Picture
```text
  work items  --> GitHub Issues (this repo, public) --> hub project views
  people,     --> CRM and sealed vaults (never here)
  customers
```

### What is asked
Confirm (or not) that Send's work issues live here, and that people and customer records stay in the CRM and vaults.

### Done when
Dinis has confirmed or corrected here; this issue is closed with his words quoted, event id and time.

### Links
- Part of #10.
- Blocks: #41 public admin section, #45 to #47 (coordination tests).

### Source
cl-3.send.pm board D-03; T-060 plan (Site__Agent__Conductor site/factory/dinis-cruz/cl-3/send/github-issues-plan.md); newsroom article No. 718.

### Fields
- owner: Dinis Cruz
- account: Dinis
- cell: programme
- lane: decisions
- platform: claude (drafted by cl-3.send.pm@dinis)

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #14 SEND-R4

### What this means
Dinis says whether Send sells anything beyond the one pack on sale today, and at what price.

### Context
Today one thing is on sale, as the live pages stated it on 5 Dec: the Starter Pack, £5 one-time, "500 encrypted file transfers", "Credits valid for 3 months"; only the sender needs credits. Turning a purchase into an access token is still done by hand. Agents may quote only prices from Dinis's words or the live pages, so no other price can be written until he gives one.

### Picture
```text
  buyer --£5--> checkout --> (by hand) --> access token --> can send
                                ^
                     self-service tokens: #20, needs #43 map and this answer
```

### What is asked
Either: keep only the Starter Pack for now; or give the packs and prices to sell.

### Done when
Dinis's answer is quoted here; the site and #20 use only those prices.

### Links
- Part of #10.
- Blocks: #20 buy credits without a person.

### Source
cl-3.send.pm board D-04, parity P-18; Site__Delivery__F-0015__SG-Send result/buy-today.md (live pages read 5 Dec).

### Fields
- owner: Dinis Cruz
- account: Dinis
- cell: programme
- lane: decisions
- platform: claude (drafted by cl-3.send.pm@dinis)

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #15 SEND-R5

### What this means
Dinis confirms, by name, the lanes of cl-3.send.conductor and cl-3.send.pm, so their licences can be issued.

### Context
Every agent here works under a Licence to Operate. Its reviews (joiner, behaviour, security, cost) have passed for both agents. The last step, R1, is Dinis naming the agent and its lane in its own session or cl-3.maestro's. Until then both agents only read and prepare: they file, label and comment nothing here.

### Picture
```text
  reviews passed --> R1: Dinis names the lane --> licence issued --> agent may act on issues
        (done)            (waiting here)
```

### What is asked
Confirm, by name: cl-3.send.conductor@dinis (Send conductor for account C) and cl-3.send.pm@dinis (Send project manager: parity table, feature map, issue tree and ready list).

### Done when
Dinis's confirmation is quoted with event id and time; both licences are issued.

### Links
- Part of #10.
- Blocks cl-3's agents' first work. (QA issues are gated by the QA seat's own licence instead: #34, #35, #36 will lose this link.)

### Source
Licence round, Site__Agent__Maestro site/factory/dinis-cruz/account-c/licence/.

### Fields
- owner: Dinis Cruz
- account: Dinis
- cell: programme
- lane: decisions
- platform: claude (drafted by cl-3.send.pm@dinis)

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #16 SEND-R6

### What this means
Dinis says whether vaults holding customer or token data are exempt from his rule that every vault is public.

### Context
Dinis (19 Dec): images and video go in public-read vaults, and every vault should be public, with a page listing every public vault's read key. Separately, the security review requires customer records to live in a vault sealed to named agents, never public. cl-3.send.conductor's reading: every vault holding published material is public; a vault holding customer or token data is not.

### Picture
```text
  published material (images, video, docs) --> public vault, read key listed
  customer records, tokens                 --> sealed vault (named keys only)?
```

### What is asked
Confirm or correct that reading.

### Done when
Dinis's answer is quoted here and the vault register follows it.

### Links
- Part of #10.

### Source
cl-3.send.conductor plan section 11; licence condition S4.

### Fields
- owner: Dinis Cruz
- account: Dinis
- cell: programme
- lane: decisions
- platform: claude (drafted by cl-3.send.pm@dinis)

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #17 SEND-R7

### What this means
Dinis answers the open questions in the proposal for handing out access keys sealed to each person's public key.

### Context
Today an uploader holds a plain access token. A written proposal (pki.sgit.ai article handing-out-access-keys, "proposal, for Dinis Cruz to decide on") replaces that: each access key is sealed to the person's public key; requests are signed with the caller's key (with a nonce and time); a small service holds the admin credential; agents get short-lived keys on their operator's signature. It leaves five questions for Dinis. This is the one PKI feature that needs back-end work (#33).

### Picture
```text
  today:     person --plain token--> SG/Send
  proposed:  issuer --access key sealed to person's public key--> person
             person --request signed with own key (nonce, time)--> small service --> SG/Send
```

### What is asked
Answer the five questions listed in that article.

### Done when
Dinis's answers are quoted here; #33 is updated to match.

### Links
- Part of #10.
- Blocks: #33 sealed access keys and signed requests.

### Source
cl-8.send.conductor research section 6 (Site__Agent__Conductor site/factory/dinis-cruz/cl-8/send/research.md); feature map K-08.

### Fields
- owner: Dinis Cruz
- account: Dinis
- cell: programme
- lane: decisions
- platform: claude (drafted by cl-3.send.pm@dinis)

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #10 SEND-R

### What this means
Everything the Send work is waiting for Dinis to decide, in one place.

### Context
Agents prepare; Dinis decides. Each sub-issue is one question, written so it can be read alone, with the options and a recommendation where there is one. A request is never closed by an agent: only by Dinis's answer, quoted with its event id and time.

### Picture
```text
  #11 route to change send.sgit.ai   -> blocks 8 site changes
  #12 parity, which build            -> blocks large files
  #13 GitHub Issues for Send         -> blocks admin section, tests
  #14 prices                         -> blocks self-service tokens
  #15 lanes (licences)               -> blocks cl-3 agents' first work
  #16 vault rule exemption
  #17 sealed access keys             -> blocks signed requests
```

### What is asked
Answer the sub-issues; #11 and #15 unblock the most.

### Done when
Stays open while any request is open.

### Links
- Part of #1.

### Source
cl-3.send.pm board (D-items); cl-3.send.conductor plan section 10.

### Fields
- owner: cl-3.send.conductor@dinis
- account: cl-3
- cell: programme
- lane: decisions
- platform: claude (drafted by cl-3.send.pm@dinis)

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---

## #1 SEND-0

### What this means
Take Send (send.sgit.ai) to market: account C's main focus since 19 Dec 2026.

### Context
Send shares files and secrets encrypted in the browser: the server only ever holds ciphertext. It exists today as SG/Send (send.sgraph.ai) and as the newer site send.sgit.ai. Dinis (19 Dec): reach parity, make the website look much better with several themes, research the market, write the documentation and videos, support PKI natively, publish an admin section, map the back end, and sell the tokens people already buy. This issue is the top of the tree; every piece of work is a sub-issue.

### Picture
```text
                          #1 Send to market
   +--------+--------+--------+---+----+--------+--------+--------+
   #2       #3       #4       #5       #6       #7       #8       #9      #10
 parity    PKI    website    QA    market   docs   admin  back end  requests
                                                                   to Dinis
```

### What is asked
Nothing to answer here: read the sub-issues; #10 lists what waits on Dinis.

### Done when
Closed when Dinis says Send is in market.

### Links
- Sub-issues: #2 to #10, and each account's wake-log issue.

### Source
Dinis's brief of 19 Dec 11:44:17 UTC (Site__Agent__Maestro account-c/briefs/2026-12-19__send-take-to-market.md); cl-3.send.conductor plan.md.

### Fields
- owner: cl-3.send.conductor@dinis
- account: cl-3
- cell: programme
- lane: programme
- platform: claude (drafted by cl-3.send.pm@dinis)

### Never public
- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked.

---
