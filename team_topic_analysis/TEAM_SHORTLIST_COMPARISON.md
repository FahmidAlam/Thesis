# Team Shortlist Comparison and Strategic Thesis Verdict
**Project:** Undergraduate CSE Thesis Discovery System  
**Context:** Two-Semester Final-Year Thesis (Month-3 Pre-Defence Milestone)  
**Date of Audit & Literature Search Cutoff:** 28 October 2026  
**Status:** Canonical Multi-Member Synthesis & Strategic Verdict  

---

## 1. Executive Summary and Strategic Context

This report synthesizes and evaluates the thesis topic submissions of three team members—**Anika**, **Fahmid**, and **Nusaiba**—based on the original topic proposals extracted from `final shortlist by team members/Anika.pdf`, `Fahmid.pdf`, and `Nusaiba.pdf`, together with Fahmid's additional research brief, [`Fahmid_Bangla_Handwriting_Age_Gender_Research_Brief.md`](file:///f:/Thesis/final%20shortlist%20by%20team%20members/Fahmid_Bangla_Handwriting_Age_Gender_Research_Brief.md).

All evaluations strictly enforce the non-negotiable project constraints:
1. **Supervisor Domain Alignment:** Priority domains are Computer Vision (CV), Image Processing (IP), Natural Language Processing (NLP), and Large Language Models (LLMs). Pure software engineering wrappers, static LangChain chatbots, routine model comparisons, and the previously rejected ESM-2/protein bioinformatics direction are excluded.
2. **Compute & Resource Realism:** Zero paid APIs. All experiments must run on a standard student laptop CPU and free-tier GPU resources (e.g., Google Colab NVIDIA T4 with 15 GB VRAM or Kaggle Kernels).
3. **Execution Timeline:** 16–20 weeks total (4–5 months), with decisive baseline outputs and reproduced public pipelines required for the **Month-3 Pre-Defence** (around Week 8).
4. **Epistemic Honesty:** Rigorous evidence grounding. No publication, Q1 placement, or novelty is claimed without verified primary sources (peer-reviewed proceedings, official arXiv preprints, or official dataset repositories).

---

## 2. Master Comparison of Shortlisted Candidates

The strongest 2–4 candidates have been selected from each team member's submission. Every candidate has been scored against the workspace's standardized 100-point rubric:
- **Novelty & Academic Contribution:** 30 pts
- **Data, Compute & Access Feasibility:** 25 pts
- **Timeline & Milestone Readiness (Month 2/3):** 20 pts
- **Methodological Rigor & Leakage Controls:** 15 pts
- **Supervisor / Core Domain Alignment:** 10 pts

### Master Shortlist Scorecard

