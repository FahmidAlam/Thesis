# THESIS RESEARCH MASTER: UNDERGRADUATE CSE RESEARCH SYSTEM

**Document Type:** Master Research Blueprint, Supervisor Mandate Synthesis, and Workspace Provenance Archive  
**Academic Level:** Undergraduate Final-Year Thesis (B.Sc. in Computer Science and Engineering)  
**Execution Window:** 16-20 core weeks (approximately four to five months), with baseline output targeted by week 8 before the Month-3 pre-defence; actual departmental dates remain to be confirmed.  
**Institutional Context:** Department of Computer Science & Engineering, Leading University, Bangladesh  
**Status:** Active Canonical Source of Truth  
**Last Updated:** 24 October 2026  

**Current selection decision:** The scientific-contribution reset of 24 October 2026 supersedes the earlier scores and ranking. Ten substantive candidate plans remain: T03, N11, T07, T02, T01, N15, N12, T06, N13 and N14. Five existing directions are strengthened; N11-N14 are four new task families and N15 reopens SQL with a different central question. The provisional recommendations are grammar-aware extraction confidence (T03), distinguishing class-prior change from collapse in adaptation resets (N11), and person-mask selection for identity-preserving pose (T07). T03 has Better supported evidence for its research path; nine candidates remain Conditional. No untested intervention is certified novel or effective. One thesis, three coordinated students, 16-20 core weeks and CPU/free T4 with no paid APIs. Engineering correctness is baseline zero; each topic must establish a consequential mechanism or validated decision/remedy beyond it. No dataset/model download or experiment has run. Rights/comparator/runtime gates remain explicit, including PubTabNet terms discrepancies and ETH3D access. Read THESIS_TOPICS_SIMPLE_GUIDE.md and THESIS_TOPIC_SHORTLIST.md, then the evidence, methods, advisor and audit documents. Earlier source/decision provenance is preserved; original-list, anomaly S1, flood and protein exclusions remain. No journal quartile is verified.

---

## 1. Executive Context and Research Environment

This document serves as the master source of truth and administrative record for our undergraduate Computer Science and Engineering (CSE) final-year thesis discovery project.

The latest planning instruction targets approximately eight weeks for proposal and baseline preparation and four to five months for thesis completion. Confirm actual departmental dates with the supervisor. The documented **Month-3 Pre-Defence Review** remains a latest baseline checkpoint. The intended review evidence includes:
1. A formally validated, defensible research gap.
2. A reproducible experimental pipeline or baseline simulation harness.
3. Preliminary empirical results reproduced on verified public datasets.
4. Measurable baselines proving that the central hypothesis is testable within student compute limits.

### Operational Hardware & Budget Constraints
All candidate research must be achievable without external grant funding or commercial GPU compute. The non-negotiable operational envelope comprises:
- Personal student hardware: Standard laptop (8?16 GB RAM, multi-core CPU, optional entry-level consumer GPU).
- Free-tier cloud computing: Google Colab (NVIDIA T4 with 15?16 GB VRAM, occasional L4 access) and Kaggle Kernels (dual T4 GPUs, 30 hours/week allocation).
- Zero paid API dependencies: Methodologies relying on paid proprietary LLM APIs (e.g., thousands of dollars in GPT-4 / Claude API tokens) are structurally inadmissible.
- Zero clinical or physical procurement dependencies: No requirement for physical microcontroller shipments, wet-lab biological assays, or multi-month hospital Institutional Review Board (IRB) patient data approvals.

---

## 2. Supervisor Mandate and Non-Negotiable Priorities

### 2.1 Formal Rejection of the ESM-2 Protein-AI Direction
In previous discovery cycles (documented in early October 2026 drafts), substantial effort was invested in exploring Protein Language Models?specifically Meta AI's `ESM-2` for drug?target affinity (DTA) prediction and pretraining leakage auditing.

**Our supervisor explicitly rejected the ESM-2 protein-AI thesis direction.**

