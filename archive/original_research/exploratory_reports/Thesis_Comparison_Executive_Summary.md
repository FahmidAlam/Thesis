# Executive Summary: Comparative Evaluation of AI Thesis Reports (ChatGPT vs. Gemini vs. Perplexity)

> **Purpose:** A concise, high-density synthesis of `report_comparison.md`, `research_gap_validation.md`, and `final_thesis_recommendation.md` evaluating ChatGPT, Gemini, and Perplexity for your **2-month Pre-Defence** and **4–5 month Undergraduate CSE Thesis**.

---

## Part 1: Report Audit & Weighted Evaluation (`report_comparison.md`)

### 1.1 Inventory & Core Characteristics of the Three Reports
| Model | Volume & Format | Citations Provided | Core Strength | Primary Blind Spot / Flaw |
| :--- | :--- | :--- | :--- | :--- |
| **1. Gemini** (`91.75 / 100`) | 3 `.md` files (~18,800 words; 138 KB) | ~22 named benchmark & critique papers inline (no DOI URLs) | Deepest technical & execution blueprints (`PyTDC`, `TabPFN`, `ESP32` `emlearn`/`TFLite Micro`, `Playwright`/`axe-core`), realistic participant/compute scoping, and explicit Fallback Plans. | Lacks clickable DOI URLs in a formal bibliography; packs slightly ambitious RQ3 extensions that require relying on its Fallback Plans. |
| **2. ChatGPT** (`88.75 / 100`) | 3 `.md` files (~10,700 words; 73.8 KB) | **27 numbered, DOI/URL-linked 2022–2026 papers** in `gaps.md` | Best verifiable 2024–2026 bibliography (CHI 2025, ACL/EACL 2026, PMLR 2024, Nature Comms 2026), sharp HCI reliance framing, PLM pretraining overlap, and Bengali LLM ablations. | **Pre-Solved Gap Trap:** Its #1 RAG Evaluator topic and software-only IoT IDS topic were already executed in the very 2026 papers it cited (`TRIVIA+` ACL 2026; *Elangovan et al.* 2026). Over-scopes HCI at $N=60\text{--}120$. |
| **3. Perplexity** (`72.10 / 100`) | 2 `.pdf` + 1 `.md` (~3,300 words total) | 0 inline citations; 6 unlinked "reference leads" | Introduces **confidence-based abstention (Risk-Coverage curves)** under shift, **HCI error-recovery affordances**, nested CV, and Jaccard feature stability. | Extremely brief executive outlines; omits modern LLMs/RAG, PLMs (`ESM-2`), and Tabular Foundation Models (`TabPFN`); underestimates `TCGA`/`GEO` & `ERR@HRI` friction. |

### 1.2 Weighted Scoring Breakdown (Out of 100)
| Criterion | Weight | Gemini (/10) | ChatGPT (/10) | Perplexity (/10) | Winner & Key Reason |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Research-gap quality** | 20% | **9.3** *(18.60)* | 8.5 *(17.00)* | 7.8 *(15.60)* | **Gemini:** Multi-factor gaps (`INT4` SLM $\times$ RAG conflict; `ESP32` $\times$ cross-dataset IDS) not scooped by 2026 papers. |
| **Literature depth & relevance** | 15% | 9.0 *(13.50)* | **9.3** *(13.95)* | 5.8 *(8.70)* | **ChatGPT:** Incorporates brand-new 2025–2026 ACL, EACL, CHI, and Nature Comms findings. |
| **Citation/source reliability** | 15% | 8.4 *(12.60)* | **9.2** *(13.80)* | 5.5 *(8.25)* | **ChatGPT:** 27 verifiable DOIs/URLs in `gaps.md` (100% verified real). |
| **Research-question quality** | 10% | **9.4** *(9.40)* | 9.0 *(9.00)* | 7.8 *(7.80)* | **Gemini:** Quantitative hypotheses + explicit Month-2 Pre-Defence milestones. |
| **Methodological analysis** | 10% | **9.5** *(9.50)* | 8.8 *(8.80)* | 8.0 *(8.00)* | **Gemini:** Best dissection of shortcut features, SRAM overflow, MNAR missingness, and negative-sampling bias. |
| **Dataset/resource analysis** | 10% | **9.5** *(9.50)* | 8.5 *(8.50)* | 7.2 *(7.20)* | **Gemini:** Exact dataset sizes, Python loaders, and zero-bottleneck student scoping ($N=30\text{--}36$). |
| **Evaluation & metrics** | 10% | **9.5** *(9.50)* | 9.0 *(9.00)* | 8.5 *(8.50)* | **Gemini + Perplexity:** Wilcoxon/CD diagrams + ECE + MCU profiling + Risk-Coverage abstention. |
| **Undergraduate feasibility** | 5% | **9.1** *(4.55)* | 8.6 *(4.30)* | 8.5 *(4.25)* | **Gemini:** `<10 min` cached embeddings, `$8` ESP32, built-in Fallback Plans. |
| **Publication potential** | 5% | **9.2** *(4.60)* | 8.8 *(4.40)* | 7.6 *(3.80)* | **Gemini:** Targets Q1/Q2 journals and Datasets & Benchmarks tracks with un-scooped empirical matrices. |
| **TOTAL SCORE** | **100%** | **91.75 / 100** | **88.75 / 100** | **72.10 / 100** | **Best Strategy: Combine Gemini's Blueprints + ChatGPT's Citations + Perplexity's Abstention Metrics** |