| ID | Proposer | Research Title | Primary Domain | Score (/100) | Evidence Confidence | Status / Verdict |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| **A1** | Anika | **DocTamper-Guided Localization of Tampered Text in Forged Documents** | CV / Image Forensics | **80 / 100** | High (Better Supported) | **Advance (Top Pick)** |
| **A2** | Anika | **Calibrated Selective Prediction and Multi-Detector Disagreement for AI-Generated Image Forensics** | CV / Trustworthy AI | **78 / 100** | High (Better Supported) | **Advance** |
| **A3** | Anika | **Early-Token Uncertainty Dynamics for Predicting Visual Hallucination in VLMs** | VLM / NLP / LLM | **75 / 100** | Moderate (Conditional) | **Advance** |
| **A4** | Anika | **Robustness Auditing of AI-Generated Image Detectors Under Social Media Compression Pipelines** | CV / Image Processing | **74 / 100** | Moderate (Conditional) | **Reserve** |
| **F1** | Fahmid | **Span-Level Boundary Localization of Human-Edited AI Text in Low-Resource Bengali** | NLP / LLMs / Low-Resource | **82 / 100** | High (Better Supported) | **Advance (Top Pick)** |
| **F2** | Fahmid | **Conflict-Aware Image Authenticity Verification via Multi-Source Evidence Fusion and Calibrated Abstention** | CV / IP / Forensics | **81 / 100** | High (Better Supported) | **Advance** |
| **F3** | Fahmid | **Temporal Constraint-Enforced GraphRAG for Resolving Multi-Version API Conflicts in LLMs** | Knowledge Graphs / LLM | **77 / 100** | Moderate (Conditional) | **Advance** |
| **F4** | Fahmid | **Confound-Aware Age-Group and Demographic Estimation from Offline Bangla Handwriting Under Cross-Institution Shifts** | CV / Pattern Recognition | **72 / 100** | Moderate (Conditional) | **Advance Conditionally** *(Preferred Topic)* |
| **N1** | Nusaiba | **Fine-Grained Localization of Digit and Text Manipulation in Smartphone-Captured Documents Under Cross-Device Variations** | CV / Document Forensics | **80 / 100** | High (Better Supported) | **Advance (Top Pick)** |
| **N2** | Nusaiba | **Task-Aware Image Restoration: Quantifying Downstream Perception Degradation Beyond Perceptual Quality** | CV / Image Processing | **79 / 100** | High (Better Supported) | **Advance** |
| **N3** | Nusaiba | **Fine-Grained Metric Learning for Subtle Industrial Surface Defect Retrieval Under Material Domain Shifts** | CV / Metric Learning | **73 / 100** | Moderate (Conditional) | **Reserve** |
| **N4** | Nusaiba | **Robust Hand Gesture Representation Under Structured Self- and Object-Occlusion** | CV / Human-Computer Interaction | **72 / 100** | Moderate (Conditional) | **Reserve** |

---

## 3. Member-by-Member Inventory and Shortlist Analysis

### 3.1 Anika's Portfolio (from `Anika.pdf`)

Anika submitted 8 distinct topics covering synthetic image detection, VLM hallucination, document forgery, multimodal deepfakes, and model disagreement.

- **Submitted Proposals:**
  1. *Topic 1:* Beyond Accuracy: Evaluating AI-Generated Image Detectors Under Real-World Transformations
  2. *Topic 2:* Can Hallucinations Be Predicted Before a Vision-Language Model Answers?
  3. *Topic 3:* Does an AI Image Detector Know When It Should Say "I'm Not Sure"?
  4. *Topic 4:* Can AI Explain Which Pixels Make a Photograph Suspicious?
  5. *Topic 5:* Can AI Detect Exactly Where a Document Has Been Forged?
  6. *Topic 6:* When Video and Audio Disagree: Detecting Multimodal Deepfakes
  7. *Topic 7:* Can an AI Answer Questions About an Image Without Inventing Details?
  8. *Topic 8:* Why Do AI Image Detectors Disagree With Each Other?

- **Top Shortlisted Candidates for Anika:**
  - **A1 (DocTamper Document Forgery Localization — 80/100):** Addresses the critical security challenge of detecting fine-grained manipulated text in receipts and invoices. Strong benchmark grounding on CVPR 2023 DocTamper.
  - **A2 (Calibrated Abstention & Multi-Detector Disagreement — 78/100):** Combines Topics 3 & 8 into a rigorous conformal prediction and ensemble uncertainty framework for synthetic media detection.
  - **A3 (Early-Token VLM Hallucination Prediction — 75/100):** Leverages token-level entropy and hidden-state dynamics to flag hallucinations before autoregressive generation completes on HALP-Bench/POPE.
  - **A4 (Real-World Image Detector Transformations — 74/100):** Stress-tests detectors across realistic social media degradation pipelines (aggressive JPEG/WebP compression and resizing).

*Detailed dossiers and scoring for Anika's topics are in [`ANIKA_SHORTLIST_ANALYSIS.md`](file:///f:/Thesis/team_topic_analysis/ANIKA_SHORTLIST_ANALYSIS.md).*

---

