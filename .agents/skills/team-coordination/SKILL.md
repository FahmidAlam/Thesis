---
name: team-coordination
description: Keeps three teammates (Fahmid, Nusaiba, Anika) and their different AI agents (Claude Code, Codex, Antigravity, etc.) working in the same repository without collisions. Use at the start and end of every work session, when claiming or closing a task, logging work, recording a decision, splitting review-paper sections, resolving git conflicts, handing work over, or summarizing team progress for a meeting.
---

# Team coordination skill

Files: `thesis/TEAM.md` (rules), `thesis/TASKS.md` (board), `thesis/DECISIONS.md` (log), `thesis/members/<name>/WORKLOG.md` (per-person log), `thesis/meetings/`.

## Session start (do this first)

1. Identify the member you are working for. If unknown, ask: *"Which team member am I working for?"*
2. Suggest `git pull` (or run `git pull --rebase` if the human allows git commands). Report if there are uncommitted local changes first.
3. Read `thesis/TASKS.md` and the member's latest `WORKLOG.md` entry; summarize: open tasks owned by this member, unclaimed tasks, anything blocked.
4. Confirm which task this session is for. If it is unclaimed, put the member's name in **Owner** and set Status `doing`.

## During the session

- Touch only files belonging to the claimed task and `thesis/members/<name>/`.
- Need to change a shared or someone else's file? Propose the change in your reply (or via a branch/PR) instead of editing it directly.
- Decisions affecting others: append a `PROPOSED` row to `thesis/DECISIONS.md`; a human confirms it.

## Session end (always)

1. Update the task's Status in `TASKS.md`.
2. Append to `thesis/members/<name>/WORKLOG.md` (newest first):
   ```markdown
   ## YYYY-MM-DD — <agent name>
   - Did: …
   - Files changed: …
   - Unverified / open: …
   - Next: …
   ```
3. Suggest a commit with a message `<area>: <what>`, staging only the files changed (`git add <files>`, never `git add -A` blindly). Commit/push only if the human asks.
4. If `.agents/skills/` changed: `python tools/sync_agent_skills.py --sync --force --prune` and `python tools/validate_agent_setup.py`.

## Git conflict playbook

- Conflict in **your** file → resolve, keeping both teammates' intended content; re-run tests/validators.
- Conflict in **someone else's** file → stop; tell the human who owns it; don't pick a side.
- Conflict in `TASKS.md`/`DECISIONS.md`/`references.bib` → usually both sides' rows should be kept (append-only files).
- Never `git push --force`, `git reset --hard` or delete branches without explicit human instruction.

## Meeting support

- **Before a meeting:** compile a progress digest from each member's latest worklog entries and `TASKS.md` (done / doing / blocked / decisions needed).
- **After a meeting:** write `thesis/meetings/YYYY-MM-DD_<topic>.md` (attendees, decisions, actions with owners), then copy decisions into `DECISIONS.md` and actions into `TASKS.md`.

## Review-paper section split

Sections are chosen individually (meeting 2026-12-10). When asked to help split: list sections from `thesis/review_paper/README.md`, show current owners, and suggest a balanced split by expected workload (SOTA and Datasets are typically largest). The humans decide.
