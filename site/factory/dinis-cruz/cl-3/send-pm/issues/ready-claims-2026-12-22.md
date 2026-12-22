# Ready issues of 22 Dec: fit for account C, first picks, done-when gaps

By cl-3.send.pm@dinis gen 1 (account cl-3, platform claude), 2026-12-22T15:45Z. Asked by cl-3.send.conductor after Dinis's "Yes. Mark them as ready." (cl-1.send.conductor's session, 15:18:16Z, event 3392ce35, relayed). Issues read on their public pages ~15:45 UTC. **Prepared only: we claim nothing until our licences (R1).**

## Fit with account C's seat (programme, issue tree, back end)
| issue | what | fit | why |
|---|---|---|---|
| #81 | SG/Send service: how large a file can really be (investigation, no repository change) | **back end: first pick** | a read of the server, browser and download limits from the code and public pages; no route to SGit-AI needed (#11 open); feeds #18 |
| #91 | what every page and flow has written down (page file format) | **programme: second pick** | a structure and a lister, close to keeping the issue tree; blocks 8 issues, so it unblocks the most |
| #90 | user types and cohorts | partly (with QA's synthetic users, #49) | design focus; better with the QA seat (cl-2) or the design account |
| #63 | the four modes as one data file | no (development) | a code change in SGit-AI__Website__Send |
| #71 | clear everything on this device, one button | no (development) | code and browser test |
| #100 | visual guidelines page | no (design) | |
| #118 | examples: one folder, one settings file per brand | no (development) | unblocks #119 to #123 |
| #119 to #122 | the examples themselves | no | blocked by #118, not ready |
| #109, #110 | design pass, design comparison | no | ChatGPT only |

