# Final Verdict, Report Ranking & Best Combined Undergraduate CSE Thesis Recommendations

> **Purpose of This Document:** This document delivers the final verdict from our deep comparative audit of the **ChatGPT**, **Gemini**, and **Perplexity** thesis reports (`report_comparison.md` and `research_gap_validation.md`). It answers all six decision questions directly, lists what to ignore from each report, provides the **Final Overall Report Ranking**, presents the **5 Strongest Combined Thesis Blueprints**, and specifies the **#1 Best Combined Research Direction** for your 2-month Pre-Defence and 4–5 month Final Defence timeline.

---

## 1. Direct Answers to the Six Core Verdict Questions (Section 17)

### Question 1: Which report is the strongest overall?
* **Best Standalone Report:** **Gemini (`91.75 / 100`)**, followed closely by **ChatGPT (`88.75 / 100`)**, with **Perplexity (`72.10 / 100`)** in third place.
* **Best Foundation for Your Thesis:** **A Strategic Combination of Gemini (for technical architecture, dataset loaders, hardware/participant scoping, and fallback plans) + ChatGPT (for DOI-verified 2024–2026 citations and factorial experimental framing) + 2 Specific Evaluation Metrics from Perplexity (selective abstention risk-coverage curves and HCI error-recovery telemetry).**

---

### Question 2: Why? (Evidence-Based Reasons)
1. **Why Gemini Ranks #1 as an Execution Blueprint (`91.75 / 100`):**
   - Gemini is the only report that bridges **high-level research gaps** all the way down to **exact implementation mechanics**: naming specific Python libraries (`PyTDC`, `TabPFN`, `emlearn`, `TFLite Micro`, `Playwright`, `axe-core`), exact dataset dimensions and download sizes, exact compute runtimes (`<10 minutes` on a free Google Colab T4 GPU to cache `ESM-2` embeddings; `<3 seconds` for `TabPFN`), and realistic undergraduate participant counts ($N=30\text{--}36$ CSE students on a coding task).
   - Crucially, our independent literature check showed that Gemini's core research gaps (e.g., `INT4`/`INT8` quantization $\times$ conflicting context in Small Language Model RAG; physical `ESP32` TinyML quantization $\times$ cross-dataset IDS transfer; `TabPFN` vs. GBDTs under MNAR missingness) **have not been pre-solved** by 2025–2026 papers.
2. **Why ChatGPT Ranks #2 (`88.75 / 100`) — And Beats Gemini on Bibliographic Verification:**
   - ChatGPT's `thesis_research_gaps.md` contains **27 numbered, DOI/URL-linked peer-reviewed citations (2022–2026)**, every spot-checked one of which is 100% real and high-impact (e.g., *Kim et al., CHI 2025 Honorable Mention*; *Hermann et al., PMLR 2024*; *Chen et al., ACL 2026*; *Strich et al., EACL 2026*; *Wang et al., Nature Communications May 2026*).
   - However, our independent verification caught a critical flaw in ChatGPT's standalone recommendations: for its **#1 Overall Topic (`RAG Evaluator Reliability under Long Context + Label Noise`)** and its **Software-Only Cross-Dataset IoT IDS topic**, **the very 2026 papers ChatGPT cited (*Chen et al., ACL 2026 `TRIVIA+`*; *Elangovan et al., 2026*; *Rodríguez et al., 2026*) already executed the core experiments ChatGPT proposed!** Furthermore, ChatGPT recommended an unrealistic $N=60\text{--}120$ adult recruitment target for an unfunded undergraduate HCI study.
3. **Why Perplexity Ranks #3 (`72.10 / 100`) — Yet Still Adds Value:**
   - Perplexity's three files (~3,300 words total) are brief executive outlines with **zero inline citations** and only 6 unlinked "reference leads," shifting literature verification back onto the student.
   - Nevertheless, Perplexity contributed two surgical methodological ideas that neither ChatGPT nor Gemini emphasized: **confidence-based abstention (risk-coverage curves)** under dataset shift (allowing a classifier to abstain when uncertain) and **error-recovery affordances ("verify/correct/undo" paths)** in HCI.

---

### Question 3: Which Report Should I Trust Most for Each Specific Task?

