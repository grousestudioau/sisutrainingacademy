---
name: ship-site
description: Checks and publishes changes to the SISU website. Use when asked to ship, publish, push, deploy or go live with changes in this repo, or to confirm that a change is live.
---

# Ship the SISU site

`main` is the live site. The git steps are under "Working together on `main`" in `CLAUDE.md`. Follow those. This adds the checks.

1. **Permission.** Push to `main` only when Josh or Ben has asked for this change to go live. Otherwise push a branch and say so. A session's own branch rules still apply.
2. **Get level.** Fetch, read what's new on `main`, and rebase.
3. **Read the diff.** Remove anything that isn't part of the job.
4. **Run the check** from the repo root:
   ```bash
   python3 .claude/skills/ship-site/scripts/check.py
   ```
   Fix every FAIL. Read each WARN and fix it or say why it stays.
5. **Look** at changed pages at phone and desktop width.
6. **Forms.** If one changed, check its endpoint and the success and error messages. Don't send a live submission without asking.
7. **Push.** Never force-push `main`. If `CLAUDE.md` or `.claude/` changed, say so in the commit message.
8. **Confirm.** Wait a minute or two, load the live page and find text that is new in this change.

If it isn't live after 10 minutes, report that. If the live site is broken, tell Josh or Ben and offer to `git revert` the commit.

Finish with what changed, which pages, whether it's live, and anything not checked.
