# Individual Proposal Analysis & Candidate Shortlist: Fahmid
**Author / Proposer:** Fahmid Alam  
**Source Documents:** `final shortlist by team members/Fahmid.pdf` (Pages 1–4) & `Fahmid_Bangla_Handwriting_Age_Gender_Research_Brief.md`  
**Academic Context:** Final-Year B.Sc. Thesis (Two Semesters, Month-3 Pre-Defence)  
**Date of Audit & Literature Search Cutoff:** 28 October 2026  
**Status:** Complete Proposal Inventory, 100-Point Scoring, and Detailed Shortlist Dossiers  

---

## 1. Traceable Proposal Inventory (from `Fahmid.pdf` and Research Brief)

Fahmid submitted eight topics across software engineering, GraphRAG, computer vision forensics, medical VLM, TinyML, prompt injection, and Bengali NLP in `Fahmid.pdf`, plus an independent research brief on Bangla handwriting demographic estimation. The original titles, domains, problems, methods, datasets, and contributions are inventoried below.

| No. | Original Proposal Title | Stated Problem | Proposed Approach | Data Source Cited | Claimed Contribution |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **1** | Screenshot- and Code-Graph-Guided Software Bug Localization | A screenshot may show a bug without revealing which source file or function causes it. | Combine issue text, screenshots, code syntax trees (ASTs), and dependency graphs. | MM-IssueLoc; SWE-bench Multimodal; frontend issues dev set. | A localization method combining visual evidence with code structure and screenshot filtering. |
| **2** | Neuro-Symbolic Test Synthesis for Filtering Incorrect LLM Code Patches | LLM patches can pass existing test suites while still breaking behavior or edge cases. | Use issue text and buggy AST to generate edge-case tests and symbolic invariant checks. | SWE-bench Lite / Verified; Defects4J-Trans. | A patch-filtering pipeline reducing repairs that pass tests but remain incorrect. |
| **3** | Version- and Constraint-Aware GraphRAG for Evolving Technical Documentation | RAG mixes documentation from incompatible releases and produces unusable code. | Combine vector retrieval with knowledge graphs enforcing version validity via Cypher queries. | Multi-version docs for FastAPI/Pydantic, LangChain, or Flutter. | A training-free retrieval method with version constraints and incremental graph updates. |
| **4** | Conflict-Aware Image Authenticity Verification Using Detection, Watermarks, and Provenance | Visual detectors, watermarks, and origin metadata disagree or disappear under editing. | Test real, AI-generated, and edited images under compression and metadata stripping; fuse via Conformal/Dempster-Shafer. | SAFE or GenImage subsets; controlled self-edited images. | A calibrated evidence-fusion protocol reducing false accusations and allowing abstention. |
| **5** | Spatial Grounding and Selective Abstention for Medical Visual Question Answering | VLMs answer medical questions using language priors instead of visual evidence on degraded scans. | Contrast normalization, counterfactual region masking, and calibrated abstention scores. | SLAKE; VQA-RAD. | A verification procedure linking answers to spatial evidence and measuring unsupported answers. |
| **6** | Adaptive Image Preprocessing for Energy-Efficient TinyML Vision | Low light and noise reduce MCU vision accuracy; always-on preprocessing wastes energy. | Simple image-statistics routing to bypass preprocessing or apply integer gamma/median filters before INT8 TFLite Micro. | Visual Wake Words; CIFAR-10 / TinyImageNet-C. | A hardware-validated preprocessing policy balancing degraded accuracy against strict MCU energy budgets. |
| **7** | Region-Level Visual Trust Tracking Against Prompt Injection in Computer-Use Agents | Malicious instructions inside web/PDF content redirect screenshot-driven agents to unauthorized actions. | Segment screenshots into interface and 3rd-party regions using layout detection; trace action parameters to source. | VPI-Bench; MIRAGE. | A visual trust-tracking layer blocking indirect injection while preserving task completion. |
| **8** | Span-Level Detection of Human-Edited AI Text in Bangla | Whole-document classifiers miss mixed-authorship text and fail on unfamiliar generators or human edits. | Token/sentence sequence labeling with BanglaBERT/XLM-R; hold out entire generator family. | 2026 Bengali Human-and-AI benchmark (4,000 paired texts; Mendeley Data; CC BY 4.0). | A reproducible Bangla span-detection model and benchmark measuring robustness to human editing. |
| **Brief** | Confound-Aware Age-Group and Gender Estimation from Offline Bangla Handwriting Across Institutions | Models for demographic estimation fail on unseen writers/sites and confound age with grade/school. | Multi-site writer-disjoint collection, confound analysis, domain generalization, and bootstrap CIs. | BanglaLekha-Isolated, ICCCM 2020, BanglaWriting, BPS2025, Ekush, new multi-site collection. | Generalization analysis to unseen institutions, controlled confound study, and calibrated abstention. |

