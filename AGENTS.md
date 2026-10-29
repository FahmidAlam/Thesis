# AGENTS.md — SHARED AGENT INSTRUCTION SET
# Google Antigravity | OpenAI Codex | Claude Code (via @AGENTS.md)

**Project:** Undergraduate CSE Thesis Discovery System  
**Context:** Final-Year B.Sc. in Computer Science & Engineering (Two Semesters, Month-3 Pre-Defence)  
**Status:** Canonical Multi-Agent Instruction Manifest  
**Last Updated:** October 2026  

---

## 1. Non-Negotiable Project Mandate & Supervisor Constraints

1. **Rejected Direction:** Our thesis supervisor **explicitly rejected the ESM-2 protein-AI / bioinformatics thesis direction**. Do NOT treat ESM-2, protein language models, peptide engineering, or drug–target affinity leakage auditing as our active research direction.
2. **Priority Research Domains:**
   - **Computer Vision (CV)**
   - **Image Processing (IP)**
   - **Natural Language Processing (NLP)**
   - **Large Language Models (LLMs)**
   - Cross-domain fusions (e.g., Multimodal Vision-Language Models, Document AI, Task-Driven Restoration) and high-impact applications (Bangla/low-resource NLP, deepfake forensics) are encouraged when they possess an authentic, defensible technical CSE contribution.
3. **No "Toy Project" Boilerplate:** Reject superficial engineering wrappers (e.g., fine-tuning Llama on local news without scientific probing; running YOLO on potholes without algorithmic contributions; standard LangChain chatbots; generic diffusion filters). Every candidate must formulate a falsifiable scientific question.
4. **Compute Feasibility:** Must run on free Google Colab (T4 GPU, 15 GB VRAM) or student laptop CPU. Zero paid API dependencies. Must guarantee working baseline results for the **Month-3 Pre-Defence**.

---

## 2. Research Integrity & Epistemic Standards

- **Zero Citation Fabrication:** Never invent a citation, author, DOI, benchmark metric, or experimental score. Every citation must be a verified peer-reviewed publication or an audited arXiv preprint.
- **Evidence Provenance:** Distinguish verified findings, unvalidated hypotheses, and exploratory suggestions. Do not cite multiple AI summaries as independent evidence.
- **Balanced Evidence:** Record evidence *challenging* or restricting a proposed gap alongside evidence supporting it. Check for recent preprints that may have preempted the idea.
- **Factuality Over Compliance:** Never claim an experiment, test, or source check was completed unless it was actually executed.

---

## 3. Canonical Research Documents

Consult these workspace documents when relevant rather than loading everything into context at once:
- `THESIS_RESEARCH_MASTER.md`: Master context, supervisor mandate, historical trajectory, and archival file inventory.
- `THESIS_TOPIC_SHORTLIST.md`: Ranked candidates across CV, IP, NLP, and LLM with explicit criteria and deep-dive profiles.
- `LITERATURE_EVIDENCE_MATRIX.md`: Verified papers, DOIs, methodologies, quantitative results, limitations, and supporting/counterevidence.
- `FEASIBILITY_AND_METHODOLOGY.md`: Dataset licenses, hardware budgets, mathematical metric formulas, risks, and two-semester timeline.
- `ADVISOR_BRIEF.md`: Top 3 finalists, scripted advisor pitches, pre-defence deliverables, and supervisor decision questions.
- `archive/original_research/`: Preserved historical source materials, early drafts, and exploratory notes.

---

## 4. Canonical Skills Directory (`.agents/skills/`)

Canonical skills live under `.agents/skills/<skill-name>/SKILL.md`. Agents should activate the appropriate skill based on the task:

1. `thesis-topic-discovery`: Trigger when discovering, evaluating, filtering, or scoring potential thesis candidates.
2. `literature-review`: Trigger when searching academic databases, auditing paper claims, verifying DOIs, or checking counterevidence.
3. `computer-vision-image-processing`: Trigger when designing CV, image restoration, downstream detection, or image forensics protocols.
4. `nlp-llm-research`: Trigger when researching LLM reliability, RAG knowledge conflicts, mechanistic interpretability, calibrated abstention, or low-resource/Bangla NLP.
5. `experimental-design-reproducibility`: Trigger when converting research questions into reproducible multi-seed protocols, ablations, and pinned environments.
6. `thesis-proposal-review`: Trigger when reviewing thesis chapters, proposal sections, advisor briefs, or preparing for defence presentations.

*Note for Claude Code:* Canonical skills are mirrored into `.claude/skills/` via `python tools/sync_agent_skills.py`.

---

## 5. Tooling & External Dependency Protocol

- **Verify Before Assuming:** Do not assume a specific MCP server, plugin, or search tool is active. Inspect actual environment tools before attempting invocations.
- **Fallback Execution:** When specialized scholarly MCPs are unavailable, use local Python analysis, primary document reading, or web search to verify claims.
- **Secrets & Credentials:** Never write API keys, passwords, or credentials into repository files. Document required environment variables in `AGENT_TOOLING_MATRIX.md`.

---

## 6. Safe File Editing and Workspace Rules

- **Preserve Source Evidence:** Never delete original research evidence or historical data just to reduce file count. Move historical assets to `archive/original_research/`.
- **Targeted Edits:** Perform precise, contiguous edits. Preserve existing unrelated comments and docstrings.
- **Local Artifact Placement:** Always save generated plans, reports, briefs, and documentation directly into the workspace root.

