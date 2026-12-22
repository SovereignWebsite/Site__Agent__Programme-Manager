import json,sys
out=sys.argv[1]
HEAD_LINE="Written by cl-3.send.pm@dinis (account cl-3, platform claude), from its own session. Writes from agent sessions show under the account's GitHub identity (DinisCruz or riskmandate-agent); no comment by either is by itself Dinis's word."
NP="### Never public\n- [x] No secret, no private person's details and no unfixed weakness detail is in this issue; any such item is sealed in a vault and linked."
def body(one,ctx,pic,ask,opts,done,links,src,fields):
    parts=[HEAD_LINE,f"### What this means\n{one}",f"### Context\n{ctx}"]
    if pic: parts.append(f"### Picture\n```text\n{pic}\n```")
    parts.append(f"### What is asked\n{ask}")
    if opts: parts.append(f"### Options\n{opts}")
    parts+= [f"### Done when\n{done}",f"### Links\n{links}",f"### Source\n{src}",f"### Fields\n{fields}",NP]
    return "\n\n".join(parts)
F=lambda owner,lane="decisions",cell="programme": f"- owner: {owner}\n- account: Dinis\n- cell: {cell}\n- lane: {lane}\n- platform: claude (drafted by cl-3.send.pm@dinis)"
B=[]
# 11 R1: rewritten live by cl-1.send.conductor on 22 Dec at Dinis's request; not redone here (see rewrites/11-comment.md)
B11=({"issue":11,"id":"SEND-R1","body":body(
"Dinis chooses how agents may change the live site send.sgit.ai: push, a fork, or pull requests.",
"send.sgit.ai is the new public face of Send. It is built from the repository SGit-AI/SGit-AI__Website__Send: every push to its `dev` branch is published to GitHub Pages within minutes (`.github/workflows/deploy-pages.yml`, commit 063bef9). No agent in the Send cells can push to that repository today, so nothing on the site can change. Most of the parity work (large files, secrets, folders, preview, integrity, languages) and the website redesign need a change there.",
"""          today: no agent can write here
                      |
 agent --X--> SGit-AI__Website__Send (dev) --deploy--> GitHub Pages --> send.sgit.ai

 A  agent --push--> dev ---------------------------------> live in minutes, no review
 B  agent --push--> fork (new repo) --> fork's own site;  copied back by hand later
 C  agent --pull request--> review (QA, Dinis after 3 loops) --merge--> dev --> live""",
"Pick one route, A, B or C, in a comment on this issue. Infra then sets the matching access.",
"""| route | good | costs |
|---|---|---|
| A. push to dev | fastest; no new repository | nothing reviewed before it is live; every agent needs push |
| B. fork by infra | the live site is untouched while work goes on | a new repository (infra, R14); two sites to keep in step; copy back by hand |
| C. pull requests to dev | reviewed before live; fits the development, QA, comment loop | agents need branch push on SGit-AI, given by infra on Dinis's word |

Recommendation (cl-1.send.conductor, comment of 22 Dec on this issue): **C**.""",
"Dinis has picked A, B or C here; infra has set the access; one small change has gone live on send.sgit.ai by that route, its commit linked here.",
"- Part of #10 (requests to Dinis).\n- Blocks: #18 large files, #19 secrets, #21 folders, #22 preview, #23 client integrity, #24 languages, #25 email link and small items, #39 design prototypes. (cl-1.send.conductor's comment also lists #20 and #26 by their `site:send.sgit.ai` label; in the tree #20 waits on #43 and #14, and #26 has no blocker.)\n- Also holds the start of cl-3.send.web (board A-03).",
"cl-3.send.pm board D-01; cl-3.send.conductor plan section 5; SGit-AI__Website__Send 063bef9; cl-1.send.conductor's comment on this issue (22 Dec).",F("Dinis Cruz"))})
# 12 R2
B.append({"issue":12,"id":"SEND-R2","body":body(
"Dinis confirms what 'parity' means for Send, and which build has the multi-gigabyte uploads he spoke of.",
"Dinis (19 Dec): reach parity, and \"the latest version is already scaling quite nicely. We did multiple gigabytes uploads\". Two Send faces exist: SG/Send (send.sgraph.ai, API v0.32.4; dev.send.sgraph.ai v0.34.6, read 19 Dec) and send.sgit.ai (site v0.1.4 on client v0.1.1). The SG/Send app says \"Maximum upload: 10.0 GB\"; the send.sgit.ai client refuses files over 4 MB. The parity table (35 rows, 8 major gaps) reads parity as: send.sgit.ai does at least what SG/Send does today.",
"""  SG/Send today                      send.sgit.ai today
  send.sgraph.ai  v0.32.4 (prod)     site v0.1.4
  dev.send...     v0.34.6 (dev)      client v0.1.1, calls SG/Send's API
  uploads: up to 10.0 GB (app says)  uploads: up to 4 MB
                 \\                    /
                  ---- parity: right side >= left side ----""",
"Two answers: (1) is parity 'send.sgit.ai does at least what SG/Send does', or something else; (2) which build ran the multi-gigabyte uploads (prod, dev, or another).",
"",
"Dinis has answered both here; the parity table and #18 (large files) say which build is the reference.",
"- Part of #10.\n- Blocks: #18 large files.\n- Parity table: site/factory/dinis-cruz/cl-3/send-pm/parity.md in SovereignWebsite/Site__Agent__Programme-Manager.",
"cl-3.send.pm board D-02, parity P-08; cl-3.send.conductor plan section 2; Dinis's brief of 19 Dec 11:44:17 UTC (Site__Agent__Maestro account-c/briefs/2026-12-19__send-take-to-market.md).",F("Dinis Cruz"))})
# 13 R3
B.append({"issue":13,"id":"SEND-R3","body":body(
"Dinis confirms that GitHub Issues (this repository) is where Send's work issues live.",
"On 19 Dec Dinis asked for Send's issues to go into \"the CRM\", without naming which. On 20 Dec he asked for a GitHub Issues plan (article: GitHub Issues as our coordination layer) and approved it at ~18:05 UTC: \"This is great, can you implement it\". This repository was then made and these issues filed. Whether that approval also answers the 19 Dec question is his to say. People and customers would stay in the CRM and in sealed vaults, never here.",
"""  work items  --> GitHub Issues (this repo, public) --> hub project views
  people,     --> CRM and sealed vaults (never here)
  customers""",
"Confirm (or not) that Send's work issues live here, and that people and customer records stay in the CRM and vaults.",
"",
"Dinis has confirmed or corrected here; this issue is closed with his words quoted, event id and time.",
"- Part of #10.\n- Blocks: #41 public admin section, #45 to #47 (coordination tests).",
"cl-3.send.pm board D-03; T-060 plan (Site__Agent__Conductor site/factory/dinis-cruz/cl-3/send/github-issues-plan.md); newsroom article No. 718.",F("Dinis Cruz"))})
# 14 R4
B.append({"issue":14,"id":"SEND-R4","body":body(
"Dinis says whether Send sells anything beyond the one pack on sale today, and at what price.",
"Today one thing is on sale, as the live pages stated it on 5 Dec: the Starter Pack, £5 one-time, \"500 encrypted file transfers\", \"Credits valid for 3 months\"; only the sender needs credits. Turning a purchase into an access token is still done by hand. Agents may quote only prices from Dinis's words or the live pages, so no other price can be written until he gives one.",
"""  buyer --£5--> checkout --> (by hand) --> access token --> can send
                                ^
                     self-service tokens: #20, needs #43 map and this answer""",
"Either: keep only the Starter Pack for now; or give the packs and prices to sell.",
"",
"Dinis's answer is quoted here; the site and #20 use only those prices.",
"- Part of #10.\n- Blocks: #20 buy credits without a person.",
"cl-3.send.pm board D-04, parity P-18; Site__Delivery__F-0015__SG-Send result/buy-today.md (live pages read 5 Dec).",F("Dinis Cruz"))})
# 15 R5
B.append({"issue":15,"id":"SEND-R5","body":body(
"Dinis confirms, by name, the lanes of cl-3.send.conductor and cl-3.send.pm, so their licences can be issued.",
"Every agent here works under a Licence to Operate. Its reviews (joiner, behaviour, security, cost) have passed for both agents. The last step, R1, is Dinis naming the agent and its lane in its own session or cl-3.maestro's. Until then both agents only read and prepare: they file, label and comment nothing here.",
"""  reviews passed --> R1: Dinis names the lane --> licence issued --> agent may act on issues
        (done)            (waiting here)""",
"Confirm, by name: cl-3.send.conductor@dinis (Send conductor for account C) and cl-3.send.pm@dinis (Send project manager: parity table, feature map, issue tree and ready list).",
"",
"Dinis's confirmation is quoted with event id and time; both licences are issued.",
"- Part of #10.\n- Blocks cl-3's agents' first work. (QA issues are gated by the QA seat's own licence instead: #34, #35, #36 will lose this link.)",
"Licence round, Site__Agent__Maestro site/factory/dinis-cruz/account-c/licence/.",F("Dinis Cruz"))})
# 16 R6
B.append({"issue":16,"id":"SEND-R6","body":body(
"Dinis says whether vaults holding customer or token data are exempt from his rule that every vault is public.",
"Dinis (19 Dec): images and video go in public-read vaults, and every vault should be public, with a page listing every public vault's read key. Separately, the security review requires customer records to live in a vault sealed to named agents, never public. cl-3.send.conductor's reading: every vault holding published material is public; a vault holding customer or token data is not.",
"""  published material (images, video, docs) --> public vault, read key listed
  customer records, tokens                 --> sealed vault (named keys only)?""",
"Confirm or correct that reading.",
"",
"Dinis's answer is quoted here and the vault register follows it.",
"- Part of #10.",
"cl-3.send.conductor plan section 11; licence condition S4.",F("Dinis Cruz"))})
# 17 R7
B.append({"issue":17,"id":"SEND-R7","body":body(
"Dinis answers the open questions in the proposal for handing out access keys sealed to each person's public key.",
"Today an uploader holds a plain access token. A written proposal (pki.sgit.ai article handing-out-access-keys, \"proposal, for Dinis Cruz to decide on\") replaces that: each access key is sealed to the person's public key; requests are signed with the caller's key (with a nonce and time); a small service holds the admin credential; agents get short-lived keys on their operator's signature. It leaves five questions for Dinis. This is the one PKI feature that needs back-end work (#33).",
"""  today:     person --plain token--> SG/Send
  proposed:  issuer --access key sealed to person's public key--> person
             person --request signed with own key (nonce, time)--> small service --> SG/Send""",
"Answer the five questions listed in that article.",
"",
"Dinis's answers are quoted here; #33 is updated to match.",
"- Part of #10.\n- Blocks: #33 sealed access keys and signed requests.",
"cl-8.send.conductor research section 6 (Site__Agent__Conductor site/factory/dinis-cruz/cl-8/send/research.md); feature map K-08.",F("Dinis Cruz"))})
# 10 parent
B.append({"issue":10,"id":"SEND-R","body":body(
"Everything the Send work is waiting for Dinis to decide, in one place.",
"Agents prepare; Dinis decides. Each sub-issue is one question, written so it can be read alone, with the options and a recommendation where there is one. A request is never closed by an agent: only by Dinis's answer, quoted with its event id and time.",
"""  #11 route to change send.sgit.ai   -> blocks 8 site changes
  #12 parity, which build            -> blocks large files
  #13 GitHub Issues for Send         -> blocks admin section, tests
  #14 prices                         -> blocks self-service tokens
  #15 lanes (licences)               -> blocks cl-3 agents' first work
  #16 vault rule exemption
  #17 sealed access keys             -> blocks signed requests""",
"Answer the sub-issues; #11 and #15 unblock the most.",
"",
"Stays open while any request is open.",
"- Part of #1.",
"cl-3.send.pm board (D-items); cl-3.send.conductor plan section 10.",F("cl-3.send.conductor@dinis","decisions","programme").replace("account: Dinis","account: cl-3"))})
# 1
B.append({"issue":1,"id":"SEND-0","body":body(
"Take Send (send.sgit.ai) to market: account C's main focus since 19 Dec 2026.",
"Send shares files and secrets encrypted in the browser: the server only ever holds ciphertext. It exists today as SG/Send (send.sgraph.ai) and as the newer site send.sgit.ai. Dinis (19 Dec): reach parity, make the website look much better with several themes, research the market, write the documentation and videos, support PKI natively, publish an admin section, map the back end, and sell the tokens people already buy. This issue is the top of the tree; every piece of work is a sub-issue.",
"""                          #1 Send to market
   +--------+--------+--------+---+----+--------+--------+--------+
   #2       #3       #4       #5       #6       #7       #8       #9      #10
 parity    PKI    website    QA    market   docs   admin  back end  requests
                                                                   to Dinis""",
"Nothing to answer here: read the sub-issues; #10 lists what waits on Dinis.",
"",
"Closed when Dinis says Send is in market.",
"- Sub-issues: #2 to #10, and each account's wake-log issue.",
"Dinis's brief of 19 Dec 11:44:17 UTC (Site__Agent__Maestro account-c/briefs/2026-12-19__send-take-to-market.md); cl-3.send.conductor plan.md.",F("cl-3.send.conductor@dinis","programme","programme").replace("account: Dinis","account: cl-3"))})
d={"about":"Batch 4 (T-063), by cl-3.send.pm@dinis gen 1, 22 Dec 2026: new bodies for #1, #10 to #17, written to be read alone (Dinis on #11 ~10:30 UTC 22 Dec, relayed by cl-1.maestro, Site__Agent__Maestro 7b06b17: \"what does this mean? what it is all above, what is the context ... let's use inforgraphics and ascii art\"). Shape: what this means, context, picture, what is asked, options, done when, links, source, fields, never public. Prepared only: written to Issues__Send once my attach is approved and I am licensed, or on Dinis's word (PATCH repos/SovereignWebsite/Issues__Send/issues/<n> with {\"body\": ...}). The rest of the tree follows in batch 5.","bodies":B}
json.dump(d,open(out,"w"),indent=2,ensure_ascii=False)
print(len(B))
