# Agent setup — using this repo with any AI agent

One set of rules (`AGENTS.md`) and one set of skills (`.agents/skills/`) serve every agent. Small adapter files point each product at them.

## Which agent reads what

| Agent | Instruction file it loads | Skills location it scans | Status |
|---|---|---|---|
| Claude Code | `CLAUDE.md` → imports `@AGENTS.md` | `.claude/skills/` (generated mirror) | Verified (in use) |
| Google Antigravity | `AGENTS.md` and `GEMINI.md` | `.agents/skills/*/SKILL.md` | Verified 2026-12-22 against Antigravity's bundled customization docs |
| OpenAI Codex | `AGENTS.md` | `.agents/skills/` | Expected per Codex docs; confirm on first use |
| Gemini CLI | `GEMINI.md` (points to `AGENTS.md`) | open `.agents/skills/` manually if not listed | Confirm on first use |
| Cursor / Windsurf | `AGENTS.md` | none — open the `SKILL.md` you need | Confirm on first use |
| GitHub Copilot | `.github/copilot-instructions.md` / `AGENTS.md` | none — open the `SKILL.md` you need | Confirm on first use |

Antigravity limits each rule file to 24 KB and all always-on rules to ~20k tokens, so keep `AGENTS.md` short and put detail in skills.

## First-time setup for a teammate

1. Clone and open the repo root (`Thesis/`) in your editor/agent — not a subfolder, or the agent may miss `AGENTS.md`.
2. Ask your agent: *"Read AGENTS.md and thesis/TEAM.md, then tell me the current open tasks."* If it cannot summarise them, it has not loaded the rules — point it at `AGENTS.md` explicitly.
3. Fill in your row in `thesis/TEAM.md` and start your `thesis/members/<name>/WORKLOG.md`.
4. Run `python tools/validate_agent_setup.py` — it should pass.

## Editing skills

- Edit only `.agents/skills/<skill>/SKILL.md` (and its `references/`, `scripts/`).
- Then run `python tools/sync_agent_skills.py --sync --force --prune` so Claude Code's mirror matches, and `python tools/validate_agent_setup.py`.
- Every `SKILL.md` needs YAML front-matter with `name` (same as the folder) and `description` (what it does and when to use it).

## Research tools (optional, configured per machine — never in the repo)

These help literature work but are not required; agents must say when they are unavailable.

| Tool | What it gives | How to add |
|---|---|---|
| arXiv MCP server | search/read arXiv papers | Claude Code: `claude plugin marketplace add blazickjp/arxiv-mcp-server` then `claude plugin install arxiv-mcp-server@arxiv-mcp` |
| Firecrawl MCP | web search + page scraping | needs an API key from firecrawl.dev, set as a header in your own MCP config |
| Built-in web search | general search | depends on the agent |

Never write API keys into repository files; use your agent's own settings or environment variables.

## Legacy documents

The old `AGENT_COMPATIBILITY.md` and `AGENT_TOOLING_MATRIX.md` (three-topic era) are in `archive/legacy/`.