---

## Part 2: Independent Gap Validation & Cross-Report Consensus (`research_gap_validation.md`)

### 2.1 Critical Independent Verification Discoveries (Oct 2026)
1. **The `TRIVIA+` (ACL 2026) Overlap in ChatGPT's #1 Topic:** ChatGPT recommended *"Reliability of Automated RAG Evaluation Under Long-Context Distractors and Label Noise"* citing **Chen et al. (ACL 2026)**. Independent verification revealed that Chen et al. **already introduced the `TRIVIA+` benchmark in that exact paper to stress-test hallucination detectors under long contexts and label noise!** To stay novel, you must combine ChatGPT's evaluator protocol with **Gemini's Quantized Small Language Models (`1B–7B` in `FP16`/`INT8`/`INT4`) under conflicting contexts**.
2. **The 2026 Software-Only IoT IDS Overlap:** ChatGPT cited **Elangovan et al. (Future Internet, 2026)** and **Rodríguez et al. (Internet of Things, 2026)**—both of which **already published software-only cross-dataset IoT IDS evaluations and label harmonization**. Therefore, a cross-dataset IoT IDS thesis in 2026–2027 **must** include **Gemini's physical `$8` `ESP32` C++ hardware profiling (`INT8` `TFLite Micro` vs. `emlearn` trees)** and **Perplexity's confidence-based abstention (Risk-Coverage curves)**.
3. **Bioinformatics Dual Leakage Synthesis:** Gemini identified **downstream sequence-homology & scaffold leakage** (*Joeres et al., Nature Comms 2025, `DataSAIL`*), while ChatGPT identified **upstream PLM pretraining overlap** (*Hermann et al., PMLR 2024*). Combining both in `PyTDC` (`Davis`/`KIBA`) or `DBAASP v3` (AMPs) creates a top-tier dry-lab thesis.
4. **HCI Sample Size Resolution:** Ignore ChatGPT's unfunded $N=60\text{--}120$ adult target. A counterbalanced **$3 \times 3$ Latin-square within-subjects study with $N=30\text{--}36$ CSE students** (Gemini/Perplexity) yields `324` task observations and $>80\%$ statistical power.

### 2.2 Where All Three Reports Agree (High-Confidence Consensus)
* **Evaluation & Robustness > Inventing "Hybrid Architectures":** Testing where strong models break under distribution shift, leakage control, or hardware compression is far more publishable and feasible than proposing a random "CNN-BiLSTM-Attention" hybrid.
* **Calibration (`ECE`, Brier) & Macro/PR Metrics Are Mandatory:** Never rely on raw Accuracy for imbalanced IoT/Bio data or subjective SUS/trust surveys alone for HCI.
* **Run a Pilot Before Month 2 Pre-Defence:** Complete baseline reproduction and 1 pilot experiment by Week 4–6 before freezing the thesis proposal.

---

## Part 3: Top 5 Combined Thesis Directions & Final Verdict (`final_thesis_recommendation.md`)