### 3.2 Fahmid's Portfolio (from `Fahmid.pdf` + Research Brief)

Fahmid submitted 8 topics across software engineering, GraphRAG, computer vision forensics, medical VLM, TinyML, prompt injection, and Bengali NLP, alongside an independent research brief on Bangla handwriting demographic estimation.

- **Submitted Proposals:**
  1. *Topic 1:* Screenshot- and Code-Graph-Guided Software Bug Localization
  2. *Topic 2:* Neuro-Symbolic Test Synthesis for Filtering Incorrect LLM Code Patches
  3. *Topic 3:* Version- and Constraint-Aware GraphRAG for Evolving Technical Documentation
  4. *Topic 4:* Conflict-Aware Image Authenticity Verification Using Detection, Watermarks, and Provenance
  5. *Topic 5:* Spatial Grounding and Selective Abstention for Medical Visual Question Answering
  6. *Topic 6:* Adaptive Image Preprocessing for Energy-Efficient TinyML Vision
  7. *Topic 7:* Region-Level Visual Trust Tracking Against Prompt Injection in Computer-Use Agents
  8. *Topic 8:* Span-Level Detection of Human-Edited AI Text in Bangla
  9. *Additional Brief:* Confound-Aware Age-Group and Gender Estimation from Offline Bangla Handwriting

- **Top Shortlisted Candidates for Fahmid:**
  - **F1 (Span-Level Detection of Human-Edited AI Text in Bangla — 82/100):** Highest scoring topic in the portfolio. Tackles mixed-authorship Bengali text using a verified, open-access 2026 Mendeley benchmark (4,000 paired texts) with token-level sequence labeling on BanglaBERT/XLM-R. Completely free of ethics delays and compute-efficient on Colab T4.
  - **F2 (Conflict-Aware Image Authenticity Verification — 81/100):** Multi-source evidence fusion combining pixel detectors, invisible watermarks, and C2PA metadata with Dempster-Shafer or conformal risk control. Directly aligns with supervisor CV/IP priorities and runs on CPU/Colab.
  - **F3 (Temporal Constraint-Aware GraphRAG for Documentation — 77/100):** Solves version-drift hallucination in technical documentation without model fine-tuning. Highly executable on laptop CPU using local graph/vector stores.
  - **F4 (Bangla Handwriting Age-Group and Gender Estimation — 72/100):** *Fahmid's personally preferred topic.* Audited thoroughly without bias. Highly challenging due to prior literature overlap (ICCCM 2020, Ekush, BPS2025), weak offline gender signal (~55% accuracy), and recruitment/ethics bottlenecks. Advanced conditionally under a strict confound-mitigation framing and an automatic pivot to public datasets if ethics approvals stall by Week 6.

*Detailed dossiers and scoring for Fahmid's topics are in [`FAHMID_SHORTLIST_ANALYSIS.md`](file:///f:/Thesis/team_topic_analysis/FAHMID_SHORTLIST_ANALYSIS.md) and [`BANGLA_HANDWRITING_AGE_GENDER_DEEP_DIVE.md`](file:///f:/Thesis/team_topic_analysis/BANGLA_HANDWRITING_AGE_GENDER_DEEP_DIVE.md).*

---

### 3.3 Nusaiba's Portfolio (from `Nusaiba.pdf`)

Nusaiba submitted 7 topics (with several alternative sub-proposals) focusing on document manipulation, task-aware image restoration, gesture recognition under occlusion, image retrieval, video retrieval, iris biometrics, and currency recognition.

- **Submitted Proposals:**
  1. *Topic 1:* Fine-Grained Localization of Digit and Text Manipulation in Smartphone-Captured Documents / Cross-Device Print-and-Scan Manipulation
  2. *Topic 2:* Task-Aware Image Restoration: Measuring the Trade-Off Between Perceptual Quality and Downstream Visual Recognition
  3. *Topic 3:* Robust Hand Gesture Recognition Under Partial Occlusion
  4. *Topic 4:* Robust Instance-Level Image Retrieval / Fine-Grained Image Retrieval for Small Surface Defects
  5. *Topic 5:* Video Retrieval for Rare Events / Robust Video Retrieval Under Blur & Poor Lighting
  6. *Topic 6:* Iris Recognition Under Image-Quality Degradation
  7. *Topic 7:* Currency and Banknote Recognition for Visually Impaired Users, On-Device

