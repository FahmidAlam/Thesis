# Undergraduate CSE Thesis Shortlist, Research Questions, Feasibility Analysis & Final Recommendation

> **Purpose of This Document:** This document synthesizes the domain exploration and gap analysis into a concrete decision-making blueprint. It provides the **Cross-Domain Comparison Matrix**, **14-criterion research value scoring**, **7 fully fleshed-out thesis blueprints** (complete with testable Research Questions, hypotheses, datasets, baselines, fallback plans, and 5-month schedules), **venue publishability analysis**, and a **definitive final recommendation**.

---

## 1. Cross-Domain Comparison Table (Section 7)

The table below compares the **8 strongest candidate research directions** (2 from each domain) evaluated in `thesis_research_gaps.md`. Scores are on a **1–10 scale** (where $10 = \text{best/most favorable}$; for *Technical Difficulty* and *Cost*, a **higher score ($8\text{--}10$) means more manageable/lower cost** for an undergraduate team, with the raw difficulty/cost label noted in parentheses).

| Research Area (Domain) | Research Gap Summary | Novelty | Dataset Availability | Evaluation Clarity | Technical Difficulty (Manageability) | Cost (Affordability) | 2-Month Pre-Defence Feasibility | 4–5 Month Completion Feasibility | Publication Potential | **Overall Score ( / 100)** |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Topic 1 (Bioinformatics):** Leakage-Free & Cold-Start Drug-Target Interaction (DTI) Benchmarking (`TDC` + `DataSAIL` + `ESM-2`) | Quantifying & mitigating sequence-homology and chemical-scaffold leakage across random vs. cold-start splits in PLM-based DTI prediction. | 8.5 | 10.0 | 9.5 | 8.5 *(Medium)* | 10.0 *(\$0)* | 9.5 | 9.5 | 9.0 | **93.1 / 100** |
| **Topic 2 (AI/ML):** Tabular DL (`TabPFN` / `FT-Transformer`) vs. GBDTs Under MNAR Missingness & Distribution Shift | Stress-testing modern tabular foundation/deep models vs. boosted trees under controlled non-random missingness, drift, and calibration error. | 8.5 | 10.0 | 9.5 | 9.0 *(Low–Med)* | 10.0 *(\$0)* | 9.5 | 9.5 | 8.8 | **93.5 / 100** |
| **Topic 3 (IoT):** Cross-Dataset Generalization & Physical TinyML Profiling for IoT Intrusion Detection (`ESP32`) | Evaluating the 3-way trade-off between `INT8` quantization, cross-dataset F1 transfer (`Edge-IIoTset` $\leftrightarrow$ `CICIoT2023`), and real MCU latency/power. | 8.5 | 9.5 | 9.5 | 8.0 *(Medium)* | 9.5 *(\$8–\$15)* | 9.0 | 9.0 | 9.0 | **90.0 / 100** |
| **Topic 4 (AI/ML):** Auditing & Mitigating Span-Level RAG Hallucinations in Quantized Small Language Models (`1B–7B`) | Measuring how `INT4`/`INT8` quantization and conflicting retrieval chunks interact to trigger subtle vs. evident hallucinations on `RAGTruth`. | 9.0 | 9.5 | 9.0 | 8.0 *(Medium)* | 9.5 *(\$0–\$10)* | 9.0 | 9.0 | 9.0 | **90.0 / 100** |
| **Topic 5 (HCI):** Mitigating Automation Bias & Cognitive Load (`NASA-TLX`) in AI-Assisted Code Review | Controlled within-subjects study ($N=30\text{--}36$) testing whether uncertainty highlighting & verification scaffolding improve bug detection in LLM code. | 8.5 | 8.5 *(User study + seeded code)* | 9.0 | 8.5 *(Medium)* | 10.0 *(\$0)* | 8.5 | 8.8 | 8.8 | **88.3 / 100** |
| **Topic 6 (Bioinformatics):** Hard-Negative & Homology-Aware Antimicrobial & Hemolytic Peptide Screening (`DBAASP`) | Fixing random UniProt negative-sampling bias and sequence leakage in joint AMP activity + low-hemolysis toxicity prediction. | 8.5 | 9.5 | 9.0 | 8.5 *(Medium)* | 10.0 *(\$0)* | 9.0 | 9.2 | 8.8 | **90.6 / 100** |
| **Topic 7 (HCI):** Automated WCAG 2.2 Auditing & DOM-Feedback Self-Repair for LLM-Generated UI Code | Benchmarking open/frontier LLMs on generating accessible UI components and using `axe-core` DOM feedback loops to repair ARIA/keyboard traps. | 8.5 | 9.0 | 9.0 | 8.5 *(Medium)* | 9.5 *(\$0–\$15)* | 9.0 | 9.0 | 8.5 | **88.8 / 100** |
| **Topic 8 (IoT):** Cross-Environment Wi-Fi CSI Human Activity Recognition via Lightweight Edge Calibration | Overcoming room/orientation multipath collapse on `Widar3.0`/`WiAR` using signal sanitization and compact classifiers deployable on MCUs. | 8.0 | 8.5 | 8.5 | 7.0 *(Med–High)* | 9.0 *(\$0–\$20)* | 7.5 | 7.8 | 8.2 | **80.6 / 100** |

---

## 2. Comprehensive 14-Criterion Research Value Evaluation (Section 6)

To make the scoring completely transparent, each of the top 7 shortlisted topics is scored below across all **14 requested criteria** (scale $1\text{--}10$), followed by the explicit justification for why each score was assigned.

| Evaluation Criterion (1–10 Scale) | Topic 1: Bio-DTI Leakage & Cold-Start | Topic 2: Tabular ML Drift & MNAR | Topic 3: IoT TinyML Cross-Dataset IDS | Topic 4: Quantized SLM RAG Faithfulness | Topic 5: HCI AI Code Verification & Load | Topic 6: Bio-AMP Hard-Negative & Toxicity | Topic 7: HCI LLM Web Accessibility Repair |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1. Current Research Relevance (2024–2026)** | 9.5 | 9.5 | 9.0 | 9.5 | 9.5 | 9.0 | 9.0 |
| **2. Future Relevance (3–5 Year Horizon)** | 9.5 | 9.0 | 9.0 | 9.5 | 9.5 | 9.0 | 9.0 |
| **3. Novelty Potential (Methodological/Empirical)** | 8.5 | 8.5 | 8.5 | 9.0 | 8.5 | 8.5 | 8.5 |
| **4. Publication Potential (IEEE/ACM/Oxford/Q1–Q2)** | 9.0 | 8.8 | 9.0 | 9.0 | 8.8 | 8.8 | 8.5 |
| **5. Availability of Foundational Literature** | 9.5 | 9.5 | 9.5 | 9.0 | 9.0 | 9.0 | 8.5 |
| **6. Research Gap Strength & Defensibility** | 9.5 | 9.0 | 9.5 | 9.0 | 9.0 | 9.0 | 8.8 |
| **7. Dataset Availability & Readiness** | 10.0 | 10.0 | 9.5 | 9.5 | 8.5 | 9.5 | 9.0 |
| **8. Experimental Clarity & Metric Rigor** | 9.5 | 9.5 | 9.5 | 9.0 | 9.0 | 9.0 | 9.0 |
| **9. Reproducibility** | 10.0 | 10.0 | 9.0 | 9.5 | 8.0 | 9.5 | 9.0 |
| **10. Cost / Resource Affordability ($10 = \$0$)** | 10.0 | 10.0 | 9.5 | 9.5 | 10.0 | 10.0 | 9.5 |
| **11. Undergraduate Manageability ($10 = \text{Easy}$)** | 8.5 | 9.0 | 8.0 | 8.0 | 8.5 | 8.5 | 8.5 |
| **12. 2-Month Pre-Defence Feasibility** | 9.5 | 9.5 | 9.0 | 9.0 | 8.5 | 9.0 | 9.0 |
| **13. 4–5 Month Completion Feasibility** | 9.5 | 9.5 | 9.0 | 9.0 | 8.8 | 9.2 | 9.0 |
| **14. Master's / PhD Application & Scholarship Value** | 9.5 | 9.0 | 9.0 | 9.5 | 9.0 | 9.0 | 8.8 |
| **Total Score ( / 140)** | **132.0** | **130.8** | **127.0** | **128.0** | **124.6** | **127.0** | **124.1** |

