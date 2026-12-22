# CLAUDE.md — Claude Code adapter

@AGENTS.md

## Claude Code specifics

- Skills are auto-discovered from `.claude/skills/`, which is a **generated mirror** of the canonical `.agents/skills/`. Never edit `.claude/skills/` directly. After changing `.agents/skills/`, run:
  ```bash
  python tools/sync_agent_skills.py --sync --force --prune
  python tools/validate_agent_setup.py
  ```
- Do not create symbolic links (they fail under normal Windows permissions).
- MCP servers (arXiv, Firecrawl, etc.) are configured per machine with `claude mcp add`; they are not shared through the repo. Check `/mcp` before relying on one.