- **Top Shortlisted Candidates for Nusaiba:**
  - **N1 (Fine-Grained Localization of Document Manipulation — 80/100):** Directly targets the vulnerability of photographed financial documents to fine-grained tampering. Excellent data availability (DocTamper) and clear methodology (frequency-domain heads + segmentation).
  - **N2 (Task-Aware Image Restoration vs. Downstream Recognition — 79/100):** Evaluates the fundamental conflict between human perceptual quality (PSNR/SSIM/LPIPS) and machine perception (YOLOv11/Faster R-CNN mAP) on degraded real-world images (SIDD, corrupted COCO). Directly operationalizes an established open gap.
  - **N3 (Fine-Grained Surface Defect Retrieval — 73/100):** Metric learning on localized industrial surface defects (MVTec AD, NEU-DET) rather than generic object retrieval.
  - **N4 (Hand Gesture Recognition Under Partial Occlusion — 72/100):** MediaPipe landmark masking and CNN robustness under structured occlusions using public benchmarks (HaGRID).

*Detailed dossiers and scoring for Nusaiba's topics are in [`NUSAIBA_SHORTLIST_ANALYSIS.md`](file:///f:/Thesis/team_topic_analysis/NUSAIBA_SHORTLIST_ANALYSIS.md).*

---

## 4. Cross-Team Duplicates, Near-Duplicates, and Synergies

A critical finding of this audit is that several proposals across team members share identical scientific goals or complementary techniques. Rather than working in isolation or submitting competing proposals, the team can strategically merge these overlaps.

```
+---------------------------------------------------------------------------------------------------+
|                                  CROSS-TEAM SYNERGY MAP                                          |
+---------------------------------------------------------------------------------------------------+
|                                                                                                   |
|  [ Anika Topic 5 ] -----------------------------------------------------> [ Nusaiba Topic 1 ]      |
|  DocTamper Text Forgery Localization                                     Document Manipulation    |
|                                         \                             /                           |
|                                          \                           /                            |
|                                           V                         V                             |
|                                  +---------------------------------------+                        |
|                                  |   UNIFIED CANDIDATE: C1               |                        |
|                                  |   Robust Fine-Grained Document        |                        |
|                                  |   Manipulation Localization           |                        |
|                                  |   (Score: 81/100 | Top Joint Pick)    |                        |
|                                  +---------------------------------------+                        |
|                                                                                                   |
|  [ Anika Topics 1, 3, 8 ] ----------------------------------------------> [ Fahmid Topic 4 ]       |
|  Detector Disagreement, Real-World                                       Conflict-Aware Fusion,   |
|  Transformations, Abstention                                             Watermarks, Provenance   |
|                                         \                             /                           |
|                                          \                           /                            |
|                                           V                         V                             |
|                                  +---------------------------------------+                        |
|                                  |   UNIFIED CANDIDATE: C2               |                        |
|                                  |   Multi-Signal Image Authenticity     |                        |
|                                  |   Verification & Calibrated Abstention|                        |
|                                  |   (Score: 82/100 | Top Forensics Pick)|                        |
|                                  +---------------------------------------+                        |
|                                                                                                   |
|  [ Anika Topic 2 & 7 ] -------------------------------------------------> [ Fahmid Topic 5 ]       |
|  VLM Hallucination Prediction &                                          Medical VLM Spatial      |
|  Visual Grounding Verification                                           Grounding & Abstention   |
|                                                                                                   |
+---------------------------------------------------------------------------------------------------+
```

### Synergy Breakdown:

