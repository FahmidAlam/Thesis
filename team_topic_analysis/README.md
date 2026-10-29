# Team Shortlist Discovery and Topic Evaluation System
**Undergraduate CSE Final-Year Thesis Discovery & Rigorous Audit**  
**Academic Context:** Department of Computer Science & Engineering | Two-Semester B.Sc. Thesis  
**Date of Audit & Search Cutoff:** 28 October 2026  
**Status:** Complete Multi-Agent Evaluation & Evidence Synthesis

---

## Deliverables Directory Structure

This directory contains the complete, evidence-backed evaluation of all thesis candidate topics submitted by the three team members (**Anika**, **Fahmid**, and **Nusaiba**), along with a deep-dive novelty audit of Fahmid's preferred topic on **Bangla Handwriting Age & Gender Estimation**.

| File | Description | Core Scope |
| :--- | :--- | :--- |
| [**`TEAM_SHORTLIST_COMPARISON.md`**](file:///f:/Thesis/team_topic_analysis/TEAM_SHORTLIST_COMPARISON.md) | **Master Shortlist Decision & Synthesis** | Comparative scorecards, 2–4 top candidates per member, cross-team duplicates/synergies, and supervisor recommendations. |
| [**`ANIKA_SHORTLIST_ANALYSIS.md`**](file:///f:/Thesis/team_topic_analysis/ANIKA_SHORTLIST_ANALYSIS.md) | **Anika Proposal Audit & Shortlist** | Traceable inventory of 8 original proposals from `Anika.pdf`, 100-pt scoring, and detailed dossiers for 4 top candidates. |
| [**`FAHMID_SHORTLIST_ANALYSIS.md`**](file:///f:/Thesis/team_topic_analysis/FAHMID_SHORTLIST_ANALYSIS.md) | **Fahmid Proposal Audit & Shortlist** | Traceable inventory of 8 proposals from `Fahmid.pdf` + 1 additional brief, scoring, and detailed dossiers for 4 top candidates. |
| [**`NUSAIBA_SHORTLIST_ANALYSIS.md`**](file:///f:/Thesis/team_topic_analysis/NUSAIBA_SHORTLIST_ANALYSIS.md) | **Nusaiba Proposal Audit & Shortlist** | Traceable inventory of 7 proposals from `Nusaiba.pdf`, scoring, and detailed dossiers for 4 top candidates. |
| [**`BANGLA_HANDWRITING_AGE_GENDER_DEEP_DIVE.md`**](file:///f:/Thesis/team_topic_analysis/BANGLA_HANDWRITING_AGE_GENDER_DEEP_DIVE.md) | **Bangla Handwriting Topic Audit** | Comprehensive novelty, confound, dataset, and feasibility audit answering all 10 mandatory research questions. |
| [**`LITERATURE_EVIDENCE_MATRIX.md`**](file:///f:/Thesis/team_topic_analysis/LITERATURE_EVIDENCE_MATRIX.md) | **Verified Literature Matrix** | Verified peer-reviewed papers, DOIs, tasks, datasets, quantitative baselines, and counterevidence across topics. |
| [**`FEASIBILITY_AND_METHODS_MATRIX.md`**](file:///f:/Thesis/team_topic_analysis/FEASIBILITY_AND_METHODS_MATRIX.md) | **Operational & Feasibility Matrix** | Data access, licenses, compute requirements (Colab T4), splits, baselines, metrics, and stop conditions. |
| [**`DECISION_LOG_AND_GAP_AUDIT.md`**](file:///f:/Thesis/team_topic_analysis/DECISION_LOG_AND_GAP_AUDIT.md) | **Methodology & Gap Audit Log** | Search audit logs, rubric details, disposition analysis, and gating decisions. |

---

## Executive Summary of Results

### 1. Top Candidates per Team Member
- **Anika:**
  1. *A1 (Original Topic 5):* **DocTamper-Guided Localization of Tampered Text in Forged Documents** (Score: **80/100**, Better Supported)
  2. *A2 (Original Topic 3 & 8 Fusion):* **Calibrated Selective Prediction and Multi-Detector Disagreement for AI-Generated Image Forensics** (Score: **78/100**, Better Supported)
  3. *A3 (Original Topic 2):* **Early-Token Uncertainty Dynamics for Predicting Visual Hallucination in VLMs** (Score: **75/100**, Conditional)
  4. *A4 (Original Topic 1):* **Robustness Auditing of AI-Generated Image Detectors Under Social Media Compression Pipelines** (Score: **74/100**, Conditional)
- **Fahmid:**
  1. *F1 (Original Topic 8):* **Span-Level Boundary Localization of Human-Edited AI Text in Low-Resource Bengali** (Score: **82/100**, Better Supported)
  2. *F2 (Original Topic 4):* **Conflict-Aware Image Authenticity Verification via Multi-Source Evidence Fusion and Calibrated Abstention** (Score: **81/100**, Better Supported)
  3. *F3 (Original Topic 3):* **Temporal Constraint-Enforced GraphRAG for Resolving Multi-Version API Conflicts in LLMs** (Score: **77/100**, Conditional)
  4. *F4 (Additional Topic):* **Confound-Aware Age-Group and Demographic Estimation from Offline Bangla Handwriting Under Cross-Institution Shifts** (Score: **72/100**, Conditional)
- **Nusaiba:**
  1. *N1 (Original Topic 1):* **Fine-Grained Localization of Digit and Text Manipulation in Smartphone-Captured Documents Under Cross-Device Variations** (Score: **80/100**, Better Supported)
  2. *N2 (Original Topic 2):* **Task-Aware Image Restoration: Quantifying Downstream Perception Degradation Beyond Perceptual Quality** (Score: **79/100**, Better Supported)
  3. *N3 (Original Topic 4 Defect Variant):* **Fine-Grained Metric Learning for Subtle Industrial Surface Defect Retrieval Under Material Domain Shifts** (Score: **73/100**, Conditional)
  4. *N4 (Original Topic 3):* **Robust Hand Gesture Representation Under Structured Self- and Object-Occlusion** (Score: **72/100**, Conditional)

### 2. Major Cross-Team Synergies & Duplicates
1. **Document Forgery Localization (Anika Topic 5 & Nusaiba Topic 1):** Both members independently proposed fine-grained tampering localization on document images. These should be combined into a premier, single collaborative thesis leveraging the CVPR 2023 DocTamper benchmark.
2. **AI-Generated Image Forensics & Abstention (Anika Topics 1, 3, 8 & Fahmid Topic 4):** Anika's detector disagreement/abstention idea directly meshes with Fahmid's multi-source evidence fusion (detectors + watermarks + C2PA provenance + conformal prediction).
3. **Bengali AI Forensics vs. Handwriting:** Fahmid's span-level AI-text detection in Bengali (Topic 8) is statistically cleaner and ethically safer than Bangla handwriting demographic estimation, but both showcase high regional impact.

### 3. Verdict on Bangla Handwriting Age/Gender Estimation
- **Score:** **72/100 (Conditional)**.
- **Novelty:** Direct prediction of age, gender, and district from Bangla handwriting is **already published** (e.g. ICCCM 2020 by Rahman et al.; Ekush 2018/2019; BPS2025 2026).
- **Core Signal Risk:** Offline gender from handwriting is historically near-chance (~55.8% accuracy).
- **Viability:** New data collection carries heavy recruitment and ethics risks within a 4–5 month window. However, the topic remains conditionally viable if reframed around **cross-institution confound mitigation and leakage falsification**, with a hard Week-6/Month-2 pivot to public datasets (Ekush + BanglaWriting + BPS2025).

