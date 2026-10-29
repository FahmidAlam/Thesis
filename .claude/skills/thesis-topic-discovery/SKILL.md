---
name: thesis-topic-discovery
description: Discovers, evaluates, and ranks undergraduate CSE thesis candidates against supervisor domain priorities, literature defensibility, and student hardware feasibility.
---

# Thesis Topic Discovery Skill

## 1. When to Activate
Activate this skill when:
- Exploring, evaluating, or ranking potential undergraduate CSE thesis topics.
- Filtering topic ideas against departmental or supervisor-mandated research constraints.
- Testing whether a candidate idea constitutes an authentic research contribution or merely an engineering/application wrapper.
- Updating or expanding the candidate shortlist (`THESIS_TOPIC_SHORTLIST.md`).

## 2. Required Inputs
Before executing topic discovery, gather:
- **Supervisor Mandates:** Active priority domains (e.g., Computer Vision, Image Processing, NLP, LLMs) and prohibited directions (e.g., rejected bioinformatics/ESM-2 topics).
- **Resource Envelope:** Student computing constraints (e.g., laptop CPU, free Google Colab T4, zero paid APIs).
- **Timeline Constraints:** Execution window (e.g., two semesters, 6–7 months total, with mandatory Month-3 Pre-Defence).
- **Candidate Idea / Seed Domain:** Proposed topic keywords, target problem, or domain intersection.

## 3. Ordered Workflow

### Step 1: Supervisor Constraint Filtering
- Verify that the proposed idea falls strictly within permitted domains (CV, IP, NLP, LLM, or defensible intersections).
- Immediately discard or reroute any topic that touches rejected directions (e.g., protein language models or wet-lab biology) or violates hardware limits.

### Step 2: "Toy Project" Audit
- Evaluate the candidate against the standard failure archetypes:
  - Is it merely training YOLO on a custom scraped dataset without methodological inquiry?
  - Is it simple LoRA fine-tuning on a local dataset without mechanistic or scientific questions?
  - Is it a generic RAG/LangChain wrapper over static PDFs?
  - Is it applying off-the-shelf image filters without perception trade-off analysis?
- If the idea matches a toy wrapper, identify a fundamental scientific question: *Why does the architecture fail? How do internal representations change? Where is the trade-off?*

### Step 3: Preliminary Literature Gap Verification
- Formulate precise academic search strings (models, datasets, failure modes).
- Search authoritative databases (arXiv, DBLP, Google Scholar, Semantic Scholar).
- Identify the closest 2–3 published papers from the last 24–36 months.
- Establish whether the proposed contribution has already been published or preempted.

### Step 4: Feasibility and Pre-Defence Viability Check
- Verify public dataset availability, download size ($<10$ GB preferred), and non-commercial license.
- Verify compute requirements: must run within a 15 GB VRAM budget (Colab T4) or local CPU.
- Define the specific, reproducible empirical deliverable achievable by **Month 3 (Pre-Defence)**.

### Step 5: Multi-Factor Scoring and Ranking
- Score the candidate across five standard dimensions:
  1. *Academic Novelty & Gap Defensibility (30 Pts)*
  2. *Student Hardware Feasibility (25 Pts)*
  3. *Month-3 Pre-Defence Viability (20 Pts)*
  4. *Methodological Rigor & Controlled Baselines (15 Pts)*
  5. *Supervisor / Institutional Alignment (10 Pts)*
- Compare total score against existing shortlisted candidates.

## 4. Expected Output Structure
When reporting evaluated topics, produce a structured markdown profile:
```markdown
### Candidate [Rank]: [Proposed Title]
- **Primary Domain & Archetype:** [e.g., Multimodal VLM / Image Processing / RAG Interpretability]
- **Plain-Language Problem Statement:** [1–2 sentences explaining the core challenge]
- **Closest Literature & Benchmarks:** [2–3 verified citations with venue and year]
- **Identified Research Gap:** [Specific limitation in current literature]
- **Focused Research Questions:** [RQ1, RQ2, RQ3]
- **Central Hypothesis & Technical Contribution:** [Falsifiable claim and CSE contribution]
- **Methodology & Baselines:** [Models, public datasets, baseline models, metrics]
- **Hardware & Pre-Defence Feasibility:** [VRAM requirement, Colab T4 runtime, Month-3 deliverable]
- **Primary Risk & Fallback:** [Main failure mode and mitigation]
- **Evaluation Score:** [Breakdown across the 5 criteria, Total / 100]
```

## 5. Source Verification and Evidence Requirements
- Never invent citations, DOIs, benchmark metrics, or publication dates.
- Distinguish between verified peer-reviewed publications, arXiv preprints, and exploratory AI suggestions.
- Do not claim novelty based solely on the absence of results from a casual search query; perform targeted multi-term queries.
- Check actual tool and search availability before asserting that a literature search was executed.

## 6. Common Failure Modes
- **The Wrapper Trap:** Presenting an application integrating an existing API as a research thesis.
- **The Compute Trap:** Selecting topics requiring multi-GPU training clusters or proprietary API bills.
- **The Data-Access Trap:** Choosing clinical or private datasets requiring multi-month IRB ethics approvals.
- **The Preemption Trap:** Overlooking recent preprints that have already solved the proposed problem.

## 7. Reporting Uncertainty and Missing Information
- If the novelty of a topic cannot be verified due to limited search access, explicitly mark the candidate as `Novelty: Unverified Lead — Requires Targeted Database Check`.
- If dataset licensing or download accessibility is ambiguous, mark as `Dataset Status: Pending Access Verification`.
- Never present an unvalidated hypothesis as an established fact.