1. **Document Forgery Localization (`Anika 5` & `Nusaiba 1`) — EXACT DUPLICATE / PRIME SYNERGY:**
   - *Original Titles:* Anika's *"Can AI Detect Exactly Where a Document Has Been Forged?"* and Nusaiba's *"Fine-Grained Localization of Digit and Text Manipulation in Smartphone-Captured Documents"*.
   - *Analysis:* Both students independently selected document text manipulation as their priority. Both identify that whole-document classification is insufficient and that fine-grained character/word manipulation localization under perspective distortion, blur, and compression is the true open challenge. Both can build directly upon the CVPR 2023 **DocTamper** dataset and Document Tampering Detector (DTD) baseline.
   - *Recommendation:* **Merge into a single, high-impact joint thesis topic.** Anika can lead the frequency-domain feature extraction and compression robustness track; Nusaiba can lead the smartphone-capture distortion and cross-device evaluation track.

2. **AI-Generated Image Forensics & Uncertainty (`Anika 1, 3, 8` & `Fahmid 4`) — HIGH SYNERGY:**
   - *Original Titles:* Anika's *"Does an AI Image Detector Know When It Should Say 'I'm Not Sure'?"* and *"Why Do AI Image Detectors Disagree With Each Other?"* vs. Fahmid's *"Conflict-Aware Image Authenticity Verification Using Detection, Watermarks, and Provenance"*.
   - *Analysis:* Anika focuses on detector-level epistemic uncertainty (model disagreement and selective prediction), while Fahmid expands this into multi-modal evidence fusion (combining pixel detectors, invisible watermarks, and C2PA metadata).
   - *Recommendation:* **Combine into a premier Trustworthy CV / Digital Forensics project.** Fahmid's evidence fusion mathematical framework (conformal prediction / Dempster-Shafer theory) provides the exact theoretical backbone needed to make Anika's selective prediction and detector disagreement publishable.

3. **VLM Visual Grounding and Hallucination (`Anika 2 & 7` & `Fahmid 5`):**
   - *Original Titles:* Anika's *"Can Hallucinations Be Predicted Before a Vision-Language Model Answers?"* vs. Fahmid's *"Spatial Grounding and Selective Abstention for Medical VQA"*.
   - *Analysis:* Both address the core limitation of Vision-Language Models relying on language priors rather than visual evidence. Anika approaches it via early-token uncertainty, while Fahmid grounds it in medical scans with counterfactual region masking.
   - *Recommendation:* If the team prefers VLMs, keep Fahmid's focus on general/biomedical visual grounding and combine it with Anika's early-warning logit metrics.

4. **Bengali AI-Text Forensics (`Fahmid 8`) vs. Bangla Handwriting Estimation (`Fahmid Brief`):**
   - Both are low-resource Bengali technologies.
   - *Analysis:* Topic 8 (human-edited AI text detection) is significantly stronger in feasibility, ethics, and data availability. It has a verified 2026 dataset (Mendeley Data, 4,008 paired samples) and requires zero ethics approvals. Topic 9 (handwriting demographic estimation) carries severe recruitment, ethics, and demographic confounding risks.

---

## 5. Dedicated Assessment: Bangla Handwriting Age & Gender Estimation

A thorough, independent audit of Fahmid's preferred topic was conducted, cross-referencing all 7 benchmark sources cited in the brief:
- *BanglaLekha-Isolated* (Data in Brief 2017, DOI: `10.1016/j.dib.2017.03.035`)
- *ICCCM 2020 Forensic Analysis* (Rahman et al., DOI: `10.1145/3411174.3411188`)
- *BanglaWriting* (Data in Brief 2021, DOI: `10.1016/j.dib.2020.106633`)
- *Singla et al. Survey* (Eng. Appl. AI 2024, DOI: `10.1016/j.engappai.2023.107432`)
- *BPS2025 Primary Script Dataset* (Data in Brief 2026, DOI: `10.1016/j.dib.2026.112700`)
- *BDSHWA Online Handwriting Dataset* (Mendeley Data 2026, `10.17632/99t9jhvksv.1`)
- *Ekush Multipurpose Database* (RTIP2R 2018, Springer CCIS 1037)