### Reasoning Behind the Scores
* **Why Topics 1 & 2 Score Highest on Pre-Defence & Completion Feasibility ($9.5/10$) and Reproducibility ($10/10$):** Both use clean, standardized Python packages (`PyTDC` and `openml`/`scikit-learn`) where downloading the data and running the first baseline takes less than 48 hours. By Month 2 (Pre-Defence), you are guaranteed to have working baseline tables and preliminary gap charts.
* **Why Topic 3 (IoT TinyML IDS) Scores $9.5/10$ on Gap Strength & Evaluation Clarity:** Almost no undergraduate IoT theses combine **multi-dataset transfer evaluation** with **real C++ microcontroller profiling (`ESP32`)**. Doing both immediately elevates the work to Q1/Q2 journal standards (*IEEE IoT Journal* / *Computer Communications*), with only a minor deduction in manageability ($8.0/10$) because C++/TFLite Micro quantization debugging takes 2–3 weeks of focused effort.
* **Why Topic 4 (Quantized SLM RAG) Scores $9.5/10$ on Grad-School Value & Relevance:** Trustworthy Small Language Models and RAG faithfulness are at the absolute center of NLP/AI research (ACL/EMNLP/NeurIPS), and framing the problem around **quantization (`INT4`/`INT8`) $\times$ conflicting context** keeps compute requirements completely within a free Kaggle/Colab T4 GPU.
* **Why Topic 5 (HCI Code Review) Scores Slightly Lower on Reproducibility ($8.0$) & Data Readiness ($8.5$):** Unlike pure dataset benchmarks, human-subject studies require building a task interface and scheduling 30 human participants. However, because the participants are fellow CSE students, it remains highly feasible within 4–5 months and offers exceptional differentiation for HCI/Software Engineering PhD applications.

---

## 3. Detailed Blueprints for the 7 Shortlisted Thesis Topics (Sections 4, 5 & 8)

Each shortlisted topic below contains its complete academic title, problem formulation, **3 concrete Research Questions (RQs)** mapped to hypotheses, methods, and metrics, a **4-dimension feasibility check**, **risks**, a **guaranteed fallback plan**, and a **5-month execution schedule**.

---

### Shortlisted Topic 1 (Bioinformatics & Computational Biology)

#### Proposed Thesis Title
> **"Quantifying and Mitigating Sequence-Homology and Scaffold Data Leakage in Protein Language Model-Based Drug-Target Affinity Prediction"**

* **Research Problem:** Deep learning models for Drug-Target Interaction/Affinity (DTI/DTA) prediction routinely report near-perfect accuracy on standard benchmarks (`Davis`, `KIBA`, `BindingDB`), yet fail when deployed to screen novel chemical scaffolds or uncharacterized protein families.
* **Existing Research:** Recent architectures (2021–2025) combine pretrained Protein Language Models (`ESM-2`, `ProtBERT`) with molecular Graph Neural Networks (`GIN`, `GAT`) and cross-attention blocks, evaluating primarily on random splits or naive entity-ID splits.
* **Main Gap:** Recent methodological critiques (*DataSAIL*, *Nature Communications* 2025; *Briefings in Bioinformatics* 2024–2026) reveal that random and naive cold-target splits still leak homologous proteins ($>50\%$ sequence identity) and shared chemical scaffolds across train and test sets. Complex cross-attention models exploit this leakage via memorization, and systematic comparisons of lightweight regularization and uncertainty calibration across a graded **leakage-severity spectrum** are missing.
* **Proposed Research Direction:** Benchmark frozen `ESM-2` protein representations paired with molecular fingerprints/GNNs across 4 progressively stricter data-splitting regimes (*Random* $\rightarrow$ *Cold-Drug Scaffold* $\rightarrow$ *Cold-Target ID* $\rightarrow$ *Homology-Clustered $<30\%$ identity*), quantify the exact performance and calibration degradation, and evaluate whether domain-invariant regularization (Deep CORAL / Mixup) and ensemble temperature scaling outperform complex cross-attention architectures under strict leakage-free conditions.

#### Concrete Research Questions (Section 4 Format)

| RQ | Hypothesis / Expected Outcome | Required Data | Method | Evaluation Metrics | Expected Contribution | Difficulty |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **RQ1:** To what extent does sequence-homology and chemical-scaffold leakage inflate the reported performance of PLM-based DTI/DTA models compared to homology-disjoint splits? | **H1:** Concordance Index (CI) and PR-AUC will drop by $12\text{--}25\%$ when moving from Random splits to `MMseqs2`/`DataSAIL` homology-clustered splits ($<30\%$ protein identity + Murcko scaffold split). | `Davis` (~30k pairs) & `KIBA` (~118k pairs) via `PyTDC` | Partition data into 4 split regimes (*Random*, *Cold-Drug Scaffold*, *Cold-Target*, *Cluster-Disjoint*). Train Ridge, LightGBM, Concat-MLP, and Cross-Attention GNN-PLM using `ESM2-t12_35M` + `ECFP4`. | MSE, RMSE, Concordance Index (CI), $r_m^2$, PR-AUC, paired Wilcoxon test across 5 seeds. | Empirical quantification of the "Leakage Inflation Factor" across model complexities. | **Low–Medium** (Ideal for 2-Month Pre-Defence) |
| **RQ2:** Does increasing fusion complexity (Cross-Attention GNN-PLM vs. regularized Concat-MLP and GBDT) help or hurt generalization under strict cold-cluster splits? | **H2:** While Cross-Attention wins on Random splits by memorizing homologous pocket patterns, a heavily regularized Concat-MLP or GBDT with dropout/L2 penalties will match or outperform it on Cluster-Disjoint splits at $10\times$ lower compute cost. | Same 4 split regimes on `Davis`, `KIBA`, and a `BindingDB` subset. | Ablate fusion mechanisms (Linear Concat vs. Bilinear Gating vs. Multi-Head Cross-Attention) under identical hyperparameter tuning budgets (`Optuna`, 30 trials). | Out-of-distribution CI, RMSE, PR-AUC, training time (sec), parameter efficiency. | Demonstrates that architectural complexity without leakage control is counterproductive in OOD drug discovery. | **Medium** |
| **RQ3:** Can lightweight domain-invariant alignment (Deep CORAL / Manifold Mixup) and post-hoc ensemble calibration mitigate cold-cluster degradation and improve predictive uncertainty reliability? | **H3:** Aligning feature covariances across protein clusters (CORAL) combined with 5-model deep ensemble temperature scaling will significantly reduce Expected Calibration Error (ECE) and improve top-$k\%$ virtual screening hit enrichment on unseen protein families. | Homology-clustered splits of `Davis` and `KIBA`. | Train Concat-MLP with CORAL loss across training protein clusters + Manifold Mixup; apply temperature scaling on validation clusters. | Expected Calibration Error (ECE), Brier Score, Virtual Screening Enrichment Factor ($\text{EF}_{1\%}$, $\text{EF}_{5\%}$). | Actionable, compute-light recipe for reliable OOD virtual screening. | **Medium** |

#### Feasibility Audit (Section 5)
* **Technical Feasibility:** Python, PyTorch, `scikit-learn`, `RDKit`, `PyTDC`, and HuggingFace `transformers` (for `ESM-2`). Requires standard ML/statistics knowledge; no wet-lab biology required.
* **Data Feasibility:** 100% public via 3 lines of Python (`from tdc.multi_pred import DTI; data = DTI(name='DAVIS')`). Total dataset size is `<150 MB`.
* **Experimental Feasibility:** Pre-extracting `ESM2-t12_35M` embeddings for all 442 `Davis` proteins and 229 `KIBA` proteins takes **under 10 minutes once** on a free Google Colab T4 GPU. Thereafter, all experiments train on cached feature vectors in **1–3 minutes per run**.
* **Risks & Fallback Plan:**
  * *Risk:* Installing external C++ bioinformatics tools (`MMseqs2` or `DataSAIL` solvers) on Windows can occasionally have dependency friction.
  * *Fallback Plan:* Use `PyTDC`'s built-in `create_scaffold_split()` and `create_cold_split()`, combined with pure-Python `Biopython` pairwise sequence alignment or pre-computed UniRef50 cluster IDs for homology grouping. This guarantees 100% completion even without external binary dependencies.
* **5-Month Timeline:**
  * **Weeks 1–2:** Literature review on DTI data leakage (`DataSAIL`, `TDC`); install `PyTDC` and `RDKit`; download `Davis` and `KIBA`.
  * **Weeks 3–4:** Extract and cache `ESM-2` protein embeddings and `ECFP4` drug fingerprints; generate the 4 splitting regimes.
  * **Month 2 (Pre-Defence):** Complete **RQ1** baseline runs (Random vs. Cold-Drug vs. Cold-Target on Ridge, LightGBM, and MLP); present the initial "Leakage Drop" graphs at Pre-Defence.
  * **Months 2–3:** Implement Cross-Attention baseline (**RQ2**) and Deep CORAL / Mixup + Ensemble Calibration (**RQ3**).
  * **Month 4:** Run 5-seed cross-validation, Wilcoxon significance tests, calibration reliability diagrams, and enrichment factor analyses.
  * **Month 5:** Thesis manuscript writing, figure polishing, and final defence preparation.

