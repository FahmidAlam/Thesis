# AGENTS.md — Shared instructions for every AI agent in this repository

Works with: Claude Code (via `CLAUDE.md`), OpenAI Codex, Google Antigravity, Gemini CLI (via `GEMINI.md`), Cursor, GitHub Copilot, Windsurf and any other agent that reads `AGENTS.md`.
This file is the single source of truth. Adapter files only point here. Last updated: 2026-12-22.

---

## 1. What this project is

**Team:** Fahmid, Nusaiba, Anika (final-year B.Sc. CSE). **Supervisor reference papers:** `Jalal Sir's papers/`.

**The one active thesis topic:**
> *An Efficient Query-Guided Hierarchical Framework for Rare Event Retrieval and Temporal Localization in Long, Untrimmed Videos*

**Research question:** How can an efficient vision-language retrieval framework identify and accurately localize rare events in long, untrimmed videos using natural-language queries?

**Current deliverable (team meeting, 2026-12-10):** a Q1-level **review paper on video retrieval (traffic + video retrieval focus)**, written section-by-section by individual members and submitted before the pre-defence. See `thesis/review_paper/README.md` and `thesis/meetings/2026-12-10_vr_meeting.md`.

**On hold (archived, do not work on unless a human asks):** Medical VQA grounding (Fahmid's former topic) and image-manipulation localization (Anika's former topic). They live in `archive/on_hold/`. Do not merge them into the active topic, cite them as active work, or reopen topic discovery.

Full scope, objectives and method: `thesis/PROJECT_BRIEF.md`.

---

## 2. Read this first (every session)

1. `thesis/PROJECT_BRIEF.md` — scope, objectives, method, evidence status.
2. `thesis/TEAM.md` — who does what, git rules, how humans and agents coordinate.
3. `thesis/TASKS.md` — the shared task board. Check what is claimed before starting.
4. The working member's own folder `thesis/members/<name>/` (ask which member you are working for if it is not obvious).
5. Only when relevant: `thesis/standards/` (research standards, hardware, timeline), `thesis/DECISIONS.md`.

---

## 3. Non-negotiable research integrity rules

The team's supervisor requires: **no hallucination, no wrong information, no wrong references.** Treat this as the highest rule.

- **Never invent** a citation, author, title, venue, year, DOI, dataset statistic, benchmark score, licence or result. If you cannot verify it in this session, write `[UNVERIFIED]` or `[CITATION NEEDED]` instead of guessing.
- **Verify every reference** against a primary source (publisher page, DOI resolver, arXiv, DBLP, official GitHub/dataset page) before it enters a draft. Use `python tools/verify_references.py <file.bib>` for BibTeX files; it checks DOIs/arXiv IDs against Crossref/arXiv.
- **Label status:** peer-reviewed journal / conference / workshop / preprint (unreviewed) / withdrawn. Never present a preprint as peer-reviewed.
- **Record provenance:** for each factual claim note the exact paper section, table or page you checked, and whether you read the full text or only the abstract.
- **AI-written summaries are not sources.** Some PDFs in `thesis/literature/papers/` are AI-generated summaries (see `thesis/literature/papers/README.md`). Never cite them; trace every claim to the original paper.
- **Separate** verified facts, hypotheses, estimates and unverified leads. Report counter-evidence and competing work, not only supporting work.
- **Never claim** an experiment, download, hardware check or verification ran unless it ran in this session and you saw the output.
- **Plagiarism:** paraphrase and cite; never paste paper text into drafts as if it were ours. Quote only with quotation marks and a citation.

---

## 4. Where things go (directory map)

```
AGENTS.md  CLAUDE.md  GEMINI.md  README.md  AGENT_SETUP.md   # rules + onboarding
.agents/skills/       # CANONICAL skills (Codex, Antigravity, Gemini CLI read here)
.claude/skills/       # generated mirror for Claude Code — never edit by hand
tools/                # sync/validate scripts, reference verifier, Gate-0 hardware probe
Jalal Sir's papers/   # supervisor's reference papers — READ-ONLY, never move/rename/edit
thesis/
  PROJECT_BRIEF.md  TEAM.md  TASKS.md  DECISIONS.md
  review_paper/       # CURRENT DELIVERABLE: protocol, screening, sections/, references.bib
  literature/         # evidence matrix, notes/, papers/ (PDFs)
  datasets/           # manifests + licences (raw/ and features/ are git-ignored)
  methodology/        # method design docs
  experiments/        # configs/, gate0/ logs; runs/ outputs are git-ignored
  src/rare_event_retrieval/   # shared Python code (metrics, pipeline)
  tests/              # unit tests for shared code
  notebooks/          # exploratory notebooks (name them <member>_<topic>.ipynb)
  writing/            # thesis chapters, pre-defence slides
  proposal/           # approved proposal + earlier submissions
  meetings/           # meeting notes YYYY-MM-DD_<topic>.md
  members/<name>/     # personal drafts + WORKLOG.md (one folder per teammate)
  standards/          # research standards, hardware profile, timeline
archive/              # on-hold topics + legacy material — read-only reference
```