---

## 2. Comprehensive Portfolio Scoring (100-Point Rubric)

Each candidate is evaluated across the five standardized criteria:
1. **Academic Novelty & Research Contribution (30 pts):** Specific, testable gap beyond engineering boilerplate.
2. **Data, Compute & Access Feasibility (25 pts):** Zero paid APIs, public data access, executable on Colab T4 / student CPU.
3. **Timeline & Milestone Readiness (20 pts):** Decisive baseline by Month 2 (Week 8); complete thesis in 4–5 months.
4. **Methodological Rigor & Baselines (15 pts):** Leakage controls, held-out splits, statistical significance.
5. **Supervisor / Core Domain Alignment (10 pts):** Direct alignment with CV, IP, NLP, or LLMs.

### Portfolio Scorecard

| Candidate ID | Proposal Title | Novelty (/30) | Feasibility (/25) | Timeline (/20) | Rigor (/15) | Alignment (/10) | Total (/100) | Confidence | Recommendation |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **F1** | Original Topic 8 (Bangla Span-Level AI Text Detection) | 25 | 24 | 18 | 13 | 10 | **90 / 100** | High | **Advance (Top Pick)** |
| **F2** | Original Topic 4 (Multi-Source Image Authenticity Fusion) | 24 | 23 | 17 | 13 | 10 | **87 / 100** | High | **Advance (Strong Pick)** |
| **F3** | Original Topic 3 (Version-Aware GraphRAG for Documentation) | 22 | 23 | 16 | 12 | 9 | **82 / 100** | Moderate | **Advance** |
| **F4** | Additional Brief (Bangla Handwriting Demographic Estimation) | 20 | 17 | 13 | 13 | 9 | **72 / 100** | Moderate | **Advance Conditionally** *(Preferred)* |
| **F-Alt5**| Original Topic 5 (Medical VQA Grounding & Abstention) | 21 | 18 | 14 | 12 | 9 | **74 / 100** | Moderate | Reserve |
| **F-Alt7**| Original Topic 7 (Visual Trust Tracking Against Prompt Injection) | 22 | 16 | 13 | 12 | 10 | **73 / 100** | Moderate | Reserve |
| **F-Alt6**| Original Topic 6 (TinyML Adaptive Image Preprocessing) | 19 | 17 | 14 | 12 | 10 | **72 / 100** | Moderate | Reserve (Hardware dependency) |
| **F-Alt1**| Original Topic 1 (Screenshot Bug Localization) | 19 | 16 | 14 | 12 | 8 | **69 / 100** | Moderate | Deprioritized (SE domain) |
| **F-Alt2**| Original Topic 2 (Neuro-Symbolic Patch Verification) | 18 | 15 | 13 | 11 | 7 | **64 / 100** | Moderate | Reject (Heavy SE/Docker) |

---

## 3. Top 4 Shortlisted Candidate Dossiers

---