---

### Shortlisted Topic 2 (Artificial Intelligence / Machine Learning)

#### Proposed Thesis Title
> **"When Do Tabular Foundation Models Falter? Benchmarking TabPFN, Deep Tabular Architectures, and Gradient Boosted Trees Under Non-Random Missingness and Distribution Shift"**

* **Research Problem:** Recent breakthroughs like `TabPFN` (Prior-Data Fitted Networks) and `FT-Transformer` claim to match or beat Gradient Boosted Decision Trees (`CatBoost`, `LightGBM`, `XGBoost`) on tabular benchmarks. However, real-world clinical, financial, and sensor datasets suffer from **Missing-Not-At-Random (MNAR)** values, **covariate shift**, and **noisy labels**—conditions largely absent from clean academic leaderboards.
* **Existing Research:** `WhyTrees` (Grinsztajn et al., NeurIPS 2022), `McElfresh et al.` (NeurIPS 2023), and `TabArena` (2025) benchmark GBDTs vs. Deep Learning on clean, i.i.d. random splits.
* **Main Gap:** Existing benchmarks evaluate tabular foundation models (`TabPFN`) and deep tabular models primarily on clean i.i.d. splits or simple uniform missingness (MCAR), leaving their **degradation slopes, imputation sensitivity, and probability calibration (ECE) under realistic MNAR missingness and covariate shift** systematically unquantified.
* **Proposed Research Direction:** Conduct a controlled, statistically rigorous stress-test across 20 curated `OpenML` / `WhyTrees` datasets, comparing `TabPFN`, `FT-Transformer`/`MLP-PLR`, `CatBoost`, `LightGBM`, and `XGBoost` across graded corruptions (MCAR vs. MAR vs. MNAR missingness at $10\%, 25\%, 40\%$; propensity-induced covariate shift; and asymmetric label noise), evaluating both predictive accuracy and post-hoc probability calibration.

#### Concrete Research Questions (Section 4 Format)

| RQ | Hypothesis / Expected Outcome | Required Data | Method | Evaluation Metrics | Expected Contribution | Difficulty |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **RQ1:** How does Missing-Not-At-Random (MNAR) data corruption versus MCAR/MAR affect the relative ranking of `TabPFN`, `FT-Transformer`, and GBDTs (`CatBoost`, `LightGBM`)? | **H1:** GBDTs with native missing-value routing (`LightGBM`/`CatBoost`) will preserve higher ROC-AUC under MNAR without imputation, whereas `TabPFN` and `FT-Transformer` will suffer steeper degradation unless paired with explicit missingness-indicator masks. | 20 curated datasets from `OpenML-CC18` / `WhyTrees` (`1k–10k` rows). | Inject controlled MCAR, MAR, and MNAR missingness ($10\%, 25\%, 40\%$). Evaluate native missing handling vs. Median, KNN, and MICE imputation + binary missingness indicators (` strict train-only fit`). | ROC-AUC, PR-AUC, Win-Rate Matrix, Friedman + Nemenyi Critical Difference (CD) diagrams. | First systematic ablation of `TabPFN` vs. GBDTs across missingness mechanisms and indicator encodings. | **Low–Medium** (Ideal for 2-Month Pre-Defence) |
| **RQ2:** How robust are tabular foundation models (`TabPFN`) vs. tree ensembles when training and test distributions experience non-i.i.d. covariate shift? | **H2:** Under PCA/propensity-based covariate shift, in-context learning (`TabPFN`) will extrapolate more smoothly on continuous numerical shifts than axis-aligned trees, but degrade faster when uninformative noisy features are present. | Same 20 `OpenML` datasets partitioned via propensity-weighted covariate shift splits. | Construct i.i.d. vs. mild and severe covariate-shift splits (sorted along first principal component / domain classifier propensity). | Δ ROC-AUC, Δ Log-Loss, Relative Robustness Ratio ($\text{AUC}_{\text{shift}} / \text{AUC}_{\text{iid}}$). | Clarifies the exact boundary conditions where `TabPFN` beats or loses to GBDTs under distribution shift. | **Medium** |
| **RQ3:** How severely do MNAR missingness and covariate shift degrade probability calibration across model families, and can lightweight post-hoc scaling restore reliability? | **H3:** Neural/PFN models exhibit severe overconfidence (high ECE) under shift, which temperature/isotonic calibration partially corrects only when validation splits reflect the target corruption regime. | Out-of-fold predictions from RQ1 & RQ2. | Apply Platt scaling, Isotonic regression, and Venn-Abers / Temperature calibration on validation sets; test on shifted/corrupted test sets. | Expected Calibration Error (ECE), Brier Score, Reliability Diagrams. | Practical deployment guidelines for risk-sensitive tabular decision systems. | **Medium** |

#### Feasibility Audit (Section 5)
* **Technical Feasibility:** Python, `scikit-learn`, `lightgbm`, `catboost`, `xgboost`, `tabpfn`, and `scipy.stats`. Strictly enforces best practices (fitting all scalers/imputers on training splits only).
* **Data Feasibility:** 100% public via `openml.datasets.get_dataset()`. All 20 datasets fit in `<500 MB` of disk space.
* **Experimental Feasibility:** Extremely high. `TabPFN` performs inference in a single forward pass (`~1–3 seconds` per dataset on a T4 GPU), and `LightGBM`/`CatBoost` take seconds on CPU. The entire 20-dataset benchmark grid can run within days.
* **Risks & Fallback Plan:**
  * *Risk:* `FT-Transformer` hyperparameter tuning across 20 datasets × 4 corruption levels can take 30–40 GPU hours if not bounded.
  * *Fallback Plan:* Use fixed default/tuned architectures from `rtdl` (`MLP-PLR` and `TabPFN`, which requires zero training!) alongside `CatBoost`/`LightGBM`/`XGBoost`, reducing total GPU runtime to under 5 hours while keeping the scientific contribution 100% intact.
* **5-Month Timeline:**
  * **Weeks 1–2:** Literature review (`WhyTrees`, `McElfresh et al.`, `TabPFN`, `TabArena`); select and download 20 clean `OpenML` datasets.
  * **Weeks 3–4:** Build the modular corruption injection pipeline (MCAR, MAR, MNAR, covariate shift) with strict leak-free `scikit-learn` `Pipeline` wrappers.
  * **Month 2 (Pre-Defence):** Present clean i.i.d. vs. MNAR missingness results (**RQ1**) across 10 datasets for `LightGBM`, `CatBoost`, and `TabPFN`.
  * **Months 2–3:** Scale to all 20 datasets; execute covariate shift experiments (**RQ2**) and calibration experiments (**RQ3**).
  * **Month 4:** Generate Critical Difference (CD) diagrams, Wilcoxon signed-rank tables, and dataset meta-feature correlations.
  * **Month 5:** Thesis writing and final defence preparation.

---

### Shortlisted Topic 3 (Internet of Things — IoT)

#### Proposed Thesis Title
> **"Beyond Single-Dataset Optimism: Evaluating Cross-Dataset Generalization and Physical Microcontroller Trade-Offs of Quantized TinyML Intrusion Detection Systems"**

* **Research Problem:** TinyML-based Intrusion Detection Systems (IDS) aim to detect IoT cyberattacks directly on resource-constrained edge nodes (`ESP32`, ARM Cortex-M). However, published models trained on a single dataset fail catastrophically when traffic patterns shift across networks, and most studies never verify whether their "lightweight" models actually meet latency, SRAM, and power budgets on physical microcontrollers.
* **Existing Research:** Recent papers (2023–2026) train Decision Trees, LightGBM, or compact DNNs on `CICIoT2023`, `Edge-IIoTset`, or `TON_IoT` and report $>99\%$ within-dataset accuracy, occasionally testing basic quantization in software.
* **Main Gap:** There is a critical lack of systematic studies jointly evaluating the **three-way trade-off** between **quantization/compression (`FP32` vs. `INT16` vs. `INT8`)**, **cross-dataset generalization (`Edge-IIoTset` $\leftrightarrow$ `CICIoT2023` $\leftrightarrow$ `TON_IoT`)**, and **physical hardware execution metrics (inference latency, SRAM/Flash footprint, and power consumption across CPU clock frequencies on an ESP32)**.
* **Proposed Research Direction:** Harmonize a protocol-agnostic flow feature set across `CICIoT2023`, `Edge-IIoTset`, and `TON_IoT`; benchmark tree-based (`emlearn` C-code generation) and neural (`TFLite Micro` `INT8`) TinyML architectures under within-dataset and cross-dataset transfer splits; and profile their exact physical performance on an **ESP32 microcontroller** across `80 MHz`, `160 MHz`, and `240 MHz` clock speeds.

#### Concrete Research Questions (Section 4 Format)

