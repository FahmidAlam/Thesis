# AGENT COMPATIBILITY ARCHITECTURE: CROSS-PLATFORM GUIDE
# Google Antigravity | OpenAI Codex | Claude Code

## Current approved-topic operational contract (updated 2026-11-18)

Read `AGENTS.md` and `active_thesis/ACTIVE_THESIS_SCOPE.md` first. Exactly three active assignments:
- Nusaiba: **An Efficient Query-Guided Hierarchical Framework for Rare Event Retrieval and Temporal Localization in Long, Untrimmed Videos**.
- Fahmid: **Spatial Grounding and Selective Abstention for Medical Visual Question Answering**.
- Anika: **Can AI Explain Which Pixels Make a Photograph Suspicious?**

Preserve these separately; do not reopen discovery, replace, merge or rename them. Old master/shortlist/advisor/feasibility/evidence reports and team rankings are historical; preserve them and archive without unnecessary changes. Current active policy supersedes old assumptions elsewhere in this document.

The thesis runs approximately 4-6 months. Pre-defence focuses on literature, problem/gap, objectives, methodology and resource feasibility; final training/results are not mandatory. Use `active_thesis/shared/HARDWARE_PROFILE.md` and `TIMELINE_AND_FEASIBILITY.md`: available desktop workstation (Ryzen 7 7700 / RTX 5060 Ti 16 GB VRAM / 16 GB system RAM), with storage/CUDA/access schedule unverified; regular personal hardware is separate and cloud allocation varies. Profile actual memory, software and access before scale-up; paid models/APIs are nonessential.

Use primary papers/official dataset sources, verify metadata, competing work and licenses, separate facts/hypotheses and write concise plain-English academic prose. Route CV/IP to all three projects, literature/design/review skills by task, and NLP/LLM only for a justified connection (especially medical VQA). Topic-discovery is explicit-request/reference only. Canonical skills are `.agents/skills/`, mirrored with the inspected sync script to `.claude/skills/`; there are seven skills including Gravitas.

Codex and Antigravity should read the shared manifest; Claude's adapter imports `@AGENTS.md`. This describes the intended instruction architecture, not proof that every installed host automatically loads files or has identical features. Inspect actual browsing, MCP, plugins, shell and delegation each session. Capability claims in older tables below are not current availability checks. No new service installation/connection without explicit permission; no secrets in files. No actual cross-host runtime test was performed by this transition.

**Document Purpose:** Architectural Specification, Multi-Agent Interoperability, and Drift Recovery Manual  
**Workspace:** Undergraduate CSE Approved-Topic Research System
**Compatibility Standard:** One Source of Truth, Thin Platform-Specific Adapters  
**Status:** Active Specification  
**Date:** October 2026  

---

## 1. Core Architectural Principle

This workspace implements a **Single Source of Truth with Thin Adapters** architecture designed to operate seamlessly across three distinct AI coding environments:
1. **Google Antigravity (IDE & CLI)**
2. **OpenAI Codex (CLI & IDE)**
3. **Claude Code (Anthropic CLI)**