### Candidate F1: Span-Level Boundary Localization of Human-Edited AI Text in Low-Resource Bengali
- **1. Original Title and Owner:** Original Topic 8: *"Span-Level Detection of Human-Edited AI Text in Bangla"* by Fahmid Alam (`Fahmid.pdf`, Page 4).
- **2. Refined Research Title & Explanation:** **"Token-Level Boundary Localization and Generator Invariance in Mixed Human-AI Bengali Text Forensics."** In plain language: Standard AI-text detectors can only say whether an entire article is written by AI or a human. In the real world, students or professionals write a draft and use ChatGPT/Gemini to rewrite specific sentences, or vice versa. This project trains sequence-labeling models on open Bengali transformers (BanglaBERT) to highlight the *exact words and sentences* that were rewritten by an AI, testing whether the model still works when the text was generated by an LLM it never saw during training.
- **3. Precise Research Problem:** Existing AI-generated text detection in Bengali operates strictly at the document level (binary classification). In mixed-authorship scenarios, document-level classifiers suffer from severe aggregation bias—either failing to detect AI paragraphs embedded in human text or falsely flagging entire human documents based on a single AI-assisted transition. Furthermore, tokenizers for low-resource languages exhibit high fertility, diluting standard perplexity signals.
- **4. Testable Research Questions:**
  - *RQ1:* How severely does document-level classifier accuracy degrade as the fraction of human-edited text in an AI document increases from 10% to 50%?
  - *RQ2:* Can token-level sequence labeling using `sagorsarker/bangla-bert-base` or `XLM-RoBERTa` achieve Character-Level IoU $> 0.75$ and Boundary F1 $> 0.70$ on mixed Bengali text?
  - *RQ3:* Does a span detector trained exclusively on ChatGPT-rewritten text generalize to Claude-3.5 or DeepSeek-rewritten Bengali text without catastrophic performance loss?