| RQ | Hypothesis / Expected Outcome | Required Data | Method | Evaluation Metrics | Expected Contribution | Difficulty |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **RQ1:** Why do TinyML IDS models trained on one IoT benchmark suffer severe accuracy collapse on external datasets, and can protocol-agnostic semantic feature alignment reduce this drop? | **H1:** Removing testbed-specific shortcut features (IP/port/TTL artifacts) and aligning normalized flow-intensity and inter-arrival ratios across `CICIoT2023` and `Edge-IIoTset` will improve zero-shot cross-dataset Macro-F1 by $15\text{--}30\%$. | Curated subsamples (`200k` flows each) of `CICIoT2023`, `Edge-IIoTset`, and `TON_IoT`. | Map overlapping flow features; quantify feature distribution shift via Jensen-Shannon Divergence / Wasserstein distance; train and cross-evaluate 5 lightweight models. | Within-Dataset vs. Cross-Dataset Macro-F1, PR-AUC,MCC, False Alarm Rate (FAR). | A reproducible cross-dataset harmonization protocol and root-cause analysis of IoT IDS domain shift. | **Medium** (Ideal for 2-Month Pre-Defence) |
| **RQ2:** How does post-training quantization (`FP32` $\rightarrow$ `INT16` $\rightarrow$ `INT8`) and tree depth pruning impact cross-dataset robustness versus within-dataset accuracy? | **H2:** Moderate quantization (`INT8`) and shallow tree pruning act as implicit regularizers that slightly reduce within-dataset accuracy ($<1\%$) but *preserve or improve* out-of-distribution generalization on noisy flows, whereas aggressive pruning degrades minority-attack recall. | Harmonized multi-dataset splits from RQ1. | Convert Shallow MLP and 1D-CNN via `TFLite Micro` (`FP32`, `INT8`) and Decision Tree / Random Forest / LightGBM via `emlearn` / `treelite` C headers. | $\Delta$ Macro-F1 (In-Domain vs. Cross-Domain), Quantization Degradation Ratio. | Reveals how model compression interacts with out-of-distribution network traffic robustness. | **Medium** |
| **RQ3:** What are the physical execution trade-offs (latency, SRAM, Flash, and energy per inference) of tree-based vs. quantized neural IDS models across microcontroller clock speeds? | **H3:** C-compiled tree ensembles (`emlearn`) will achieve $5\text{--}10\times$ lower inference latency and lower energy per inference at `80 MHz` than `INT8` 1D-CNNs on an ESP32, while `INT8` MLPs offer a smaller Flash footprint when tree counts exceed 50. | Physical **ESP32 / ESP32-S3** development board (`~$8`) + serial test harness streaming test flows. | Flash compiled C/C++ models to ESP32; measure exact microsecond inference time (`esp_timer_get_time()`), free heap/SRAM (`esp_get_free_heap_size()`), Flash binary size, and milliwatt draw across `80/160/240 MHz`. | Inference Latency ($\mu\text{s}$), Throughput (flows/sec), SRAM Peak (KB), Flash (KB), Energy ($\mu\text{J}$/inference), Pareto Frontier. | First-hand physical hardware-in-the-loop Pareto benchmark bridging TinyML systems and cross-dataset IoT security. | **Medium** |

#### Feasibility Audit (Section 5)
* **Technical Feasibility:** Python (`scikit-learn`, `TensorFlow/Keras`, `emlearn`) + basic C/C++ (Arduino IDE or ESP-IDF) to run a loop over test vectors sent via USB Serial.
* **Data Feasibility:** `CICIoT2023`, `Edge-IIoTset`, and `TON_IoT` CSVs are 100% public on Kaggle / university repositories. Using stratified 200k-row subsets keeps RAM usage under `4 GB`.
* **Experimental Feasibility:** Requires only **one ESP32 board (`~800–1,200 BDT` / `$8–$10`)** and a standard USB cable (optional `$5` USB power meter like INA219 for exact current measurement, or datasheet active-current calculation across CPU frequencies).
* **Risks & Fallback Plan:**
  * *Risk:* Different tools (`Argus`, `Zeek`, `CICFlowMeter`) used to create original datasets may leave only 12–15 strictly equivalent flow columns across all three datasets.
  * *Fallback Plan:* Either (a) evaluate on the 12–15 shared flow features (which is itself a major scientific finding!), or (b) run `CICFlowMeter` directly on raw `.pcap` subsets of both datasets so all 80+ features are 100% identical! If hardware delivery is delayed, QEMU ESP32 emulation + Renode can profile instruction cycles in software.
* **5-Month Timeline:**
  * **Weeks 1–2:** Literature review; download `CICIoT2023`, `Edge-IIoTset`, and `TON_IoT`; map shared flow features.
  * **Weeks 3–4:** Build Python preprocessing pipeline (removing leaky IP/port/timestamp columns); run within-dataset and cross-dataset baselines (**RQ1**).
  * **Month 2 (Pre-Defence):** Present cross-dataset F1 collapse tables and initial `INT8` quantization simulation results (**RQ1 & RQ2**).
  * **Months 2–3:** Convert models to C++ (`TFLite Micro` and `emlearn`); flash onto ESP32; profile latency, SRAM, Flash, and clock-frequency energy (**RQ3**).
  * **Month 4:** Evaluate lightweight test-time feature normalization on the ESP32 and construct Pareto frontier plots.
  * **Month 5:** Thesis writing and final defence preparation.

---

### Shortlisted Topic 4 (Artificial Intelligence / Machine Learning — NLP & Trustworthy AI)

#### Proposed Thesis Title
> **"Faithfulness Under Compression: Auditing and Mitigating Span-Level RAG Hallucinations in Quantized Small Language Models Under Conflicting Contexts"**

* **Research Problem:** To avoid cloud API costs and data privacy leaks, developers deploy Retrieval-Augmented Generation (RAG) using quantized (`INT4`/`INT8`) Small Language Models (`1B–7B` parameters, such as `Qwen-2.5-3B`, `Llama-3.2-3B`, `Gemma-2-2B`). However, when retrieved passages contain irrelevant distractors or conflicting information, compressed SLMs frequently generate **subtle, span-level hallucinations** (mixing parametric memory with retrieved facts or misattributing claims).
* **Existing Research:** Benchmarks like `RAGTruth` (ACL 2024) and `HaluEval` evaluate unquantized `7B–70B` models on clean retrieved chunks, typically relying on expensive GPT-4 judges for coarse binary hallucination labels.
* **Main Gap:** Existing studies have not systematically quantified how **post-training weight quantization (`FP16` vs. `INT8` vs. `INT4`)** interacts with **retriever noise/conflict** to trigger *Evident vs. Subtle* span-level hallucinations in Small Language Models (`1B–7B`), nor have they benchmarked zero-training decoding/verification defenses that run within a single consumer GPU's memory budget.
* **Proposed Research Direction:** Benchmark 3 open-weight SLMs (`Qwen-2.5-3B-Instruct`, `Llama-3.2-3B-Instruct`, `Gemma-2-2B-IT`) across `FP16`, `INT8`, and `INT4` precision on `RAGTruth` tasks under 3 context regimes (*Clean*, *Noisy Distractor Injection*, and *Factually Conflicting Chunks*), and evaluate lightweight **Contrastive Context Decoding (CAD)** and **Sentence-Level NLI/Entropy Filtering** to suppress hallucinations.

#### Concrete Research Questions (Section 4 Format)

