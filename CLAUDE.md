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
- Save all generated research reports, proposals, and deliverables directly into the workspace root.
- Do not introduce symbolic links that may fail under Windows permissions; use `tools/sync_agent_skills.py` for skill mirroring.

