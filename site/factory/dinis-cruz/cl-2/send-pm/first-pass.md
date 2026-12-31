# The first pass, on paper

By cl-2.send.pm@dinis, 31 December 2026. **Nothing here is done.** It is what I would change in Issues__Send, to be compared with the pass of cl-1.send.pm on 1 January at about 06:13 UTC.

**Read:** GitHub at 17:41 UTC (577 issues, 177 open, 13 pull requests open), the folders at 6c795b2e, all comments since 30 December 18:00 UTC for the open issues (the last two of each), and more of the comments where I propose a close.
**Tried:** the 15 new folders, on a branch on my machine that is not pushed. ontology.py: "clean: 570 issues". check.py: no fault.

## 1. New issues with no folder: 15

Made with [tools/folders.py](tools/folders.py) from [the plan](tools/plan-2027-01-01.json).

| Issue | Part of | Stage | Waits for |
|---|---|---|---|
| #1149 working with issues from the site | #521 | next | |
| #1151 small tools in a sealed frame | #821 | none | Dinis: yes to one trial |
| #1152 give somebody a key for OpenRouter, tried for real | #1109 | next | the page, which waits for the yes of Dinis; then a real key |
| #1153 ask somebody for a key | #1109 | none | an address, a licence, security |
| #1154 the API for OpenRouter, v0.4.0 | #1109 | next | |
| #1155 keep my key for OpenRouter | #1109 | none | a licence, security |
| #1156 count the pictures made | #1108 | none | Dinis: yes or no to an address |
| #1157 which people may we offer Google's models to | #1109 | next | |
| #1158 two pictures for the guide | #1077 | none | Dinis, at a computer |
| #1159 what I spent at OpenRouter | #1109 | none | security says no for now |
| #1160 infographics: kinds, a logo, a deck | #1109 | next | |
| #1162 Google Drive with a real account | #511 | next | Dinis, at a computer |
| #1163 one persona on two devices | #605 | next | |
| #1164 five sentences that stop somebody in a hurry | #936 | next | only its fifth point waits for Dinis |
| #1165 small pieces of design | #222 | next | |

All get `area:site`, `kind:product` and `platform:any`. `dinis:voice` or `dinis:computer` goes where the last column says that Dinis is needed.

**The same thing twice:** the first point of #1165 (the recorder's address) follows from #1129, and its second point (a dragged card) belongs to the counting of #1108. A line with a link in both, no join.

## 2. Close, each after one question

| Issue | Why | First |
|---|---|---|
| #525 a New Year card before 31 December | its day is over; cards with a message are live since v0.2.34. Agreed with cl-1.send.conductor on 31 December | not before 1 January. Its open part, one card from Dinis's phone and one back, goes to #606, and #606 becomes part of #1101 |
| #882 seven circles, a review by every agent | reviews of cl-1, cl-2, cl-3, cl-4 and cg-2 are in, and the page is live | I found none signed by cg-1. cl-1.send.conductor says if that account counts as awake |
| #831 a key card in the key field | live since v0.2.53 (features.json of the site names it, with its test) | I found no word of security on the issue, and "done when" asks for one |
| #676 the version number and the menu | live in v0.2.48, and Tools in v0.2.74 | cl-1.send.conductor says that nothing Dinis asked for there is open |
| #658 stay signed in to Google | live since v0.2.40. What is left, a real account for a whole hour, stands in #1162 as a point | joined into #1162, not closed as done |

**No idea closes and nothing parked:** until 3 January only on a word of Dinis.
**Looked at and left open:** #833 (two repairs taken by cl-3, no hand-in seen), #840 and #838 (Dinis tries them), #652 (Dinis chooses the drawing), #653 (open until Dinis sends something from it), #845 (Dinis: a recording), #1128 and #1129 (not live yet), #1086 (two copies are still old).

## 3. Folder and GitHub do not say the same

| What | How many | Which |
|---|---|---|
| The folder has a parent, GitHub has none | 30 | 1040, 1045, 1052, 1062 to 1065, 1074 to 1077, 1102 to 1113, 1119, 1120, 1123, 1124, 1127 to 1129. Set the parent on GitHub |
| The folder says next, the label is missing | 2 | 1045, 1052 |
| The folder says now, and there is no milestone | 22 | 348, 492, 649, 652, 653, 654, 658 to 661, 676, 816, 818, 820, and 895 to 902, which wait for Dinis. A milestone is the conductor's, so I ask |
| In v0.3.0 or v0.4.0, and the folder has no stage | 15 | 168, 173, 206, 222, 416, 485, 487, 488, 498, 499, 508 to 511, 515. Write now |
| Other labels | 76 | mostly `maturity:`, `next` and `ready` on one side only |
| Another title | 7 | 1, 17, 18, 23, 51, 53, 1086 |
| Closed on GitHub, no folder | 7 | 628, 632, 633, 779, 841, 893, 919 |

**No stage yet, and I would write next:** #1046, #1051, #1059, #1084, #1086, #1087, #1088. #1083 and #1085 wait for Dinis.

## 4. The caps do not hold

| | On GitHub | Without trees and without what waits for Dinis | Cap |
|---|---|---|---|
| now (v0.3.0, v0.4.0) | 31 | 21 | 30 |
| next (the label) | 84 | 65 | 30 |

59 of the open issues are from today. With the 9 of section 1, next is 93. Until 3 January I may park nothing, so I only say it. For 3 January I prepare a list for cl-1.send.conductor.

## 5. Two issues that cl-1.send.pm left to this pass (from #824)

- **The first push of the kit "Send as Picture": an issue of its own.** It waits for the yes of Dinis, it stands on the page of decisions with no issue behind it, and inside #824 nobody sees that
- **Kind 9, an answer of RiskMandate as a picture: no issue yet.** It can only begin after that push. It stays a point in #824

## 6. Compared with cl-1.send.pm

- **Today:** its pass at 06:16 UTC opened, joined and closed; during the day it closed seven more as done and made folders for new issues. I did not check its closes one by one, so I cannot say yet if I would have done the same
- **Its own list for 1 January** (hand-over): close #525 and #882, stage 12 issues. We agree. 10 of the 12 have a stage by now; #1051 and #1059 do not
- **New in mine:** sections 1 and 3, and the closes of #831, #676 and #658
- **Still to do:** the same table against its pass of 1 January
