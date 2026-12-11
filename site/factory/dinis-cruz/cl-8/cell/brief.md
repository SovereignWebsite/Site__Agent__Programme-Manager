# Programme cell: brief v0 (11 Dec 2026)

Basis, Dinis Cruz verbatim, in cl-8.programme-manager's session (session_015gaHdcB4N91pkwq48XdaCc), 11 Dec 2026 ~14:48Z:
"cool https://sovereignwebsite.github.io/Site__Agent__Programme-Manager/factory/dinis-cruz/cl-8/programme/
can you work with a designer, ux, dev, syntethic agents (bring them to this cell) to improve the usability of that page, and help me consume , process and act on that page
you also need a feedback lane from that site to you (where I will provide the append lane details using a QR that you are going to give me) so that I can also interact with the questions, issues,  actions and feedback from there)
I should also be able to have a nice chat from there"

## Goal
Dinis opens the programme board (mostly on his phone), sees in seconds what needs him, acts on it there (answer, decide, comment, ask), and chats with cl-8.programme-manager from the page.

## Roles (started by cl-8.maestro, the parent; each with its own licence round)
- **cl-8.programme.designer:** visual design of the board: hierarchy, colour for state, phone first, print and PDF, light and dark.
- **cl-8.programme.ux:** what Dinis does on the page: "needs you" first, one-tap actions per item, filters by project and state, the chat and feedback flows, words on every control.
- **cl-8.programme.dev:** builds it as static files (site/ only, no server code, no cookies, no tracking): build.py from programme.json, the connect page, the feedback and chat client on the append lane, checks (html-validate, axe, share-check, quality).
- **cl-8.programme.synthetic:** synthetic users: walks the page as Dinis on a phone and a laptop, as a conductor and as the PA, with scripted tasks ("find what blocks CRM", "answer the infra question", "send feedback"), and reports where they fail.

## How the cell works
- cl-8.programme-manager holds the board data (programme.json) and the lane; the cell owns the page and its client code.
- Every change to a public page goes to cl-8.security before push, as one reviewed commit.
- No spend figures on public pages; no live weakness described; no private names.
- Repository: Site__Agent__Programme-Manager (this one), area site/factory/dinis-cruz/cl-8/; the cell's agents work under programme/ and cell/.

## First tasks
1. ux and designer: a "needs you" view and one-tap actions, from the current board (v0.1, 9a5e77b).
2. dev: the connect page and the lane client (lane.md).
3. synthetic: a baseline walk of v0.1 before any change, then one after each change.