Rather than duplicating instructions or maintaining competing rule files (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`), the workspace centralizes all research mandates, evidence standards, and canonical skills into provider-neutral locations, projecting lightweight adapters for platform-specific discovery.

```
                              ========================================
                              ||       CANONICAL SOURCE OF TRUTH    ||
                              ========================================
                                     │                     │
               ┌─────────────────────┘                     └─────────────────────┐
               ▼                                                                 ▼
      ┌─────────────────┐                                               ┌─────────────────┐
      │    AGENTS.md    │ (Universal Instructions)                      │ .agents/skills/ │ (7 Canonical Skills)
      └─────────────────┘                                               └─────────────────┘
               │                                                                 │
      ┌────────┼─────────────────┐                                               │
      │        │                 │                                               │ (Python Mirror Sync)
      │        ▼                 ▼                                               ▼
      │ ┌──────────────┐ ┌──────────────┐                               ┌─────────────────┐
      │ │   Codex      │ │ Antigravity  │                               │ .claude/skills/ │ (Claude Mirror)
      │ └──────────────┘ └──────────────┘                               └─────────────────┘
      │                                                                          │
      └──────────────────────────┐                                               │
                                 ▼                                               │
                        ┌─────────────────┐                                      │
                        │    CLAUDE.md    │ (Thin Adapter: @AGENTS.md)           │
                        └─────────────────┘                                      │
                                 │                                               │
                                 ▼                                               ▼
                        ┌─────────────────────────────────────────────────────────┐
                        │                       Claude Code                       │
                        └─────────────────────────────────────────────────────────┘
```

---

## 2. File Roles and Platform Discovery Matrix

| File / Directory | Role in Workspace | Google Antigravity | OpenAI Codex | Claude Code |
| :--- | :--- | :---: | :---: | :---: |
| `AGENTS.md` | Universal shared project instructions and supervisor mandates | Primary Instruction File | Primary Instruction File | Imported via `@AGENTS.md` |
| `CLAUDE.md` | Thin Claude adapter importing `@AGENTS.md` | Ignored | Ignored | Primary Root Instruction File |
| `.agents/skills/<skill>/SKILL.md` | Canonical skills source of truth (7 skills) | Discovered as local skills | Discovered as local skills | Not directly scanned |
| `.claude/skills/<skill>/SKILL.md` | Mirrored skills synchronized from `.agents/skills/` | Ignored | Ignored | Automatically discovered |
| `tools/sync_agent_skills.py` | Stdlib Python skill synchronization utility | Executed via shell | Executed via shell | Executed via shell |
| `tools/validate_agent_setup.py` | Stdlib Python workspace integrity validator for active docs & skills | Executed via shell | Executed via shell | Executed via shell |
| `active_thesis/ACTIVE_THESIS_SCOPE.md` | Authoritative 3-topic charter & owner navigation | Canonical source | Canonical source | Canonical source |
| `active_thesis/shared/` | Shared `HARDWARE_PROFILE.md`, `RESEARCH_STANDARDS.md`, `TIMELINE_AND_FEASIBILITY.md` | Consulted on demand | Consulted on demand | Consulted on demand |
| `active_thesis/topics/<topic>/` | Per-topic briefs, literature, datasets, methodology, experiments & advisor drafts | Owner work dir | Owner work dir | Owner work dir |
| `active_thesis/advisor_submission/` | Approved per-topic & combined advisor submission briefs | Reference/review | Reference/review | Reference/review |
| `AGENT_TOOLING_MATRIX.md` | Lean tooling, MCP servers, and plugin evaluation | Reference for setup | Reference for setup | Reference for setup |
| `archive/` | Preserved legacy discovery, shortlists, old root reports, and PDFs (`original_research/`, `legacy_pre_active_focus/`) | Historical archive (ignored) | Historical archive (ignored) | Historical archive (ignored) |

---

## 3. Skill Synchronization Mechanism (`tools/sync_agent_skills.py`)

### 3.1 Design Constraints
- **Zero Third-Party Dependencies:** Uses strictly the Python standard library (`pathlib`, `hashlib`, `shutil`, `argparse`, `os`, `sys`). Requires no `npm`, `node`, `pip install`, or virtual environment activation to run.
- **No Symbolic Links:** Avoids symlinks because Windows environments often restrict symlink creation to elevated administrator privileges or developer mode.
- **Directional Safety:** The canonical source is strictly `.agents/skills/`. The script never modifies canonical files when synchronizing to `.claude/skills/`.
- **Path Containment:** Evaluates absolute resolved paths to ensure no relative path traversal escapes the target directory.

### 3.2 Operating Modes
1. **Drift Detection (`--check`):**
   Compares canonical and mirror directories using SHA256 checksums. Reports synchronized, missing, divergent, and extra files. Returns exit code `0` on perfect sync, exit code `1` on drift.
   ```bash
   python tools/sync_agent_skills.py --check
   ```
2. **Safe Synchronization (`--sync`):**
   Copies newly created skills from canonical to mirror. For existing mirror files with matching hashes, it takes no action. If a mirror file differs from canonical, it refuses to overwrite and flags a conflict, returning exit code `1`.
   ```bash
   python tools/sync_agent_skills.py --sync
   ```
3. **Forced Overwrite (`--sync --force`):**
   Explicitly allows replacing divergent mirror files with canonical copies, returning exit code `0`.
   ```bash
   python tools/sync_agent_skills.py --sync --force
   ```

---

## 4. Repository Validation Suite (`tools/validate_agent_setup.py`)

Run this single validation command to verify the complete setup across all dimensions:
```bash
python tools/validate_agent_setup.py
```

### Verification Checks Performed:
1. **Canonical Skill Manifest Integrity:** Confirms each of the 7 skills under `.agents/skills/` has exactly one `SKILL.md` with valid YAML frontmatter containing non-empty `name` and `description`, and verifies that `name` matches the directory name.
2. **Mirror Synchronization:** Confirms that `.claude/skills/` exists, contains all canonical skills, has identical SHA256 hashes, and has no untracked extra files.
3. **Active Canonical Thesis Documents:** Confirms all required active scope, shared policy, topic brief, advisor submission, and root governance files exist and are non-empty.
4. **Instruction Architecture:** Verifies that `AGENTS.md` defines priority domains and that `CLAUDE.md` correctly imports `@AGENTS.md`.
5. **Markdown Link Resolution:** Scans all relative markdown links across active canonical documents and canonical skills and verifies that target files exist on disk.

---

## 5. Platform-Specific Configuration Requirements

Because plugins, MCP connections, and environment variables are strictly product-specific and do not transfer between platforms, each environment must be configured independently:

### 5.1 Google Antigravity
- **Instruction Discovery:** Automatically parses root `AGENTS.md`.
- **Skill Discovery:** Discovers canonical skills in `.agents/skills/`.
- **MCP & Tooling:** Configured in Antigravity settings or `mcp_config.json`. Does not read Claude Code MCP configurations.

### 5.2 OpenAI Codex
- **Instruction Discovery:** Automatically parses root `AGENTS.md`.
- **Skill Discovery:** Discovers canonical skills in `.agents/skills/`.
- **CLI Execution:** Runs bash/PowerShell scripts locally in workspace root.

### 5.3 Claude Code
- **Instruction Discovery:** Automatically reads root `CLAUDE.md`, which recursively imports `@AGENTS.md`.
- **Skill Discovery:** Automatically scans `.claude/skills/`.
- **MCP & Tooling:** Configured via Claude Code CLI commands (`claude mcp add ...`) or `~/.claude.json`. Separate from Antigravity/Codex.

---

## 6. Known Limitations and Synchronization Drift Recovery

### Known Limitations
1. **Manual Sync Trigger:** Editing a canonical skill in `.agents/skills/` does not automatically update `.claude/skills/` in real time. The developer must run `python tools/sync_agent_skills.py --sync`.
2. **Windows Path Separators in Imports:** Claude Code natively supports `@AGENTS.md` relative imports. Do not use Windows backslashes (`@.\AGENTS.md`) in import statements.
3. **Case Sensitivity:** Windows filesystems are case-insensitive by default. All script filenames and skill directory names are kept strictly lower-case with hyphens (kebab-case) to ensure cross-platform compatibility on Linux/macOS.

### Drift Recovery Procedure
If `python tools/validate_agent_setup.py` or `python tools/sync_agent_skills.py --check` reports drift or conflicting files:

1. **Step 1: Inspect what differs:**
   ```bash
   python tools/sync_agent_skills.py --check
   ```
2. **Step 2: Confirm canonical truth:**
   Verify that your intended changes are present in `.agents/skills/`. Canonical files should always contain the authoritative edit.
3. **Step 3: Force overwrite mirror drift:**
   ```bash
   python tools/sync_agent_skills.py --sync --force
   ```
4. **Step 4: Re-validate workspace:**
   ```bash
   python tools/validate_agent_setup.py
   ```
   Confirm that all 5 validation checks report `[PASS]`.