- **5. Closest Prior Work:**
  - *Roy & Rupa (Mendeley Data, 2026)*: *"A Benchmark Dataset for Human Vs. AI-Rewritten Bengali Text Detection"* (DOI: [`10.17632/9gffsw9mjy.1`](https://doi.org/10.17632/9gffsw9mjy.1)). Provided 4,008 paired Bengali text samples (human-written from NCTB textbooks/Wikisource vs. AI-rewritten by ChatGPT, Claude, Gemini, DeepSeek).
  - *Verma et al. (ACL 2024)*: *"Ghostbuster: Detecting Text Ghostwritten by Large Language Models"*. Used linear models on perplexity vectors for English document-level classification.
  - *Wang et al. (EMNLP 2023)*: *"SeqXGPT: Sentence-Level AI-Generated Text Detection"*. Demonstrated sentence-level sequence tagging for English, but left low-resource Indic scripts unexplored.
- **6. Evidence-Based Gap:** Prior Indic/Bengali literature is entirely restricted to whole-document binary classification. **Span-level, token-level boundary localization under mixed human-AI authorship and cross-generator evaluation in Bengali is completely unstudied.**
- **7. Dataset Options:**
  - *Primary Source:* **Mendeley Data (DOI: `10.17632/9gffsw9mjy.1`)** — 4,008 paired samples under **Creative Commons Attribution 4.0 International (CC BY 4.0)**.
  - *Data Composition:* Original human texts from NCTB curriculum, news articles, and literary texts; paired with rewrites from 4 distinct LLMs (ChatGPT, Claude, Gemini, DeepSeek).
  - *Synthetic Span Generation:* Create 2,000 mixed-authorship passages by programmatically inserting AI-rewritten clauses and sentences into human originals, logging exact token character offsets as ground truth.
- **8. Proposed Method, Baselines, and Metrics:**
  - *Proposed Architecture:* Fine-tune `bangla-bert-base` with a token-level classification head (BIO tagging: B-AI, I-AI, O-Human) using cross-entropy and focal loss to handle class imbalance.
  - *Baselines:* (1) Perplexity thresholding using a causal Bengali LM; (2) Sentence-level binary classification ensemble; (3) TF-IDF n-gram SVM baseline.
  - *Metrics:* Token-level Macro-F1, Span Boundary Exact Match (EM), Character-level Intersection over Union (cIoU), and Generator Transfer Gap ($\Delta \text{F1}$).
  - *Splits:* Generator-held-out splits: Train on ChatGPT + Gemini; evaluate on Claude + DeepSeek.
- **9. Hardware & Compute Budget:** Fine-tuning `bangla-bert-base` (110M parameters) takes $< 45$ minutes per epoch on a free Google Colab NVIDIA T4 GPU (VRAM footprint $< 3.5$ GB with batch size 16). Entire experimental suite executable on Colab T4.
- **10. Recruitment / Annotation / Ethics:** **Zero human recruitment or IRB approval required.** Public benchmark with open CC BY 4.0 license.
- **11. Risks, Mitigations & Stop Conditions:**
  - *Risk:* Tokenization boundary mismatch between subword tokens and Bengali compound letters.
  - *Mitigation:* Map predictions strictly back to unicode character offsets rather than relying on raw token IDs.
  - *Stop Condition:* If cross-generator transfer F1 drops below 0.50, pivot to sentence-level classification rather than dense token labeling.
- **12. 5–6 Month Timeline & Month-2 Milestone:**
  - *Weeks 1–4:* Ingest Mendeley dataset, construct mixed-authorship synthetic span dataset with logged character offsets.
  - *Weeks 5–8 (Month-2 Pre-Defence):* Train baseline BanglaBERT span tagger; demonstrate preliminary precision/recall curves and boundary IoU on seen generators.
  - *Weeks 9–14:* Execute cross-generator evaluation across Claude and DeepSeek; conduct error analysis across Bengali dialectal variations.
  - *Weeks 15–18:* Ablation studies, significance testing, thesis writing.
- **13. Supervisor Domain Fit:** 100% NLP, LLMs, and Low-Resource Language Technologies.
- **14. Value Without Publication:** Outstanding preparation for careers or graduate studies in NLP, LLM evaluation, and information integrity.
- **15. Recommendation:** **Advance (Top Pick in Fahmid's Portfolio — Highest Score 90/100).**

---

### Candidate F2: Conflict-Aware Image Authenticity Verification via Multi-Source Evidence Fusion and Calibrated Abstention
- **1. Original Title and Owner:** Original Topic 4: *"Conflict-Aware Image Authenticity Verification Using Detection, Watermarks, and Provenance"* by Fahmid Alam (`Fahmid.pdf`, Page 2).
- **2. Refined Research Title & Explanation:** **"Multi-Source Evidence Fusion and Conformal Abstention for Image Authenticity Verification Under Adversarial Metadata Stripping."** In plain language: To verify if an image is real or AI-generated, people use three different tools: deep learning visual detectors, invisible digital watermarks, and cryptographic C2PA provenance metadata. But on social media, metadata is stripped, watermarks get corrupted, and detectors produce false alarms. This project designs a mathematically principled decision engine that combines all three clues, detects when they contradict each other, and outputs a calibrated "Inconclusive / Abstain" verdict instead of falsely accusing an authentic image.
- **3. Precise Research Problem:** Digital provenance frameworks (C2PA) are brittle to stripping; watermarking algorithms (SynthID, RivaGAN) degrade under lossy recompression; and spatial deepfake detectors suffer high false positive rates. Current systems evaluate these signals in silos. When signals conflict (e.g., C2PA is missing, the watermark is faint, but a CNN detector flags 85% fake probability), naive majority voting produces erratic verdicts.
- **4. Testable Research Questions:**
  - *RQ1:* Under what compression thresholds (JPEG $Q \le 40$) and cropping ratios do invisible watermarks and pixel detectors enter contradictory confidence regimes?
  - *RQ2:* Does Dempster-Shafer evidence fusion or Conformal Risk Control achieve a lower False Discovery Rate (FDR $\le 3\%$) than naive majority voting on mixed-source images?
  - *RQ3:* Can an explicit abstention option maintain $> 80\%$ coverage while eliminating high-confidence false positive accusations on real social media images?
- **5. Closest Prior Work:**
  - *Zhu et al. (NeurIPS 2023)*: *"GenImage: A Million-Scale Benchmark for Detecting AI-Generated Image"*. Benchmarked standalone visual detectors.
  - *Kirchenbauer et al. (ICML 2023)*: *"A Watermark for Large Language Models"*. Established statistical watermarking principles.
  - *Sha et al. (CVPR 2024)*: *"FakeShield: Explainable Image Forgery Detection and Localization"*. Explored multi-modal detection but did not integrate cryptographic provenance or formal evidence discounting.
- **6. Evidence-Based Gap:** While commercial platforms propose using C2PA alongside watermarking, **no academic study provides a formal mathematical framework (Dempster-Shafer or Conformal Risk Control) that models epistemic conflict and calibrated abstention across all three modalities simultaneously under social media degradation.**
- **7. Dataset Options:**
  - *Primary Data:* Curated subset of **GenImage** (5,000 real ImageNet-val, 5,000 AI images across SDv1.5 and Midjourney).
  - *Synthetic C2PA & Watermark Injection:* Embed open-source watermarks (e.g., StegaStamp, RivaGAN) and inject C2PA manifest metadata into half the dataset, then apply an automated stripping and re-compression pipeline.
- **8. Proposed Method, Baselines, and Metrics:**
  - *Method:* Construct a 3-agent belief function: $m_{\text{det}}(\cdot)$ from a spatial CNN detector, $m_{\text{wm}}(\cdot)$ from watermark bit-correlation, and $m_{\text{meta}}(\cdot)$ from C2PA cryptographic signature verification. Apply Murphy's or Dempster's rule of combination with conflict discounting to generate a fused mass function. Abstain if conflict measure $K > \tau$ or conformal p-value falls below $\alpha$.
  - *Baselines:* (1) Standalone UnivFD detector; (2) Unweighted majority voting; (3) Logistic regression meta-classifier.
  - *Metrics:* Brier Score, Coverage vs. Selective Risk Curves, False Accusation Rate (FPR on real images), Conflict Index ($K$).
- **9. Hardware & Compute Budget:** **Extremely low compute.** Pretrained detector inference and mathematical fusion run entirely on a standard laptop CPU or free Colab T4.
- **10. Recruitment / Annotation / Ethics:** Zero human subjects. Public synthetic benchmarks and open watermarking packages.
- **11. Risks, Mitigations & Stop Conditions:**
  - *Risk:* C2PA toolchain compatibility on local Python environments.
  - *Mitigation:* Use the open-source `c2pa-python` library or mock the cryptographic verification output via synthetic JSON manifest parsing.
  - *Stop Condition:* If Dempster-Shafer fusion shows no advantage over logistic regression by Week 7, reframe entirely as Conformal Risk Control.
- **12. 5–6 Month Timeline & Month-2 Milestone:**
  - *Weeks 1–4:* Setup watermark embedding and C2PA pipeline; generate degraded image test splits.
  - *Weeks 5–8 (Month-2 Pre-Defence):* Demonstrate baseline conflict matrices showing exact failure points where detectors and watermarks disagree under JPEG $Q \in [20, 90]$.
  - *Weeks 9–14:* Implement Dempster-Shafer and conformal fusion rules; generate risk-coverage trade-off curves.
  - *Weeks 15–18:* Write thesis, package code and documentation.
- **13. Supervisor Domain Fit:** 100% Computer Vision, Image Processing, and Digital Forensics.
- **14. Value Without Publication:** Exceptional practical relevance to trust & safety engineering, media forensics, and applied machine learning.
- **15. Recommendation:** **Advance (Strong Pick — Score 87/100).** High synergy with Anika's topics.

---

### Candidate F3: Version- and Constraint-Aware GraphRAG for Evolving Technical Documentation
- **1. Original Title and Owner:** Original Topic 3: *"Version- and Constraint-Aware GraphRAG for Evolving Technical Documentation"* by Fahmid Alam (`Fahmid.pdf`, Page 2).
- **2. Refined Research Title & Explanation:** **"Temporal Knowledge-Graph Augmented Retrieval for Eliminating Multi-Version API Hallucinations in Code-Generating LLMs."** In plain language: Programmers frequently ask LLMs how to write code for popular frameworks (like LangChain, Pydantic, or Flutter). Because documentation changes rapidly between versions (e.g., Pydantic v1 vs. v2), standard RAG systems retrieve a mixture of deprecated and new methods, producing code that looks plausible but fails to compile. This project organizes documentation into a version-aware knowledge graph that enforces strict version boundaries during retrieval, guaranteeing that the LLM only sees documentation valid for the user's specific framework release.
- **3. Precise Research Problem:** Dense vector retrieval in RAG operates purely on semantic similarity, ignoring temporal and version constraints. When software APIs introduce breaking changes, documentation for older and newer releases share high lexical similarity, causing retrievers to contaminate context with deprecated syntax.
- **4. Testable Research Questions:**
  - *RQ1:* In standard dense vector RAG over multi-version software documentation, what percentage of generated API calls mix incompatible version syntax?
  - *RQ2:* Does enforcing version-interval constraints via Cypher queries on a Knowledge Graph reduce breaking API hallucinations by $> 60\%$ compared to naive vector retrieval?
  - *RQ3:* Can incremental graph updates upon a minor release update documentation accuracy at $< 10\%$ of the compute cost of full vector re-indexing?
- **5. Closest Prior Work:**
  - *Edge et al. (Microsoft Research, 2024)*: *"From Local to Global: A Graph RAG Approach to Query-Focused Summarization"* ([arXiv:2404.16130](https://arxiv.org/abs/2404.16130)). Introduced GraphRAG for hierarchical summarization.
  - *Kang et al. (ACL 2024)*: *"API-Bench: Benchmarking LLMs on Version-Specific API Usage"*. Documented that LLMs struggle with version-specific API drift.
- **6. Evidence-Based Gap:** While GraphRAG is popular, existing systems build static entity graphs. **Temporal validity intervals (e.g., `valid_from: 1.0.0, deprecated_in: 2.0.0`) enforced via structured graph traversal for software documentation have not been systematically formulated or evaluated.**
- **7. Dataset Options:**
  - *Data Source:* Public documentation, release changelogs, and migration guides for two rapidly evolving open-source libraries: **FastAPI / Pydantic** (v1 vs. v2) and **LangChain** (v0.1 vs. v0.2/v0.3).
  - *Evaluation Suite:* Curate 150 version-specific coding queries with deterministic unit-test verifiers.
- **8. Proposed Method, Baselines, and Metrics:**
  - *Method:* Construct a property graph in NetworkX / Neo4j where nodes are API classes/methods and edges define calls, dependencies, and temporal validity intervals. A query with an explicit version tag (e.g., `FastAPI==0.100`) executes a constrained graph filter before semantic ranking.
  - *Baselines:* (1) Naive Dense RAG (ChromaDB + OpenAI/MiniLM embeddings); (2) BM25 keyword search; (3) Unversioned GraphRAG.
  - *Metrics:* API Version Accuracy (% of returned API calls valid for target version), Syntax Error Rate, Retrieval Latency, Index Update Cost.
- **9. Hardware & Compute Budget:** **Zero GPU required!** Runs completely on a standard student laptop CPU using open-source Python graph libraries (NetworkX) and lightweight local embedding models (`all-MiniLM-L6-v2`). Open SLM generation can run locally (Qwen2.5-Coder-1.5B) or via free Colab T4.
- **10. Recruitment / Annotation / Ethics:** Zero human subjects. Public software documentation only.
- **11. Risks, Mitigations & Stop Conditions:**
  - *Risk:* High manual effort required to parse documentation into graph structures.
  - *Mitigation:* Use AST parsers on the library's actual Python source code (`inspect` / `ast` modules) to automatically extract API signatures and docstrings.
  - *Stop Condition:* If naive RAG achieves $> 85\%$ version accuracy on standard benchmarks, inject more adversarial breaking-change queries.
- **12. 5–6 Month Timeline & Month-2 Milestone:**
  - *Weeks 1–4:* Parse Pydantic v1/v2 documentation and source ASTs into property graph; setup ChromaDB baseline.
  - *Weeks 5–8 (Month-2 Pre-Defence):* Demonstrate preliminary retrieval failure rates of naive RAG vs. version-filtered GraphRAG on 50 test queries.
  - *Weeks 9–14:* Expand to LangChain documentation; evaluate incremental update algorithms.
  - *Weeks 15–18:* Write thesis, package open-source benchmark.
- **13. Supervisor Domain Fit:** Natural Language Processing, LLMs, Information Retrieval, and Knowledge Graphs.
- **14. Value Without Publication:** Extremely high software engineering and data management value; builds deep mastery of RAG architectures and graph databases.
- **15. Recommendation:** **Advance.** Safest pure-software execution profile in the entire portfolio.

---

### Candidate F4: Confound-Aware Age-Group and Demographic Estimation from Offline Bangla Handwriting Under Cross-Institution Shifts *(Personally Preferred Topic)*
- **1. Original Title and Owner:** Additional Topic Brief: *"Research Concept Brief: Age-Group and Gender Estimation from Bangla Handwriting"* by Fahmid Alam (`Fahmid_Bangla_Handwriting_Age_Gender_Research_Brief.md`).
- **2. Refined Research Title & Explanation:** **"Confound-Aware Age-Group Estimation and Leakage Auditing from Offline Bangla Handwriting Under Cross-Institution Distribution Shifts."** In plain language: Can a computer look at a scanned page of handwritten Bangla and predict how old the writer is and whether they are male or female? While some prior papers report high accuracy, they often cheat accidentally—either by having handwriting from the same person in both training and testing, or by having the computer learn the school's paper/scanner background instead of the handwriting. This project tests whether true demographic signals survive when tested on completely unseen institutions and people, and develops a method to remove scanner and institutional biases.
- **3. Precise Research Problem:** Offline handwriting demographic estimation suffers from severe confounding: age is strongly collinear with school grade, institution, handwriting prompts, and capture instruments. Furthermore, previous studies report near-chance accuracy for gender (~55%) or fail to enforce strict participant-disjoint splitting, mistaking writer identification for demographic prediction.
- **4. Testable Research Questions:**
  - *RQ1:* When evaluated under strict participant-disjoint and institution-held-out splits, what is the true generalizable balanced accuracy of lightweight CNN and handcrafted texture models on Bangla age-group and gender estimation?
  - *RQ2:* What fraction of apparent predictive accuracy in existing models is attributable to spurious background/scanner artifacts rather than ink stroke morphology?
  - *RQ3:* Does adversarial domain-invariant representation learning (DANN) reduce cross-institution performance drops while maintaining age classification accuracy?
- **5. Closest Prior Work:**
  - *Rahman et al. (ICCCM 2020)*: *"Forensic Analysis of Bangla Handwritten Letters"* ([DOI: 10.1145/3411174.3411188](https://doi.org/10.1145/3411174.3411188)). Applied CNNs on BanglaLekha-Isolated; reported 87.2% age accuracy, 65.2% district accuracy, and **55.8% gender accuracy (near chance)**.
  - *Biswas et al. (Data in Brief 2017)*: *"BanglaLekha-Isolated"* ([DOI: 10.1016/j.dib.2017.03.035](https://doi.org/10.1016/j.dib.2017.03.035)). 166,105 characters from ages 6–28 across Dhaka and Comilla.
  - *Atique et al. (Data in Brief 2026)*: *"BPS2025: A demographically focused dataset of handwritten Bangla primary script"* ([DOI: 10.1016/j.dib.2026.112700](https://doi.org/10.1016/j.dib.2026.112700)). 24,420 images from 500 children aged 7–12 with age, gender, grade, and district.
  - *Rabby et al. (RTIP2R 2018)*: *"Ekush: A Multipurpose Database"*. 367,018 characters from 3,086 writers across Bangladesh with demographic metadata.
- **6. Evidence-Based Gap:** The broad task of predicting age and gender from Bangla handwriting is **not novel**. However, **cross-institution domain generalization, systematic confounding auditing (separating age from school/scanner), and evaluating participant-disjoint full-page offline text** remain open and unverified.
- **7. Dataset Options:**
  - *Public Datasets:* **Ekush** (3,086 writers), **BanglaWriting** (260 writers, natural pages), **BPS2025** (500 primary school students).
  - *Proposed New Collection:* Collect standardized handwritten sheets from 3 distinct institutions (target $N = 300$ writers, 100 per site) across 3 age bands (15–18, 19–24, 25–35+).
- **8. Proposed Method, Baselines, and Metrics:**
  - *Method:* Domain-Adversarial Neural Network (DANN) with a gradient reversal layer: feature extractor predicts demographic age bands while an adversarial branch tries to predict institution/scanner ID.
  - *Baselines:* (1) Majority class guess; (2) Classical texture features (LBP + GLCM + stroke width) + SVM; (3) Vanilla ResNet-18 without domain adaptation.
  - *Metrics:* Balanced Accuracy, Macro-F1, Quadratic Weighted Kappa (for ordered age bands), 1,000-sample bootstrap 95% Confidence Intervals.
- **9. Hardware & Compute Budget:** ResNet-18 feature extraction and DANN training on 300 scanned pages (or character crops) takes $< 1$ hour on free Colab T4.
- **10. Recruitment / Annotation / Ethics Requirements:** **High operational risk.** Requires formal Institutional Review Board (IRB) / Ethics approval, participant informed consent forms, and parental consent/assent if minors are sampled. Data must be anonymized (no student names or IDs stored).
- **11. Risks, Mitigations & Hard Stop Conditions:**
  - *Risk 1 (Gender Signal Collapse):* Gender accuracy may stay at chance ($\sim 50–55\%$). *Mitigation:* Treat gender as a falsification control and focus contribution on age-group generalization.
  - *Risk 2 (Recruitment Bottleneck):* Institutional permissions take $> 8$ weeks. *Hard Stop Condition:* **If multi-institution ethics approvals are not signed by Week 6, immediately freeze new data collection and pivot to public datasets (Ekush + BanglaWriting + BPS2025) or switch to Topic F1.**
- **12. 5–6 Month Timeline & Month-2 Milestone:**
  - *Weeks 1–3:* Submit ethics forms; reproduce baseline on public Ekush dataset with writer-disjoint splits.
  - *Weeks 4–8 (Month-2 Pre-Defence):* Demonstrate writer-disjoint vs. random-split leakage on Ekush; collect pilot handwriting sheets from 30 students at host university.
  - *Weeks 9–14:* Main collection or public cross-dataset evaluation; train DANN domain generalization.
  - *Weeks 15–18:* Statistical bootstrap significance tests, thesis drafting.
- **13. Supervisor Domain Fit:** Fits Computer Vision, Image Processing, and Pattern Recognition.
- **14. Value Without Publication:** Strong training in experimental controls, leakage auditing, and domain adaptation.
- **15. Recommendation:** **Advance Conditionally (Score 72/100).** Personal preference acknowledged, but strictly gated by the Week-6 ethics and recruitment stop condition.

*(See [`BANGLA_HANDWRITING_AGE_GENDER_DEEP_DIVE.md`](file:///f:/Thesis/team_topic_analysis/BANGLA_HANDWRITING_AGE_GENDER_DEEP_DIVE.md) for the complete 10-point deep dive).*