| Rank | Combined Thesis Title & Domain | Merged Components (Gemini + ChatGPT + Perplexity) | Data, Compute & Cost | 2-Mo / 5-Mo Feasibility |
| :---: | :--- | :--- | :--- | :---: |
| **#1** | **[AI/ML — Tabular & Uncertainty]**<br>*When Do Tabular Foundation Models Falter? Benchmarking `TabPFN`, Deep Tabular Models, and GBDTs Under Non-Random Missingness (MNAR), Covariate Shift, and Selective Abstention* | **Gemini Topic 2** (20 `OpenML` datasets, `TabPFN` vs. `CatBoost`/`LightGBM` under MNAR & shift) + **Perplexity Topic 4** (`Risk-Coverage` selective abstention & post-hoc calibration) + **ChatGPT** (Wilcoxon/Friedman rank stability). | 20 `OpenML-CC18` / `WhyTrees` datasets (`<500 MB`). Laptop CPU + Free Colab T4 (`$0`). | **9.8 / 10**<br>**9.6 / 10** |
| **#2** | **[Bioinformatics — AI for Science]**<br>*Disentangling Pretraining Overlap, Sequence-Homology, and Scaffold Leakage in Protein Language Model-Based Drug-Target (`PyTDC`) & Peptide (`DBAASP`) Prediction* | **Gemini Topic 1 & 6** (`PyTDC` `Davis`/`KIBA` or `DBAASP` AMPs + `ESM-2` + `DataSAIL` splits + Deep CORAL/calibration) + **ChatGPT Shortlist D** (*Hermann et al. 2024* pretraining overlap bins). | `PyTDC` (`Davis`/`KIBA`) or `DBAASP v3` (`<150 MB`). `ESM-2` cached in `<10 mins` on Colab T4 (`$0`). | **9.5 / 10**<br>**9.5 / 10** |
| **#3** | **[IoT — Edge Security & TinyML]**<br>*Do Lightweight IoT Intrusion Detectors Generalize on Real Edge Hardware? A Cross-Dataset, Quantization (`INT8`), and Selective-Abstention Study on `ESP32` Microcontrollers* | **ChatGPT Shortlist C** (Label harmonization across `CICIoT2023` & `TON_IoT`) + **Gemini Topic 3** (`Edge-IIoTset` + C++ deployment via `emlearn` & `TFLite Micro` on physical `ESP32` at `80/160/240 MHz`) + **Perplexity Topic 1** (`Risk-Coverage` abstention). | `CICIoT2023`, `Edge-IIoTset`, `TON_IoT` subsets + **1 physical ESP32 board (`~$8` / `1,000 BDT`)**. | **9.2 / 10**<br>**9.0 / 10** |
| **#4** | **[AI/ML — Quantized SLMs & RAG]**<br>*Faithfulness and Evaluator Stability Under Compression: Stress-Testing Quantized Small Language Models (`1B–7B`, `FP16`/`INT8`/`INT4`) and Automated Judges in Noisy RAG* | **Gemini Topic 4** (`Qwen-2.5-3B`, `Llama-3.2-3B`, `Gemma-2-2B` in `FP16`/`INT8`/`INT4` under conflicting context + Contrastive Decoding) + **ChatGPT Shortlist A/E** (Evaluator Kendall's $\tau$ rank stability on `RAGTruth`/`MIRAGE`). | `RAGTruth` (ACL 2024) + `MIRAGE` perturbations. Free Kaggle `2×T4` / Colab T4 (`$0`). | **9.0 / 10**<br>**9.0 / 10** |
| **#5** | **[HCI — Human-AI Code Verification]**<br>*Calibrating Reliance and Error Recovery in AI-Assisted Programming: A Controlled Study of Uncertainty Cues, Source Evidence, and Cognitive-Forcing Scaffolding* | **Gemini Topic 5** (Seeded-bug code review sandbox with $N=30\text{--}36$ CS students + `NASA-TLX`) + **ChatGPT Shortlist B** (*Kim et al. CHI 2025* behavioral reliance vs. trust) + **Perplexity Topic 2** (Error-recovery speed). *(Alt: **Gemini Topic 7** Automated WCAG 2.2 UI Self-Repair).* | React/Streamlit code sandbox + **$N=30\text{--}36$ CSE students** ($3\times 3$ Latin square = 324 trials; `$0`). | **8.8 / 10**<br>**9.0 / 10** |

---

### Final Decision Rule: Which Single Topic Should You Pick Today?
* **Pick Combined Direction #1 (Tabular `TabPFN` vs. GBDTs under MNAR, Shift & Abstention)** if you want **pure CS/ML terminology**, zero hardware/participant dependencies, and working Month-2 Pre-Defence tables within 2 weeks.
* **Pick Combined Direction #2 (Leakage-Aware PLM Drug-Target / Peptide Prediction)** if you want **high-prestige AI-for-Science / Biomedical ML differentiation** for Master's/PhD scholarship applications.
* **Pick Combined Direction #3 (Cross-Dataset IoT IDS + Physical `ESP32` + Abstention)** if your thesis committee values a **physical microcontroller hardware demonstration** alongside rigorous machine learning evaluation.
