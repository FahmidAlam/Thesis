# AGENT TOOLING MATRIX: RESEARCH-FOCUSED TOOLCHAIN & MCP EVALUATION

## Current approved-topic operational contract (updated 2026-11-18)

Read `AGENTS.md` and `active_thesis/ACTIVE_THESIS_SCOPE.md` first. Exactly three active assignments:
- Nusaiba: **An Efficient Query-Guided Hierarchical Framework for Rare Event Retrieval and Temporal Localization in Long, Untrimmed Videos**.
- Fahmid: **Spatial Grounding and Selective Abstention for Medical Visual Question Answering**.
- Anika: **Can AI Explain Which Pixels Make a Photograph Suspicious?**

Preserve these separately; do not reopen discovery, replace, merge or rename them. Old master/shortlist/advisor/feasibility/evidence reports and team rankings are historical; preserve them and archive without unnecessary changes. Current active policy supersedes old assumptions elsewhere in this document.

The thesis runs approximately 4-6 months. Pre-defence focuses on literature, problem/gap, objectives, methodology and resource feasibility; final training/results are not mandatory. Use `active_thesis/shared/HARDWARE_PROFILE.md` and `TIMELINE_AND_FEASIBILITY.md`: available desktop workstation (Ryzen 7 7700 / RTX 5060 Ti 16 GB VRAM / 16 GB system RAM), with storage/CUDA/access schedule unverified; regular personal hardware is separate and cloud allocation varies. Profile actual memory, software and access before scale-up; paid models/APIs are nonessential.

Use primary papers/official dataset sources, verify metadata, competing work and licenses, separate facts/hypotheses and write concise plain-English academic prose. Route CV/IP to all three projects, literature/design/review skills by task, and NLP/LLM only for a justified connection (especially medical VQA). Topic-discovery is explicit-request/reference only. Canonical skills are `.agents/skills/`, mirrored with the inspected sync script to `.claude/skills/`; there are seven skills including Gravitas.

Codex and Antigravity should read the shared manifest; Claude's adapter imports `@AGENTS.md`. This describes the intended instruction architecture, not proof that every installed host automatically loads files or has identical features. Inspect actual browsing, MCP, plugins, shell and delegation each session. Capability claims in older tables below are not current availability checks. No new service installation/connection without explicit permission; no secrets in files. No actual cross-host runtime test was performed by this transition.

**Academic Focus:** Computer Vision (CV), Image Processing (IP), Natural Language Processing (NLP), Large Language Models (LLM)  
**Target Environments:** Google Antigravity, OpenAI Codex, Claude Code  
**Policy:** Zero automatic installations; zero hardcoded secrets; verify before relying; prioritize primary academic sources  
**Status:** Canonical Tooling Specification  
**Last Updated:** October 2026  

---

## 1. Executive Summary & Tooling Philosophy

Conducting rigorous academic research in an undergraduate CSE thesis requires tools that prioritize **primary scholarly evidence, deterministic reproducibility, and zero-cost feasibility**.

Superficial web-search snippets and commercial chatbot summaries are **insufficient evidence** for thesis claims. Our tooling architecture emphasizes:
1. Direct access to peer-reviewed scholarly metadata and preprints (arXiv, Semantic Scholar, DBLP).
2. Direct inspection of codebases and datasets (Hugging Face, GitHub, PyTorch, official benchmark portals).
3. Local citation and bibliographic management (Zotero, BibTeX).
4. Strict separation between verified built-in agent features, optional external Model Context Protocol (MCP) servers, candidate plugins, and pure skill-based workflows that require zero external setup.

---

## 2. Tooling Architecture: Four Complementary Layers

```
========================================================================================================
LAYER 1: BUILT-IN CORE TOOLS (Natively Available in Agents)
  ├── File Reading / PDF Parsing / Editing
  ├── Terminal / PowerShell Subprocess Execution
  └── Local Python Virtual Environments
========================================================================================================
                                    │
                                    ▼
========================================================================================================
LAYER 2: PORTABLE SKILL-BASED WORKFLOWS (Zero External Setup Required)
  ├── computer-vision-image-processing   ──> Med-VQA Track A/B controls, video frame budgets, forensics maps
  ├── nlp-llm-research                   ──> VLM calibration, conformal risk folding, query normalization
  ├── experimental-design-reproducibility──> Gate-0 VRAM/decode probes, group splits, cluster bootstraps
  ├── literature-review                  ──> 2021-2026 watchlists, preemption checks, Q1/Q2 venue targeting
  ├── thesis-proposal-review             ──> Rejection-risk audits, pre-defence & committee Q&A readiness
  ├── gravitas                           ──> Scoped code/pipeline verification (`VERDICT: PASS/FAIL`)
  └── thesis-topic-discovery             ──> Dormant legacy discovery reference (`allow_implicit_invocation: false`)
========================================================================================================
                                    │
                                    ▼
========================================================================================================
LAYER 3: CANDIDATE MCP SERVERS (Optional External Integrations via Model Context Protocol)
  ├── arXiv MCP Server                   ──> Structured metadata, abstract & PDF discovery
  ├── Semantic Scholar MCP Server        ──> Citation graph traversal, highly influential citations
  ├── Zotero Local MCP Server            ──> Local SQLite/API citation collection and BibTeX syncing
  └── Fetch / Puppeteer MCP Server       ──> Clean headless scraping of official dataset docs
========================================================================================================
                                    │
                                    ▼
========================================================================================================
LAYER 4: CANDIDATE PLUGINS & EXTENSIONS (IDE / CLI Specific)
  ├── Python / Jupyter Extensions        ──> Interactive experiment prototyping & GPU debugging
  └── Git / GitHub Integration           ──> Deterministic version control and artifact tagging
========================================================================================================
```

