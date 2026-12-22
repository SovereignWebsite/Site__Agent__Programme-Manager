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
