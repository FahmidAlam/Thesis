# AGENTS.md — SHARED AGENT INSTRUCTION SET
# Google Antigravity | OpenAI Codex | Claude Code (via @AGENTS.md)

**Project:** Undergraduate CSE Approved-Topic Research System
**Context:** Final-Year B.Sc. in Computer Science & Engineering (4-6 Months; Literature/Proposal-Focused Pre-Defence)
**Status:** Canonical Multi-Agent Instruction Manifest  
**Last Updated:** November 2026 (Active 3-Topic Execution Focus; Legacy Archived)  

---

## 1. Non-Negotiable Project Mandate & Supervisor Constraints

1. **Rejected & Archived Directions:** Our thesis supervisor **explicitly rejected ESM-2 protein-AI / bioinformatics**, and all old candidate shortlists, Bangla handwriting proposals, standalone RAG topics, and Nusaiba's earlier instance image-retrieval direction have been archived under `archive/` (`original_research/` and `legacy_pre_active_focus/`). Do NOT revive archived topics or clutter root with discovery docs.
2. **Locked Approved Scope (3 Active Topics):**
   - **Primary Focus — Fahmid (Topic B):** *Spatial Grounding and Selective Abstention for Medical Visual Question Answering* (`active_thesis/topics/fahmid_medical_vqa_grounding/`).
   - **Primary Focus — Nusaiba (Topic A):** *An Efficient Query-Guided Hierarchical Framework for Rare Event Retrieval and Temporal Localization in Long, Untrimmed Videos* (`active_thesis/topics/nusaiba_rare_event_video_retrieval/`).
   - **Secondary Focus — Anika (Topic C):** *Can AI Explain Which Pixels Make a Photograph Suspicious?* (`active_thesis/topics/anika_image_manipulation_localization/`).
   Domains: Medical Computer Vision / VLM reliability, long-video multimodal retrieval and temporal localization, and explainable image forensics. NLP/LLM methods apply only with a justified connection to an approved active question.
3. **Scope Authority:** Read `active_thesis/ACTIVE_THESIS_SCOPE.md` before any research or coding task. Do not recommend additional topics, reopen discovery, or replace, merge, or rename approved directions without explicit user and advisor instruction. Keep owners and questions individually identifiable.
4. **Scientific & Publication Standards:** Each project must test a falsifiable question beyond a demo wrapper. Aim for conference/Q1-Q2 journal methodological rigor (ablation controls, leakage-free patient/video/source grouping, appropriate CIs, and honest reporting of null/negative findings and hardware constraints).
5. **Compute & Milestones:** Full thesis is approximately **4–6 months**. Pre-defence (~Month 3) emphasizes literature differentiation, problem/gap, objectives, leakage-free methodology, dataset/license feasibility, and a credible plan (optional pilot when practical; completed full training is not mandatory). Read `active_thesis/shared/HARDWARE_PROFILE.md` and `active_thesis/shared/TIMELINE_AND_FEASIBILITY.md`: the available desktop workstation has Ryzen 7 7700, RTX 5060 Ti (**16 GB VRAM**, user-confirmed; free disk, CUDA compatibility, and access schedule remain unverified until Gate-0 measurement), and 16 GB system RAM. No essential paid APIs or hosted models unless authorized.

---

## 2. Research Integrity & Epistemic Standards

- **Zero Citation Fabrication:** Never invent a citation, author, DOI, benchmark metric, or experimental score. Every citation must be a verified peer-reviewed publication or an audited preprint (marked explicitly as preprint).
- **Evidence Provenance:** Distinguish verified findings, unvalidated hypotheses, estimates, and unverified leads. Do not cite multiple AI summaries as independent evidence.
- **Balanced Evidence:** Record competing work and counterevidence *challenging* or restricting a proposed gap alongside supporting evidence (especially recent 2024–2026 preprints).
- **Factuality Over Compliance:** Never claim an experiment, hardware check, dataset download, or source audit passed or ran unless executed in this session with observed output.

---

## 3. Canonical Active Research Documents