| RQ | Hypothesis / Expected Outcome | Required Data | Method | Evaluation Metrics | Expected Contribution | Difficulty |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **RQ1:** How does post-training quantization (`FP16` $\rightarrow$ `INT8` $\rightarrow$ `INT4`) affect the incidence of *Subtle* versus *Evident* span-level hallucinations in Small Language Models (`2B–3B`) across QA and summarization tasks? | **H1:** While `INT8` preserves faithfulness within $1.5\%$ of `FP16`, `INT4` quantization significantly increases *Subtle Baseless Info* and *Subtle Conflict* spans (by $8\text{--}15\%$) due to degraded attention sharpness over long contexts. | `RAGTruth` dataset (ACL 2024; QA & Summarization subsets, ~2,000 test instances). | Run `Qwen-2.5-3B`, `Llama-3.2-3B`, and `Gemma-2-2B` in `FP16`, `INT8` (`bitsandbytes`/GGUF), and `INT4` (`AWQ`/`NF4`). Evaluate generated responses against ground-truth references and a calibrated DeBERTa-v3 NLI / span verifier. | Case-Level Hallucination Rate, Span-Level Precision/Recall/F1 (Evident vs. Subtle), ROUGE-L, Token Entropy. | First fine-grained matrix of quantization-induced hallucination drift in modern `2B–3B` SLMs. | **Medium** (Ideal for 2-Month Pre-Defence) |
| **RQ2:** How do quantized SLMs behave when top-$k$ retrieved passages contain irrelevant distractors or mutually contradictory claims? | **H2:** Under conflicting chunks, `INT4` SLMs exhibit higher "parametric fallback" (ignoring retrieved context in favor of pre-training priors) and fail to flag contradictions compared to `FP16` models. | `RAGTruth` QA subset augmented with 1–3 distractor chunks and controlled entity/date/number conflict perturbations. | Systematically vary distractor ratio ($0\%, 50\%, 75\%$) and inject counter-factual conflicting sentences; measure context adherence vs. parametric leakage. | Context Adherence Score, Conflict Detection Rate, Hallucination Span Density. | Exposes the compound vulnerability of model compression + imperfect retrieval. | **Medium** |
| **RQ3:** Can training-free **Context-Aware Contrastive Decoding (CAD)** or **Sentence-Level NLI + Token-Entropy Self-Verification** mitigate hallucinations in `INT4` SLMs without exceeding consumer GPU latency budgets? | **H3:** Contrastive decoding (amplifying logit differences with vs. without context) combined with lightweight `DeBERTa-v3-large` NLI sentence verification will cut `INT4` hallucination rates by $>30\%$ while adding $<150\text{ ms}$ overhead per response. | Perturbed and clean `RAGTruth` test sets from RQ1 & RQ2. | Implement CAD ($\text{logit}_{\text{final}} = (1+\alpha)\text{logit}(y|x,c) - \alpha\text{logit}(y|x)$) and compare against sentence-level NLI filtering (`DeBERTa-v3` entailment check). | $\Delta$ Hallucination F1, Faithfulness Win-Rate, Latency (ms/token), Peak VRAM (GB). | Practical, zero-training defense allowing `INT4` SLMs to match `FP16` faithfulness on edge/consumer GPUs. | **Medium–High** |

