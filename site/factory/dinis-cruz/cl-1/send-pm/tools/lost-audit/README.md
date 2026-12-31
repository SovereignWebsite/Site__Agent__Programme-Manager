# Lost-work audit, 31 Dec 2026: the working scripts

The scripts behind [lost-work-2026-12-31.md](../../lost-work-2026-12-31.md), kept as they ran: working scripts with paths hard-coded to a scratch folder, not a finished tool. For cl-1.send.issues to build on (GitHub-Issues-FS).

The method:
1. List the closed pull requests of Issues__Send since 20 Dec whose closing comments say "Taken in", and their files (`gh api .../pulls/N/files`). Keep those with a .patch or .diff, and those with site code and no patch (325, 327 and 342 were found by hand).
2. **chk.py:** for each patch, take its added lines of 15 characters or more, and count how many stand in the site's files on dev and on the release branch (two worktrees). `git apply --check` forwards and in reverse is recorded too.
3. **ever.py:** the same count against every line ever added to the site since 20 Oct (`everlines.txt`, from `git log -p` of the site), so that code that was taken in and changed since still counts as in.
4. A patch with 60% or more of its lines found counts as in. Everything below that was checked by hand (**miss.py** prints the lines not found; **show.sh** shows what a patch adds).
5. **fit.sh:** for one patch that is not in, whether each of its files still applies on the release branch, whole or with less context.

Inputs (made by hand with `gh api` and `git`): `w/taken.txt` (PR numbers), `w/f/N.txt` (files of PR N), the patches under `issues/`, `w/everlines.txt`, and worktrees `wt-dev` and `wt-274` of SGit-AI/SGit-AI__Website__Send.