Consult on demand (all legacy shortlist/discovery documents live strictly inside `archive/` and are ignored during active work):
- `active_thesis/ACTIVE_THESIS_SCOPE.md`: authoritative owners, titles, questions, and navigation.
- `active_thesis/topics/<topic>/TOPIC_BRIEF.md`: approved topic scope, initial design, datasets, and unresolved checks.
- `active_thesis/topics/<topic>/advisor_material/`: proposals and handbooks (e.g., `FAHMID_THESIS_MASTER_HANDBOOK.md`, `NUSAIBA_RARE_EVENT_VIDEO_PROPOSAL.md`).
- `active_thesis/advisor_submission/`: detailed submission briefs (`COMBINED_ADVISOR_SUBMISSION.md`, `FAHMID_MEDICAL_VQA_GROUNDING_DETAILS.md`, `NUSAIBA_RARE_EVENT_VIDEO_RETRIEVAL_DETAILS.md`, `ANIKA_IMAGE_MANIPULATION_LOCALIZATION_DETAILS.md`).
- `active_thesis/shared/RESEARCH_STANDARDS.md`, `HARDWARE_PROFILE.md`, and `TIMELINE_AND_FEASIBILITY.md`: active shared rules, Gate-0 hardware evidence, and 4–6 month phase plan.

---

## 4. Canonical Skills Directory (`.agents/skills/`)

Canonical skills live under `.agents/skills/<skill-name>/SKILL.md` (mirrored into `.claude/skills/` via `python tools/sync_agent_skills.py --sync --force`):

1. `computer-vision-image-processing`: Topic-specific CV/IP protocols, Track A/B medical grounding & soft equal-area perturbation, matched-budget hierarchical video retrieval & temporal localization, and forensic manipulation localization & transform stability.
2. `nlp-llm-research`: Multimodal VLM calibration, question-only shortcut auditing, conformal risk control score folding, natural-language query debiasing, and absent-event gating strictly for approved topics.
3. `experimental-design-reproducibility`: Gate-0 GPU/VRAM/decode benchmarking, leakage-free group splits, matched-budget / matched-coverage controls, cluster bootstrap CIs, 4-month vs 6-month execution paths, and artifact manifests.
4. `literature-review`: Topic-specific 2021–2026 search protocols, competitor watchlists (`LoBA`, `Adapt or Calibrate?`, `CARE-MVLM`, `CONE`, `AKS`, `T*`, `Holmes-VAU`, `TruFor`, `IMDL-BenCo`, `FakeShield`), counterevidence, license audits, and Q1/Q2 venue targeting stored under `active_thesis/topics/<topic>/literature/`.
5. `thesis-proposal-review`: Pre-defence, chapter, slide, and Q1/Q2 manuscript auditing calibrated to exact rejection traps and defence Q&A for Fahmid, Nusaiba, and Anika.
6. `gravitas`: Scoped engineering reliability runtime for experiment scripts, splitters, evaluators, and Gate-0 probes (`VERDICT: PASS/FAIL` backed by observed logs).
7. `thesis-topic-discovery`: Frozen legacy reference only (`allow_implicit_invocation: false`); activate only on explicit user + advisor request for brand-new topic discovery.

---

## 5. Tooling & External Dependency Protocol

- **Verify Before Assuming:** Inspect actual environment tools, MCP servers, plugins, and local Python packages per session before using them.
- **Fallback Execution:** When scholarly MCPs are unavailable, use web search, official publisher/arXiv pages, and local Python scripts.
- **Secrets & Credentials:** Never write API keys, passwords, or credentials into repository files. Document environment variable conventions in `AGENT_TOOLING_MATRIX.md`.

---

## 6. Safe File Editing and Workspace Rules

- **Preserve Source Evidence:** Never delete archived original research evidence or historical datasets; keep them safely in `archive/` (`original_research/` and `legacy_pre_active_focus/`). Do not open or modify `archive/` during ordinary active thesis work.
- **Active Artifact Placement:** Save all new topic literature, dataset manifests, code, experiments, and advisor drafts strictly inside `active_thesis/topics/<topic>/` (`literature/`, `datasets/`, `methodology/`, `experiments/`, `advisor_material/`) and shared policies under `active_thesis/shared/`. Keep workspace root limited to `AGENTS.md`, `CLAUDE.md`, `AGENT_COMPATIBILITY.md`, `AGENT_TOOLING_MATRIX.md`, `active_thesis/`, `archive/`, `tools/`, `.agents/`, and `.claude/`.
- **Prose & Clarity:** Write concise, understandable academic prose and explain technical terminology in plain English. Always distinguish hypotheses, Gate-0 estimates, and measured outputs.