**Mandate:** Do not treat ESM-2, protein language models, peptide design, or bioinformatics data leakage auditing as our current thesis direction. This direction is formally closed and archived. The supervisor?s guidance firmly steers our research toward core, mainstream Computer Science and Engineering disciplines where departmental faculty expertise, publication pipelines, and examination committees are concentrated.

### 2.2 Priority Research Domains
The supervisor established four highest-priority domains:
1. **Computer Vision (CV)**
2. **Image Processing (IP)**
3. **Natural Language Processing (NLP)**
4. **Large Language Models (LLMs)**

Combining these core domains with one another (e.g., Vision-Language Models, Multimodal DocVQA, Task-Driven Low-Light Restoration for Object Detection) or interfacing them with high-impact application sectors is strongly encouraged, **provided the combination carries an authentic, defensible technical CSE contribution**.

Potential application sectors include:
- Bangla and low-resource Indic language technologies
- Document AI and optical document understanding
- Accessibility and assistive interfaces
- Educational AI and reasoning calibration
- Healthcare informatics (using strictly public, un-gated benchmarks)
- Misinformation forensics and synthetic media detection
- Multimodal and mobile agentic systems

### 2.3 Elimination of "Toy Project" Boilerplate
A central priority from our supervisor is steering clear of the "Toy Project Trap." Final-year CSE defence committees routinely reject superficial engineering projects, including:
- Generic object detection: Training YOLOv8/YOLOv11 on custom web-scraped images (e.g., potholes, garbage, traffic signs) without novel algorithmic contributions.
- Trivial fine-tuning: Applying LoRA to Llama-3 or Mistral on a local news sentiment dataset without scientific probing or mechanistic insight.
- RAG app wrappers: Building a standard LangChain/LlamaIndex vector retrieval chatbot over institutional PDFs.
- Standard image filtering: Applying canned OpenCV or diffusion filters to photos without analyzing task-level perception trade-offs.

A defensible CSE research thesis must formulate:
1. A **falsifiable scientific hypothesis** exploring *why* an architecture fails, *how* internal mechanisms behave, or *where* trade-offs emerge.
2. **Methodological rigor** with controlled baselines, ablation studies, and statistical significance testing.
3. Guaranteed viability for the Month-3 Pre-Defence.

---

## 3. Synthesis of the Historical Research Trajectory

The thesis discovery process followed three distinct evolutionary phases:

```
[Phase A: Broad CSE Survey (Oct 2, 2026)]
   ? 18 Diverse CSE Subfields (PQC, Forensics, ZK-Rollups, Carbon-Aware, Vector DB, FHIR NLP, etc.)
   ?
[Phase B: Four-Topic Shortlist & Audit (Oct 6?15, 2026)]
   ? Topic 1: ESM-2 DTA Leakage (Bioinformatics/ML)
   ? Topic 2: SAR Flood Mapping & OSMnx (Remote Sensing/CV)
   ? Topic 3: Carbon/Tariff/Outage Scheduling (Systems/SimPy)
   ? Topic 5: Vector DB & Filtered ANNS (Databases/C++)
   ?  [SUPERVISOR INTERVENTION & DIRECTION PIVOT]
   ?  Supervisor rejects ESM-2 direction; mandates CV, Image Processing, NLP, and LLM focus.
   ?
[Phase C: Mainstream AI Re-Discovery (Oct 18, 2026)]
   ? 16 High-Novelty Candidates organized across 4 Clusters (VLM, CV/IP, LLM Reliability, NLP)
   ?
[Current Phase: Unified Cross-Platform System (Oct 21, 2026)]
   ? Superseded 5-to-8 candidate shortlist; current task selects 15 new directions using it as exclusions,
   ? portable multi-agent skill architecture (.agents / .claude), and lean tooling matrix.
```

---

## 4. Audit of Previously Explored Candidates & Disposition