---

## 3. Detailed Tooling Evaluation Across the Four Layers

### Category 1: Useful Built-In Functionality

| Tool / Capability | Primary Contribution | Research Tasks Supported | Availability Status | Permissions & Notes |
| :--- | :--- | :--- | :---: | :--- |
| **Local File Reader & Editor** | High-precision read/write of Markdown, Python scripts, YAML, and configuration files. | All phases; maintaining canonical matrices and scripts. | **Verified Active** (Antigravity, Codex, Claude) | Requires standard workspace directory read/write access. |
| **PDF Text & OCR Extraction** | Direct programmatic extraction of text, tables, and figures from academic PDFs. | Reading downloaded papers, checking equations and tables. | **Verified Active** (Antigravity native; Claude via pdftotext/pypdf) | Runs locally on disk; preserves document privacy. |
| **Shell / Subprocess Execution** | Headless execution of Python verification scripts, unit tests, and git commands. | Running `sync_agent_skills.py`, `validate_agent_setup.py`. | **Verified Active** (PowerShell on Windows, Bash on Linux) | User-controlled command approval guardrails apply. |
| **Standard Python Runtime** | Native execution of standard-library scripts and scientific packages (PyTorch, SciPy, OpenCV). | Calculating selective risk/AURC, `tIoU`/AUROC, mask IoU/Dice, and cluster bootstraps. | **Verified Active** (Python 3.10+ installed) | Standard Python virtual environment recommended. |

---

### Category 2: Portable Skills (Zero External Dependencies)

These workflows execute entirely through prompt-guided agent procedures without requiring API keys, network connections, or external software installations:

| Skill Identifier | Functional Contribution | Why No External Tool Is Required |
| :--- | :--- | :--- |
| **`computer-vision-image-processing`** | Guides Track A/B medical grounding & perturbation, matched-budget hierarchical video retrieval, and mask-aligned forensics. | Built on deterministic OpenCV/PyTorch preprocessing, split, and metric protocols. |
| **`nlp-llm-research`** | Guides question-only shortcut tests, conformal risk control folding, VLM LoRA memory sizing, and natural-language video query debiasing. | Formulates reproducible Hugging Face / PyTorch calibration and abstention scripts. |
| **`experimental-design-reproducibility`** | Enforces Gate-0 hardware profiling, patient/video/scene group splits, matched compute/coverage comparisons, and cluster bootstraps. | Implemented cleanly via standard scientific Python (`numpy`, `scipy`, `torch`). |
| **`literature-review`** | Tracks topic-specific 2021–2026 watchlists (`LoBA`, `CARE-MVLM`, `CONE`, `AKS`, `Holmes-VAU`, `TruFor`, `IMDL-BenCo`), licenses, and Q1/Q2 fit. | Operates over primary papers, web checks, and structured topic evidence matrices. |
| **`thesis-proposal-review`** | Audits active proposals, chapters, and manuscripts against exact rejection traps, pre-defence milestones, and defence committee Q&A. | Executes structured adversarial checks against active briefs and shared standards. |
| **`gravitas`** | Enforces scoped engineering verification for experiment pipelines, Gate-0 probes, and workspace validators. | Backed by deterministic repo checks (`validate_agent_setup.py`, `sync_agent_skills.py`). |
| **`thesis-topic-discovery`** | Dormant legacy discovery workflow (`allow_implicit_invocation: false`), kept only for explicit advisor-sanctioned discovery. | Safeguards active 3-topic focus against accidental scope drift. |

---

### Category 3: Candidate Model Context Protocol (MCP) Servers

MCP servers provide structured, real-time API integrations. **None are pre-installed; each must be configured separately in each agent environment.**

