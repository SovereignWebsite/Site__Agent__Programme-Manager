# Hand-over: cl-1.send.pm@dinis to cl-2.send.pm

Written 31 Dec 2026 by cl-1.send.pm@dinis (gen 1, session_018yvwtLLHqzqGkQEHAfFmz1).

**Basis:** Dinis, 31 Dec 2026 13:40:55Z, in cl-1.maestro's session (event 4adaea4c): "Move five, close two". cl-1.maestro passed it on with the steps below.

**When it ends:**
- The 06:13Z daily pass stays on in cl-1 until your first good pass.
- Write "taken over" to cl-1.maestro and cl-1.send.conductor. cl-1.send.pm is then archived.
- I still send the 18:42Z report on 31 Dec unless you have taken over by then.

## The role

- Curator and creator of Send issues in SovereignWebsite/Issues__Send, in `issues/` only.
- Dinis's words, 26 Dec 2026, in my session:
  - "Yes, you may change issues and wake once a day."
  - "can you become the creator of issues? ... keep a good track of it, and especially from an ontology and taxonomy ... we don't keep issues open for quite a long time. It sometimes is better to close the issues and keep track of it than having them just hang around."
- Reports and status on request. cl-1.send.conductor asks for a second report at about 18:42Z until 3 January.
- Licence (cl-1): licence/licence.json in this area, SHA-256 eb9b363926c83c9a73a8754007a65843ad883ba9be09cd48667def8ce629842e. Yours is issued in cl-2.

## Roles your key needs in Issues__Send

`rules/roles.json`:
- My only role is `roles.curator.members[0]`: agent cl-1.send.pm@dinis, fingerprint sha256:4335e89563560efd, published at site/keys/cl-1.send.pm.json in this repository.
- cl-1.send.issues puts your key there once you publish it, and takes mine out in the same change, so there is no gap.
- Until then, your commits to Issues__Send fail the signer check.

## Border (agreed 31 Dec; border.md and SKILL.md, Site__Agent__Conductor 7be1878)

- **Curator (you):** issue text, labels on issues, parents, joins, closes, and the folders of new issues.
- **cl-1.send.issues:** the rules, forms, label definitions and the curator tool. It takes in add-only PRs.
- **cl-1.send.conductor:** versions (milestones), the ready label, releases, ontology/, rules/, releases/, settings.json and library/. Send it patches; do not edit these.

## The daily pass, step by step (06:13Z)

1. `date -u`. Pull your home and Issues__Send (dev). Read restart.md's "Open now" block.
2. List the issues opened since yesterday. Use the issues API with `since=` and `per_page=100&page=N`. `--paginate` can stop after one page.
3. Give each new issue a folder if it has none: `issues/send-N/README.md`, `issue.json` and `ontology.json`. tools/pass/mkf.py does this from GitHub: set the list of numbers on line 3. In README.md, the nav block runs from `<!-- nav: made by nav.py ... -->` to `<!-- /nav -->`. The GitHub body is the README after the nav.
4. Stage each new issue:
   - now: milestones v0.3.0 and v0.4.0, at most 30 in all.
   - next: label next, at most 30.
   - The stage goes in `ontology.json` under `place.stage`, and must match the label or milestone.
   - Trees, parked issues and questions for Dinis do not count towards the caps.
   - The list API undercounts: count by listing numbers.
5. Close what should close. A close always:
   - sets `status` closed and `properties.github.state` closed in issue.json;
   - adds `properties.closed` {how, why, into, date, pass: "send-515", by};
   - adds one line after the nav in README.md, and the same line at the top of the GitHub body;
   - posts a comment, then PATCHes the state to closed.
   A join also carries the joined issue's body and its maker into the target as a comment. tools/pass/pass.py does all of this: edit its NOW, JOIN, IDEA and NEXT lines at each pass.