### Key Findings:
1. **The Broad Problem Is Not Novel:** Predicting age, gender, and geographic origin from offline Bangla handwriting characters was already executed by Rahman et al. (ICCCM 2020) on BanglaLekha-Isolated, and demographic metadata is already cataloged in Ekush (3,086 writers) and BPS2025 (500 children).
2. **The Gender Signal Risk:** In Rahman et al. (2020), gender classification accuracy was **55.8%**, which the authors noted is effectively close to random chance (50%). Static offline handwriting in Bangla lacks the dynamic stroke-velocity and pen-pressure signals present in online datasets like BDSHWA. If the thesis is pitched as an "accurate dual-task age and gender detector", it will likely fail.
3. **Severe Confounding:** In naive multi-institution data collection, age is almost perfectly collinear with school grade and institution. A model evaluated without cross-institutional held-out splits simply memorizes scanner background noise or institutional handwriting templates.
4. **Feasibility & Ethics Bottlenecks:** Collecting authentic handwriting from hundreds of participants across 3 institutions with formal ethics approval and parental consent for minors is a high-risk bottleneck for a 4–5 month undergraduate timeline.

### Strategic Verdict for Fahmid:
- **Score:** **72 / 100** (Conditional).
- **Recommendation:** Do not discard, but **refocus the scientific question away from an accuracy race**. Frame the thesis as an **empirical audit of demographic leakage, cross-institution domain generalization, and confound mitigation** in offline handwriting.
- **Go/No-Go Gate:** Enforce a hard Week-6 checkpoint: if institutional ethics approval and multi-site permissions are not granted by Week 6, immediately pivot to public datasets (Ekush + BanglaWriting + BPS2025) or switch to **Fahmid's top-scoring Topic F1 (Bengali AI-Text Span Detection — 82/100)** or **F2 (Image Authenticity Verification — 81/100)**.