#### 1. arXiv Scholarly MCP Server
- **Contribution:** Direct structured querying of arXiv API by paper ID, author, title, and subject category (`cs.CV`, `cs.CL`, `cs.AI`).
- **Research Tasks:** Discovering recent 2024–2026 preprints, retrieving abstracts, verifying preemption status.
- **Source & Docs:** [modelcontextprotocol/servers - arxiv](https://github.com/modelcontextprotocol/servers/tree/main/src/arxiv)
- **Credentials & Privacy:** Zero API key required (public REST endpoint). High privacy; queries are public metadata.
- **Platform Configuration:**
  - *Google Antigravity:* Add to Antigravity MCP settings.
  - *OpenAI Codex:* Add to Codex MCP configuration file.
  - *Claude Code:* Run `claude mcp add arxiv -- npx -y @modelcontextprotocol/server-arxiv`.
- **Status & Limitations:** *Candidate (Needs Manual Setup).* Rate-limited by arXiv API (3-second politeness window).

#### 2. Semantic Scholar Academic Graph MCP Server
- **Contribution:** Retrieves citation counts, highly influential citations, author h-indices, and bibliographic references via Semantic Scholar API.
- **Research Tasks:** Tracing citation networks, checking whether a paper has been challenged or superseded.
- **Source & Docs:** [Semantic Scholar Academic Graph API](https://www.semanticscholar.org/product/api)
- **Credentials & Privacy:** Free tier available without API key (rate-limited); optional free API key for higher throughput.
- **Platform Configuration:** Requires separate configuration in Antigravity, Codex, and Claude.
- **Status & Limitations:** *Candidate (Unverified in current session).* Coverage of very recent (last 30 days) preprints can lag behind arXiv.

#### 3. Zotero Local Citation MCP Server
- **Contribution:** Directly queries local Zotero desktop SQLite database or local web API to search collections, extract BibTeX keys, and export citations.
- **Research Tasks:** Synchronizing thesis bibliography (`references.bib`), avoiding manual copy-paste of citations.
- **Source & Docs:** Community Zotero MCP servers (e.g., `mcp-zotero` via GitHub).
- **Credentials & Privacy:** Connects to local Zotero desktop client via local port or read-only API key. Zero cloud leakage.
- **Platform Configuration:** Requires Zotero installed on workstation and separate MCP registration in each tool.
- **Status & Limitations:** *Candidate (Requires local Zotero client).* Must maintain organized Zotero collections.

#### 4. Fetch / Puppeteer Clean Document MCP Server
- **Contribution:** Converts complex web pages (documentation, dataset terms, Hugging Face model cards) into clean, readable Markdown.
- **Research Tasks:** Verifying dataset licenses, reading model release notes, checking benchmark leaderboards.
- **Source & Docs:** [modelcontextprotocol/servers - fetch](https://github.com/modelcontextprotocol/servers/tree/main/src/fetch)
- **Credentials & Privacy:** Zero credentials required.
- **Platform Configuration:** Configured per agent.
- **Status & Limitations:** *Candidate.* Cannot bypass cloudflare captchas or paywalls.

---

### Category 4: Candidate IDE Plugins and Extensions

| Plugin / Extension | Platform | Research Contribution | Verification Status |
| :--- | :--- | :--- | :---: |
| **Python & Pylance Extension** | Antigravity / VS Code | Type checking, linting, and virtual environment path auto-detection. | **Verified Available** in standard IDE |
| **Jupyter Notebook Extension** | Antigravity / VS Code | Interactive execution of data exploration and visualization cells. | **Verified Available** in standard IDE |
| **GitLens / GitHub Pull Requests** | Antigravity / VS Code | Inspecting commit history, tracking diffs, and tagging experimental milestones. | **Verified Available** in standard IDE |

---

## 4. Cross-Platform Configuration Matrix

Because plugins and MCP connections are strictly non-transferable between AI environments, this matrix documents the exact setup locations for each product:

```
+---------------------------------------------------------------------------------------------------+
| INTEGRATION          | GOOGLE ANTIGRAVITY          | OPENAI CODEX               | CLAUDE CODE     |
+---------------------------------------------------------------------------------------------------+
| Universal Rules      | AGENTS.md (Root)            | AGENTS.md (Root)           | CLAUDE.md (@AGENTS.md)
| Local Skills         | .agents/skills/             | .agents/skills/            | .claude/skills/ |
| Skill Sync Utility   | python tools/sync_agent...  | python tools/sync_agent... | python tools/...|
| Workspace Validator  | python tools/validate...    | python tools/validate...   | python tools/...|
| MCP Configuration    | antigravity_mcp_config.json | codex_config.json          | claude mcp add  |
| API Credentials      | Local User Environment Vars | Local User Environment Vars| Local User Env  |
+---------------------------------------------------------------------------------------------------+
```

---

## 5. Security, Secrets, and Environmental Hygiene

1. **Zero Secrets in Repository:** Never commit API tokens, passwords, or personal credentials into git.
2. **Environment Variable Injection:** If using Semantic Scholar or external scholarly APIs, pass keys via shell environment variables (e.g., `export S2_API_KEY="..."` or `$env:S2_API_KEY="..."`).
3. **Reproducible Local Fallback:** In the absence of external MCP servers, the active canonical skills and Python standard library scripts provide **100% complete functional coverage** for literature review, experimental design, proposal review, and workspace validation tasks.
