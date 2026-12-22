# CLAUDE.md — CLAUDE CODE ADAPTER

@AGENTS.md

---

## Claude Code Specific Operational Guidelines

### 1. Skill Discovery & Synchronization
- In Claude Code, project skills are automatically discovered from `.claude/skills/<skill-name>/SKILL.md`.
- Canonical skills live in `.agents/skills/`. To update or synchronize skills, run:
  ```bash
  python tools/sync_agent_skills.py --sync
  ```
- To verify that canonical and mirrored skills are in perfect synchronization without drift, run:
  ```bash
  python tools/sync_agent_skills.py --check
  ```

### 2. Environment & Validation
- This workspace runs on Windows with Python 3.10+.
- Validate the full repository setup (skills, manifests, canonical documents, links) at any time:
  ```bash
  python tools/validate_agent_setup.py
  ```

### 3. File Access & Workflow Conventions
- Follow all research priorities, citation integrity rules, and supervisor constraints defined in `@AGENTS.md`.
- Save all active research materials in the appropriate `active_thesis/topics/<topic>/` folder (`literature/`, `datasets/`, `methodology/`, `experiments/`, `advisor_material/`) and shared policies in `active_thesis/shared/`. Keep legacy documents undisturbed in `archive/`.
- Do not introduce symbolic links that may fail under Windows permissions; use `tools/sync_agent_skills.py` for skill mirroring.


## Approved research entry point

Read `active_thesis/ACTIVE_THESIS_SCOPE.md` after `@AGENTS.md`:
- **Fahmid (Topic B):** *Spatial Grounding and Selective Abstention for Medical Visual Question Answering*
- **Nusaiba (Topic A):** *An Efficient Query-Guided Hierarchical Framework for Rare Event Retrieval and Temporal Localization in Long, Untrimmed Videos*
- **Anika (Topic C):** *Can AI Explain Which Pixels Make a Photograph Suspicious?*

These are the only active topics. Legacy discovery, candidate shortlists, and superseded reports are archived under `archive/` to keep focus strictly on active work. Do not reopen discovery. The 4–6-month timeline, proposal/feasibility-focused pre-defence, verified-source rules, and desktop workstation Gate-0 checks are inherited from `AGENTS.md` and `active_thesis/shared/`. Use concise, clear academic writing.