*(See [`BANGLA_HANDWRITING_AGE_GENDER_DEEP_DIVE.md`](file:///f:/Thesis/team_topic_analysis/BANGLA_HANDWRITING_AGE_GENDER_DEEP_DIVE.md) for the exhaustive 10-point audit).*

---

## 6. Recommended Final 3 Proposals to Take to the Supervisor

To maximize defence success and graduate application impact, the team should present **three distinct, highly defensible candidate packages** spanning the supervisor's preferred domains:

```
+---------------------------------------------------------------------------------------------------+
|                        TOP 3 ADVISOR PITCH RECOMMENDATIONS                                       |
+---------------------------------------------------------------------------------------------------+
|                                                                                                   |
|  OPTION 1: THE FORENSIC COLLABORATION (Computer Vision & Document Forensics)                      |
|  "Fine-Grained Localization of Digital Tampering in Photographed Documents (DocTamper)"           |
|  - Proposers: Anika & Nusaiba (Joint Track)                                                       |
|  - Score: 81 / 100 | Evidence: High | Compute: Colab T4 | Dataset: DocTamper (170k images)        |
|  - Pitch: Solves character-level forgery detection in receipts/invoices under smartphone capture. |
|                                                                                                   |
|  OPTION 2: THE LOW-RESOURCE NLP FRONTIER (NLP & Large Language Models)                           |
|  "Span-Level Boundary Localization of Human-Edited AI Text in Low-Resource Bengali"               |
|  - Proposer: Fahmid (or Full Team NLP Track)                                                      |
|  - Score: 82 / 100 | Evidence: High | Compute: Colab T4 | Dataset: Mendeley 2026 (4,000 texts)    |
|  - Pitch: Moves beyond document-level AI detection to pinpoint exact human-AI edited boundaries.   |
|                                                                                                   |
|  OPTION 3: THE TRUSTWORTHY MULTI-MODAL AUDIT (Computer Vision & Trustworthy AI)                   |
|  "Conflict-Aware Image Authenticity Verification via Multi-Source Evidence Fusion"               |
|  - Proposers: Fahmid & Anika (Forensics Track)                                                    |
|  - Score: 81 / 100 | Evidence: High | Compute: Colab T4 / CPU | Dataset: GenImage + C2PA          |
|  - Pitch: Fuses pixel detectors, watermarks, and C2PA metadata with calibrated abstention.        |
|                                                                                                   |
|  RESERVE / CONDITIONAL OPTION: (Fahmid's Preferred Topic)                                         |
|  "Confound-Aware Age-Group Estimation and Leakage Auditing from Offline Bangla Handwriting"       |
|  - Proposer: Fahmid                                                                               |
|  - Score: 72 / 100 | Evidence: Moderate | Constraint: Hard Week-6 ethics gate                    |
|                                                                                                   |
+---------------------------------------------------------------------------------------------------+
```

### Scripted 2-Minute Pitch for Option 1 (Document Forgery):
> *"Sir, we have unified Anika's and Nusaiba's proposals into a single, high-impact Computer Vision and Document Forensics thesis: Fine-Grained Localization of Tampered Text in Photographed Documents. While whole-image forgery detection is common, pinpointing which specific numbers or characters were altered in receipts, invoices, and certificates under camera blur and perspective distortion remains an open challenge. Using the CVPR 2023 DocTamper benchmark, our contribution is a lightweight dual-stream architecture combining spatial attention with frequency-domain DCT analysis to detect tampering at the character level, designed specifically to run within our Colab T4 budget."*

### Scripted 2-Minute Pitch for Option 2 (Bengali AI-Text Spans):
> *"Sir, Fahmid's top proposal targets the frontier of NLP and LLM integrity for low-resource languages: Span-Level Boundary Localization of Human-Edited AI Text in Bengali. Existing tools only classify entire documents, failing completely when a human writer polishes AI text or uses an LLM to rewrite specific paragraphs. Using a newly released 2026 benchmark of 4,000 paired texts on Mendeley Data, we will fine-tune token-level sequence labelers on BanglaBERT to locate the exact boundaries where human writing transitions into AI generation, evaluating robustness against unseen LLM generator families."*

---

## 7. Actionable Next Steps for the Team

1. **Review Detailed Dossiers:** Each member should inspect their individual analysis file:
   - Anika: [`ANIKA_SHORTLIST_ANALYSIS.md`](file:///f:/Thesis/team_topic_analysis/ANIKA_SHORTLIST_ANALYSIS.md)
   - Fahmid: [`FAHMID_SHORTLIST_ANALYSIS.md`](file:///f:/Thesis/team_topic_analysis/FAHMID_SHORTLIST_ANALYSIS.md)
   - Nusaiba: [`NUSAIBA_SHORTLIST_ANALYSIS.md`](file:///f:/Thesis/team_topic_analysis/NUSAIBA_SHORTLIST_ANALYSIS.md)
2. **Review the Handwriting Audit:** Fahmid must review [`BANGLA_HANDWRITING_AGE_GENDER_DEEP_DIVE.md`](file:///f:/Thesis/team_topic_analysis/BANGLA_HANDWRITING_AGE_GENDER_DEEP_DIVE.md) to understand the strict methodological reframing required if pursuing that direction.
3. **Select Joint vs. Individual Trajectories:** Decide whether to pitch **Option 1 (Joint DocTamper)**, **Option 2 (Bengali AI-Text)**, or **Option 3 (Image Authenticity Fusion)** to the supervisor during the upcoming meeting.
4. **Prepare Pre-Defence Harvester (Week 1–4):** Immediately verify environment dependencies and download target benchmarks (`DocTamper` or `9gffsw9mjy`) to lock in the baseline before Week 8.