| Previous Topic | Domain | Original Status | Literature Audit & Supervisor Outcome | Final Disposition |
| :--- | :--- | :--- | :--- | :--- |
| **Topic 1: ESM-2 Pretraining Leakage in DTA** | Bio-ML / PLMs | Ranked #1 in early drafts | **Supervisor explicitly rejected this bio-AI direction.** Furthermore, literature audit showed the "seen vs. unseen" kinase split was mathematically flawed because UniRef50 clusters all UniProt sequences at 50% identity. | **Formally Rejected & Archived.** Preserved in `archive/original_research/` as historical background. |
| **Topic 2: Terrain-Aware SAR Flood Distillation** | Remote Sensing / CV | Shortlisted | RQ1 (comparing SAR-only vs. Optical-distilled on Sen1Floods11) was **exhaustively preempted by Phunjanna et al. (arXiv:2608.30895, Aug 31, 2026)**. A hallucinated citation (`Tan et al., Oct 2026`) was audited and purged. Small 512?512 chips disconnect road networks. | **Pivoted.** Pixel-level flood mapping dropped; retained only if reframed as graph-level road network reachability error propagation. |
| **Topic 3: Carbon- & Outage-Aware Batch Scheduling** | Distributed Systems | Shortlisted | Generic trace replay crowded by *CarbonScaler* (SIGMETRICS '24), *GAIA* (ASPLOS '24), and *SPADE* (OSDI '26). Outside the supervisor's core CV/NLP domain preference. | **Archived.** Viable systems fallback, but deprioritized in favor of supervisor's core AI mandate. |
| **Topic 4 / Area 10: Clinical NLP & FHIR for Bangla** | Healthcare NLP | Longlisted | Required clinical entity extraction from doctor notes. High data-validation and ethics risk: synthetic clinical text without licensed MBBS double-annotation is routinely rejected by clinical informatics venues (JAMIA, JMIR). | **Deprioritized / High Risk.** Preserved as reference for low-resource NLP methods. |
| **Topic 5 / Area 8: Filtered Vector Search (ANNS)** | Databases / Systems | Shortlisted | Generic HNSW vs. IVF-PQ benchmarking was **substantially duplicated** by the creators of *RaBitQ* (SIGMOD '24, VLDB '26) and 2025?2026 ANNS surveys. C++ engineering burden too heavy for short timeline. | **Archived.** Not viable without extensive low-level systems rewrites. |

---

## 5. Historical Landscape Notes ? Superseded, Excluded as Topic Templates

The following notes explain the prior discovery cycle. Their open-gap and numerical assertions have not all been verified, and none licenses recycling these directions into the new shortlist.

### 5.1 Computer Vision & Modern Image Processing
- **Paradigm Shift:** The field has transitioned from training convolutional detectors from scratch to fine-tuning foundation backbones (e.g., `DINOv2`, `SigLIP`, `SAM-2`, `YOLOv11`).
- **Open Gap:** **Task-Driven Restoration vs. Human Perception.** Most low-level image processing models (Retinexformer, Zero-DCE) optimize for human visual metrics (PSNR, SSIM, LPIPS), which frequently introduce oversmoothing or edge artifacts that degrade downstream computer vision models (object detection, tracking, segmentation). Joint task-driven restoration represents an urgent, open challenge.
- **Forensic Challenges:** Diffusion models (Midjourney, Flux, Stable Diffusion 3) produce photorealistic fakes. While detectors achieve 98% AUROC on uncompressed images, aggressive social media re-compression (JPEG $Q < 50$, WebP) wipes out high-frequency forensic noise. Learning compression-invariant structural artifacts remains an active research front.

### 5.2 Large Language Models & Reasoning
- **Mechanistic Interpretability:** Rather than treating LLMs as promptable black boxes, modern research examines internal representations via activation patching and logit lens techniques (`TransformerLens`).
- **Knowledge Conflicts in RAG:** When retrieved external context directly contradicts pre-trained parametric memory, models exhibit erratic behavior (either stubbornly clinging to memory hallucinations or gullibly accepting poisoned context). Mechanistic layer localization of this conflict is an open frontier.
- **Quantization Degradation:** Aggressive 4-bit and 2-bit quantization (AWQ, GPTQ) reduces memory footprints but distorts internal confidence calibration and representation geometry, causing models to hallucinate with high confidence.
- **Test-Time Compute & Overthinking:** Reasoning models (DeepSeek-R1-Distill, QwQ) spend test-time tokens exploring thoughts. While effective in math/code, extended reasoning on commonsense and linguistic ambiguity tasks frequently triggers "overthinking failure" where correct initial hypotheses are abandoned.

### 5.3 Natural Language Processing & Low-Resource Languages
- **Calibrated Abstention:** Teaching models to recognize their own knowledge boundaries and output "I don't know" rather than hallucinating is critical. Mathematical guarantees via Conformal Risk Control offer rigorous error bounds without full retraining.
- **Indic & Bangla Code-Mixed Dynamics:** South Asian digital communication relies heavily on Romanized Bangla ("Banglish"). Tokenizers exhibit severe tokenization explosion (fertility $> 3.5\times$), diluting cross-attention and inducing intermediate semantic drift between Romanized text and native script.
- **Evaluation Bias in LLM Judges:** Automated evaluation using LLMs as judges suffers from severe verbosity bias and omission blindness, failing to penalize missing factual claims if the output is lengthy and fluent.

---

## 6. Provenance of Evidence & Epistemic Standards

To uphold strict research integrity, all claims, benchmarks, and citations in this workspace are held to rigorous epistemic standards:

1. **No Fabricated Citations:** Never invent a citation, author, DOI, or conference venue. Every paper cited must correspond to a verified publication in peer-reviewed proceedings (e.g., CVPR, ICCV, ECCV, NeurIPS, ICML, ICLR, ACL, EMNLP, NAACL, TACL, Science, Nature Communications) or a verifiable arXiv preprint.
2. **Purging of Hallucinated Citations:** In early AI exploration, an unverified paper (*"Tan et al., Journal of Hydrology, Oct 2026"*) was flagged during literature review and permanently purged from active materials.
3. **Primary Source Grounding:** Claims regarding model architectures (`Qwen2-VL`, `SAM-2`, `DINOv2`, `Llama-3.2`), datasets (`POPE`, `ExDark`, `GenImage`, `AmbiQA`), and baselines must be grounded in primary author documentation and verified experimental codebases.
4. **Distinction between Evidence and Hypotheses:** Unproven assumptions and speculative proposals are explicitly labeled as hypotheses ($H_1$) or unvalidated leads, never as verified findings.
5. **No AI Consensus as Fact:** The fact that multiple commercial AI engines (ChatGPT, Gemini, Perplexity) suggest a topic or cite a gap does not constitute academic evidence. Only primary scholarly literature confirms a gap.

---

## 7. Open Methodological Issues and Pre-Defence Requirements

To pass the Month-3 Pre-Defence review, any selected candidate must establish the following pipeline before the end of Month 3:
1. **Dataset Ingestion & Split Protocol:** Public dataset downloaded, verified, and split with deterministic random seeds.
2. **Reproduced SOTA Baseline:** At least one published baseline model evaluated on the clean dataset, reproducing reported literature numbers within reasonable statistical error.
3. **Failure Boundary Characterization:** Quantitative evidence demonstrating where the baseline fails under stress (e.g., optical degradation, compression, knowledge conflict, out-of-distribution shift).
4. **Preliminary Intervention:** A working prototype of the proposed intervention (e.g., visual contrastive decoding, feature-preservation loss, linear probe, conformal filter) showing initial improvement over baseline.

---

## Appendix: Source-File Mapping and Archival Provenance

All original research documents, exploratory notes, and historical files have been cataloged and safely preserved in `archive/original_research/`. No original evidence has been deleted.

```
archive/original_research/
??? exploratory_reports/         # Preserved exploratory Markdown reports
??? historical_pdfs/             # Preserved proposal PDFs and slide summaries
??? chatgpt/                     # Early ChatGPT exploration sessions (Oct 6?10)
??? final/                       # Comprehensive evaluation drafts (Oct 15)
??? Gemini/                      # Early Gemini analysis sessions (Oct 6)
??? perplexity/                  # Early Perplexity landscape checks (Oct 6)
```

### Detailed Inventory of Preserved Documents

| Original File Name | Preserved Archive Path | Original Date | Size | Content Summary & Disposition |
| :--- | :--- | :--- | :--- | :--- |
| `CV_NLP_LLM_Thesis_Topics_Discovery.md` | `archive/original_research/exploratory_reports/` | Oct 18, 2026 | 67.9 KB | 16 candidate topics across CV, IP, LLM, and NLP. Canonical foundation for `THESIS_TOPIC_SHORTLIST.md`. |
| `Shortlisted_CSE_Thesis_Topics_Review.md` | `archive/original_research/exploratory_reports/` | Oct 15, 2026 | 52.2 KB | Detailed 4-topic review (ESM-2, SAR Flood, Carbon, Vector DB). Source for historical audit. |
| `CSE_Thesis_Discovery_Report.md` | `archive/original_research/exploratory_reports/` | Oct 15, 2026 | 122.7 KB | Broad 24-candidate CSE discovery report across systems, AI, and IoT. |
| `thesis_research_feasibility_and_novelty_analysis.md` | `archive/original_research/exploratory_reports/` | Oct 15, 2026 | 133.8 KB | Extensive feasibility and hardware analysis for early candidates. |
| `CSE_Thesis_Research_Areas_Guide.md` | `archive/original_research/exploratory_reports/` | Oct 2, 2026 | 94.3 KB | Foundational guide covering 18 CSE research areas. |
| `Advisor_Quick_Explanation_Notes_Topic_1_and_2.md` | `archive/original_research/exploratory_reports/` | Oct 11, 2026 | 7.2 KB | Briefing notes for Topic 1 (ESM-2) and Topic 2 (SAR flood). |
| `Thesis_Proposal_Directions_4_and_5.md` | `archive/original_research/exploratory_reports/` | Oct 11, 2026 | 13.3 KB | Early proposal drafts for Directions 4 (ESM-2) and 5 (SAR flood). |
| `topic_candidates_literature_corrected.md` | `archive/original_research/exploratory_reports/` | Oct 11, 2026 | 9.9 KB | Literature corrections purging hallucinated SAR references. |
| `final_thesis_shortlist.md` | `archive/original_research/exploratory_reports/` | Oct 10, 2026 | 89.1 KB | Intermediate synthesis of top thesis options. |
| `expanded_cse_thesis_shortlist.md` | `archive/original_research/exploratory_reports/` | Oct 10, 2026 | 123.4 KB | Expanded topic shortlist from multi-engine synthesis. |
| `emerging_cse_research_landscape.md` | `archive/original_research/exploratory_reports/` | Oct 10, 2026 | 115.4 KB | Broad survey of emerging CSE paradigms. |
| `emerging_cse_research_gaps.md` | `archive/original_research/exploratory_reports/` | Oct 10, 2026 | 42.9 KB | Preliminary gap identification across systems and AI. |
| `expanded_cse_research_landscape.md` | `archive/original_research/exploratory_reports/` | Oct 10, 2026 | 98.6 KB | Additional landscape expansion notes. |
| `expanded_cse_research_gaps.md` | `archive/original_research/exploratory_reports/` | Oct 10, 2026 | 43.4 KB | Gap validation notes. |
| `expanded_cse_final_recommendation.md` | `archive/original_research/exploratory_reports/` | Oct 10, 2026 | 26.0 KB | Early recommendation draft. |
| `final_thesis_direction.md` | `archive/original_research/exploratory_reports/` | Oct 10, 2026 | 39.7 KB | Early direction selection rationale. |
| `thesis_candidate_validation.md` | `archive/original_research/exploratory_reports/` | Oct 10, 2026 | 38.1 KB | Multi-metric validation table. |
| `thesis_shortlist_defence_rationale.md` | `archive/original_research/exploratory_reports/` | Oct 10, 2026 | 42.0 KB | Defence questions and committee defense strategy. |
| `existing_research_reports_synthesis.md` | `archive/original_research/exploratory_reports/` | Oct 10, 2026 | 25.2 KB | Cross-model consensus and divergence analysis. |
| `previous_batch_topic_analysis.md` | `archive/original_research/exploratory_reports/` | Oct 10, 2026 | 33.7 KB | Analysis of historical senior batch theses. |
| `undergrad_thesis_topic_shortlist.md` | `archive/original_research/exploratory_reports/` | Oct 10, 2026 | 83.7 KB | Early undergraduate topic list. |
| `research_gap_validation.md` | `archive/original_research/exploratory_reports/` | Oct 7, 2026 | 33.5 KB | Detailed check of early gap hypotheses. |
| `Thesis_Comparison_Executive_Summary.md` | `archive/original_research/exploratory_reports/` | Oct 6, 2026 | 10.7 KB | Executive summary comparing early directions. |
| `report_comparison.md` | `archive/original_research/exploratory_reports/` | Oct 6, 2026 | 41.8 KB | Comparative analysis across ChatGPT, Gemini, Perplexity. |
| `final_thesis_recommendation.md` | `archive/original_research/exploratory_reports/` | Oct 6, 2026 | 32.4 KB | Initial recommendation notes. |
| `carbon.md` | `archive/original_research/exploratory_reports/` | Oct 15, 2026 | 4.3 KB | Brief scratch notes on carbon scheduling. |
| `comprehensive_cse_thesis_discovery_and_evaluation.md` | `archive/original_research/final/` | Oct 15, 2026 | 180.3 KB | Full longform synthesis of the 24-topic longlist. |
| `Anika's Thesis Candidates(7-12).pdf` | `archive/original_research/historical_pdfs/` | Oct 2, 2026 | 222.1 KB | Early 2-page brief on Clinical NLP (FHIR) and Vector DBs. |
| `thesis topics.pdf` | `archive/original_research/historical_pdfs/` | Oct 11, 2026 | 102.3 KB | 3-page proposal for ESM-2 Leakage and SAR Flood Mapping. |
| `topics for thesis.pdf` | `archive/original_research/historical_pdfs/` | Oct 11, 2026 | 124.1 KB | Companion PDF of topic proposals. |
| `CSE_Thesis_Discovery_Report.pdf` | `archive/original_research/historical_pdfs/` | Oct 15, 2026 | 1.3 MB | Compiled PDF of the 24-topic discovery report. |
| `CSE_Thesis_Research_Areas_Guide.pdf` | `archive/original_research/historical_pdfs/` | Oct 2, 2026 | 222.6 KB | Compiled PDF of the 18 research areas guide. |
| `Advisor_Quick_Explanation_Notes_Topic_1_and_2.pdf` | `archive/original_research/historical_pdfs/` | Oct 11, 2026 | 125.0 KB | Compiled advisor explanation notes. |
| `Thesis_Proposal_Directions_4_and_5.pdf` | `archive/original_research/historical_pdfs/` | Oct 11, 2026 | 101.7 KB | Compiled proposal for Directions 4 and 5. |
| `topic_candidates_literature_corrected.pdf` | `archive/original_research/historical_pdfs/` | Oct 11, 2026 | 101.4 KB | Compiled PDF of literature corrections. |
| `Thesis_Comparison_Executive_Summary.pdf` | `archive/original_research/historical_pdfs/` | Oct 6, 2026 | 12.9 KB | Executive summary PDF. |
| `cse_thesis_discovery_report_2026.pdf` | `archive/original_research/final/` | Oct 15, 2026 | 2.3 MB | Comprehensive final PDF report. |
| `Thesis_Research_Feasibility_and_Novelty_Analysis.pdf` | `archive/original_research/final/` | Oct 15, 2026 | 1.5 MB | Compiled PDF on feasibility analysis. |

### Preserved Active Build Scripts and Useful PDFs in Workspace Root
The following scripts and their target PDFs remain in the workspace root to ensure complete backward compatibility:
- `build_cv_nlp_pdf.py` (36.5 KB) $\rightarrow$ Generates `CV_ImageProcessing_LLM_NLP_Thesis_Topics.pdf` (24.4 KB).
- `build_pdf.py` (55.1 KB) $\rightarrow$ Generates `Shortlisted_CSE_Thesis_Topics_Review.pdf` (36.4 KB).

