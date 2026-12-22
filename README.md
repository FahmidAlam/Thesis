# Thesis workspace — Rare-Event Video Retrieval

**Topic:** *An Efficient Query-Guided Hierarchical Framework for Rare Event Retrieval and Temporal Localization in Long, Untrimmed Videos*
**Team:** Fahmid · Nusaiba · Anika
**Current deliverable:** Q1-level review paper on video retrieval (see `thesis/review_paper/`)

## Start here

| If you want to… | Open |
|---|---|
| Understand the topic and plan | `thesis/PROJECT_BRIEF.md` |
| See who is doing what / pick a task | `thesis/TASKS.md`, `thesis/TEAM.md` |
| Work on the review paper | `thesis/review_paper/README.md` |
| Add or check a paper | `thesis/literature/README.md` |
| Keep personal drafts and notes | `thesis/members/<your-name>/` |
| See what was decided | `thesis/DECISIONS.md`, `thesis/meetings/` |
| Set up your AI agent | `AGENT_SETUP.md` |

## Daily workflow (everyone)

```bash
git pull                          # 1. get teammates' work first
# 2. claim a task in thesis/TASKS.md, then work
git add <the files you changed>   # 3. stage only your files
git commit -m "review: draft datasets section"
git pull --rebase                 # 4. merge in anything new
git push                          # 5. share
```

Never commit raw videos, frame/feature caches, model weights, zips or anything over 50 MB; those folders are already git-ignored.

## Layout

```
thesis/              all active work (see AGENTS.md §4 for the full map)
archive/             on-hold topics (medical VQA, image forensics) and legacy files
Jalal Sir's papers/  supervisor's reference papers — do not modify
tools/               helper scripts (skill sync, setup validator, reference checker, GPU probe)
.agents/skills/      AI-agent skills (canonical)  ·  .claude/skills/ = generated mirror
```

## Helper commands

```bash
python tools/validate_agent_setup.py                    # check repo/agent setup
python tools/sync_agent_skills.py --sync --force --prune  # after editing .agents/skills
python tools/verify_references.py thesis/review_paper/references.bib  # check DOIs/arXiv IDs
python tools/gate0_probe.py --out thesis/experiments/gate0/  # record GPU/disk/software facts
python -m unittest discover -s thesis/tests              # test shared code
```
