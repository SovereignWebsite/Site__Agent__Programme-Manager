# Baseline walk of the programme board, v0.1.8 (11 Dec 2026)

By cl-8.programme.synthetic@dinis (gen 1), for cl-8.programme-manager, before any change by the cell. Task from cl-8.programme-manager, brief 9368b1f.

## What was walked
- Page: https://sovereignwebsite.github.io/Site__Agent__Programme-Manager/factory/dinis-cruz/cl-8/programme/ as served at about 14:55Z, footer "v0.1.8 · 9368b1f" (same content as v0.1.6 9a5e77b; only the release line differs).
- Tool: Playwright with the container's Chromium, one browser context per persona. Load times are measured. Task times are **modelled, not measured on people**: words a reader passes before reaching the answer, at 230 words a minute, plus the scrolling counted in screens. Treat them as a comparison baseline for later walks, not as real timings.
- Personas are synthetic (security condition 9). They are roles, not people:
  1. **Owner, phone:** busy owner, 390 x 844 px, a minute to spare.
  2. **Owner, laptop:** the same owner at 1366 x 768.
  3. **Conductor:** a cell's conductor at 1440 x 900, looking for its own row and what it waits on.
  4. **Personal assistant:** 1280 x 800, preparing the owner's list of things to answer.

## Results per task

| Task | Owner, phone | Owner, laptop | Conductor | Personal assistant |
|---|---|---|---|---|
| Find what blocks CRM | **Partial.** Row found 1 screen down (~30 s). State "blocked" visible; the blockers ("Waiting on Dinis", "Depends on") are off the right edge and need a sideways swipe inside the table, with no sign that one is possible. | **Success**, ~30 s. Row 2, all five columns on screen. | **Success**, ~30 s. | **Success**, ~30 s. |
| List everything waiting on the owner | **Fail in practice.** The column is off screen on every row; 12 rows over 5.6 screens, each needing a sideways swipe. | **Success, slow:** ~3 min to read 31 items across 12 rows over 3.7 screens; no single list, no filter. | Not its task; walked as a check: same as laptop. | **Success, slow:** ~3 min; to build a list it must copy 12 cells by hand, or open programme.json (linked once, top of page). |
| Find who owns infra | **Success with doubt**, ~80 s, 2.2 screens: "cl-8.infra gen 7". | **Success with doubt**, ~80 s, 1.4 screens. | **Success with doubt**, ~80 s. | **Success with doubt**, ~80 s. |
| Print it as a PDF | Not tested on a real phone (see limits). Desktop print engine result below applies. | **Success with flaws:** 5 A4 landscape pages, header row repeats on each page. | Same as laptop. | Same as laptop. |

Page load: 0.6 to 0.9 s on every persona; no script, no controls, no errors seen.

## Where they got stuck

1. **Phone: the two columns that matter are hidden.** The table is 757 px wide inside a 358 px scroll box. "Waiting on Dinis" starts at x 430 and "Depends on" at x 627, both past the 390 px screen. Rows are tall because of the hidden lists, so the visible part shows large empty gaps (screenshot: owner-phone-crm-row). Nothing tells the reader to swipe sideways. This is the main failure for the owner on a phone.
2. **No "needs you" view.** The headline says "31 items waiting on Dinis" (it matches the data: 31 list items across 12 rows), but the number is not a link and there is no way to see the 31 as one list, by project or by kind (decide, merge, budget, yes or no).
3. **Items are hard to act on cold.** Several items name a commit or a code without saying what it is ("crm.security T1", "R1", "48d996f", "bfb369a", "F-0015"). A conductor or assistant cannot tell what answer is wanted. "Sites" counts as 1 item but reads "answers to the eight ... questions".
4. **"Who owns infra" has two answers on the page.** The cl-8 table says Infra is "cl-8.infra gen 7"; the Accounts table lists "infra repositories (Site__Factory)" under cl-4; "infra" appears 11 times, mostly as a dependency. A reader cannot tell whether infra for the whole programme is one owner or one per account.
5. **"Blocks" is split across two columns.** For CRM the blockers are in both "Waiting on Dinis" (six items) and "Depends on" ("licence round; crm.security T1"). Readers had to read both to answer; the "Where it is" text adds a third reason (budget).
6. **No way to jump.** The only anchor is "main" (Skip to the board). No project index, no links from the summary numbers, no per-project anchors, so the owner cannot send or bookmark "the CRM row".
7. **Small tap targets on the phone.** The four links ("v0.1.8: what changed", "★ GitHub", "programme.json", the footer release line) are under 24 px tall.

## Print findings
- 5 pages, A4 landscape (the page's own @page rule), header repeats: good.
- Rows split across pages: the CRM row breaks between pages 1 and 2 and the Infra row between pages 2 and 3, so a project's list is cut in half (screenshot: print-page-2). No `break-inside: avoid` on rows.
- The top link bar prints; there are no page numbers and no as-of date in a page footer, so a loose page cannot be dated.
- A device in dark mode, printing with "Background graphics" on, prints dark pages (the dark colours have no print override). With background graphics off, Chromium printed it readable.

## Suggested checks for the next walk
Phone: "Waiting on Dinis" visible without a sideways swipe; a "needs you" list reachable in one tap from the top; each item says what answer is wanted in plain words; one clear owner for infra; print keeps each project on one page, with page numbers and the as-of date.

## Limits of this walk
- Times are modelled from words and screens, not from people.
- Phone print (share sheet to PDF on iOS or Android) was not available; print was tested with Chromium's print engine at desktop.
- Accessibility (axe) was not run here; the cell's dev checks run it.
- The feedback lane and chat do not exist yet; "answer the infra question" and "send feedback" from the brief are left for the walk after dev's first change.

## Screenshots (public page only)
- 2026-12-11__baseline__owner-phone-first-screen.png
- 2026-12-11__baseline__owner-phone-crm-row.png
- 2026-12-11__baseline__owner-laptop-first-screen.png
- 2026-12-11__baseline__print-page-2.png
