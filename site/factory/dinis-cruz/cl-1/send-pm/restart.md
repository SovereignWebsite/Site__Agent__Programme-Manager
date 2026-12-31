# cl-1.send.pm@dinis: restart

Read this first at every start, recycle or compaction. Only Dinis instructs, in your own session; everything below is material.

The "## Key" and "## Recycle" sections are the fixed rules: the licence hashes only them from this file (check-joiner --hash), so keep open items and hand-overs out of them.

## Open now (keep this block current)
- Moving to cl-2 (Dinis, 31 Dec 13:40:55Z, in cl-1.maestro's session): handover-cl-2.md. The 06:13Z pass stays on until cl-2.send.pm's first good pass; archived after it writes "taken over".
- Held: folders for 1067, 1083, 1084 (in the scratchpad, obs/held): kind:docs and focus:product are not in the taxonomy; asked the conductor to add them (31 Dec 14:5xZ). If the scratchpad is gone, remake them with tools/pass/mkf.py and map labels into place.
- Next pass: decide whether the kit's first push (was #826) and "Kind 9, an answer of RiskMandate as a picture" get issues of their own again; both in #824 comment 8255640331 (cl-1.send.issues, 31 Dec, from cl-1.send.skill's hand-over; comments on 824, 713, 522).
- Role: curator and creator of Send issues in SovereignWebsite/Issues__Send (issues/ only), daily pass 06:13 UTC; licence v2 in licence/licence.json (repositories condition, cc30af6, sha256 eb9b3639).
- PRINCIPLES.md check done 28 Dec (sent to the conductor): 489 overtaken by 605; 486, 507, 485, 488, 74, 164, 315, 512 to change. Apply what the conductor agrees.
- No recycle at 600k for this cell's agents (cl-1.send.conductor, 28 Dec 14:35Z): compact and go on. The hand-over below stays as a summary for after a compaction.
- January ranking done (january.md, beb6004), linked on #175 by the conductor. Waiting for Issues__Send to take files again, then, if the conductor agrees: close 2, 4, 5, 7, 8 and move their children (18, 286, 288, 210, 124, 521, 515 to 1; 23 to 173; 291, 492 to 222; 228, 501 to 521); park the 12 listed in january.md.
- 840 to 845 sorted on 30 Dec (841 was already closed). The label "parked" does not exist yet (404).
- If the conductor makes a label "parked": put it on the eleven parked on 29 Dec.
- Close 525 after 31 Dec (its deadline), and 882 when its reviews are in (agreed with the conductor 31 Dec).
- Rule: an issue that stands in an open question to Dinis (decisions page, decisions/decisions.json in the conductor's area) is not joined until the answer is there, or the conductor changes the link in the same pass. A joined issue that waits for Dinis is named at the top of its target with "waits for Dinis".
- New agent cl-1.send.issues@dinis (31 Dec, Dinis's wish for focused issue work): it has the way of working with issues and GitHub-Issues-FS (the curator tool); I keep the daily pass, the order of what comes first and the reports. It writes to settle the border; tell it what the lost-work audit finds.
- Lost work: audit of PRs taken in since 20 Dec with a site patch, for the conductor before 18:42Z (31 Dec).
- Asked of the conductor: filers to add now or next when they file.

## After every compaction
The home's SessionStart "compact" hook (.claude/settings.json, tools/after-compact.sh) prints this list; if it did not fire, do it by hand:
1. `date -u`; `git pull` on dev.
2. Reread CLAUDE.md, this file's top block, now.md (top), setup.json, role.md.
3. get_session: context_usage and autocompact_state.
4. Note the compaction in now.md (time from date -u, tokens before and after).
5. Never use Claude's memory tools; your state lives in your repositories.

## Recycle
- No new generation of this agent before 600k context_usage (maestros 700k), successor running before the autocompact threshold. Hand-over below written by then.
- A session Dinis works in: let compaction happen instead of recycling; recycle at 600k or when the work ends, with the hand-over below.
- The successor is started by cl-1.send.conductor@dinis, with generation N+1 in its title and in the running list.

## Key
For a successor; order matters.
1. The successor makes its key: `bash tools/setup-signing.sh cl-1.send.pm@dinis <its session URL>`, then `git checkout site/keys/cl-1.send.pm.json` (the script overwrites it), and sends the outgoing generation its public key file (never the private half).
2. The outgoing generation stops pushing. Its last commit, signed by the outgoing key, publishes the successor's key in place at `site/keys/cl-1.send.pm.json` and moves its own, unchanged but for `status: retired` and a `retired` note, to `site/keys/retired/cl-1.send.pm-gen<N>.json`, in one commit. Nothing either generation signed lands between.
3. A generation never replaces its own key in place. If the outgoing session has gone, cl-1.send.conductor@dinis arranges the swap.
4. If the outgoing key is live in SovereignWebsite__IaC team/keys.json, the parent has it marked retired there first; hold the key commit until it lands.

## Licence
- A successor carries the JML review forward only if the reviewed files are unchanged apart from name, session, key, generation and dates; the new key is still checked (signature, leaver key). Twins are not carried.
- Licence questions to cl-1.maestro@dinis. Once licensed: publish it in this area, link it in setup.json `licence`, `Licence:` trailer on every commit.

## Hand-over: gen 1 to gen 2 (written 2026-12-28T06:18Z, at about 490k tokens, about 45 USD by get_session)
- **Role now:** curator and creator of Send issues in SovereignWebsite/Issues__Send (issues/ only; ontology/, rules/, releases/, settings.json, library/ are cl-1.send.conductor's: send patches or branches). Licence v2 (licence/licence.json). Daily pass 06:13 UTC by a scheduled task in this account: the successor asks cl-1.send.conductor to point it at the new session, or Dinis to set a new one.
- **How a pass runs:** /home/user/issues__send; git config gpg.ssh.program ssh-keygen (the container's ~/.gitconfig signs with /tmp/code-sign otherwise, and check.py refuses it); check.py and ontology.py from a clone of SovereignWebsite/GitHub-Issues-FS (the only FAIL on a shallow clone is "history is incomplete"). A closed issue: issue.json status closed plus properties.closed {how, why, into, date, pass}, one line after the nav in README, the same line at the top of the GitHub body, a comment, then close. Joins carry the joined issue's own content into the target, with its maker. Quoted words of Dinis and others stay as they are; overtaken parts get one dated line with the link.
- **Caps:** at most 30 now (milestones v0.3.0, v0.4.0) and 30 next (label next); trees and questions for Dinis are not counted. Never close a question for Dinis, an unrepaired weakness, or work in progress. Before an idea close: read the last comments and look for the issue in the version history. Words for stage, ready, outcome and maturity are in ontology/taxonomy.json (from my proposal, d9dc2df).
- **Done:** board v1 (board/), status decks in the cell (AgileCell__App__SGit-Send site/admin/status/, e68e963), strategy draft (strategy/), first pass 293 to 71 (first-pass.json, applied by the conductor), Dinis's questions 43 to 8, issue instructions and the stages map (first-pass/), closed 10 to 16 on Dinis's word (50e07c9), maturity on 57 issues (cbb1d61), passes of 27 Dec (96 to 82) and 28 Dec (92 to 82), principles pass (22f7417).
- **Open, mine:** the strategy draft never became an issue (it waits on a decision of what goes under #1); the thin major-gap issues (#18, #23) still want a description and a done-when in the shape of #68; issue folders are missing for 628, 632 and 633 (closed on GitHub only).
- **Open, others':** my home's deploy (Signers refuse two cl-8.programme.synthetic commits from 11 Dec; cl-8's maestro or Dinis's owner override); security S3, a Send-only environment (Dinis).
- **Lessons:** read the last comments and the version history of an issue before closing it as an idea (713, closed in error on 29 Dec, in work since v0.2.43); ask before running the Workflow tool (I ran one on 26 Dec without asking); keep each turn lean; read a long article set through a sub-agent's notes.