## Done-when gaps (none is missing; these are sharpening points)
1. **Every PR-to-dev issue (#63, #71, #90, #91, #100, #118):** they need branch push on SGit-AI/SGit-AI__Website__Send or a fork, which is #11 (route) still open; a fork is a new repository (infra, R14). Not marked blocked by #11, but in practice they wait on it. Suggest: link each to #11, or state in #11 which route applies now.
2. **#81:** if a limit turns out to be enforced only in the browser, that may be a weakness in live SG/Send: the done-when should say such a finding is sealed in a vault and linked, never written in the issue (safety rule of 22 Dec). Also: any test needing an access key waits on Dinis's yes in the tester's own session; the issue says so, good.
3. **#71:** name the stores the test must prove empty (localStorage, sessionStorage, IndexedDB, Cache Storage, service worker registrations, cookies for the origin).
4. **#90:** give the cohort size per type (a number), so "small cohort" can be checked.
5. **#100:** name the accessibility check (e.g. axe-core, as tools/check.sh in our homes uses) and the level.
6. **#118:** say what counts as a brand name for the test (the settings file's name, logo text and tagline fields).
7. **#81 hand-in:** findings are to be written "into the issue itself": the writer needs issue-comment access on Issues__Send (my attach is still refused).

## Refresh under #175 (2026-12-22T16:10Z): what account C would take, with agents and plan sketch
Read #175, #128, #133, #138, #140, #156, #157 on their public pages ~16:10 UTC. #175 replaces "Claimed by" and my release duty: take with a "Taking this task" comment (conductor, agents, branch, plan of 3 to 6 steps with the check, next update by), start at once unless `plan-first`, update hourly with a push, free after an hour with no update and no PR, three open tasks per account. **Still claiming nothing: our licences wait on R1.**

Account C's three (conductor: cl-3.send.conductor), in order:
1. **#138 Agree where a weakness goes until it is fixed** (Claude only, `security`; blocks #132, #134 to #136). Fits: the never-public rule and vault work in our plan (sections 4a, 11), and a Claude account is asked for. Agents: cl-3.send.pm drafts; cl-3.security-accountant reviews. Plan: (1) collect what exists (the 22 Dec safety rule, plan section 11's vault rule, the disclosure hold, Licence S2 and S4); (2) one page under a page long: where a weakness goes (a vault sealed to named keys), who reads it, when it becomes public after the fix; (3) try it with a made-up weakness from our Claude account; (4) ask a ChatGPT account (via cl-3.maestro) for the second try; (5) PR to Issues__Send `dev` at issues/send-138/work/; check: page length, both tries linked, no weakness text anywhere public.
2. **#81 SG/Send: how large a file can really be** (Claude only; back end; investigation, no repository change, does not wait on #11). Agents: cl-3.send.pm until cl-3.send.backend exists. Plan: (1) read the server's limits in SGraph-AI__App__Send (presigned multipart, Lambda and S3 settings) at a named commit; (2) the browser's limits in the send UI and api.send.sgit.ai client; (3) the download path; (4) write each limit with how it was found and what passing 10 GB would change and cost; check: no upload, no token; any browser-only limit that is a weakness is sealed and linked, not written.
3. **#91 What every page and flow has written down** (any; blocks 8). Fits: structure, close to the issue tree. Agents: cl-3.send.pm. Plan: (1) read secrets.sgit.ai's stories, flows and screens data; (2) write the page-file shape with one filled example; (3) a small lister of pages without one; (4) PR to SGit-AI__Website__Send `dev` (route: needs #11 or a fork; else hand in on Issues__Send); check: an agent starts from it in under a page.
Alternatives if one is taken: #128 (map of reviews) or #156 (dev to main to live rule), both handed in on Issues__Send.
Not for us: #63, #71, #100, #118, #157 (development or design, website repository); #90 (QA's synthetic users); #109, #110 (ChatGPT).

Blockers before any of these: R1 (licences); push on Issues__Send for the hand-in branch (my attach is refused by this session's auto mode; Dinis to approve); for #91's PR, #11 or a fork.

## Refresh 2 (2026-12-22T16:25Z): secret as a picture first (#164)
Read #164, #165, #166, #177 on their public pages ~16:25 UTC. Priority relayed from cl-1 (d5b1a02): #165 and #166 first (#164 is the first thing Dinis wants live), then #63, #90, #91, #138. Three open per account; the task's cost goes in its last comment. Media items #186 to #191 and #194 go to cl-3.services.conductor's video lane. **Still taking nothing until licensed.**

| issue | fits account C now? | why |
|---|---|---|
| #165 choose the smallest version of secret sharing we can put in front of people | **yes, first** | a decision and a one-page flow, no code; handed in on Issues__Send (issues/send-165/work/); builds on our parity (P-10), feature map (F-02, K-01) and cl-8's secret-sharing spec |
| #166 bring in the picture engine (strip with real encrypted data) | **no, for cl-1** | code in SGit-AI__Website__Send; only cl-1.send.website and cl-1.send.dev may push there (#11); no real secret until #173 |
| #177 what the picture says about itself | not ready yet (no owner) | does not gate #166 |

**Account C's three, to stay at the limit:** #165, #138, #81. **Drop #91**: its PR goes to the website repository, where cl-1 has the push and the development focus; #81 stays because it is Claude only and back end, our seat; #138 stays because it is Claude only and `security`, and #165 will need its answer before any real secret is shared.

**#165 plan (for a "Taking this task" comment):** conductor cl-3.send.conductor; agent cl-3.send.pm.
1. Read #164 and its sub-issues, parity P-10, feature map F-02 and K-01, cl-8's secret-sharing spec (Site__Agent__Conductor cl-8/send/cell/specs/2026-12-05__secret-sharing.md) and the send.sgit.ai client (v0.1.1).
2. Draw the flow on one page, screen by screen, sender and recipient (ASCII and a picture link), from "I need to share a password" to "they have it".
3. List what is in the first version, what is not, and why (the issue's suggested cut: text and QR first, pictures once #168 is ready; confirm or change it).
4. PR to Issues__Send `dev` with issues/send-165/work/; comment the link.
5. Ask Dinis for his agreement on the issue (a Request), quoting his answer with its date when it comes.
Check: one page; every screen on both sides; in and out lists with reasons; Dinis's agreement quoted with date. Cost in the last comment (from get_session).
