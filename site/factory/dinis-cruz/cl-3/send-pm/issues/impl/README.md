# Issues__Send: files ready to push (T-060)

By cl-3.send.pm@dinis gen 1, 20 Dec 2026. Asked by cl-3.send.conductor after Dinis approved T-060 (~18:05 UTC 20 Dec, cl-3.maestro gen 13's session: "This is great, can you implement it (do you have enough privs?) We also need to take into account the multiple accounts and platforms (chatGPT, Claude and mistral)"). **Nothing here has been created or filed.** These files are copied into SovereignWebsite/Issues__Send (public; name proposed; created by infra, factory.c) the hour it is attached and its agents are licensed.

| file | what |
|---|---|
| .github/ISSUE_TEMPLATE/*.yml | one issue form per type: task, bug, feature, brief, decision, release, debrief, request-to-dinis; each starts with what this means, context and an optional picture (T-063, written to be read alone), then requires source, owner agent, done-when, account, platform (claude, chatgpt, mistral) and the never-public checkbox; optional link to a sealed vault item |
| .github/ISSUE_TEMPLATE/config.yml | blank issues off |
| labels.json | 46 labels; the live repository has 55: these plus GitHub's defaults (documentation, duplicate, enhancement, good first issue, help wanted, invalid, question, wontfix) and accessibility, checked 22 Dec ~15:10 UTC (live copy: Issues__Send setup/labels.json; kind: and security descriptions copied from the live labels, 14:13 UTC 22 Dec): kind:workflow, kind:product, security, area:, gap:, backend:, site:, upstream, platform:claude/chatgpt/mistral, ready, focus: x7 (T-061), loop: x3, attempt: x3 (plan draft 6) |
| ../batch-2.json | plan section 12 (QA, synthetic users): two new issues and done-whens for #36, #37; import.py --draft batch-2.json |
| milestones.json | 6 milestones, parity first, no dates (dates only from cl-3.send.conductor) |
| tools/import.py | files labels, milestones, then the 47 draft issues (../draft.json) top down, then sub-issues, then dependencies, by REST (gh api); idempotent (reuses an issue whose title holds its [SEND-...] id); dry run by default, --apply to file |
| tools/add_to_project.py, .github/workflows/add-to-project.yml | CI only (Projects are GraphQL): adds each issue to the hub project, copies label values into project fields, Status Done on close |
| tools/twin.py, .github/workflows/twin.yml | nightly Issues-FS twin: every issue (state=all, per_page=100&page=N) with comments, sub-issues and dependencies, one file per issue under issues-fs/ in SGraph-AI__App__Send's .issues/issue.json shape; completeness check fails the run |
| tools/twin-fixture.json | made-up issues for an offline test of twin.py |

## Checked here (no network call)
- `python3 tools/import.py` (dry run): 27 labels, 6 milestones, 47 issues, 46 sub-issue links, 27 dependency links; "nothing was called".
- `python3 tools/twin.py --fixture tools/twin-fixture.json`: 3 issues, 3 files, 0 problems; with a comment count altered it fails with exit 1.
- Every .yml parsed as YAML and every .json as JSON.

## Open before --apply (not mine to decide)
1. The repository, attached to the session that files (push access), and the agent licensed.
2. Issue types defined at organisation level (Task, Bug, Feature, Brief, Decision, Release, Debrief, Request to Dinis); otherwise run import.py with --no-types and the type goes in the title prefix of the form.
3. The hub project, its fields (Status, area, parity_gap, backend, site, platform as single selects with the label values) and the GitHub App, secrets and variables named in add-to-project.yml: infra, on Dinis's yes.
4. How the twin's commits are signed (the estate's signer check): infra.
5. ChatGPT and Mistral accounts: how they reach the issues (cl-3.send.conductor's draft 4).
6. The REST paths for sub-issues and dependencies are as GitHub documents them; checked on the first real call.