| Task / Dimension | Most Trustworthy Report | Why & How to Use It |
| :--- | :--- | :--- |
| **1. Literature Research & Recent (2024–2026) Papers** | **ChatGPT** *(paired with Gemini's benchmark table)* | Use the 27 DOI-linked references in [chatgpt/thesis_research_gaps.md](file:///F:/Thesis/chatgpt/thesis_research_gaps.md) (`Lines 395–438`) plus the benchmark synthesis table in [Gemini/thesis_research_gaps.md](file:///F:/Thesis/Gemini/thesis_research_gaps.md) (`Section 1`) as your starting bibliography. |
| **2. Research-Gap Identification** | **Gemini** *(for technical/data gaps)* + **ChatGPT** *(for behavioral/pretraining gaps)* | Gemini best identifies **methodological & systems gaps** (MNAR missingness, `INT4` SLM RAG conflict, physical `ESP32` TinyML transfer, hard-negative AMPs). ChatGPT best identifies **pretraining overlap leakage** (*Hermann et al., 2024*) and **trust-vs-reliance dissociation** (*Kim et al., CHI 2025*). |
| **3. Topic Generation** | **Combined (Gemini + ChatGPT)** | The strongest topics emerge when you merge Gemini's concrete technical setup with ChatGPT's 2025–2026 literature framing (see Section 2 below). |
| **4. Research Questions (RQs)** | **Gemini** *(for quantitative hypotheses & milestones)* + **ChatGPT** *(for factorial clarity)* | Gemini explicitly tags **RQ1** as your **2-Month Pre-Defence deliverable** and states expected percentage drops. ChatGPT writes crisp factorial RQs (`cue × difficulty × AI correctness`). |
| **5. Undergraduate Feasibility & Timelines** | **Gemini** *(for pipelines & fallback plans)* + **ChatGPT** *(Week 3–4 pilot rule)* | Trust Gemini's participant scoping ($N=30\text{--}36$ CSE students), compute scoping (`<10 min` cached embeddings), and explicit Fallback Plans, combined with ChatGPT's rule to run a pilot in Weeks 3–4. |
| **6. Citation Quality & Formatting** | **ChatGPT** *(specifically `thesis_research_gaps.md`)* | Only `chatgpt/thesis_research_gaps.md` provides direct clickable DOIs and ACL Anthology URLs. (Ignore the raw `citeturn...` token strings left in ChatGPT's text). |

---

### Question 4: Should I Use One Report or Combine Multiple Reports?
**You should combine them.** Using any single report alone leaves an unnecessary vulnerability:
* If you use **ChatGPT alone**, you risk accidentally repeating *Chen et al. (ACL 2026, `TRIVIA+`)* on RAG evaluator reliability or struggling to recruit $60\text{--}120$ HCI participants.
* If you use **Gemini alone**, you have to manually look up the DOIs for its cited papers and you miss out on *Hermann et al. (2024)* (PLM pretraining overlap) and Perplexity's *risk-coverage abstention curves*.
* If you use **Perplexity alone**, you lack a literature review, recent citations, and modern model baselines.

**The Optimal Workflow:** Pick one of the **5 Combined Thesis Directions** in Section 2 below, which already fuses the verified citations of ChatGPT, the technical pipeline and fallback plan of Gemini, and the evaluation rigor of Perplexity.

---

### Question 5: What Information Should I Explicitly Ignore?

Discard the following recommendations across the three reports:
1. **Ignore ChatGPT's un-modified Shortlist A (*"Reliability of Automated RAG Evaluation Under Long-Context Distractors and Label Noise"* on unquantized models):** As verified in `research_gap_validation.md`, *Chen et al. (ACL 2026)* already published `TRIVIA+` testing hallucination detectors under long-context grounding and label noise. **Fix:** Only pursue RAG evaluation/faithfulness if you anchor it on **Quantized Small Language Models (`1B–7B` in `FP16`/`INT8`/`INT4`)** or **Low-Resource/Bengali RAG** (Direction #4 below).
2. **Ignore ChatGPT's $N=60\text{--}120$ participant target for HCI (Shortlist B):** Unfunded recruitment of 100+ adults will derail a 4–5 month undergraduate schedule. **Fix:** Use a **within-subjects Latin-square design with $N=30\text{--}36$ CSE students** (Gemini's Topic 5 / Perplexity's Topic 2).
3. **Ignore ChatGPT's & Gemini's Single-Cell Integration Stress-Test (`scIB` — ChatGPT Shortlist G):** **Wang et al. (May 2026, *Nature Communications*, `SCMBench`)** just benchmarked 23 single-cell integration methods across batch effects, sparsity, and compute efficiency. The space is too saturated for a 4-month thesis.
4. **Ignore Perplexity's `ERR@HRI` Multimodal HRI Breakdown topic (Perplexity Shortlist 6) and `TCGA` $\rightarrow$ `GEO` Microarray/RNA-seq Harmonization topic (Perplexity Shortlist 3):** `ERR@HRI` has dataset-access and video-processing overhead, while `TCGA` $\rightarrow$ `GEO` cross-platform probe mapping is tedious and methodologically dated compared to modern `PyTDC` / `DBAASP` / `CAFA` sequence benchmarks.
5. **Ignore Software-Only Cross-Dataset IoT IDS (ChatGPT Shortlist C without hardware):** Because *Elangovan et al. (2026)* and *Rodríguez et al. (2026)* already published software-only cross-dataset IoT IDS studies, you **must** include either physical `$8` `ESP32` profiling (Gemini) + confidence-based abstention (Perplexity) to make an IoT IDS thesis publishable in 2026–2027.

---

## 2. The Strongest 5 Combined Thesis Directions (Section 17.6)

Below are the **5 strongest, fully verified thesis blueprints** synthesized from the best elements of **ChatGPT + Gemini + Perplexity**, covering all four domains so you can choose the exact domain that matches your team's interests.

---

### Combined Direction #1 (AI/ML — Tabular Data & Uncertainty Rigor) — 🏆 Tied #1 Overall

* **Proposed Title:** **"When Do Tabular Foundation Models Falter? Benchmarking `TabPFN`, Deep Tabular Models, and Gradient Boosted Trees Under Non-Random Missingness, Covariate Shift, and Selective Abstention"**
* **Synthesized From:** **Gemini Topic 2** (`TabPFN` vs. `CatBoost`/`LightGBM` across 20 `OpenML` datasets under MNAR missingness & shift) + **Perplexity Topic 4** (Post-hoc probability calibration, operational thresholds, and **Risk-Coverage selective abstention curves**) + **ChatGPT Section 6** (Strict seed/split reproducibility & Wilcoxon/Friedman rank stability).
* **Research Problem:** Modern tabular foundation models (`TabPFN`) and deep tabular architectures claim competitive or superior accuracy against Gradient Boosted Decision Trees (`CatBoost`, `LightGBM`, `XGBoost`). However, existing benchmarks (`WhyTrees` NeurIPS 2022; `McElfresh et al.` NeurIPS 2023; `TabArena` 2025) evaluate models on clean, i.i.d. splits, ignoring real-world **Missing-Not-At-Random (MNAR)** corruption, **covariate shift**, and **overconfident miscalibration**.
* **Verified Research Gap:** No systematic benchmark jointly quantifies the **accuracy degradation, probability calibration drift (`ECE`), and selective-abstention (`risk-coverage`) performance** of `TabPFN` vs. GBDTs across graded MCAR/MAR/MNAR missingness and non-i.i.d. covariate shift.
* **Research Questions:**
  1. **RQ1 (Month-2 Pre-Defence Deliverable):** How does Missing-Not-At-Random (MNAR) versus MCAR/MAR corruption affect the relative ranking of `TabPFN`, `MLP-PLR`, `CatBoost`, and `LightGBM` across native missing-value handling vs. imputation + missingness-indicator masks?
  2. **RQ2:** How robust are tabular foundation models (`TabPFN`) compared to tree ensembles under PCA/propensity-induced covariate shift?
  3. **RQ3:** How severely do MNAR missingness and covariate shift degrade probability calibration (`ECE`, Brier score), and can post-hoc calibration (Platt/Isotonic/Temperature scaling) combined with **confidence-based abstention (Risk-Coverage curves)** prevent high-confidence errors under shift?
* **Dataset / Resources:** 15–20 curated tabular classification datasets (`1,000–10,000` rows) from `OpenML-CC18` / `WhyTrees` via Python `openml`. Compute: Standard laptop CPU + free Google Colab/Kaggle T4 GPU (`$0` cost).
* **Method:** Leak-free `scikit-learn` pipelines fitting all imputers/calibrators strictly on training/validation folds; 5-fold cross-validation across 4 corruption levels ($0\%, 10\%, 25\%, 40\%$).
* **Evaluation Metrics:** ROC-AUC, PR-AUC, Expected Calibration Error (ECE), Brier Score, **Area Under the Risk-Coverage Curve (AURC)** for selective abstention, Friedman + Nemenyi Critical Difference (CD) diagrams, and paired Wilcoxon signed-rank tests.
* **Expected Contribution:** A highly citable, NeurIPS/ICML Datasets & Benchmarks-style empirical study establishing exact deployment boundaries and safe abstention rules for `TabPFN` vs. GBDTs.
* **Main Risks & Fallback:** If deep baseline tuning takes too long, restrict neural models to zero-training `TabPFN` + default `MLP-PLR` alongside `CatBoost`, `LightGBM`, and `XGBoost` (total runtime `<4 hours`).
* **2-Month Pre-Defence Feasibility:** **9.8 / 10** (Clean i.i.d. vs. MNAR tables across 10 datasets can be generated in Week 3).
* **4–5 Month Completion Feasibility:** **9.6 / 10** (Zero external dependencies, 100% deterministic code).

---

### Combined Direction #2 (Bioinformatics & AI-for-Science) — 🏆 Tied #1 Overall

* **Proposed Title:** **"Disentangling Pretraining Overlap, Sequence-Homology, and Scaffold Leakage in Protein Language Model-Based Drug-Target and Functional Prediction"**
* **Synthesized From:** **Gemini Topic 1** (`PyTDC` `Davis`/`KIBA` Cold-Drug, Cold-Target, and `DataSAIL`/`MMseqs2` homology-clustered DTI splits + calibration) + **ChatGPT Shortlist D** (*Hermann et al., PMLR 2024* upstream PLM pretraining data-leakage awareness & sequence-identity bucket evaluation) + **Perplexity Topic 3** (Bootstrap confidence intervals & calibration slope).
* **Research Problem:** Deep learning models using Protein Language Models (`ESM-2`) report near-perfect scores in Drug-Target Affinity (DTA) and protein function benchmarks, but suffer catastrophic collapse on novel targets or chemical scaffolds due to unmeasured data leakage.
* **Verified Research Gap:** Existing DTI/protein studies rarely separate **downstream train-test homology/scaffold leakage** (*Joeres et al., Nature Comms 2025*) from **upstream PLM pretraining sequence exposure** (*Hermann et al., PMLR 2024*), nor do they test whether simple regularized/calibrated models beat complex cross-attention architectures once leakage is removed.
* **Research Questions:**
  1. **RQ1 (Month-2 Pre-Defence Deliverable):** How much does predictive performance (Concordance Index, PR-AUC, RMSE) degrade across progressively stricter splitting regimes (*Random* $\rightarrow$ *Cold-Drug Scaffold* $\rightarrow$ *Cold-Target* $\rightarrow$ *Homology-Clustered $<30\%$ identity*), and how does performance vary by UniRef50 pretraining similarity bucket?
  2. **RQ2:** Does complex multi-head Cross-Attention fusion actually outperform a heavily regularized Concat-MLP or GBDT (`LightGBM`) under strict homology-disjoint splits, or does Cross-Attention merely overfit homologous shortcuts?
  3. **RQ3:** Can lightweight feature-level regularization (Deep CORAL / Mixup) and post-hoc ensemble temperature scaling improve out-of-distribution calibration (`ECE`) and confidence-thresholded virtual screening enrichment ($\text{EF}_{1\%}$)?
* **Dataset / Resources:** `Davis` (~30k pairs) and `KIBA` (~118k pairs) via `PyTDC` (`pip install PyTDC`), `RDKit` Morgan fingerprints, and frozen `ESM2-t12_35M` embeddings (cached in `<10 minutes` on a free Colab T4 GPU). *(Note: Can also be run on `DBAASP v3` Antimicrobial Peptides [Gemini Topic 6] if you prefer single-sequence peptide toxicity/activity over drug-protein pairs).*
* **Evaluation Metrics:** Concordance Index (CI), RMSE, PR-AUC, performance stratified by sequence-identity bins ($<30\%, 30\text{--}50\%, >50\%$), Expected Calibration Error (ECE), Virtual Screening Enrichment Factor ($\text{EF}_{1\%}$), and paired Wilcoxon tests.
* **Expected Contribution:** A rigorous methodological audit and calibration framework for trustworthy PLM-based drug discovery, highly attractive to *Briefings in Bioinformatics*, *Bioinformatics*, or *IEEE/ACM TCBB*.
* **Main Risks & Fallback:** If C++ `DataSAIL` installation has OS friction, use `PyTDC`'s native `create_scaffold_split()` and `create_cold_split()` paired with `Biopython` sequence identity clustering.
* **2-Month Pre-Defence Feasibility:** **9.5 / 10** (`PyTDC` downloads in 1 minute; cached `ESM-2` embeddings allow RQ1 baseline tables by Week 4).
* **4–5 Month Completion Feasibility:** **9.5 / 10** (Fast tabular/vector training after 1-time embedding extraction).

---

### Combined Direction #3 (IoT Security & Edge TinyML Systems) — Best Systems/Hardware Thesis

* **Proposed Title:** **"Do Lightweight IoT Intrusion Detectors Generalize on Real Edge Hardware? A Cross-Dataset, Quantization, and Selective-Abstention Study on Microcontrollers"**
* **Synthesized From:** **ChatGPT Shortlist C** (Rule-based label harmonization & temporal/cross-dataset transfer across `CICIoT2023`, `TON_IoT`, citing *Elangovan et al. 2026* & *Rodríguez et al. 2026*) + **Gemini Topic 3** (Harmonizing `Edge-IIoTset` $\leftrightarrow$ `CICIoT2023` and deploying C-compiled trees [`emlearn`] vs. `INT8` neural models [`TFLite Micro`] onto a physical `$8` **ESP32** across clock frequencies) + **Perplexity Topic 1** (**Confidence-based abstention / Risk-Coverage curves** to reject uncertain out-of-distribution flows).
* **Research Problem:** While recent 2026 studies show that IoT IDS accuracy drops sharply across datasets in software simulations, edge security requires models that simultaneously survive cross-network distribution shift, flag unknown/uncertain traffic via calibrated abstention, and execute within `<256 KB` SRAM on a physical microcontroller.
* **Verified Research Gap:** No prior study jointly evaluates the **four-way interaction** between **cross-dataset semantic feature harmonization**, **model quantization (`FP32` vs. `INT8`)**, **confidence-based selective abstention under shift**, and **physical microcontroller execution (latency, SRAM, Flash, and energy across CPU frequencies on an ESP32)**.
* **Research Questions:**
  1. **RQ1 (Month-2 Pre-Defence Deliverable):** Under a harmonized, leak-free flow feature schema across `CICIoT2023`, `Edge-IIoTset`, and `TON_IoT`, how severely does Macro-F1 and PR-AUC degrade across datasets for tree-based (`RF`, `LightGBM`) vs. compact neural (`MLP`, `1D-CNN`) models?
  2. **RQ2:** How does post-training quantization (`FP32` $\rightarrow$ `INT8`) and tree-depth pruning affect cross-dataset generalization, and can **calibrated confidence-based abstention (Risk-Coverage thresholding)** filter out high-confidence false alarms under domain shift?
  3. **RQ3:** When compiled to C/C++ (`emlearn` and `TFLite Micro`) and flashed onto a physical **ESP32 microcontroller** (`80 MHz`, `160 MHz`, `240 MHz`), which model family achieves the optimal Pareto frontier across Cross-Dataset Macro-F1, Inference Latency ($\mu\text{s}$), Peak SRAM (KB), Flash (KB), and Energy per Inference ($\mu\text{J}$)?
* **Dataset / Resources:** Stratified 200k-flow subsets of `CICIoT2023`, `Edge-IIoTset`, and `TON_IoT`; Python (`scikit-learn`, `emlearn`, `TensorFlow/TFLite Micro`); **1 physical ESP32 development board (`~$8` / `~1,000 BDT`)**.
* **Evaluation Metrics:** Within- vs. Cross-Dataset Macro-F1, PR-AUC, False Alarm Rate (FAR), ECE, **Risk-Coverage Abstention Curve (Retained-Sample F1 at 80%/90% coverage)**, and physical ESP32 Latency ($\mu\text{s}$), SRAM (KB), Flash (KB), and Power (mW).
* **Expected Contribution:** Bridges the gap between 2026 cross-dataset software benchmarks and physical TinyML microcontroller deployment, providing a complete hardware-in-the-loop Pareto analysis.
* **Main Risks & Fallback:** If multi-class label harmonization across 3 datasets is messy, start with binary (Benign vs. Attack) and 4 shared macro-categories (DDoS, Recon, Spoofing/MITM, BruteForce) across 2 datasets (`CICIoT2023` $\leftrightarrow$ `Edge-IIoTset`).
* **2-Month Pre-Defence Feasibility:** **9.2 / 10** (Software cross-dataset baseline + quantization simulation ready by Week 6).
* **4–5 Month Completion Feasibility:** **9.0 / 10** (Flashing 4–5 models onto an ESP32 over USB serial takes ~2 weeks in Month 3).

---

### Combined Direction #4 (AI/ML — Trustworthy NLP, Small Language Models & RAG)

* **Proposed Title:** **"Faithfulness and Evaluator Stability Under Compression: Stress-Testing Quantized Small Language Models (`1B–7B`) and Automated Judges in Noisy Retrieval-Augmented Generation"**
* **Synthesized From:** **Gemini Topic 4** (`FP16` vs. `INT8` vs. `INT4` post-training quantization of `1B–7B` SLMs on `RAGTruth` under conflicting/distractor contexts + Contrastive Context Decoding) + **ChatGPT Shortlists A & E** (Testing whether automated RAG evaluators/judges maintain rank agreement with human labels under perturbations, citing *Niu et al. ACL 2024*, *Park et al. NAACL 2025 `MIRAGE`*, and *Chen et al. ACL 2026*).
* **Research Problem:** Local and edge RAG deployments rely on quantized Small Language Models (`Qwen-2.5-3B`, `Llama-3.2-3B`, `Gemma-2-2B` in `INT4`/`INT8`) and lightweight automated evaluators (`DeBERTa-v3` NLI / small LLM judges). However, how weight quantization interacts with retrieval noise (distractors, order permutation, conflicting facts) to induce subtle span-level hallucinations—and whether lightweight automated evaluators reliably detect those quantized hallucinations—remains unquantified.
* **Verified Research Gap:** Unlike *Chen et al. (ACL 2026, `TRIVIA+`)*, which tested unquantized detectors on long contexts, no study has audited the **compound effect of SLM weight quantization (`FP16` $\rightarrow$ `INT8` $\rightarrow$ `INT4`) $\times$ retrieval conflict/permutation on span-level hallucinations (`RAGTruth`)**, while simultaneously verifying whether lightweight local evaluators (`NLI` vs. `SLM-as-a-Judge`) preserve Kendall's $\tau$ ranking agreement against human annotations.
* **Research Questions:**
  1. **RQ1 (Month-2 Pre-Defence Deliverable):** How does post-training quantization (`FP16` $\rightarrow$ `INT8` $\rightarrow$ `INT4`) affect *Evident* vs. *Subtle* span-level hallucination rates in `2B–3B` SLMs on `RAGTruth` under clean vs. distractor/conflicting retrieved passages?
  2. **RQ2:** Do lightweight automated faithfulness evaluators (`DeBERTa-v3-large` NLI, lexical overlap, and `3B/7B` SLM-as-a-Judge) maintain ranking agreement (Spearman's $\rho$, Kendall's $\tau$) with a human-verified reference set ($n=200$ double-annotated items, Cohen's $\kappa$) across quantization levels and retrieval permutations?
  3. **RQ3:** Can training-free **Context-Aware Contrastive Decoding (CAD)** or **NLI Sentence Abstention** recover `FP16`-level faithfulness in `INT4`-quantized SLMs within a single consumer GPU latency budget?
* **Dataset / Resources:** `RAGTruth` (ACL 2024) + `MIRAGE` perturbations; open-weight SLMs (`Qwen-2.5-3B`, `Llama-3.2-3B`, `Gemma-2-2B`) run on free Kaggle (`2×T4`) / Colab T4 GPU (`$0` cost). *(Optional Bonus Extension from ChatGPT: Include a parallel evaluation on 200 Bengali/code-switched RAG queries!).*
* **Evaluation Metrics:** Span-Level Hallucination F1 (Subtle vs. Evident), Evaluator Kendall's $\tau$ / Spearman's $\rho$ vs. Human Labels (with Cohen's $\kappa$), Latency (ms/token), and Peak VRAM (GB).
* **Expected Contribution:** Resolves both the *generator compression faithfulness problem* and the *evaluator reliability problem* on consumer hardware, avoiding overlap with `TRIVIA+` (ACL 2026).
* **2-Month Pre-Defence Feasibility:** **9.0 / 10**.
* **4–5 Month Completion Feasibility:** **9.0 / 10**.

---

### Combined Direction #5 (HCI — Human-AI Reliance, Code Verification & Error Recovery)

* **Proposed Title:** **"Calibrating Reliance and Error Recovery in AI-Assisted Programming: A Controlled Study of Uncertainty Cues, Source Evidence, and Cognitive-Forcing Scaffolding"**
* **Synthesized From:** **Gemini Topic 5** (Web code-review sandbox with seeded AI bugs tested on $N=30\text{--}36$ CSE students + `NASA-TLX` workload) + **ChatGPT Shortlist B** (Distinguishing subjective trust from behavioral *appropriate reliance*, *overreliance*, and *underreliance* across task difficulty, citing *Kim et al. CHI 2025*) + **Perplexity Topic 2** (Measuring **error-recovery time and success** via explicit verify/correct/undo affordances). *(Note: If you prefer an automated + rubric accessibility study without recruiting 30 students, use **Gemini Topic 7: Automated WCAG 2.2 DOM Self-Repair in LLM UIs** instead).*
* **Research Problem:** Programmers frequently accept plausible-looking LLM code containing subtle logical or security bugs (*over-reliance*), and recent CHI 2025 evidence (*Kim et al.*) shows that adding standard AI explanations actually *increases* over-reliance on wrong answers.
* **Verified Research Gap:** While prior studies test static explanations in general QA, there is a lack of controlled, within-subjects experimental evidence in **AI-assisted programming** comparing how **passive uncertainty/inconsistency cues** versus **active cognitive-forcing & error-recovery scaffolding** affect behavioral reliance calibration (accepting correct code vs. rejecting/fixing buggy code), error-recovery speed, and `NASA-TLX` cognitive workload across easy vs. hard tasks.
* **Research Questions:**
  1. **RQ1 (Month-2 Pre-Defence Pilot Deliverable):** How do *Explanation-Only (C1)*, *Uncertainty + Inconsistency Highlighting (C2)*, and *Cognitive-Forcing Verification + Recovery Prompts (C3)* affect programmers' **Appropriate Reliance Rate** (accepting correct AI code while rejecting/fixing seeded buggy AI code)?
  2. **RQ2:** How do these interface interventions impact **Error-Recovery Time**, **Fix Accuracy**, and **NASA-TLX cognitive workload subscales** across easy vs. high-complexity coding tasks?
  3. **RQ3:** To what extent does self-reported subjective trust diverge from actual behavioral reliance (Trust Calibration Gap), and how is this moderated by student programming proficiency?
* **Dataset / Resources:** 9 curated Python/C++ functions (3 correct, 6 with seeded logical/edge-case/security bugs); lightweight React/Streamlit web sandbox; **$N=30\text{--}36$ CSE undergraduate participants** in a $3 \times 3$ Latin-square counterbalanced within-subjects study (`324` total task trials).
* **Evaluation Metrics:** Appropriate Reliance (%), Over-Reliance on Buggy AI (%), Under-Reliance on Correct AI (%), Error-Recovery Time (sec), 6-subscale NASA-TLX, Subjective Trust vs. Behavioral Reliance Correlation, analyzed via Generalized Linear Mixed Models (GLMM) and Friedman/Wilcoxon tests.
* **Expected Contribution:** Directly extends *Kim et al. (CHI 2025)* and *Buçinca et al. (CHI 2021/2025)* into software engineering with objective behavioral + workload + recovery metrics.
* **2-Month Pre-Defence Feasibility:** **8.8 / 10** (Web sandbox + 6-student pilot completed by Week 6).
* **4–5 Month Completion Feasibility:** **9.0 / 10** (Running 30–36 classmates in campus computer labs takes 1–2 weeks in Month 3).

---

## 3. Final Report Ranking & Best Combined Research Direction (Section 18)

### 3.1 Overall Report Ranking

**1. Gemini — `91.75 / 100`**
* **Reason:** Provides the most actionable, technically complete, and realistic experimental blueprints across all four domains. Excels in separating author-stated vs. methodologically inferred limitations, auditing dataset shortcut artifacts, specifying exact Python tools/hardware parameters (`PyTDC`, `TabPFN`, `ESP32`, `Playwright`/`axe-core`), designing zero-bottleneck participant/compute plans, and formulating un-scooped multi-factor research gaps with explicit Fallback Plans. *(Main weakness: lacks clickable DOI URLs in a formal bibliography).*

**2. ChatGPT — `88.75 / 100`**
* **Reason:** Provides the strongest verifiable 2024–2026 academic bibliography (`27 DOI/URL-linked references` in `gaps.md`), outstanding conceptual framing of the "Research Contribution Ladder," sharp factorial HCI reliance definitions (*Kim et al., CHI 2025*), upstream PLM pretraining leakage awareness (*Hermann et al., PMLR 2024*), and a great Bengali LLM causal ablation angle. *(Main weaknesses: accidentally proposed its #1 RAG Evaluator topic and software-only IoT IDS topic without realizing the 2026 papers it cited—`TRIVIA+` ACL 2026 and `Elangovan et al. 2026`—already executed the core versions of those experiments; left raw `cite...` tokens unresolved in two files; and over-scoped HCI recruitment at $N=60\text{--}120$).*

**3. Perplexity — `72.10 / 100`**
* **Reason:** Far too brief (~3,300 words across all three files) with zero inline citations and only 6 unlinked reference leads, omitting modern foundation/PLM/RAG benchmarks in AI/ML and Bioinformatics. However, its strict biostatistical rules (nested CV, bootstrap CIs, Jaccard stability) and two specific evaluation ideas (**confidence-based abstention / risk-coverage curves** and **HCI error-recovery affordances**) are high-value additions when merged into Gemini and ChatGPT's blueprints.

---

### 3.2 Best Combined Research Direction Overall

If you want the **single safest, highest-scoring, fastest-executing, and most publishable undergraduate thesis** across all reports, choose:

```mermaid
flowchart LR
    A["Domain: AI/ML or Bioinformatics"] --> B["Topic:Combined Direction #1 (Tabular Foundation Models under MNAR & Shift) OR Combined Direction #2 (Leakage-Aware PLM Drug-Target Prediction)"]
    B --> C["Gap: Clean i.i.d. / Homology-Leaky Benchmark Inflation & Miscalibration Under Shift"]
    C --> D["RQs: 1. Degradation Curve (Pre-Defence) | 2. Architecture vs. Regularization | 3. Calibration & Selective Abstention"]
    D --> E["Method: Strict Leak-Free Splits + Cached/Fast Foundation Models (TabPFN / ESM-2) vs. GBDTs"]
    E --> F["Evaluation: Macro-F1 / PR-AUC / CI + ECE + Risk-Coverage Abstention + Wilcoxon/CD Diagrams"]
    F --> G["Contribution: Reproducible Stress-Test Benchmark & Safe Deployment Protocol"]
```

* **Domain:** **Evaluation-Centric AI/ML** (*Combined Direction #1*) **OR** **Dry-Lab Bioinformatics** (*Combined Direction #2*) *(Choose #1 if you want pure CS terminology; choose #2 if you want AI-for-Science/Biomedical prestige for grad school scholarships; choose Combined Direction #3 if your department loves physical `ESP32` IoT hardware).*
* **Topic:** **When Do Tabular Foundation Models Falter? Benchmarking `TabPFN`, Deep Tabular Models, and Gradient Boosted Trees Under Non-Random Missingness, Covariate Shift, and Selective Abstention** *(Combined Direction #1)*.
* **Research Gap:** Recent leaderboards (`WhyTrees`, `TabArena` 2025) evaluate `TabPFN` and GBDTs on clean i.i.d. splits, leaving their degradation slopes, imputation sensitivity, probability calibration (`ECE`), and confidence-based abstention (`Risk-Coverage`) under realistic **Missing-Not-At-Random (MNAR)** corruption and **covariate shift** unquantified.
* **Research Questions:**
  * **RQ1 (Month-2 Pre-Defence):** How does MNAR vs. MCAR/MAR missingness alter the relative ranking of `TabPFN`, `MLP-PLR`, `CatBoost`, and `LightGBM` across native missing routing vs. imputation + indicator masks?
  * **RQ2 (Month 3):** Under propensity-induced covariate shift, when does in-context tabular learning (`TabPFN`) outperform or lose to axis-aligned tree ensembles?
  * **RQ3 (Month 4):** Can post-hoc probability calibration (Platt/Isotonic/Temperature scaling) paired with **selective abstention (Risk-Coverage thresholding)** eliminate high-confidence errors under shift?
* **Method:** 15–20 curated `OpenML-CC18` / `WhyTrees` datasets; strict train-only preprocessing pipelines; 5-fold cross-validation across 4 graded corruption levels ($0\%, 10\%, 25\%, 40\%$).
* **Evaluation:** ROC-AUC, PR-AUC, Expected Calibration Error (ECE), Brier Score, **Area Under the Risk-Coverage Curve (AURC)**, Friedman + Nemenyi Critical Difference diagrams, and paired Wilcoxon signed-rank tests with 95% bootstrap confidence intervals.
* **Expected Contribution:** A rock-solid, zero-cost, 100% reproducible empirical benchmark that cannot fail due to "negative results," guarantees working tables by Week 3 for your 2-Month Pre-Defence, and targets top Datasets & Benchmarks workshops or Q1/Q2 journals (*Expert Systems with Applications*, *Pattern Recognition*, *Machine Learning*).