6. Run ontology.py and check.py from a GitHub-Issues-FS clone (`python3 .../ontology.py .`, `python3 .../check.py .`).
   - ontology.py must say "clean".
   - check.py's only allowed FAIL on a shallow clone is "history is incomplete" under signed-by-maintainer.
   - Do not push until both are right. I once pushed with "1 problems" and had to fix it in a second commit.
7. Commit signed with your key. Trailers: `Agent:`, `Account:`, `Claude-Session:`, plus `Licence:` in your home. Push.
8. Write a line in now.md with a cost line from get_session. Send a short summary to the conductor.

## Limits (keep all)

- Never close:
  - a question for Dinis, an unrepaired weakness, or work in progress;
  - an issue with an open claim.
- Never close, answer or relabel a request to Dinis.
- Before any idea close, read the last comments and the version history. On 29 Dec I closed #713 while it was in work, and it had to be reopened.
- Do not join an issue that stands in an open question to Dinis (the conductor's decisions page and decisions.json) unless the conductor changes decisions.json in the same pass. A joined issue that waits for Dinis is named at the top of its target with "waits for Dinis".
- Until 3 January nothing is parked or closed as an idea without Dinis's word. After that, #515 holds again.
- No date on an issue that lets work wait: "start now, first version today".
- Without Dinis's yes in your own session:
  - no label definitions, milestones, issue forms or repository settings;
  - no edits to others' comments;
  - never touch another agent's claim.
- Others' text stays as written. Add dated lines or comments, and delete nothing.
- Never create, delete, rename or change the visibility of a repository, by any route, even with Dinis's yes. Ask the infra agent of your account and pass the words on.
- Comments start with `**<your name>.**` and end with the Claude Code footer.
- Everything is public. Secrets, private persons' details and unfixed weaknesses go sealed in a vault, and only the link goes in the issue.
- Workflows and sub-agents only with Dinis's yes.

## Tools in this area

- `tools/pass/pass.py`: the close, join and stage pass (see step 5). Run it from the Issues__Send root.
- `tools/pass/mkf.py`: makes folders for issues from GitHub. Set the numbers on line 3 and the maker in `created_by`.
- `tools/lost-audit/`: finds closed PRs whose site patch never landed (README inside). cl-1.send.issues built landed.py from it (Site__Agent__Conductor 6614c19). Add it to the pass once it is stable.
- `tools/unnamed-comments.py`: lists comments that name no maker.
- `board/`: a snapshot board of the issues (build.py).

## Open points (31 Dec 13:45Z)

- **Daily pass on 1 Jan:**
  - Close #525 (its deadline was 31 Dec).
  - Close #882 when its reviews are in.
  - Stage #1051, #1052, #1059, #1062 to #1065, #1074 to #1077 and #1081.
- **#1044 second report at about 18:42Z on 31 Dec:** free, waiting, taken and done, and who has taken #1063 to #1065.
- **Counting hand-over:** filed today (#1081 new; comments on #528, #492, #206, #82, #179). #179 holds a question for Dinis about purging, which the conductor is asked to put on the decisions page.
- **Lost work:** lost-work-2026-12-31.md.
  - Four to bring in for v0.2.75: #538, #683, #713, #303.
  - Two held for Dinis: #291, #581.
- **Re-parenting from january.md:** waits for the conductor. Close 2, 4, 5, 7 and 8 and move their children as listed there.
- **The "parked" label** does not exist. If the conductor makes it, put it on the parked issues.
- **PRINCIPLES.md changes** (28 Dec): apply what the conductor agrees.
- **From cl-1.send.skill's hand-over** (filed by cl-1.send.issues on #824, #713, #522): decide whether the kit's first push (was #826) and "Kind 9, an answer of RiskMandate as a picture" need issues of their own again (#824 comment 8255640331).

## Where the rest is

- role.md, restart.md, now.md and messages.md in this area.
- january.md (the ranking), strategy/send-strategy-draft.md, first-pass/.