**Placement rules**
- Personal or unfinished work → `thesis/members/<name>/`. Promote to a shared folder when it is ready for the team.
- Shared files (`TASKS.md`, `DECISIONS.md`, `review_paper/references.bib`, `src/`) → make small, focused edits; never rewrite another member's section wholesale.
- Never commit raw videos, extracted frames, feature caches, model weights, zips or files > 50 MB. They belong in `thesis/datasets/raw/`, `thesis/datasets/features/` or `thesis/experiments/runs/` (all git-ignored).
- Never put API keys, tokens or passwords in any file.
- Do not create new top-level folders or root files without a human asking.
- Do not edit `archive/` or `Jalal Sir's papers/`.

---

## 5. How agents coordinate with the team

Several people, each with a different AI agent, work in this repo at once. To avoid collisions:

1. **Pull first.** Before editing, ask the human to `git pull` (or run it if permitted).
2. **Claim before you work.** In `thesis/TASKS.md`, put the member's name on a task before starting it; mark it done when finished.
3. **Stay in your lane.** Edit only the files for the claimed task and the member's own folder.
4. **Log what you did.** At the end of a session, append 2–5 lines to `thesis/members/<name>/WORKLOG.md`: date, agent used, what changed, what is unverified, next step.
5. **Record decisions.** Any choice that affects teammates (dataset, model, scope, section split, citation style) goes in `thesis/DECISIONS.md` with date and who decided. Agents propose; humans decide.
6. **Commit small.** One logical change per commit, message format `<area>: <what>` (e.g. `review: draft datasets section`). Commit or push only when the human asks.

---

## 6. Skills (in `.agents/skills/`)

| Skill | Use it for |
|---|---|
| `rare-event-video-retrieval` | Domain expertise: long-video temporal grounding, text-video retrieval, video anomaly detection, hierarchical/keyframe search, datasets, metrics, compute budgets |
| `literature-review` | Searching, screening (PRISMA), verifying and logging papers into the evidence matrix |
| `review-paper-writing` | Drafting and structuring the Q1 review paper sections with verified citations |
| `vlm-query-understanding` | Vision-language models, text query encoding, paraphrase robustness, LLM/VLM rerankers, absent-event rejection |
| `experimental-design-reproducibility` | Hypotheses, leakage-free splits, baselines, statistics, Gate-0 hardware, artifact logging |
| `thesis-writing-review` | Reviewing drafts, proposal, slides; defence Q&A; overclaim and citation audits |
| `team-coordination` | Claiming tasks, worklogs, decisions, git hygiene, merging teammates' work |
| `gravitas` | Writing, debugging or reviewing code with verified evidence |

If your agent does not auto-load skills, open the relevant `SKILL.md` and follow it.

---

## 7. Environment and tools

- Windows 11 workstations; Python 3.10+. Shared GPU desktop: Ryzen 7 7700, RTX 5060 Ti 16 GB VRAM, 16 GB RAM (disk, CUDA and access schedule unverified until Gate-0: run `python tools/gate0_probe.py`). Details: `thesis/standards/HARDWARE_PROFILE.md`.
- Timeline: thesis ≈ 4–6 months; pre-defence ≈ month 3 is literature/proposal-focused (`thesis/standards/TIMELINE_AND_FEASIBILITY.md`).
- No paid APIs or hosted models are required. Do not install software or connect services without the human's permission.
- Check which tools you actually have this session (web search, arXiv, MCP servers, shell). If you lack web access, say so and do not "verify" from memory.
- After editing anything in `.agents/skills/`, run `python tools/sync_agent_skills.py --sync --force --prune`, then `python tools/validate_agent_setup.py`.

---

## 8. Writing style

Concise, plain-English academic prose. Explain technical terms the first time (e.g. "temporal IoU — how much the predicted time span overlaps the true one"). Prefer tables for comparisons. State limitations honestly; negative or null results are reported, not hidden.
