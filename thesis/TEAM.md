# Team, roles and working rules

## Members

| Member | Agent(s) used | Current focus | Personal folder |
|---|---|---|---|
| Fahmid | Claude Code | _fill in_ | `members/fahmid/` |
| Nusaiba | _fill in_ | _fill in_ | `members/nusaiba/` |
| Anika | _fill in_ | _fill in_ | `members/anika/` |

Supervisor: Jalal Sir (reference papers in `../Jalal Sir's papers/` — read-only).

## Workstreams (claim in `TASKS.md`; none are pre-assigned)

| Workstream | Covers |
|---|---|
| Review paper | Protocol, screening, assigned sections, references |
| Literature evidence | Evidence matrix, competitor watchlist, counter-evidence |
| Data | Dataset access, licences, manifests, splits |
| Pipeline | Frame decoding, feature extraction, hierarchical search code |
| Evaluation | Metrics, absent-event rejection, statistics |
| Writing | Thesis chapters, pre-defence slides |

Per the 2026-12-10 meeting: review-paper sections are chosen **individually**, and **every update is individual** (each person owns and reports their own part).

## Git rules (to avoid overwriting each other)

1. `git pull` before you start, every time.
2. Edit only your claimed files + your own `members/<name>/` folder.
3. Commit small and often: `<area>: <what>` — e.g. `review: draft SOTA section`, `lit: add 5 TSG papers`, `src: add tIoU metric`.
4. `git pull --rebase` then `git push`. If a conflict appears in a file you don't own, stop and ask its owner.
5. For big changes to shared files (`src/`, `review_paper/references.bib`, `PROJECT_BRIEF.md`) use a branch `<name>/<topic>` and a pull request so a teammate can look first.
6. Never commit data, weights, zips, or anything > 50 MB (already git-ignored).

## Shared files — how to edit

| File | Rule |
|---|---|
| `TASKS.md` | Add/claim/close your own rows only |
| `DECISIONS.md` | Append only; never edit past entries |
| `review_paper/references.bib` | Append entries; keep keys `firstauthorYEARword`; verify before adding |
| `literature/LITERATURE_MATRIX.md` | Append entries; mark who added them |
| `review_paper/sections/*.md` | Only the section owner edits; others comment in their worklog or via PR |

## AI agents

Every agent reads `AGENTS.md`. Tell your agent which member you are at the start of a session (e.g. *"I'm Anika; continue my task in TASKS.md"*). Agents must log their session in `members/<name>/WORKLOG.md` and must never edit another member's sections.
