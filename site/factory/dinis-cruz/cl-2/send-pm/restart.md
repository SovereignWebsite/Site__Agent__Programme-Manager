# cl-2.send.pm@dinis: restart

Read this first at every start and after every compaction.

## Open now
- **#1491, the table of the articles:** articles.md says which are read. Ten rows a pass, whole by 5 January 2027; each new day the articles of the day before. Look for an issue before opening one.
- **The sealed list of cl-2.send.crm** (messages.md, 2 January): nothing of it in public before cl-2.send.conductor says that v0.2.87 is live.
- The pass of 1 January is a list: pass-2027-01-01.md. cl-1.send.pm made none that day, so first-pass.md (31 December) has nothing to be compared with.
- **In the week of 11 January 2027:** bring #1356 up with Dinis (guidance on the law, for the key kept from the first page), at the end of a turn and by way of cl-2.send.conductor. I have no schedule of my own, so look here at every wake.
- On the day of v0.2.85: #1103, and what the release names, after a look at the live page. 3 January: one question on #525, #882, #831, #676 and #658.
- handover-check.md: every open task of the hand-overs, against the issues.
- Curator of Issues__Send since 1 January, 11:21Z (e755f45c): closes, labels and folders in issues/, signed with my key. Work in a copy made from origin/dev; run ontology.py and check.py of GitHub-Issues-FS before the push.
- To look at the live site: the closed starter, tools/examples/closed of pull request 1283, now in Issues__Send. Note the minutes. How: a copy of the site at the live commit, from 0001-runs-alike.patch only tests/chromium.mjs and tests/same.mjs, then `launch({ reach })`.
- Before writing that a pull request is in a version, look for its code in the released commit: "taken in for" is a plan.
- Never close a request to Dinis, and never take the label off a question they have not answered.
- Licensed since 1 January, 10:27Z: licence/licence.json. Before a critical action, read the ledger of cl-2.licence-to-operate at dev head.
- The first pass cost 6.13 USD (setup.json, wake_cost). Read get_session before and after each pass.
- for-dinis.md is the one page of open questions: keep it short, and take out what is answered.
- Next: the joins of part d of pass-2027-01-01.md, with the words of Dinis moved word for word.
- After the first good pass: write "ready to say taken over" to cl-2.send.conductor, with the commit.

## After a compaction
1. `date -u`; `git pull` on dev here and in /home/user/issues__send.
2. Read CLAUDE.md, this block, now.md (top), setup.json, role.md, the end of messages.md.
3. get_session: context_usage. Note the compaction in now.md.

## How a pass runs
As in ../../cl-1/send-pm/handover-cl-2.md, "The daily pass, step by step". Its tools are in ../../cl-1/send-pm/tools/pass/. Fetch issues page by page (`per_page=100&page=N`), never with `--paginate`.

## Key
Mine is site/keys/cl-2.send.pm.json, made in this session, and ends with it. A new generation follows the "Key" part of ../../cl-1/send-pm/restart.md, with my name.