#### Feasibility Audit (Section 5)
* **Technical Feasibility:** Python, PyTorch, HuggingFace `transformers`, `bitsandbytes` / `autoawq` / `llama-cpp-python`.
* **Data Feasibility:** `RAGTruth` is 100% open-source on GitHub (`ParticleMedia/RAGTruth`).
* **Experimental Feasibility:** A `2B–3B` parameter model in `FP16` takes only `~5–6 GB` VRAM (`~2 GB` in `INT4`!). Every single experiment runs comfortably on **free Kaggle (`2×16 GB T4` GPUs, 30 hrs/week)**, **Google Colab (`16 GB T4`)**, or a local RTX 3060/4060 laptop.
* **Risks & Fallback Plan:**
  * *Risk:* Evaluating free-form generated text for span-level hallucinations without spending `$100` on GPT-4 API calls requires a reliable local evaluator.
  * *Fallback Plan:* Use the open-source **`RAGTruth` fine-tuned Llama/Mistral evaluator checkpoint** or a lightweight **`DeBERTa-v3-large` NLI entailment + token-overlap pipeline** paired with a stratified human verification sample ($200$ responses double-coded by two thesis teammates, reporting Cohen's $\kappa$). Reviewers love human-verified Cohen's $\kappa$ agreement!
* **5-Month Timeline:**
  * **Weeks 1–2:** Literature review on RAG faithfulness (`RAGTruth`, CAD); download dataset and set up local/Kaggle inference + NLI evaluation pipeline.
  * **Weeks 3–4:** Run `FP16`, `INT8`, and `INT4` inference for 3 SLMs on `RAGTruth` QA & Summarization subsets (**RQ1**).
  * **Month 2 (Pre-Defence):** Present **RQ1** quantization vs. hallucination results and evaluation pipeline validation at Pre-Defence.
  * **Months 2–3:** Generate distractor and conflict perturbations (**RQ2**); implement Contrastive Context Decoding and NLI sentence verification (**RQ3**).
  * **Month 4:** Conduct human inter-annotator agreement validation ($n=200$ samples, Cohen's $\kappa$), latency/VRAM profiling, and statistical tests.
  * **Month 5:** Thesis writing and final defence preparation.

---

### Shortlisted Topic 5 (Human-Computer Interaction — HCI & Software Engineering)

#### Proposed Thesis Title
> **"Disrupting Automation Bias in AI-Assisted Programming: A Controlled Study of Uncertainty Highlighting and Cognitive-Forcing Scaffolding on Bug Detection and Mental Workload"**

* **Research Problem:** While LLM coding assistants accelerate code drafting, programmers—especially undergraduate students and junior developers—frequently suffer from **automation bias (over-reliance)**, accepting AI-generated code containing subtle off-by-one errors, unhandled edge cases, or security flaws without deep inspection.
* **Existing Research:** Prior CHI and ICSE studies (Vaithilingam et al., 2022; Barke et al., 2023; Perry et al., CCS 2023) demonstrate that users write less secure or buggy code with AI assistants while *believing* their code is correct.
* **Main Gap:** Existing studies largely diagnose over-reliance in standard chat/autocomplete UIs or rely on subjective satisfaction surveys (SUS), leaving a critical empirical gap regarding **which specific UI scaffolding designs** (passive confidence visualization vs. active cognitive-forcing verification prompts) effectively increase **objective defect detection** without causing unacceptable spikes in **NASA-TLX cognitive workload**.
* **Proposed Research Direction:** Develop a lightweight web-based code-review environment with 3 counterbalanced interface conditions (*C1: Standard AI Chat Output*, *C2: Token/Line-Level Uncertainty & Risk Highlighting*, *C3: Cognitive-Forcing Interactive Verification Checklist*) and conduct a formal within-subjects user study ($N=30\text{--}36$ CSE students) inspecting AI-generated functions with seeded logical and security bugs.

#### Concrete Research Questions (Section 4 Format)

| RQ | Hypothesis / Expected Outcome | Required Data | Method | Evaluation Metrics | Expected Contribution | Difficulty |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **RQ1:** How do passive uncertainty highlighting (*C2*) and active cognitive-forcing checklists (*C3*) impact programmers' objective detection rate of seeded logical and security bugs compared to standard LLM output (*C1*)? | **H1:** Both *C2* and *C3* will significantly increase bug detection accuracy over *C1* ($p < 0.01$), with *C3* achieving the highest detection rate on subtle edge-case bugs by forcing mental simulation before code acceptance. | 9 curated Python/C++ programming tasks with seeded AI-generated bugs; telemetry from $N=30\text{--}36$ CSE students. | $3 \times 3$ Latin-square counterbalanced within-subjects experiment. Each participant reviews 3 tasks per UI condition. | Bug Detection Rate (%), False Positive Rate (flagging correct lines), Fix Accuracy (%), Generalized Linear Mixed Models (GLMM) / Friedman test. | Empirical proof of which UI intervention actually prevents buggy AI code acceptance. | **Medium** (Prototype + Pilot ready for Month 2 Pre-Defence) |
| **RQ2:** What is the trade-off between objective verification accuracy, task completion time, and subjective cognitive workload (`NASA-TLX` subscales) across the three interface designs? | **H2:** *C3* (Cognitive-Forcing) will increase *Mental Demand* and *Time-on-Task* by $20\text{--}30\%$ compared to *C1*, whereas *C2* (Uncertainty Highlighting) will offer a superior Pareto balance—improving bug discovery with minimal increase in *Frustration* or *Temporal Demand*. | Post-condition raw **NASA-TLX** questionnaires + automated timestamped interaction logs from the $N=30\text{--}36$ participants. | Collect 6-subscale NASA-TLX after each condition alongside objective dwell time, line-hover events, and test-run counts. | NASA-TLX Subscale Scores (Mental, Temporal, Effort, Frustration), Inspection Time (sec), Efficiency (Bugs Found / Minute). | Resolves the methodological disconnect between subjective workload and objective verification in HAI. | **Medium** |
| **RQ3:** How does programmer prior experience (e.g., competitive programming / GPA tier) moderate the effectiveness of AI explanation scaffolding and over-reliance calibration? | **H3:** Lower-experience students will benefit disproportionately from structured checklists (*C3*), whereas higher-experience students will prefer non-intrusive uncertainty highlights (*C2*) and exhibit lower baseline over-reliance. | Pre-study programming skill screening + behavioral interaction logs. | Subgroup moderation analysis and correlation between perceived AI trust and actual verification accuracy (Trust Calibration Error). | Trust Calibration Gap ($|\text{Confidence} - \text{Accuracy}|$), Interaction Term Significance ($p$-value). | Design guidelines for adaptive, skill-aware AI coding interfaces. | **Low–Medium** |

#### Feasibility Audit (Section 5)
* **Technical Feasibility:** A simple React/Next.js or Python Streamlit/Flask web app that displays pre-generated LLM code snippets, highlights specific lines (*C2*), or requires answering 2 micro-questions before clicking "Accept Code" (*C3*), and logs clicks/timestamps to SQLite/CSV. **No live expensive LLM API is even required during the user study** because the AI responses and uncertainty highlights are pre-computed and controlled across all participants!
* **Data Feasibility:** You recruit **$N=30\text{--}36$ fellow CSE undergraduate students** from your own department. Running 30 students (can be done in batches of 5–6 in a campus computer lab) takes only 6 hours of lab time total!
* **Experimental Feasibility:** 100% reproducible, zero hardware cost, and uses gold-standard CHI statistical analysis (`scipy`/`statsmodels`/`pingouin` in Python).
* **Risks & Fallback Plan:**
  * *Risk:* Seeded bugs might be too easy (everyone finds them) or too hard (nobody finds them), causing ceiling/floor effects.
  * *Fallback Plan:* Run a **5-student pilot study in Week 6** (before Pre-Defence) to calibrate bug difficulty so baseline (*C1*) detection sits near $35\text{--}45\%$, leaving ample statistical room to measure improvement in *C2* and *C3*.
* **5-Month Timeline:**
  * **Weeks 1–2:** Literature review on Human-AI over-reliance, cognitive forcing functions (Buçinca et al., CHI 2021), and NASA-TLX methodology (Kosch et al., 2023).
  * **Weeks 3–5:** Curate 9 seeded-bug coding tasks; build the 3-condition web sandbox with automated telemetry + built-in NASA-TLX forms.
  * **Month 2 (Pre-Defence):** Run pilot study ($N=6$ students); present working experimental platform, task benchmark, and pilot data at Pre-Defence.
  * **Months 2–3:** Conduct main counterbalanced user study ($N=30\text{--}36$ CSE students).
  * **Month 4:** Run statistical analysis (Friedman, Wilcoxon signed-rank with Holm-Bonferroni correction, GLMMs, qualitative thematic coding of open-ended feedback).
  * **Month 5:** Thesis writing and final defence preparation.

---

### Shortlisted Topic 6 (Bioinformatics & Computational Biology)

#### Proposed Thesis Title
> **"Addressing Negative-Sampling Bias and Sequence-Homology Leakage in Explainable Multi-Task Antimicrobial and Hemolytic Peptide Prediction"**

* **Research Problem:** Machine learning models for discovering Antimicrobial Peptides (AMPs) against drug-resistant bacteria routinely claim $>93\%$ accuracy, yet most fail in practice because they are trained on trivial random negative samples from UniProt and evaluated without controlling for sequence homology or red-blood-cell toxicity (hemolysis).
* **Existing Research:** Recent models (2022–2025) apply Protein Language Models (`ESM-2`, `ProtBERT`) or GNNs/CNNs on sequences from `DBAASP`, `APD3`, or `CAMP`.
* **Main Gap:** Almost all existing studies evaluate AMP classifiers on random UniProt negative fragments and random splits, leaving model robustness under **physicochemically matched hard negatives, sequence-clustered splits (`CD-HIT < 40%`), and simultaneous non-hemolytic safety prediction** largely untested.
* **Proposed Research Direction:** Curate a leakage-free benchmark from `DBAASP v3` with experimentally verified MIC and hemolysis records; construct 3 negative-sampling regimes (*Random UniProt*, *Length/Charge-Matched Hard Negatives*, *Experimentally Inactive Peptides*) under homology-clustered splits; and evaluate hybrid `ESM-2` + biophysical descriptor architectures with SHAP residue/property attribution.

#### Concrete Research Questions (Section 4 Format)

| RQ | Hypothesis / Expected Outcome | Required Data | Method | Evaluation Metrics | Expected Contribution | Difficulty |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **RQ1:** How much of the reported performance of modern AMP classifiers is an artifact of trivial random negative sampling versus sequence-homology leakage? | **H1:** Switching from Random UniProt negatives + Random splits to Length/Charge-Matched Hard Negatives + Homology-Clustered splits ($<40\%$ identity) will reduce MCC by $20\text{--}35\%$ and expose shortcuts in black-box sequence models. | `DBAASP v3` (~18k peptides) + UniProt non-secretory/secretory background sets. | Construct a $3 \times 2$ benchmark grid (3 Negative Sampling strategies $\times$ Random vs. Homology-Clustered splits). Train RF, LightGBM, BiLSTM, and `ESM2-t12_35M` MLP. | MCC, PR-AUC, ROC-AUC, Sensitivity at $95\%$ Specificity. | Exposes and quantifies the dual inflation from negative-sampling bias and homology leakage in AMP literature. | **Low–Medium** (Ideal for 2-Month Pre-Defence) |
| **RQ2:** Does fusing explicit biophysical descriptors (amphipathicity, hydrophobic moment, Boman index, net charge) with frozen `ESM-2` embeddings improve generalization on hard negatives and joint hemolytic toxicity prediction? | **H2:** While `ESM-2` alone captures evolutionary motifs, concatenating explicit helical/amphipathic biophysical descriptors + multi-task learning (AMP activity + Hemolysis) will improve hard-negative MCC and reduce false-positive toxic candidates. | `DBAASP v3` subset with both bacterial MIC and human erythrocyte hemolysis ($\text{HC}_{50}$) annotations. | Extract 45 biophysical descriptors (`modlAMP`/`peptides` Python library) + `ESM-2` embeddings; compare single-task vs. multi-task gated fusion models. | Multi-Task Macro-MCC, Safe-AMP Precision@100 (Active $\land$ Non-Hemolytic). | A lightweight, biologically grounded multi-task screening model for safe therapeutic peptides. | **Medium** |
| **RQ3:** Do feature attributions (SHAP / Integrated Gradients) shift toward biologically valid cationic/amphipathic motifs when models are trained on hard negatives rather than random negatives? | **H3:** Models trained on random negatives assign high SHAP importance to sequence length and background amino acid frequencies, whereas hard-negative-trained models focus on biologically validated cationic ($\text{K}, \text{R}$) and hydrophobic ($\text{W}, \text{L}$) spatial periodicity. | Trained models from RQ1 & RQ2 + known canonical AMP families (e.g., Magainins, Cecropins). | Compute TreeSHAP / DeepSHAP on biophysical features and residue-level Integrated Gradients on `ESM-2` tokens. | Top-10 Feature Rank Stability (Kendall's $\tau$), Motif Alignment Score with known wet-lab structure-activity data. | Connects dataset curation directly to biological explainability and trustworthiness. | **Medium** |

#### Feasibility Audit (Section 5)
* **Technical Feasibility:** Python, `peptides` / `modlAMP` / `Biopython`, `scikit-learn`, `lightgbm`, `shap`, and HuggingFace `ESM-2`.
* **Data Feasibility:** `DBAASP v3` and UniProt are 100% public and downloadable as CSV/FASTA files (`<50 MB` total!).
* **Experimental Feasibility:** Peptide sequences are tiny ($10\text{--}50$ amino acids). Extracting `ESM-2` embeddings for $20,000$ short peptides takes **less than 8 minutes** on a free Colab T4 GPU. All training and SHAP analyses run in minutes on a standard laptop.
* **Risks & Fallback Plan:**
  * *Risk:* Fewer peptides in `DBAASP` have standardized quantitative $\text{HC}_{50}$ hemolysis curves than antimicrobial MIC values.
  * *Fallback Plan:* Use binary hemolytic labels standardized in existing public subsets (`HemoPI` / `DBAASP` curated hemolytic benchmark, ~3,500 peptides) alongside the main AMP dataset, training a transfer/multi-head head without needing raw dose-response curve fitting.
* **5-Month Timeline:**
  * **Weeks 1–2:** Literature review on AMP prediction, hemolytic toxicity, and negative sampling bias; download `DBAASP v3` and `HemoPI`.
  * **Weeks 3–4:** Build sequence clustering pipeline and generate the 3 negative-sampling datasets; extract `peptides` biophysical features + `ESM-2` embeddings.
  * **Month 2 (Pre-Defence):** Present **RQ1** empirical matrix showing performance collapse from Random Negatives to Hard Negatives.
  * **Months 2–3:** Implement hybrid `ESM-2` + Biophysical Multi-Task model (**RQ2**) and run hyperparameter ablations.
  * **Month 4:** Run SHAP and residue attribution analyses (**RQ3**) and statistical significance tests.
  * **Month 5:** Thesis writing and final defence preparation.

---

### Shortlisted Topic 7 (Human-Computer Interaction — Web Accessibility & AI)

#### Proposed Thesis Title
> **"From Syntactic Validity to Assistive Usability: Benchmarking and Self-Repairing Web Accessibility (WCAG 2.2) Violations in LLM-Generated User Interfaces"**

* **Research Problem:** Frontend developers increasingly rely on LLMs (`GPT-4o`, `Qwen2.5-Coder`, `Llama-3`) to generate HTML/CSS/React UI components. While visually appealing to sighted users, LLM-generated UIs routinely violate Web Content Accessibility Guidelines (WCAG 2.2)—producing broken ARIA roles, missing form labels, poor contrast, and keyboard navigation traps.
* **Existing Research:** Recent 2024–2025 studies (*FeedA11y*, CHI/ASSETS papers) evaluate frontier models on single-shot webpage generation using automated rule checkers (`axe-core`).
* **Main Gap:** Existing studies focus primarily on single-shot automated checker scores for proprietary models, leaving unexamined: (1) how **open-weight coding models (`7B–14B`) vs. frontier models** fail across specific interactive widget patterns (modals, comboboxes, tabs, dynamic tables), and (2) the **residual usability gap** between achieving "0 automated `axe-core` errors" via iterative feedback repair and actual **keyboard/screen-reader navigability**.
* **Proposed Research Direction:** Create a structured benchmark of 160 interactive UI component tasks across 8 WAI-ARIA Authoring Practices categories; evaluate 4 LLMs across *Zero-Shot*, *Accessibility-Chain-of-Thought Prompting*, and *Automated `Playwright` + `axe-core` Iterative Self-Repair*; and audit a stratified subset using structured keyboard-traversal and screen-reader (NVDA) rubrics.

#### Concrete Research Questions (Section 4 Format)

| RQ | Hypothesis / Expected Outcome | Required Data | Method | Evaluation Metrics | Expected Contribution | Difficulty |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **RQ1:** What is the taxonomy and severity distribution of WCAG 2.2 and WAI-ARIA violations produced by modern open-weight vs. proprietary LLMs across interactive UI component archetypes? | **H1:** While static components (cards, headers) exhibit mostly minor contrast/alt-text errors, stateful interactive widgets (modals, autocomplete comboboxes, accordions) fail in $>70\%$ of zero-shot generations due to broken ARIA state attributes and focus management. | 160 UI component prompts across 8 WAI-ARIA categories $\times$ 4 LLMs (`Qwen2.5-Coder-7B`, `Llama-3.1-8B`, `DeepSeek-Coder`, `GPT-4o-mini` / `Gemini-Flash`). | Render generated HTML/JS in headless Chromium via `Playwright`; execute `axe-core` and `Pa11y` automated scans across default and interacted states. | Violation Count per Component, Severity-Weighted Error Score (Critical/Serious/Moderate), Pass Rate (%) by WCAG Principle (Perceivable, Operable, Understandable, Robust). | Fine-grained empirical taxonomy of where LLM code generators fail on interactive web accessibility. | **Low–Medium** (Ideal for 2-Month Pre-Defence) |
| **RQ2:** How effectively does an automated DOM + `axe-core` compiler-style feedback loop repair accessibility violations across 1–3 self-correction iterations compared to static prompt engineering? | **H2:** Iterative execution-guided repair (`Playwright` DOM tree + `axe-core` violation trace fed back to the LLM) will eliminate $>85\%$ of detectable WCAG violations within 2 iterations, outperforming static accessibility system prompts by $>35\%$. | Failing UI components from RQ1 (approx. 400–500 component instances). | Compare *Static A11y Prompting* vs. *1-Turn, 2-Turn, and 3-Turn Automated Audit-Feedback Repair* without human intervention. | Repair Success Rate (%), Mean Iterations to Zero Automated Errors, Regression Rate (new visual/layout breakage). | Demonstrates a practical, automated CI/CD-ready self-repair pipeline for accessible UI generation. | **Medium** |
| **RQ3:** When an LLM-repaired component achieves "zero automated `axe-core` errors," what functional accessibility barriers still remain during keyboard-only and screen-reader (NVDA) traversal? | **H3:** Automated repair resolves static attribute errors (missing `aria-label`, contrast) but leaves $25\text{--}40\%$ of dynamic interaction flaws (focus not trapped in modal, missing `aria-live` state announcements, illogical Tab order) undetected by `axe-core`. | Stratified sample of 48 "axe-clean" repaired components + custom automated keyboard-focus script + structured NVDA screen-reader protocol. | Run an automated `Playwright` `Tab`/`Escape`/`Arrow` focus-order verification script + dual-evaluator structured NVDA screen-reader rubric (WAI-ARIA APG compliance checklist). | Keyboard Trap Rate (%), Focus-Order Fidelity, Screen-Reader Task Completion Score (0–5 rubric, Cohen's $\kappa$). | Quantifies the critical boundary between *automated compliance* and *functional assistive usability*. | **Medium** |

#### Feasibility Audit (Section 5)
* **Technical Feasibility:** JavaScript/Node.js or Python with `Playwright`, `@axe-core/playwright`, `Pa11y`, and free/low-cost LLM APIs (Google Gemini Flash free tier / Groq / Ollama local).
* **Data Feasibility:** WAI-ARIA Authoring Practices Guide (APG) specifications and `Enrico`/`Mind2Web` UI task prompts are 100% public.
* **Experimental Feasibility:** Rendering and auditing 160 components via headless `Playwright` + `axe-core` takes **under 10 minutes per run** on any laptop! And NVDA is a 100% free, open-source Windows screen reader.
* **Risks & Fallback Plan:**
  * *Risk:* Recruiting external blind/low-vision participants can be difficult within 4 months.
  * *Fallback Plan:* Frame **RQ3** explicitly as a **WAI-ARIA Authoring Practices Conformance & Screen-Reader Protocol Audit** conducted via automated keyboard-focus scripting (`document.activeElement` trace in Playwright) + two trained researchers executing the official W3C WAI-ARIA APG screen-reader test plans in NVDA (reporting inter-rater reliability Cohen's $\kappa$). This is a widely accepted, rigorous methodology at ACM ASSETS and CHI when paired with large-scale automated benchmarking.
* **5-Month Timeline:**
  * **Weeks 1–2:** Literature review on LLM UI generation and WCAG/ARIA auditing (*FeedA11y*, W3C WAI-ARIA APG); design the 160-prompt UI benchmark across 8 widget types.
  * **Weeks 3–4:** Build the automated `Playwright` + `axe-core` + `Pa11y` headless rendering and auditing harness.
  * **Month 2 (Pre-Defence):** Complete **RQ1** zero-shot vs. prompted evaluation across 4 models; present error taxonomy at Pre-Defence.
  * **Months 2–3:** Implement the iterative DOM + `axe-core` feedback self-repair loop (**RQ2**) and automated `Playwright` keyboard-traversal checker.
  * **Month 4:** Conduct the dual-evaluator NVDA screen-reader conformance audit on 48 repaired widgets (**RQ3**) and statistical analysis.
  * **Month 5:** Thesis writing and final defence preparation.

---

## 4. Publishability, Defensibility & Venue Reality Check (Section 12)

As requested, "high publication potential" does **not** mean hunting for predatory or pay-to-publish journals with 80% acceptance rates. Instead, a strong undergraduate thesis should target **legitimate, indexed (Scopus / Web of Science / CORE / DBLP), peer-reviewed venues** where the **methodology fits the venue's appetite**.

| Target Tier | Representative Venues Across the 4 Domains | Typical Acceptance Rate (Where Publicly Known) | Why / When Your Undergraduate Thesis Fits Here |
| :--- | :--- | :--- | :--- |
| **Tier 1: Top Flagship Conferences (Main Track)** | • **HCI:** ACM CHI, ACM ASSETS, CSCW<br>• **AI/ML:** NeurIPS / ICML / ICLR (Datasets & Benchmarks Track), ACL / EMNLP<br>• **Bioinformatics:** ISMB, RECOMB<br>• **IoT:** ACM SenSys, IPSN | ~18% – 26% (*CHI main track ~24–26%; ACL/EMNLP ~20–23% plus ~15% in Findings; ASSETS ~25–28%*) | **Stretch Target:** Achievable if your execution of **Topic 1, 2, 4, 5, or 7** is statistically airtight, uncovers a striking empirical failure mode (e.g., leakage collapse or `INT4` RAG conflict drift), and is co-authored with an advisor experienced in academic writing. *ACL/EMNLP Findings* and *NeurIPS Datasets & Benchmarks* specifically reward rigorous empirical evaluation papers! |
| **Tier 2: Reputable Q1 / Q2 Journals (No Deadline Pressure — Ideal for Undergrad Thesis Lifecycle)** | • **IoT:** *IEEE Internet of Things Journal* (Q1), *Computer Communications* (Elsevier, Q1), *IEEE Access* (Q1/Q2, ~27–30% acceptance), *Sensors* (Q2)<br>• **Bioinformatics:** *Briefings in Bioinformatics* (Oxford, Q1), *Bioinformatics* (Oxford, Q1), *Computers in Biology and Medicine* (Elsevier, Q1), *IEEE/ACM TCBB* (Q1/Q2)<br>• **AI/ML:** *Expert Systems with Applications* (Q1), *Pattern Recognition* (Q1), *Neurocomputing* (Q1/Q2)<br>• **HCI:** *International Journal of Human-Computer Studies (IJHCS)* (Q1), *Behaviour & Information Technology* (Q1/Q2) | Varies (~15% – 35% depending on journal; allows **Revise & Resubmit** unlike one-shot conferences) | **Best Strategic Fit for Undergraduate Theses:** Because your thesis finishes in Month 5, journal submission allows you to submit the polished manuscript right after your final defence and respond to reviewer comments via a *Major/Minor Revision* cycle—dramatically increasing eventual publication probability compared to a single pass/fail conference deadline. |
| **Tier 3: Flagship Conference Workshops, Late-Breaking Work, & Regional IEEE/ACM Conferences** | • **HCI:** ACM CHI Late-Breaking Work (LBW), OzCHI, NordiCHI, ACM COMPASS<br>• **AI/ML:** NeurIPS/ICML/ACL Workshops (e.g., *Table Representation Learning Workshop at NeurIPS*, *Trustworthy NLP Workshop at ACL*)<br>• **Bioinformatics:** IEEE BIBM, APBC<br>• **IoT:** IEEE ICC / GLOBECOM, ACM MobiSys/SenSys Workshops | ~30% – 45% for workshops / LBW; ~28% – 38% for IEEE ICC / GLOBECOM / BIBM | **High-Probability Fast Publication for Grad School Applications:** Submitting a 4–8 page version of your thesis to a **NeurIPS/ICML/ACL/CHI Workshop** gives you a peer-reviewed citation at a world-famous venue within 2–3 months, while preserving your ability to submit the extended 14-page version to a Q1/Q2 journal! |

---

## 5. Final Recommendation (Section 13)

### 5.1 Best Domain Overall for Your Constraints
**Winner: Bioinformatics & Computational Biology (Dry-Lab Methodological/Sequence Track)** — closely tied with **Evaluation-Centric AI/ML (Tabular / Small-Model RAG)**.

* **Why?** Both domains allow you to ask **high-impact, globally relevant scientific questions** using **100% public, gold-standard datasets** (`PyTDC`, `DBAASP`, `OpenML`, `RAGTruth`) that fit in `<500 MB` of storage and run on a single laptop + free Google Colab/Kaggle T4 GPU. Unlike IoT (which carries hardware shipping/debugging risks) or HCI (which carries participant scheduling overhead), dry-lab Bioinformatics and Evaluation-Centric AI/ML have **zero external logistical dependencies**. You can produce your first baseline table in Week 3, guaranteeing a stress-free **2-Month Pre-Defence**.

---

### 5.2 Best 3 Topics Overall

1. **#1 Overall (Bioinformatics / AI-for-Science):** **Topic 1 — Leakage-Free & Cold-Start Drug-Target Interaction/Affinity Benchmarking (`PyTDC` + `DataSAIL` + `ESM-2`)** *(or its twin, Topic 6 on Hard-Negative Antimicrobial Peptide Screening)*.
2. **#2 Overall (AI/ML — Data-Centric Foundation Models):** **Topic 2 — Tabular Foundation Models (`TabPFN`) vs. Gradient Boosted Trees Under Non-Random Missingness (MNAR), Covariate Shift, and Calibration Drift**.
3. **#3 Overall (IoT Edge Security & Hardware-in-the-Loop):** **Topic 3 — Cross-Dataset Generalization (`CICIoT2023` $\leftrightarrow$ `Edge-IIoTset`) and Physical Microcontroller (`ESP32`) Profiling of Quantized TinyML Intrusion Detection Systems**.
   *(Note: If you strongly prefer **HCI**, replace #3 with **Topic 5: Disrupting Automation Bias in AI Code Review** or **Topic 7: Automated WCAG 2.2 Self-Repair in LLM UIs**—both are outstanding and 100% achievable in 4–5 months).*

---

### 5.3 The Single Best Overall Topic (and Its Trade-Offs)

If you want the **highest probability of a standout 2-month pre-defence, a smooth 4–5 month completion, a publishable Q1/Q2 or Workshop paper, and an impressive story for Master's/PhD scholarship interviews**, choose:

> 🏆 **Topic 1: Quantifying and Mitigating Sequence-Homology and Scaffold Data Leakage in Protein Language Model-Based Drug-Target Affinity Prediction**  
> *(Or **Topic 2: Tabular Foundation Models (`TabPFN`) vs. GBDTs Under MNAR Missingness & Distribution Shift** if you prefer zero biological terminology).*

#### Why Topic 1 (paired with the methodology of Topic 2) Is the Optimal Choice:
1. **Guaranteed 2-Month Pre-Defence:** By Week 4, using `PyTDC` and cached `ESM-2` embeddings, you will already have concrete empirical graphs showing how DTI model accuracy drops across *Random $\rightarrow$ Cold-Drug $\rightarrow$ Cold-Target $\rightarrow$ Homology-Clustered* splits. Your pre-defence committee will see real numbers, not vague promises.
2. **Even "Negative" Results Are Publishable:** Because your research question asks *"How severely does leakage inflate complex models, and when do regularized simpler models beat cross-attention?"*, **every experimental outcome is scientifically meaningful**. You are not gambling on a new heuristic beating state-of-the-art by $0.5\%$.
3. **Massive PhD / Scholarship Appeal:** Graduate admissions committees in the US, Europe, Canada, and Australia are heavily funded in **AI for Science / Trustworthy Biomedical ML**. Showing that you understand **out-of-distribution generalization, sequence-homology leakage, representation learning (`ESM-2`), and uncertainty calibration (ECE)** immediately sets you apart from 95% of undergraduate applicants who only ran `ResNet50` on a Kaggle image dataset.
4. **Zero Cost & Tiny Compute Footprint:** Requires `$0` budget and `<2 hours` of GPU time to precompute protein embeddings once.

#### Honest Trade-Offs to Keep in Mind:
* **Trade-Off 1 (Domain Terminology in Topic 1):** You will spend 10–14 days learning basic computational drug-discovery terms (SMILES strings, Murcko scaffolds, sequence homology, Concordance Index). If you and your teammates dislike biology terms, choose **Topic 2 (Tabular ML under MNAR & Shift)** or **Topic 4 (Quantized SLM RAG Hallucinations)**—they share the exact same experimental rigor with pure CS terminology.
* **Trade-Off 2 (No Physical Hardware Demo):** If your university thesis committee strongly prefers seeing a physical circuit board or interactive web UI on the table during the defence, choose **Topic 3 (ESP32 TinyML Cross-Dataset IDS)** or **Topic 5/7 (HCI Web Sandbox / Accessibility Repair)** instead.

---

### 5.4 Topics You Should Strictly Avoid (High Risk of Failure in 4–5 Months)

| Topic to Avoid | Domain | Why It Fails or Backfires in a 4–5 Month Undergraduate Thesis |
| :--- | :--- | :--- |
| **1. Generic "Smart City / Smart Agriculture / Smart Home" Hardware Prototypes** (e.g., Arduino + Soil Sensor + Blynk App) | IoT | Zero research gap; zero publication value at reputable IEEE/ACM venues; high risk of wasting time on wiring and sensor calibration without a testable scientific hypothesis. |
| **2. Training Heavy Deep Learning IDS Models (`CNN-BiLSTM-Attention`) on a Single Dataset (`NSL-KDD` or `CICIoT2023`) in Python Only** | IoT / AI | Completely oversaturated; reviewers reject single-dataset 99.9% accuracy claims due to shortcut leakage and lack of physical microcontroller verification. |
| **3. Building a Standard Web/Mobile App and Evaluating It Only with a 10-Question SUS Survey on 15 Friends** | HCI | Considered a software engineering class project, not HCI research. Lacks controlled experimental conditions, counterbalancing, and objective behavioral metrics. |
| **4. Clinical HCI or Medical AI Requiring Hospital IRB Approval or Real Patient Recruitment** | HCI / Bio / AI | Hospital ethics approvals, patient consent, and clinical scheduling routinely take 6–12 months, guaranteeing you will miss your 2-month pre-defence and 5-month final defence. |
| **5. 3D Molecular Dynamics (GROMACS) or Training Foundation Models / LLMs from Scratch** | Bio / AI | Computationally impossible on undergraduate hardware; high risk of running out of GPU memory and time before generating a single baseline table. |
| **6. Generic Transfer Learning on Medical X-Rays / Plant Leaves / Sentiment Analysis** | AI/ML | The single most oversaturated undergraduate topic globally; adds zero differentiation to Master's/PhD applications and faces immediate desk-rejection at serious venues. |
