# Final Thesis Direction: Top Three Candidates, Overall Recommendation, Minimum Viable Thesis, and Two-Semester Execution Roadmap

**Companion Deliverables:**
* [emerging_cse_research_landscape.md](file:///f:/Thesis/emerging_cse_research_landscape.md) (Domain Landscapes & 69 Verified Sources)
* [emerging_cse_research_gaps.md](file:///f:/Thesis/emerging_cse_research_gaps.md) (Critical Gap Analysis & Saturation Checks)
* [undergrad_thesis_topic_shortlist.md](file:///f:/Thesis/undergrad_thesis_topic_shortlist.md) (6 Shortlisted Candidates, Novelty Matrix & Weighted Scoring)

---

## 1. Executive Summary of the Final Three Research Directions

Following our multi-domain investigation and weighted feasibility scoring in [undergrad_thesis_topic_shortlist.md](file:///f:/Thesis/undergrad_thesis_topic_shortlist.md), we select the **Top Three Finalist Research Directions** across distinct CSE areas—ensuring the selection is driven by empirical rigor and two-semester feasibility rather than AI hype:

| Rank | Finalist Thesis Title | Primary CSE Domain | Weighted Score | Compute & Hardware Required | Why It Made the Final 3 |
|---:|---|---|---:|---|---|
| **#1 (Overall Recommended)** | *Sink-Centric Program Slicing and Contrastive Commit Learning for Paired Vulnerability Detection in C/C++* | **Software Engineering, Program Analysis & Code Security** | **9.32 / 10** | 1 GPU (16 GB VRAM: Colab/Kaggle) + 16 GB RAM CPU | Solves a stark, quantified failure mode in ICSE 2025 (`PrimeVul` $<10\%$ `P-C`); 100% public data; zero human-subject or hardware delay risk. |
| **#2** | *Auditing and Mitigating Phylogenetic, Clonal, and Geographic Data Leakage in Machine Learning for Antimicrobial Resistance Prediction* | **Bioinformatics & Computational Biology** | **9.29 / 10** | **Zero GPU / Zero Wet-Lab** (16–32 GB RAM Laptop/PC) | Directly builds on 2025–2026 *Nature Communications* (`DataSAIL`) & *Bioinformatics* (`ALPAR`) tools; high global & South Asian public health impact; guaranteed publishable audit even under null ML results. |
| **#3** | *Compressed and Overconfident? Auditing and Mitigating Calibration and Hallucination-Probe Degradation in Quantized Multilingual LLMs* | **AI/ML Efficiency, Trustworthiness & Multilingual NLP** | **9.20 / 10** | 1 GPU (16–24 GB VRAM: Colab/Kaggle) | Unites EMNLP 2024 (`Marchisio et al.`), ICML 2024 (`Li et al.`), and *Nature* 2024 (`Farquhar/Kossen et al.`) with zero LLM pretraining required. |

> **Domain-Specific Alternative Note:** If your thesis supervisor specializes strictly in **Embedded Systems / IoT** or **Human-Computer Interaction (HCI)**, we also provide a concise bridge in Section 6 showing how to swap in **Topic 4 (TinyML On-Device Continual Drift Learning on ESP32-S3, Score: 8.77)** or **Topic 5 (*BornoVerify* Bilingual LLM Reliance Study, Score: 8.69)** from [undergrad_thesis_topic_shortlist.md](file:///f:/Thesis/undergrad_thesis_topic_shortlist.md).

---

## 2. Deep Specification of Finalist #1 (Software Engineering, Program Analysis & Code Security)

### 2.1 Final Thesis Title
**Sink-Centric Program Slicing and Contrastive Commit Learning for Paired Vulnerability Detection in C/C++**

### 2.2 Research Problem and Validated Gap
Deep learning and Large Language Model (LLM) vulnerability detectors routinely report $60\%\text{--}91\%$ F1 on legacy datasets (`Big-Vul`, `Devign`). However, when Ding et al. (ICSE 2025 [59]) evaluated SOTA code models (`CodeBERT`, `GraphCodeBERT`, `StarCoder2`, `CodeLlama`, `GPT-4`) on **PrimeVul-Paired**—which tests whether a detector can distinguish a real-world vulnerable function $f_{\text{vuln}}$ from its exact developer-patched version $f_{\text{patch}}$—**Pair-wise Correct (`P-C`) accuracy collapsed below $10\%$**. Over $80\%$ of the time, models predict the exact same label for both the vulnerable and patched code (`P-V` or `P-B`).
* **The Validated Gap:** Security commits typically modify only 1–5 lines (e.g., adding a bounds check or integer overflow guard) inside a 100–300 line function. Flat whole-function tokenization drowns out the localized patch signal in $>95\%$ unchanged boilerplate and encourages shortcut learning on project-specific variable names (Steenhoek et al., ICSE 2023 [61]). Combining **static backward/forward program slicing around CWE-sensitive sinks** (`Joern`/`Tree-sitter`) with **pair-wise contrastive commit learning (LoRA)** to explicitly separate $(f_{\text{vuln}}, f_{\text{patch}})$ representations has not been systematically benchmarked on `PrimeVul` and project-disjoint `DiverseVul` splits.

### 2.3 Strongest Research Questions
* **RQ1 (Context & Granularity Bottleneck):** How does replacing raw whole-function inputs with static CWE-sink-centric backward/forward program slices ($k \in \{1, 2, 3\}$ data/control-flow hops) impact Pair-wise Correct (`P-C`) accuracy and Vulnerability Detection Score (`VD-S` at $\text{FPR} \le 0.5\%$) on `PrimeVul`?
* **RQ2 (Contrastive Commit Supervision):** Does fine-tuning code language models (`UniXcoder-base`, `StarCoder2-3B`, `Qwen2.5-Coder-1.5B/7B`) with a joint **Binary Cross-Entropy + Pair-wise Commit Margin Contrastive Loss** over $(f_{\text{vuln}}, f_{\text{patch}})$ slices significantly reduce identical pair predictions (`P-V` + `P-B`) compared to unpaired training?
* **RQ3 (Shortcut Invariance & Cross-Project Generalization):** To what extent does sink-slicing + AST/PDG identifier normalization preserve `P-C` and `VD-S` under (a) semantics-preserving variable/function renaming [61] and (b) zero-shot transfer to unseen software projects in `DiverseVul` [60]?
* **RQ4 (Mechanistic Attribution Alignment):** Using Integrated Gradients (`Captum`), does sink-centric contrastive learning significantly increase the overlap between the model's top-$K$ attributed tokens and the ground-truth developer security patch lines?

### 2.4 Key Supporting and Competing Papers
* **Supporting Foundation:** Ding et al. (*ICSE 2025*, `PrimeVul` [59]); Steenhoek et al. (*ICSE 2023*, Integrated Gradients audit [61]); Croft et al. (*ICSE 2023*, Dataset quality audit [62]); Chen et al. (*RAID 2023*, `DiverseVul` [60]).
* **Competing Baselines to Beat:** Fu & Tantithamthavorn (*MSR 2022*, `LineVul` [63]); `UniXcoder` / `CodeT5+` / `StarCoder2` whole-function fine-tuning baselines in `PrimeVul` [59]; zero-shot/chain-of-thought LLM prompting (`Qwen2.5-Coder-7B`); and static analyzers (`Cppcheck`, `Semgrep`).

### 2.5 Proposed Method and Experimental Design
```mermaid
flowchart LR
    A["Raw C/C++ Commit Pair\n(f_vuln, f_patch) in PrimeVul"] --> B["Static Parser\n(Joern CPG / Tree-sitter AST)"]
    B --> C["Identify Security Sinks\n(Pointers, Arrays, Alloc, API)"]
    C --> D["Extract k-Hop Backward/Forward\nControl & Data-Flow Slices"]
    D --> E["Code Encoder + LoRA\n(UniXcoder / Qwen2.5-Coder)"]
    E --> F["Joint BCE + Pairwise\nContrastive Margin Loss"]
    F --> G["Evaluation:\n1. PrimeVul P-C & VD-S\n2. DiverseVul Cross-Project\n3. Identifier Renaming Audit\n4. Integrated Gradients Overlap"]
```
1. **Sink-Centric Slicer:** Use `Joern` or `Tree-sitter` to identify CWE-relevant sinks (pointer dereferences, array indexing, memory allocations `malloc`/`free`, string/buffer operations `memcpy`/`strcpy`, integer arithmetic inside conditions) and extract compact $k$-hop backward/forward control- and data-dependence slices.
2. **Pair-wise Contrastive Fine-Tuning:** Encode sliced pairs $(s_{\text{vuln}}, s_{\text{patch}})$ via `UniXcoder-base` (125M) and LoRA-adapted `Qwen2.5-Coder-1.5B` / `StarCoder2-3B`. Optimize $\mathcal{L} = \mathcal{L}_{\text{BCE}}(s_{\text{vuln}}, 1) + \mathcal{L}_{\text{BCE}}(s_{\text{patch}}, 0) + \lambda \max\big(0, m - D_{\cos}(h_{\text{vuln}}, h_{\text{patch}})\big)$.
3. **Metamorphic & Attribution Verification:** Evaluate models before and after AST-based variable renaming (`VAR_0`, `VAR_1`) and compute Integrated Gradients token attribution overlap (`Recall@K` on ground-truth patch diff lines).

### 2.6 Datasets, Resources, and Estimated Requirements
* **Datasets:** `PrimeVul` & `PrimeVul-Paired` ([GitHub](https://github.com/DLVulDet/PrimeVul), [HuggingFace](https://huggingface.co/datasets/columbia-sec/PrimeVul)) and `DiverseVul` ([GitHub](https://github.com/wagner-group/diversevul)).
* **Compute & Storage:** $<25\text{ GB}$ disk space; CPU for slicing (`Joern`/`Tree-sitter`); **1 GPU (16 GB VRAM: free Google Colab T4, Kaggle T4$\times$2, or local RTX 3090/4090)** for LoRA/encoder training (~40 minutes per epoch on a 25k stratified subset).

### 2.7 Evaluation Metrics and Baselines
* **Metrics:** Pair-wise metrics (`P-C`, `P-V`, `P-B`, `P-R` [59]), **VD-S** (False Negative Rate at $\text{FPR} \le 0.5\%$), Macro-F1, MCC, PR-AUC, and **Diff-Attribution Precision@10**.
* **Baselines:** `LineVul` (`CodeBERT`), whole-function `UniXcoder` & `StarCoder2`, `Semgrep`/`Cppcheck`, and `Qwen2.5-Coder` prompting.
* **Statistical Tests:** McNemar's test for paired `P-C` comparisons; 10,000-iteration paired bootstrap for `VD-S` and `PR-AUC` 95% CIs; Wilcoxon signed-rank test on attribution scores.

### 2.8 Expected Contribution
1. Empirical proof and quantification of how sink-centric program slicing resolves the context dilution bottleneck on `PrimeVul-Paired`.
2. A lightweight contrastive commit training objective that forces code models to learn patch semantics rather than project-level identifier shortcuts.
3. A CWE-stratified diagnostic taxonomy showing which vulnerability classes can be detected intra-procedurally vs. those requiring inter-procedural call graphs.

### 2.9 Main Limitations and Fallback Plan
* **Main Limitation:** `Joern`'s fuzzy C++ parser can struggle on macro-heavy or incomplete code snippets lacking header definitions.
* **Fallback Plan:** Use `tree-sitter-c` and `tree-sitter-cpp` (which parse arbitrary incomplete C/C++ functions with $100\%$ reliability in milliseconds) to extract AST + intra-function def-use variable chains around sink lines, and focus primary training on `UniXcoder-base` (125M) + `Qwen2.5-Coder-1.5B` LoRA.

### 2.10 Two-Semester Milestone Plan (Provisional 15 Weeks / Semester)
* **Semester 1 (Literature, Pipeline Setup, Baseline Reproduction & Pre-Defence):**
  * *Weeks 1–3:* Deep literature review of `PrimeVul` [59], `DiverseVul` [60], `Steenhoek et al.` [61], and `Croft et al.` [62]; download datasets.
  * *Weeks 4–6:* Build automated `Tree-sitter` / `Joern` C/C++ sink identification and $k$-hop slicing pipeline; validate on 500 `PrimeVul-Paired` functions.
  * *Weeks 7–10:* Reproduce whole-function `LineVul` (`CodeBERT`) and `UniXcoder` baselines on `PrimeVul-Paired`, verifying the $<10\%$ `P-C` baseline failure.
  * *Weeks 11–13:* Run initial RQ1 preliminary experiment (1-hop/2-hop slice vs. whole function on `UniXcoder`).
  * *Weeks 14–15:* Write thesis proposal report and deliver **Semester 1 Pre-Defence** with concrete baseline + preliminary RQ1 results.
* **Semester 2 (Contrastive Training, Robustness Audits, Analysis & Final Defence):**
  * *Weeks 1–4:* Implement and train the Pair-wise Commit Contrastive Loss across `UniXcoder`, `StarCoder2-3B` (LoRA), and `Qwen2.5-Coder-1.5B` (RQ2).
  * *Weeks 5–7:* Run AST identifier-anonymization robustness checks and cross-project zero-shot evaluation on `DiverseVul` (RQ3).
  * *Weeks 8–10:* Run `Captum` Integrated Gradients attribution analysis and CWE-wise error breakdown (RQ4); execute statistical significance tests (McNemar, bootstrap).
  * *Weeks 11–13:* Draft complete thesis manuscript (Introduction, Literature Review, Methodology, Experimental Results, Threats to Validity) and package open-source GitHub artifact.
  * *Weeks 14–15:* Incorporate supervisor feedback, finalize slides, and complete **Semester 2 Final Defence**.

### 2.11 Main Reasons the Topic Could Fail & How to Prevent Them
1. *Training on all 235,000 benign functions in `PrimeVul` on a slow GPU:* Prevent this by using the standard `PrimeVul-Paired` training pairs + a 1:5 stratified benign sample (~25,000 functions total) for representation learning, while evaluating on the full official `PrimeVul-Paired` test set.
2. *Over-slicing (removing the patched line):* Prevent this by computing "Slice Patch-Line Recall" during Semester 1 Week 6 to ensure $k=2$ hops retains $>92\%$ of security-relevant lines before training any neural models.

### 2.12 Why It Is Preferable to Relevant Alternatives
Unlike full `SWE-bench` agent repair (which requires terabytes of Docker containers and heavy API costs) or legacy `Big-Vul` classification (which is saturated and invalidated by $20\%\text{--}71\%$ label noise [62]), this topic targets a pristine 2025 ICSE benchmark (`PrimeVul` [59]), runs on 1 free GPU, and sits at the exact intersection of **Program Analysis + AI for SE** prized by top US/European CS departments.

---

## 3. Deep Specification of Finalist #2 (Bioinformatics & Computational Biology)

### 3.1 Final Thesis Title
**Auditing and Mitigating Phylogenetic, Clonal, and Geographic Data Leakage in Machine Learning for Antimicrobial Resistance Prediction**

### 3.2 Research Problem and Validated Gap
Machine learning models predicting bacterial antimicrobial resistance (AMR) from Whole-Genome Sequencing (WGS) data routinely report $>0.90\text{--}0.96$ ROC-AUC under standard random $k$-fold cross-validation (Ren et al., *Bioinformatics* 2022 [39]). However, because bacterial clinical isolates share clonal evolutionary ancestry, random splitting places nearly identical outbreak strains in both training and test sets. Models achieve inflated accuracy by memorizing lineage-specific "passenger mutations" rather than causal resistance genes—collapsing on unseen phylogenetic clades or underrepresented geographic regions (e.g., South Asia/Africa) and causing dangerous false-susceptible **Very Major Errors (VME)** (Joeres et al., *Nature Communications* 2025 [34]; Yurtseven et al., *Bioinformatics* 2026 [36]; Cheon et al., *Briefings in Bioinformatics* 2026 [37]).
* **The Validated Gap:** While Yurtseven et al. [36, 38] introduced the Phylogeny-Related Parallelism Score (`PRPS`) primarily on clonal *M. tuberculosis*, Gram-negative priority pathogens (*Klebsiella pneumoniae*, *Escherichia coli*, *Salmonella enterica*) acquire resistance via both chromosomal mutations and horizontal plasmid transfer, and exhibit severe genotype–phenotype discordance modulated by non-coding regulatory elements (Cheon et al. [37]). No study has systematically benchmarked the **4-tier leakage hierarchy (Random $\rightarrow$ `DataSAIL` similarity $\rightarrow$ Core-Genome Clade-Blocked $\rightarrow$ Cross-Geography Leave-One-Region-Out)** alongside a combined **PRPS convergent-evolution + regulatory/plasmid context mitigation** across these pathogens.

### 3.3 Strongest Research Questions
* **RQ1 (Quantifying the 4-Tier Leakage Drop):** Across *E. coli*, *K. pneumoniae*, and *S. enterica* and four critical antibiotics (Ciprofloxacin, Ceftazidime, Gentamicin, Meropenem), how severely do ROC-AUC, PR-AUC, MCC, and clinical Very Major Error (VME) rates degrade across Random CV, `DataSAIL` similarity splits [34], Phylogenetic Clade-Blocked splits, and Cross-Geography holdout splits?
* **RQ2 (Mechanistic Audit via SHAP & CARD):** What proportion of top-50 SHAP features in random-split vs. phylogeny-blocked ML models map to verified causal resistance determinants in `CARD 2023` [40] versus non-causal lineage housekeeping genes?
* **RQ3 (Mitigation via Convergent-Evolution & Regulatory Context):** Does combining **PRPS convergent-evolution feature weighting** [36, 38] with **upstream regulatory/codon-adaptation and plasmid-context features** [37] significantly reduce false-susceptible VME rates on unseen clades and South Asian/African isolates compared to standard ML (`XGBoost`/`1D-CNN`) and rule-based `CARD RGI`?

### 3.4 Key Supporting and Competing Papers
* **Supporting Foundation:** Joeres, Blumenthal, & Kalinina (*Nature Communications* 2025, `DataSAIL` [34]); Yurtseven, Joeres, & Kalinina (*Bioinformatics* 2026, `ALPAR` [36]); Cheon, Nguyen, & Unno (*Briefings in Bioinformatics* 2026 [37]); Yurtseven et al. (*BMC Microbiology* 2023, `PRPS` [38]); Bernett et al. (*Briefings in Bioinformatics* 2024 [46]).
* **Competing Baselines & Resources:** Ren et al. (*Bioinformatics* 2022, FCGR + CNN [39]); Alcock et al. (*NAR* 2023, `CARD 2023` & `RGI` [40]); Olson et al. (*NAR* 2023, `BV-BRC` [41]); Teufel et al. (*NAR Genom Bioinform* 2023, `GraphPart` [35]).

### 3.5 Proposed Method and Experimental Design
```mermaid
flowchart LR
    A["BV-BRC Assembled Genomes\n& AST Phenotypes (3 Species, 4 Drugs)"] --> B["Feature Extraction:\n1. Pan-genome / Unitigs\n2. CARD RGI Hits\n3. Regulatory (Promoter/CAI/Plasmid)"]
    A --> C["Mash Distance & FastTree\nPhylogeny Construction"]
    C --> D["4-Tier Splitting:\n1. Random CV\n2. DataSAIL Similarity\n3. Clade-Blocked\n4. Cross-Geography"]
    B --> E["PRPS Convergent-Evolution\nWeighting + Group-DRO / XGBoost"]
    D --> E
    E --> F["Evaluation:\nMCC, PR-AUC, Clinical VME/ME\n& SHAP Causal Precision vs CARD"]
```

### 3.6 Datasets, Resources, and Estimated Requirements
* **Datasets:** 3,000–4,500 assembled bacterial genomes and laboratory AST SIR phenotypes from **BV-BRC** (`https://www.bv-brc.org/`, FTP: `ftp://ftp.bvbrc.org/`) + **CARD 2023** (`https://card.mcmaster.ca/download`).
* **Compute & Hardware:** **100% Dry-Lab, Zero GPU Required.** Runs on a standard 16–32 GB RAM laptop/desktop using `Mash`, `FastTree`, `DataSAIL`, `ALPAR`, `scikit-learn`, `xgboost`, `lightgbm`, and `shap`.

### 3.7 Evaluation Metrics and Baselines
* **Metrics:** Matthews Correlation Coefficient (MCC), PR-AUC, ROC-AUC, Balanced Accuracy, clinical **Very Major Error (VME: false susceptible %)** and **Major Error (ME: false resistant %)**, and **SHAP Causal Precision@50** against `CARD`.
* **Baselines:** Mechanistic `CARD RGI` [40], unfiltered $k$-mer/gene `XGBoost` & `Random Forest`, `FCGR 1D-CNN` [39], and `ALPAR` [36].
* **Statistical Tests:** Paired bootstrap (10,000 resamples) for PR-AUC/MCC; McNemar's test for VME reductions; Wilcoxon signed-rank test with Holm-Bonferroni correction across 12 species–drug combinations.

### 3.8 Expected Contribution
1. A definitive 4-tier leakage benchmark quantifying how clonal and geographic structure inflates ML AMR metrics across Gram-negative priority pathogens.
2. A SHAP-based mechanistic audit proving how naive ML memorizes passenger mutations.
3. An open-source `Snakemake` pipeline integrating `PRPS` convergent-evolution scoring with regulatory context features to improve out-of-clade clinical reliability.

### 3.9 Main Limitations and Fallback Plan
* **Main Limitation:** De-novo annotation (`Bakta`/`Prokka`) across 4,500 genomes can be slow on a 4-core laptop.
* **Fallback Plan:** Directly use **pre-computed `.PATRIC.features.tab` and `.PATRIC.specialty_genes.tab` annotations** from the `BV-BRC` FTP server on 1,500–2,000 isolates across 2 species (*E. coli* and *K. pneumoniae*), which completes all feature extraction in $<3$ hours on a standard laptop.

### 3.10 Two-Semester Milestone Plan (Provisional 15 Weeks / Semester)
* **Semester 1 (Cohort Curation, Splitting Pipeline, Baseline Leakage Audit & Pre-Defence):**
  * *Weeks 1–3:* Literature review of `DataSAIL` [34], `ALPAR` [36], `Cheon et al.` [37], and `CARD 2023` [40]; configure `Snakemake` environment.
  * *Weeks 4–6:* Download 2,000 *E. coli* and *K. pneumoniae* genomes, AST phenotypes, and pre-annotated feature tables from `BV-BRC` FTP.
  * *Weeks 7–10:* Compute `Mash` distance matrices and `FastTree` phylogenies; generate the 4 splitting tiers (`Random`, `DataSAIL`, `Clade-Blocked`, `Cross-Geography`).
  * *Weeks 11–13:* Train baseline `XGBoost`, `Random Forest`, and `CARD RGI` across the 4 splitting tiers for *E. coli* (RQ1 preliminary results).
  * *Weeks 14–15:* Write proposal report and present **Semester 1 Pre-Defence** showing the empirical accuracy/VME collapse from Random to Clade-Blocked splits.
* **Semester 2 (PRPS + Regulatory Feature Engineering, SHAP Audit & Final Defence):**
  * *Weeks 1–4:* Extract upstream regulatory/CAI/plasmid context features [37] and compute `PRPS` convergent-evolution scores [36, 38]; expand cohort to *S. enterica*.
  * *Weeks 5–7:* Train and evaluate PRPS-weighted + Clade-Group-DRO classifiers against all baselines across all 12 species–drug pairs (RQ3).
  * *Weeks 8–10:* Run `SHAP` attribution analysis mapping top-50 features against `CARD 2023` to quantify passenger-mutation filtering (RQ2); run statistical tests.
  * *Weeks 11–13:* Write complete thesis manuscript and package reproducible `Snakemake` repository.
  * *Weeks 14–15:* Finalize revisions and deliver **Semester 2 Final Defence**.

### 3.11 Main Reasons the Topic Could Fail & How to Prevent Them
1. *Trying to assemble raw sequencing reads (FASTQ) from scratch:* Avoid raw SRA reads; strictly download assembled `.fna` contigs and `.PATRIC.features.tab` files from `BV-BRC`.
2. *Severe class imbalance for certain drugs (e.g., >95% susceptible):* Select drugs (`Ciprofloxacin`, `Ceftazidime`, `Gentamicin`, `Ampicillin`/`Meropenem`) where `BV-BRC` has at least 150+ Resistant and 150+ Susceptible isolates per species, and report PR-AUC and MCC rather than raw Accuracy.

### 3.12 Why It Is Preferable to Relevant Alternatives
Requires **zero wet-lab access, zero GPU budget, and zero human-subject IRB delays**, while addressing a problem (Antimicrobial Resistance + ML Rigor) that directly appeals to computational biology, bioinformatics, and trustworthy ML PhD labs across the US and Europe.

---

## 4. Deep Specification of Finalist #3 (AI/ML Efficiency, Trustworthiness & Multilingual Robustness)

### 4.1 Final Thesis Title
**Compressed and Overconfident? Auditing and Mitigating Calibration and Hallucination-Probe Degradation in Quantized Multilingual LLMs**

### 4.2 Research Problem and Validated Gap
To run 7B–8B parameter LLMs on consumer GPUs or edge servers, practitioners rely on 4-bit Post-Training Quantization (`AWQ`, `GPTQ`, `NF4`). However, Marchisio et al. (EMNLP 2024 [50]) proved that 4-bit quantization disproportionately degrades **non-Latin script languages** (e.g., Bangla, Hindi, Arabic, Japanese), while Li et al. (ICML 2024 [51]) showed 4-bit quantization degrades English self-calibration (Expected Calibration Error, ECE). Simultaneously, Farquhar et al. (*Nature* 2024 [52]) and Kossen et al. (2024 [53]) introduced *Semantic Entropy Probes (SEPs)*—linear classifiers on single-pass LLM hidden layers that detect hallucinations cheaply.
* **The Validated Gap:** Activation-aware quantizers (`AWQ`, `GPTQ`) calibrate quantization scales using English-only text (`WikiText2`/`C4`), clipping outlier activations produced by non-Latin script token embeddings. Nobody has audited whether 4-bit quantization induces **severe overconfidence (ECE inflation) and breaks internal hallucination probes (`SEPs`)** in non-Latin scripts, nor whether **Script-Balanced PTQ Calibration Sets** (`FLORES-200`) restore both calibration and cross-lingual hallucination detection.

### 4.3 Strongest Research Questions
* **RQ1 (Multilingual Calibration Collapse Under PTQ):** How do `INT8`, `NF4`, `GPTQ-4bit`, and `AWQ-4bit` affect generative accuracy, Expected Calibration Error (ECE), and Brier Score in non-Latin scripts (Bangla, Hindi, Arabic) compared to Latin scripts (English, Spanish)?
* **RQ2 (Survival & Cross-Lingual Transfer of Semantic Entropy Probes):** Do single-pass Semantic Entropy Probes (`SEPs` [53]) retain their hallucination-detection AUROC and selective abstention utility (`AUARC`) under 4-bit quantization, and can an English-trained SEP zero-shot detect hallucinations in Bangla, Hindi, and Arabic?
* **RQ3 (Mitigation via Script-Balanced Activation Calibration):** Does calibrating `AWQ-4bit` and `GPTQ-4bit` scales on a compact 256-sample **Script-Balanced Multilingual Calibration Set** (`FLORES-200`) significantly reduce non-Latin ECE and improve SEP hallucination-detection AUROC compared to English `WikiText2`/`C4` calibration?

### 4.4 Key Supporting and Competing Papers
* **Supporting Foundation:** Marchisio et al. (*EMNLP Findings 2024* [50]); Li et al. (*ICML 2024*, `llmc` [51]); Farquhar, Kossen, Kuhn, & Gal (*Nature 2024*, Semantic Entropy [52]); Kossen et al. (*arXiv 2024*, `Semantic Entropy Probes` [53]); Geng et al. (*NAACL 2024*, Calibration Survey [54]).
* **Competing Baselines:** English-calibrated `AWQ`/`GPTQ` [50, 51]; Token-level Sequence Log-Probability; Maximum Softmax Probability (MSP); Verbalized Confidence prompting [54]; Multi-sample Semantic Entropy ($5\times$ compute overhead [52]).

### 4.5 Proposed Method and Experimental Design
```mermaid
flowchart LR
    A["Open 7B-8B Multilingual LLMs\n(Qwen2.5-7B, Aya-Expanse-8B, Llama-3.1-8B)"] --> B["Quantization Matrix (llmc / AutoAWQ):\n1. FP16\n2. INT8 / NF4\n3. AWQ/GPTQ-4b (English WikiText2)\n4. AWQ/GPTQ-4b (Script-Balanced FLORES)"]
    B --> C["Multilingual Benchmarks\n(EN, ES, BN, HI, AR):\nGlobal-MMLU, MKQA, MGSM"]
    C --> D["Extract Single-Pass Hidden States\n& Multi-Sample Semantic Entropy"]
    D --> E["Evaluate Accuracy, ECE, Brier,\nCross-Lingual SEP AUROC & AUARC"]
```

### 4.6 Datasets, Resources, and Estimated Requirements
* **Benchmarks:** `CohereForAI/Global-MMLU` ([HuggingFace](https://huggingface.co/datasets/CohereForAI/Global-MMLU)), `apple/ml-mkqa` ([GitHub](https://github.com/apple/ml-mkqa)), `juletxara/mgsm` ([HuggingFace](https://huggingface.co/datasets/juletxara/mgsm)), and `facebook/flores` (`FLORES-200`).
* **Toolkits:** `OATML/semantic-entropy-probes` ([GitHub](https://github.com/OATML/semantic-entropy-probes)) and `ModelTC/llmc` ([GitHub](https://github.com/ModelTC/llmc)).
* **Compute:** **Zero LLM pretraining or backpropagation.** Requires only PTQ calibration (~30 mins/model on 1 GPU), batched LLM inference (`vLLM`), and CPU logistic regression for `SEPs`. Runs on **1 GPU with 16–24 GB VRAM** (Colab T4/L4, Kaggle T4$\times$2, or local RTX 3090/4090).

### 4.7 Evaluation Metrics and Baselines
* **Metrics:** Exact Match / Accuracy, Expected Calibration Error (**ECE**, 15 bins), **Brier Score**, Hallucination Detection **AUROC**, and **Area Under the Accuracy-Rejection Curve (AUARC)**.
* **Baselines:** FP16 reference, English-calibrated `AWQ`/`GPTQ`, Sequence Log-Likelihood, Verbalized Confidence, and $M=5$ Multi-Sample Semantic Entropy.
* **Statistical Tests:** DeLong's test for paired AUROC comparisons; 10,000-iteration paired bootstrap for ECE and AUARC 95% CIs; McNemar's test for accuracy.

### 4.8 Expected Contribution
1. First empirical study quantifying how 4-bit PTQ distorts uncertainty calibration (ECE) and hidden-state hallucination probes (`SEPs`) across Latin vs. non-Latin scripts.
2. Demonstration of cross-lingual hidden-state uncertainty transfer (English $\rightarrow$ Bangla/Hindi/Arabic).
3. A practical, zero-inference-cost **Script-Balanced PTQ Calibration protocol** that improves low-resource LLM trustworthiness.

### 4.9 Main Limitations and Fallback Plan
* **Main Limitation:** Running $M=5$ multi-sample generations across 5 languages and 3 models takes ~40–60 GPU hours if done naively.
* **Fallback Plan:** Use `vLLM` continuous batching on 2 models (`Qwen2.5-7B-Instruct` and `Aya-Expanse-8B`) across 4 languages (English, Bangla, Hindi, Arabic) with 400 prompts per benchmark, completing all runs in **$<18$ GPU hours total**.

### 4.10 Two-Semester Milestone Plan (Provisional 15 Weeks / Semester)
* **Semester 1 (Literature, PTQ Setup, RQ1 Accuracy/ECE Audit & Pre-Defence):**
  * *Weeks 1–3:* Literature review of `Marchisio et al.` [50], `Li et al.` [51], `Farquhar et al.` [52], and `Kossen et al.` [53]; set up `AutoAWQ`, `vLLM`, and `semantic-entropy-probes`.
  * *Weeks 4–6:* Prepare parallel evaluation splits (400–500 items/lang) for `Global-MMLU`, `MKQA`, and `MGSM` across English, Spanish, Bangla, Hindi, and Arabic.
  * *Weeks 7–10:* Quantize `Qwen2.5-7B-Instruct` and `Aya-Expanse-8B` into `INT8`, `NF4`, and English-calibrated `AWQ-4bit`/`GPTQ-4bit`.
  * *Weeks 11–13:* Run RQ1 experiments measuring Accuracy, ECE, and Brier Score degradation across scripts.
  * *Weeks 14–15:* Write proposal report and deliver **Semester 1 Pre-Defence** with complete RQ1 empirical curves.
* **Semester 2 (Semantic Entropy Probes, Script-Balanced PTQ Mitigation & Final Defence):**
  * *Weeks 1–4:* Extract mid-to-late layer hidden states and compute ground-truth correctness / semantic entropy clusters on `MKQA` and `MGSM`; train and evaluate within-language and cross-lingual `SEPs` (RQ2).
  * *Weeks 5–7:* Construct the Script-Balanced `FLORES-200` calibration sets (varying script ratios and token entropy selection); re-quantize models via `AWQ`/`GPTQ` and evaluate ECE, Accuracy, and `SEP` AUROC recovery (RQ3).
  * *Weeks 8–10:* Run subword tokenization fertility correlation analysis, layer-wise probe sensitivity ablations, and bootstrap/DeLong statistical tests.
  * *Weeks 11–13:* Write full thesis manuscript and release open-source evaluation & calibration scripts.
  * *Weeks 14–15:* Finalize revisions and complete **Semester 2 Final Defence**.

### 4.11 Main Reasons the Topic Could Fail & How to Prevent Them
1. *Out-of-memory (OOM) errors when extracting hidden states for all layers and all tokens:* Following Kossen et al. [53], extract hidden states **only at 2 specific token positions** (the Token-Before-Generation `TBG` and the Last Generated Token `SLT`) across 8 selected layers—reducing storage from ratusan GBs to $<200\text{ MB}$ of NumPy arrays!
2. *Noisy NLI clustering in Bangla/Hindi:* On `MKQA` and `MGSM`, pair multilingual NLI (`mDeBERTa-v3-base-xnli`) with normalized exact-answer matching so ground-truth hallucination labels are 100% noise-free.

### 4.12 Why It Is Preferable to Relevant Alternatives
Unlike generic "fine-tune BERT/LLaMA on a Bangla dataset" theses (which are heavily saturated) or pretraining projects (which are computationally impossible), this topic leverages your comparative advantage in Bangla/South Asian scripts while solving a **fundamental AI safety, compression, and representation-learning question** publishable at ACL, EMNLP, NAACL, or ICLR.

---

## 5. Overall Recommendation & Direct Answers to the Six Core Decision Questions

If you have flexibility in choosing your supervisor and domain, **our #1 Overall Recommendation is Finalist #1 (*Sink-Centric Program Slicing and Contrastive Commit Learning for Paired Vulnerability Detection in C/C++*)**, closely followed by **Finalist #2 (*Auditing and Mitigating Phylogenetic & Geographic Data Leakage in ML for AMR*)** if you prefer a zero-GPU computational biology/ML profile, or **Finalist #3 (*Calibration & Hallucination Probes in Quantized Multilingual LLMs*)** if you want an AI/NLP-focused graduate application profile.

Below, we answer the six mandatory decision questions directly for our **#1 Overall Recommendation (`PrimeVul` Neuro-Symbolic Paired Vulnerability Detection)**, with cross-notes for Finalists #2 and #3:

### 1. What topic would you choose for this timeline, and why?
I would choose **Sink-Centric Program Slicing and Contrastive Commit Learning for Paired Vulnerability Detection in C/C++** (Finalist #1).
* **Why:** First, it has **zero external bottleneck risk**: the datasets (`PrimeVul` [59] and `DiverseVul` [60]) are 100% public, already cleaned, and require no hospital MoUs, no custom hardware shipping, and no human-participant scheduling. Second, it avoids the "AI hype trap" while still using modern representation learning (`UniXcoder` / `StarCoder2` / `Qwen2.5-Coder` LoRA), combining **classical CSE fundamentals (Compilers/Program Analysis: ASTs, Control/Data Flow Graphs, Program Slicing)** with **Security and Machine Learning**. US and European PhD admissions committees in Software Engineering, Systems Security, and Programming Languages value students who understand static program analysis + ML far higher than students who only call LLM APIs.

### 2. What is the strongest evidence that the research gap is real?
The gap is established by **four independent, top-tier peer-reviewed studies (2023–2025)**:
1. **Ding et al. (ICSE 2025, `PrimeVul` [59])** proved across 755 real C/C++ projects that state-of-the-art code models drop from $>60\text{--}90\%$ F1 on old noisy benchmarks to **$<3\%\text{--}10\%$ Pair-wise Correct (`P-C`)** when tested on vulnerable functions paired with their exact security patches $(f_{\text{vuln}}, f_{\text{patch}})$.
2. **Steenhoek et al. (ICSE 2023 [61])** proved via Integrated Gradients that whole-function deep learning models fail because they attend to spurious identifier names and logging statements rather than causal bug lines.
3. **Croft et al. (ICSE 2023 [62])** proved that $20\%\text{--}71\%$ of labels in older datasets (`Big-Vul`, `Devign`) were inaccurate or duplicated clones.
4. **Chen et al. (RAID 2023, `DiverseVul` [60])** proved that whole-function models fail to generalize across unseen software projects.

### 3. What distinguishes the topic from existing studies?
Existing studies either (a) train flat sequence classifiers (`LineVul` [63], `CodeBERT`, `StarCoder2`) on raw whole-function source code where $98\%$ of tokens between $f_{\text{vuln}}$ and $f_{\text{patch}}$ are identical boilerplate, or (b) build heavy whole-program graph neural networks (`Devign`) trained with standard unpaired binary cross-entropy on noisy datasets. This thesis is distinguished by:
1. **Sink-Centric Intra-Procedural Slicing** (`Joern`/`Tree-sitter`) that compresses 200-line functions into compact $k$-hop data/control-flow slices around CWE sinks before tokenization.
2. **Pair-wise Contrastive Commit Supervision** that explicitly trains the encoder to push matched $(f_{\text{vuln}}, f_{\text{patch}})$ representations apart in embedding space.
3. **Rigorous Verification** using `PrimeVul`'s `P-C` and `VD-S` metrics, `DiverseVul` project-disjoint transfer, AST variable-renaming invariance, and Integrated Gradients patch-line attribution.

### 4. What is the Minimum Viable Thesis (MVT) that remains academically credible?
If time or compute becomes constrained in Semester 2, the **Minimum Viable Thesis (MVT)** is:
* **Scope:** Evaluate `PrimeVul-Paired` (~1,100 test commit pairs + 15,000 training functions) using a single fast encoder (`microsoft/unixcoder-base`, 125M parameters, which trains in $<30$ minutes on a free Google Colab T4 GPU) and fast `Tree-sitter` AST/def-use slicing.
* **Experiments:** Compare 4 clean conditions in a $2 \times 2$ factorial design: **(Whole Function vs. 2-Hop Sink Slice) $\times$ (Standard Binary Cross-Entropy vs. Paired Contrastive Loss)**, plus an AST variable-renaming robustness check and CWE-category breakdown.
* **Why the MVT is 100% academically credible:** Even with a single 125M backbone (`UniXcoder`), this $2 \times 2$ factorial ablation + variable-renaming audit answers all core research questions with statistical rigor (McNemar's test + bootstrap CIs) and constitutes a complete, defensible undergraduate thesis. Expanding to 1.5B–3B LoRA models (`Qwen2.5-Coder` / `StarCoder2`) and `DiverseVul` cross-project transfer then serves as high-value bonus depth.

### 5. What would make you reject or change the topic after the initial literature review?
During **Weeks 1–4 of Semester 1**, you should run a quick "Go / No-Go" check and pivot only if:
1. **Slicing Coverage Check Fails:** If your initial script on 200 `PrimeVul-Paired` commits shows that >40% of real-world C/C++ security patches modify macro definitions or external struct headers outside the function body (meaning intra-procedural slicing cannot see the patch diff) $\rightarrow$ *Adjustment:* Filter `PrimeVul-Paired` specifically to self-contained intra-procedural CWEs (Buffer Overflow `CWE-119/125/787`, Integer Overflow `CWE-190`, Null Pointer Dereference `CWE-476`, Use-After-Free `CWE-416`), which represent $>70\%$ of the dataset.
2. **Direct Duplicate Publication:** If a paper published in late 2026 already performs the exact `Joern` sink-slicing + pair-wise contrastive loss experiment on `PrimeVul-Paired` $\rightarrow$ *Adjustment:* Either pivot immediately to **Finalist #2 (AMR Phylogenetic Leakage Audit)** or shift the `PrimeVul` study toward **Dual-Oracle Security-Preserving Patch Verification (`Secure-Pass@k`)**.

### 6. What additional skills, resources, or supervisor expertise would be required?
* **Student Skills Required:** Intermediate Python and PyTorch (`HuggingFace transformers`), basic familiarity with C/C++ syntax (pointers, arrays, control flow), and basic command-line Linux/Git skills. You do *not* need deep compiler theory—`tree-sitter` and `Joern` provide ready-to-use Python/CLI APIs.
* **Hardware/Compute Resources:** A standard laptop (8–16 GB RAM) + free Google Colab T4 / Kaggle T4$\times$2 GPU (or a single desktop GPU in your university lab).
* **Supervisor Expertise:** Any CSE faculty member working in **Software Engineering, Cybersecurity, Programming Languages/Compilers, or Machine Learning/NLP**. Because the evaluation metrics (`P-C`, `VD-S`, F1, McNemar's test) are quantitative and self-contained, your supervisor does not need specialized biological or hardware lab equipment.

---

## 6. Quick Decision Matrix: Choosing Among the Top Candidates by Your Career & Supervisor Profile

To help you make your final decision with your prospective thesis supervisor this week, use this decision guide:

| If Your Primary Goal / Supervisor Profile Is... | Choose This Thesis Direction | Key Advantage for Your Profile |
|---|---|---|
| **Software Engineering, Cybersecurity, Systems, or AI-for-Code PhD/MS** | **Finalist #1:** *Sink-Centric Program Slicing & Contrastive Commit Learning on `PrimeVul`* | Combines program analysis (`Tree-sitter`/`Joern`) + deep learning (`LoRA`); zero data/hardware risk; targets ICSE/FSE/MSR/ISSTA communities. |
| **Bioinformatics, Computational Biology, Data Science, or Trustworthy ML PhD/MS (Zero GPU)** | **Finalist #2:** *Auditing & Mitigating Phylogenetic and Geographic Data Leakage in AMR ML* (or **Topic 6:** *$\le 8\text{ GB}$ RAM Tiered Metagenomic Sketching*) | 100% dry-lab, runs on a standard laptop with zero GPU needed; builds on 2025–2026 *Nature Communications* / *Nature Biotech* / *Bioinformatics* papers. |
| **Core AI/ML, NLP, Efficient Deep Learning, or AI Safety PhD/MS** | **Finalist #3:** *Calibration & Hallucination-Probe Degradation in Quantized Multilingual LLMs* | Tackles quantization (`AWQ`/`GPTQ`), calibration (`ECE`), and *Nature* 2024 Semantic Entropy Probes across English & Bangla/Hindi on 1 GPU. |
| **Embedded Systems, IoT, Edge Computing, or Cyber-Physical Systems PhD/MS** | **Shortlisted Topic 4:** *Label-Efficient On-Device Continual Learning for TinyML Under Sensor Drift on MCUs* ([Details in Shortlist](file:///f:/Thesis/undergrad_thesis_topic_shortlist.md)) | Directly addresses the 2026 TinyML ODL survey gap [9] on a $\$10$ `ESP32-S3` + `INA219` current sensor (with `Renode` emulator fallback). |
| **Human-Computer Interaction (HCI), Usable Security, Accessibility, or ICTD PhD/MS** | **Shortlisted Topic 5:** *BornoVerify: Low-Friction Cross-Lingual Verification UI for Bilingual LLM Reliance* ([Details in Shortlist](file:///f:/Thesis/undergrad_thesis_topic_shortlist.md)) | Extends CSCW 2023 [17] & FAccT 2024 [18] to Bangla/Banglish/English interaction with a controlled $N=36$ campus experiment. |

