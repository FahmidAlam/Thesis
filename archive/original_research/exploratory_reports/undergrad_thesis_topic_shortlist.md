# Undergraduate CSE Thesis Topic Shortlist: Detailed Specifications, Novelty Assessment, Two-Semester Feasibility, and Weighted Ranking

**Companion Deliverables:**
* [emerging_cse_research_landscape.md](file:///f:/Thesis/emerging_cse_research_landscape.md) (Domain Landscapes & 69 Verified Sources)
* [emerging_cse_research_gaps.md](file:///f:/Thesis/emerging_cse_research_gaps.md) (Critical Gap Analysis & Saturation Checks)
* [final_thesis_direction.md](file:///f:/Thesis/final_thesis_direction.md) (Top 3 Finalists, Overall Recommendation & Milestone Plan)

---

## 1. Initial Pool of 11 Promising Candidate Topics & Screening to Top 6

Based on our systematic literature review and research-gap classification in [emerging_cse_research_gaps.md](file:///f:/Thesis/emerging_cse_research_gaps.md), we first generated **11 evidence-backed candidate topics** distributed across the investigated CSE domains according to the strength of their empirical evidence and two-semester feasibility:

| ID | Candidate Topic Title | Primary Domain | Linked Gap | Screening Decision | Reason for Advancement or Filtering |
|---|---|---|---|---|---|
| **C1** | *Sink-Centric Program Slicing and Contrastive Commit Learning for Paired Vulnerability Detection in C/C++* | Software Engineering & Code Security | Gap 1 (Strong) | **SHORTLISTED (Topic 1)** | Direct, high-impact ICSE 2025 gap (`PrimeVul` $<10\%$ `P-C`); 100% public data; runs on 1 GPU + CPU static analysis (`Joern`). |
| **C2** | *Auditing and Mitigating Phylogenetic, Clonal, and Geographic Data Leakage in Machine Learning for Antimicrobial Resistance Prediction* | Bioinformatics & CompBio | Gap 2 (Strong) | **SHORTLISTED (Topic 2)** | Strong 2025–2026 evidence (`DataSAIL`, `ALPAR`, `Cheon et al.`); zero wet-lab needed; runs on a laptop/workstation; high global + South Asian health relevance. |
| **C3** | *Compressed and Overconfident? Auditing and Mitigating Calibration and Hallucination-Probe Degradation in Quantized Multilingual LLMs* | AI/ML Efficiency & Trustworthiness | Gap 3 (Strong) | **SHORTLISTED (Topic 3)** | Bridges EMNLP 2024 (`Marchisio et al.`), ICML 2024 (`Li et al.`), and *Nature* 2024 (`Farquhar/Kossen et al.`); zero pretraining; runs on 1 GPU (16–24 GB VRAM). |
| **C4** | *Label-Efficient On-Device Continual Learning for TinyML Under Real-World Sensor Drift and Microcontroller Memory Constraints* | IoT, Edge Systems & TinyML | Gap 4 (Strong) | **SHORTLISTED (Topic 4)** | Directly addresses the #1 gap in Pavan et al.'s (2026) TinyML ODL survey; uses $<\$25$ hardware (`ESP32-S3`) + open `Renode` MCU emulator fallback. |
| **C5** | *Calibrating Trust Across Scripts: Low-Friction Cross-Lingual Verification Interfaces to Mitigate Human Over-Reliance on Bilingual (Bangla/Banglish/English) LLM Outputs* | HCI & Human-AI Interaction | Gap 5 (Strong) | **SHORTLISTED (Topic 5)** | Extends CSCW 2023 (`Vasconcelos et al.`) and FAccT 2024 (`Kim et al.`) to diglossic South Asian interaction; feasible $N=36$ campus study with pre-cached responses. |
| **C6** | *Tiered Adaptive $k$-mer Sketching for Low-Memory ($\le 8\text{ GB}$ RAM) Joint Taxonomic and Antimicrobial Resistome Profiling in Metagenomics* | Bioinformatics Algorithms | Gap 7 (Strong) | **SHORTLISTED (Topic 6)** | Extends `sylph` (*Nature Biotech* 2024) to short `CARD` resistance genes; pure algorithmic/systems dry-lab project runnable on an 8–16 GB RAM laptop. |
| **C7** | *Privacy vs. Energy on the Smart-Home Edge: Adaptive Traffic Shaping Against Encrypted Matter-over-Wi-Fi/Thread Fingerprinting* | IoT Protocol Security & Privacy | Gap 6 (Strong) | **Reserve / Merged Backup** | High novelty (`Schlett et al. 2026`), but debugging C++ `connectedhomeip` Matter SDK state machines carries slightly higher Semester 1 setup friction than C4. Retained as a specialized IoT security variant. |
| **C8** | *Exposing and Mitigating "Hidden Darkness" (Dark Patterns) and Accessibility Debt in AI-Assisted Front-End Development* | HCI, Accessibility & Usable Security | Gap 8 (Strong) | **Reserve / Merged Backup** | Very strong (`AccessGuru` 2025 + `Chen et al.` 2025), but requires both a 240-component benchmark audit AND a developer coding study; C5 offers a tighter experimental scope. |
| **C9** | *Closing the Functionality–Security Loop in LLM Code Generation and Repair (`Secure-Pass@k`)* | Software Engineering (APR & Security) | Gap 9 (Mod-Strong) | **Filtered at Screening** | Strong practical value, but Docker execution of `SWE-bench` + `CodeQL` database compilation across hundreds of patches is disk- and CPU-heavy compared to C1 (`PrimeVul-Paired`). |
| **C10** | *Leakage-Free Cross-Environment Benchmarking and Streaming Drift Adaptation for Edge IoT Intrusion Detection* | Cybersecurity & IoT NIDS | Gap 10 (Mod-Strong) | **Filtered at Screening** | Valuable audit of `CICIoT2023`, but the IoT NIDS literature is extremely crowded; admissions committees may view NIDS topics skeptically unless carefully framed. |
| **C11** | *Homology-Aware Benchmarking of Quantized & PEFT Protein Language Models (`ESM-2` / `SaProt`)* | Bioinformatics & Protein ML | Gap 11 (Moderate) | **Filtered at Screening** | Solid single-GPU empirical study, but C2 (AMR phylogenetic leakage) and C6 (low-memory metagenomic sketching) offer stronger methodological differentiation. |

---

## 2. Deep Specification of the 6 Shortlisted Thesis Candidates (Section 6)

Below, each of the **6 shortlisted candidates (Topics 1–6)** is specified across all 12 required dimensions. Every research design is structured so that **even if the primary algorithmic hypothesis yields a negative or null result, the diagnostic benchmark and empirical analysis still constitute a complete, defensible undergraduate thesis**.

---

### Shortlisted Topic 1 [Wider CSE: Software Engineering, Program Analysis & Code Security]

#### 1. Proposed Thesis Title
*Sink-Centric Program Slicing and Contrastive Commit Learning for Paired Vulnerability Detection in C/C++*

#### 2. Research Problem
Deep learning and Large Language Model (LLM) vulnerability detectors achieve high binary F1-scores ($60\%\text{--}91\%$) on legacy benchmarks (`Big-Vul`, `Devign`), yet fail catastrophically when asked to distinguish a real-world vulnerable C/C++ function $f_{\text{vuln}}$ from its exact developer-patched version $f_{\text{patch}}$ (`Pair-wise Correctness P-C` $<10\%$), or when evaluated under realistic low false-positive constraints (`VD-S` at $\text{FPR} \le 0.5\%$).

#### 3. Research Background
Early transformer models such as `LineVul` (Fu & Tantithamthavorn, MSR 2022 [63]) treated vulnerability detection as flat sequence classification over raw function source code. However, Croft et al. (ICSE 2023 [62]) demonstrated that $20\%\text{--}71\%$ of vulnerability labels in `Big-Vul` and `Devign` are inaccurate and heavily duplicated. Steenhoek et al. (ICSE 2023 [61]) used Integrated Gradients attribution to show that deep learning detectors rely on spurious tokens (identifier names, comments, logging macros) rather than causal control/data flow. Most recently, Ding et al. (ICSE 2025 [59]) introduced **PrimeVul** (6,968 vulnerable and 228,800 benign functions across 755 projects) and proved that across `CodeBERT`, `GraphCodeBERT`, `CodeT5+`, `StarCoder2`, `CodeLlama`, and `GPT-4`, **Pair-wise Correct (`P-C`) accuracy is below $10\%$**—models predict both the pre-patch vulnerable function and post-patch fixed function as having the exact same label over $80\%$ of the time.

#### 4. Research Gap
When a 150-line C/C++ function is patched with a 2-line bounds check or integer-overflow guard, $>98\%$ of the lexical tokens remain identical between $f_{\text{vuln}}$ and $f_{\text{patch}}$. Flat function-level encoders pool embeddings across all tokens, drowning out the localized security fix [59], while cross-entropy training on unpaired functions never forces the model to attend to fine-grained control/data-flow differences around sensitive sinks [60, 61]. No study has systematically evaluated whether combining **static backward/forward program slicing around CWE-sensitive sinks (`Joern`/`Tree-sitter`)** with **pair-wise contrastive LoRA fine-tuning** breaks the $<10\%$ `P-C` ceiling on `PrimeVul-Paired` and transfers zero-shot to unseen software projects in `DiverseVul` [60].

#### 5. Research Questions
* **RQ1 (Granularity & Context Bottleneck):** How does replacing raw whole-function inputs with static CWE-sink-centric backward/forward program slices (at varying $k$-hop data/control-flow radii) affect Pair-wise Correct (`P-C`) accuracy and Vulnerability Detection Score (`VD-S`) on `PrimeVul`?
* **RQ2 (Contrastive Commit Learning):** Does fine-tuning code language models (`UniXcoder`, `StarCoder2-3B`, `Qwen2.5-Coder-1.5B/7B`) with a **supervised pair-wise contrastive margin loss** over $(f_{\text{vuln}}, f_{\text{patch}})$ commit pairs reduce identical pair predictions (`P-V` and `P-B`) compared to standard binary cross-entropy training?
* **RQ3 (Spurious Shortcut & Cross-Project Robustness):** How invariant are slice-based contrastive models compared to whole-function baselines under (a) semantics-preserving identifier anonymization (`VAR_1`, `FUNC_1`) and dead-code injection [61], and (b) strict project-disjoint evaluation on `DiverseVul` [60]?

#### 6. Hypotheses
* **H1:** Isolating 2-hop backward and forward data/control-flow slices around security-sensitive sinks (pointer arithmetic, memory allocation, array indexing, external API calls) increases the token-ratio of patch-modified lines by $\ge 4\times$ and significantly improves `P-C` over whole-function truncation ($p < 0.01$, McNemar's test).
* **H2:** Adding a pair-wise contrastive hinge/cosine margin objective between matched $(f_{\text{vuln}}, f_{\text{patch}})$ embeddings significantly decreases the rate of degenerate identical predictions (`P-V` + `P-B`) without inflating False Positive Rate at the $\text{FPR} \le 0.5\%$ threshold (`VD-S`).
* **H3:** Whole-function baselines suffer a $>15\%$ relative drop in F1/P-C when project-specific variable and function identifiers are anonymized, whereas sink-sliced + AST/PDG-normalized models degrade by $<5\%$.

#### 7. Potential Contribution (Research vs. Application Distinction)
* *Why this is not an application project:* You are not building a generic IDE linter UI. You are conducting a controlled **neuro-symbolic program analysis + representation learning study** that (1) diagnoses why SOTA code models fail on paired security patches, (2) introduces a reproducible static-slice + contrastive-commit learning method, and (3) provides an attribution-verified benchmark across `PrimeVul` and `DiverseVul`.

#### 8. Research Method
1. **Static Slicing Pipeline (CPU):** Parse `PrimeVul` C/C++ functions using `Joern` (fuzzy C/C++ parser generating Code Property Graphs: AST + CFG + PDG) or `Tree-sitter` + lightweight reaching-definition analysis. Identify candidate security sinks (e.g., `memcpy`, `strcpy`, `malloc`/`free`, pointer dereferences, array subscripts, arithmetic in loop/allocation bounds) and extract 1-hop and 2-hop backward/forward program slices plus explicit patch-diff context during training.
2. **Model Architectures & LoRA Training (1 GPU):** Use encoder-only (`microsoft/unixcoder-base`, 125M params; `microsoft/graphcodebert-base`, 125M params) and decoder/encoder-decoder code LLMs (`Qwen/Qwen2.5-Coder-1.5B` or `bigcode/starcoder2-3b`) adapted via Low-Rank Adaptation (`LoRA`, $r=16, \alpha=32$, 4-bit/BF16). Train under three objectives: (i) standard Binary Cross-Entropy (BCE), (ii) Class-balanced Focal Loss, and (iii) **Joint BCE + Paired Commit Contrastive Loss** ($\mathcal{L}_{\text{total}} = \mathcal{L}_{\text{BCE}} + \lambda \max(0, m - \|z_{\text{vuln}} - z_{\text{patch}}\|_2)$).
3. **Metamorphic & Attribution Audit:** Apply `Tree-sitter` AST transformations to systematically rename identifiers and strip comments on the test set [61], and compute Integrated Gradients (`Captum`) token attribution overlap with actual ground-truth patch diff lines.

#### 9. Datasets and Resources
* **Primary Dataset:** **PrimeVul** & **PrimeVul-Paired** (Ding et al., ICSE 2025 [59]) — Official URL: [https://github.com/DLVulDet/PrimeVul](https://github.com/DLVulDet/PrimeVul) & HuggingFace: [https://huggingface.co/datasets/columbia-sec/PrimeVul](https://huggingface.co/datasets/columbia-sec/PrimeVul) (Open-access MIT/Academic license; Paired test set has ~1,100 high-precision $(f_{\text{vuln}}, f_{\text{patch}})$ pairs; training can use the paired + stratified benign subset of 25,000–40,000 functions so epochs run in $<45$ minutes on 1 GPU).
* **Secondary Cross-Project Dataset:** **DiverseVul** (Chen et al., RAID 2023 [60]) — Official URL: [https://github.com/wagner-group/diversevul](https://github.com/wagner-group/diversevul) (CWE-stratified project-disjoint test split).
* **Software & Hardware:** Python 3.10+, PyTorch, HuggingFace `transformers` + `peft`, `Joern` (`https://joern.io/`) / `tree-sitter-c` / `tree-sitter-cpp`, `Captum` (Integrated Gradients). Runs on **1 GPU (16 GB VRAM, e.g., Google Colab T4, Kaggle T4$\times$2, or local RTX 3090/4090)** and standard 16 GB RAM CPU.

#### 10. Evaluation
* **Baselines:** (1) `LineVul` (`CodeBERT` whole-function [63]), (2) `UniXcoder` whole-function [59], (3) `Qwen2.5-Coder-1.5B/7B` zero-shot & few-shot prompting, and (4) Static analyzer baseline (`Cppcheck` / `Flawfinder` / `Semgrep` C/C++ rules).
* **Metrics:** Pair-wise metrics (`P-C`: both right; `P-V`: both predicted vulnerable; `P-B`: both predicted benign; `P-R`: reversed [59]); **VD-S** ($\text{FNR}$ at $\text{FPR} \le 0.5\%$); Macro-F1, MCC, PR-AUC; and **Attribution Precision@K** (percentage of top-$K$ attributed tokens lying on the ground-truth patch diff lines).
* **Statistical Tests:** McNemar's test on paired binary/pair-wise classification outcomes; paired bootstrap (10,000 resamples) for 95% confidence intervals on `VD-S` and `PR-AUC`; Wilcoxon signed-rank test on attribution overlap across CWE categories.

#### 11. Expected Findings (Including Null-Hypothesis Value)
* **Positive Outcome:** Sink-centric slicing + contrastive learning boosts `P-C` from $<8\%$ to $18\%\text{--}30\%$ and improves attribution overlap with actual bug lines by $>2\times$.
* **If Hypothesis Is Not Supported (Null Outcome):** Even if `P-C` improves only marginally on certain CWEs (e.g., complex logic/race bugs where intra-procedural slicing misses inter-procedural context), **quantifying exactly which CWE families are solvable via intra-procedural slicing vs. those requiring inter-procedural call graphs** provides a high-value empirical taxonomy publishable at MSR, ISSTA, or ICSE workshops.

#### 12. Risks and Fallback Plan
* *Risk:* `Joern` CPG generation can occasionally fail or run slowly on uncompilable C/C++ fragments with missing header macros.
* *Fallback Plan:* Use `tree-sitter-c`/`tree-sitter-cpp` (which parses incomplete C/C++ syntax trees in milliseconds with 100% reliability) combined with lightweight AST control/variable-use dependency extraction around sink tokens, and train on `UniXcoder-base` (125M parameters, which fine-tunes in $<30$ minutes on a free Colab GPU).

---

### Shortlisted Topic 2 [Domain 3: Bioinformatics & Computational Biology]

#### 1. Proposed Thesis Title
*Auditing and Mitigating Phylogenetic, Clonal, and Geographic Data Leakage in Machine Learning for Antimicrobial Resistance Prediction*

#### 2. Research Problem
Machine learning models trained on bacterial Whole-Genome Sequencing (WGS) data routinely claim $>0.90\text{--}0.96$ ROC-AUC for predicting antimicrobial resistance (AMR) under standard random $k$-fold cross-validation. However, because bacterial datasets contain closely related clonal outbreak isolates, models memorize lineage-specific "passenger mutations" and geographic sampling biases—leading to severe generalization collapse and dangerous false-susceptible predictions (**Very Major Errors, VME**) when evaluated on unseen phylogenetic clades or underrepresented Global South regions.

#### 3. Research Background
Public databases such as `BV-BRC` (formerly PATRIC; Olson et al., NAR 2023 [41]) and `CARD 2023` (Alcock et al., NAR 2023 [40]) have enabled widespread ML modeling of AMR using $k$-mers, SNPs, and Frequency Chaos Game Representations (Ren et al., *Bioinformatics* 2022 [39]). Recently, Joeres et al. (*Nature Communications* 2025 [34]) introduced **DataSAIL** for similarity-aware data splitting, while Yurtseven et al. (*BMC Microbiology* 2023 [38]; *Bioinformatics* 2026, `ALPAR` [36]) introduced the **Phylogeny-Related Parallelism Score (PRPS)** to filter out vertical clonal mutations. Concurrently, Cheon et al. (*Briefings in Bioinformatics* 2026 [37]) demonstrated that genotype–phenotype discordance in priority pathogens is heavily influenced by non-coding regulatory regions (promoter strength, ribosome binding sites, codon adaptation index).

#### 4. Research Gap
While `PRPS` was originally validated on strictly clonal *Mycobacterium tuberculosis* [38], Gram-negative ESKAPE pathogens (*Klebsiella pneumoniae*, *Escherichia coli*, *Salmonella enterica*) acquire resistance via both chromosomal mutations and plasmid-mediated horizontal gene transfer (HGT). Furthermore, `BV-BRC` is heavily skewed toward North American and European isolates [41]. No study has conducted a unified, multi-tier leakage audit comparing **Random CV $\rightarrow$ `DataSAIL` similarity splits $\rightarrow$ Core-Genome Clade-Blocked splits $\rightarrow$ Cross-Geography (Leave-One-Continent-Out, specifically testing South Asia/Africa holdouts)** alongside a mitigation strategy that combines **PRPS convergent-evolution weighting with regulatory/contextual AMR features** [37].

#### 5. Research Questions
* **RQ1 (Quantifying the Multi-Tier Leakage Hierarchy):** Across *E. coli*, *K. pneumoniae*, and *S. enterica* tested against four front-line antibiotics (Ciprofloxacin, Ceftazidime, Gentamicin, Meropenem), how much do ROC-AUC, PR-AUC, MCC, and clinical Very Major Error (VME) rates degrade when moving from Stratified Random CV to (a) `DataSAIL` Mash-distance splits, (b) Core-Genome Phylogenetic Clade-Blocked splits, and (c) Cross-Geography holdout splits?
* **RQ2 (Passenger Mutation vs. Causal Mechanism Attribution):**Using SHAP feature attribution mapped against the curated `CARD 2023` ontology [40], what fraction of top-ranked features in random-split models are non-causal lineage/housekeeping markers compared to models trained under phylogeny-aware regularization?
* **RQ3 (Mitigating Out-of-Clade & Cross-Region Drop):** Does combining **Phylogeny-Related Parallelism Score (PRPS) sample/feature weighting** [36, 38] with **regulatory and mobile-element context features** (promoter/RBS scores + plasmid/chromosomal context [37]) and Group-DRO across clades significantly reduce VME rates on unseen clades and geographic regions?

#### 6. Hypotheses
* **H1:** Black-box whole-genome $k$-mer / SNP classifiers suffer a $\ge 0.12\text{--}0.25$ drop in PR-AUC/MCC and a $>2\times$ increase in clinical Very Major Error (VME) rate when moving from Random 5-fold CV to Phylogenetic Clade-Blocked and Cross-Geography splits.
* **H2:** Under Random CV, $<25\%$ of top-50 SHAP features in whole-genome $k$-mer/SNP models correspond to known `CARD` resistance determinants or target genes, whereas PRPS + regulatory context filtering increases causal SHAP precision@50 by $\ge 2\times$.
* **H3:** Integrating PRPS convergent-evolution weighting with regulatory/plasmid context features significantly outperforms both unweighted ML (`XGBoost`/`LightGBM`/`1D-CNN`) and purely rule-based `CARD RGI` on out-of-clade and South Asian/African test isolates ($p < 0.01$, paired bootstrap / Wilcoxon test).

#### 7. Potential Contribution
1. A rigorous, reproducible **4-Tier Genomic Leakage Benchmark** (`Random`, `DataSAIL`, `Clade-Blocked`, `Cross-Geography`) for 3 Gram-negative priority pathogens on public `BV-BRC` data.
2. Empirical proof and SHAP mechanistic audit of how clonal passenger mutations distort black-box AMR predictors.
3. A lightweight, CPU-runnable **Convergent-Evolution + Regulatory Context (PRPS-Reg)** feature weighting pipeline that lowers false-susceptible VME rates on unseen lineages.

#### 8. Research Method
1. **Cohort Curation (Dry-Lab):** Query `BV-BRC` CLI/FTP [41] for 3,000–4,500 quality-filtered assembled genomes (contigs $\le 200$, N50 $\ge 20\text{ kb}$, completeness $\ge 95\%$) of *E. coli*, *K. pneumoniae*, and *S. enterica* with lab-verified SIR phenotypes (Ciprofloxacin, Ceftazidime, Gentamicin, Meropenem), isolation country, and year.
2. **Feature Engineering:** Extract (a) canonical 31-mers / pangenome gene presence-absence (`Panaroo`/`Roary` or `BV-BRC` protein families), (b) `CARD RGI` (`v6+`) strict/loose resistance hits [40], and (c) upstream regulatory/contextual features (promoter motif scores, RBS free energy, Codon Adaptation Index, and plasmid vs. chromosome contig classification via `PlasFlow`/`Mob-suite` or $k$-mer signatures, following Cheon et al. [37]).
3. **Splitting & Phylogenetic Tree Construction:** Compute fast all-vs-all genome distances using `Mash` ($k=21, s=10,000$); build phylogenetic trees via `Mashtree` / `FastTree`; generate (i) Stratified Random folds, (ii) `DataSAIL` similarity-blocked folds [34], (iii) `TreeCluster` monophyletic clade-blocked folds, and (iv) Geographic folds (Train: Europe/North America; Test: Asia/Africa/South America).
4. **Model Training & PRPS Regularization:** Compute PRPS scores [36, 38] over the phylogenetic tree to down-weight clade-restricted passenger mutations; train `Logistic Regression (L1/ElasticNet)`, `Random Forest`, `XGBoost`, `LightGBM`, and `FCGR 1D-CNN` [39] under standard ERM vs. Clade-Group-DRO.

#### 9. Datasets and Resources
* **Genomes & AST Phenotypes:** **BV-BRC** (`https://www.bv-brc.org/`, FTP: `ftp://ftp.bvbrc.org/`, Open CC-BY/Public Domain).
* **Mechanistic Ground Truth:** **CARD 2023** (`https://card.mcmaster.ca/download`) & **NCBI AMRFinderPlus** (`https://github.com/ncbi/amr`).
* **Splitting & Pipeline Tools:** `DataSAIL` (`https://github.com/kalininalab/DataSAIL`), `ALPAR` (`https://github.com/kalininalab/ALPAR`), `GraphPart` (`https://github.com/graph-part/graph-part`), `Mash`, `FastTree`, `scikit-learn`, `xgboost`, `lightgbm`, `shap`, `Snakemake`.
* **Hardware:** Runs 100% on a **standard laptop/workstation (16–32 GB RAM, 4–8 CPU cores)** or free Google Colab. Zero wet-lab or specialized GPU required.

#### 10. Evaluation
* **Baselines:** (1) Rule-based `CARD RGI` & `AMRFinderPlus` (mechanistic baseline), (2) Unfiltered $k$-mer/SNP `XGBoost` & `Random Forest`, (3) `FCGR + 1D-CNN` (Ren et al. [39]), and (4) Standard `ALPAR` pipeline (Yurtseven et al. [36]).
* **Metrics:** ROC-AUC, PR-AUC, Matthews Correlation Coefficient (MCC), Balanced Accuracy, clinical **Very Major Error (VME: false susceptible %)** and **Major Error (ME: false resistant %)** (evaluated against FDA/CLSI clinical thresholds: $\text{VME} \le 1.5\%, \text{ME} \le 3.0\%$), and **SHAP Causal Precision@K** against `CARD`.
* **Statistical Tests:** DeLong's test / paired bootstrap (10,000 iterations) for ROC-AUC/PR-AUC differences; McNemar's test for VME/ME reductions; Wilcoxon signed-rank test across species–drug pairs with Holm-Bonferroni correction.

#### 11. Expected Findings (Including Null-Hypothesis Value)
* **Positive Outcome:** Demonstrates a $15\%\text{--}30\%$ MCC drop under clade/geographic splits for naive ML models, while PRPS + regulatory context restores out-of-clade generalization and cuts VME rates significantly.
* **If Hypothesis Is Not Supported (Null Outcome):** Even if ML with PRPS + regulatory features *cannot* beat rule-based `CARD RGI` on strictly unseen phylogenetic clades for certain plasmid-borne drugs, **proving that complex ML models offer zero true gain over curated biological rule catalogs (`RGI`) once clonal leakage is removed** (mirroring Bernett et al. [46] and Kedzierska et al. [49]) is a landmark negative/audit result highly publishable in *Bioinformatics* or *Briefings in Bioinformatics*.

#### 12. Risks and Fallback Plan
* *Risk:* Running full de-novo genome annotation (`Prokka`/`Bakta`) on 4,500 genomes on a local laptop CPU can take several days.
* *Fallback Plan:* Download **pre-annotated `.PATRIC.features.tab` and `.PATRIC.specialty_genes.tab` tables** directly from the `BV-BRC` FTP server along with FASTA assemblies for 1,500–2,000 isolates of 2 species (*E. coli* and *K. pneumoniae*, matching the 1,000-genome scale of `ALPAR` [36]), reducing preprocessing time from days to $<3$ hours on a standard laptop!

---

### Shortlisted Topic 3 [Domain 4: AI/ML Efficiency, Robustness & Uncertainty Quantification]

#### 1. Proposed Thesis Title
*Compressed and Overconfident? Auditing and Mitigating Calibration and Hallucination-Probe Degradation in Quantized Multilingual LLMs*

#### 2. Research Problem
Deploying 7B–8B parameter Large Language Models on consumer or edge hardware requires 4-bit or 8-bit Post-Training Quantization (PTQ: `AWQ`, `GPTQ`, `NF4`). However, quantization is calibrated almost exclusively on English text (`WikiText2`/`C4`), causing severe, hidden generative degradation in non-Latin script languages (e.g., Bangla, Hindi, Arabic) and distorting the internal hidden-state representations and token probabilities required for uncertainty calibration (ECE) and single-pass hallucination detection (*Semantic Entropy Probes*).

#### 3. Research Background
Marchisio et al. (EMNLP Findings 2024 [50]) evaluated quantized multilingual LLMs across 23 languages, proving that non-Latin scripts suffer significantly worse degradation under 4-bit PTQ than English, and that multiple-choice accuracy (`mMMLU`) masks massive drops in open-ended generation. Concurrently, Li et al. (ICML 2024 [51]) showed that 4-bit PTQ degrades self-calibration (Expected Calibration Error, ECE) in English. Meanwhile, Farquhar et al. (*Nature* 2024 [52]) and Kossen et al. (2024 [53]) introduced *Semantic Entropy* and single-pass *Semantic Entropy Probes (SEPs)*—linear classifiers trained on mid-to-late LLM hidden layers that detect hallucinations without expensive multi-sample generation.

#### 4. Research Gap
No existing study connects **multilingual quantization disparities** [50] with **uncertainty calibration and internal hallucination probing** [51, 52, 53]. Specifically, it remains unknown: (1) whether 4-bit quantization causes multilingual LLMs to become systematically *more overconfident* (higher ECE/Brier score) when hallucinating in non-Latin scripts (Bangla, Hindi, Arabic) versus English; (2) whether linear Semantic Entropy Probes (`SEPs` [53]) trained on FP16 or English hidden states survive 4-bit quantization and transfer zero-shot across scripts; and (3) whether replacing standard English-only PTQ calibration data (`WikiText2`) with a **script-balanced multilingual activation calibration set** during `AWQ`/`GPTQ` quantization restores both calibration and hallucination probe accuracy.

#### 5. Research Questions
* **RQ1 (Quantization-Induced Overconfidence Across Scripts):** How do weight-only and activation-aware PTQ methods (`BitsAndBytes INT8`, `NF4`, `GPTQ-4bit`, `AWQ-4bit`) affect task accuracy, Expected Calibration Error (ECE), and Brier Score across Latin-script (English, Spanish) vs. non-Latin-script (Bangla, Hindi, Arabic) languages?
* **RQ2 (Robustness & Cross-Lingual Transfer of Semantic Entropy Probes):** Do single-pass Semantic Entropy Probes (`SEPs` [53]) retain their hallucination-detection AUROC and selective abstention utility (`AUARC`) under 4-bit quantization, and how well does an SEP trained on English hidden states transfer zero-shot to detect hallucinations in Bangla, Hindi, and Arabic?
* **RQ3 (Mitigation via Script-Balanced PTQ Calibration & Probe Recalibration):** Does curating a compact (128–256 sample) **Script-Balanced Multilingual Calibration Set** (spanning high-entropy token distributions across scripts from `FLORES-200`) during `AWQ`/`GPTQ` quantization significantly reduce non-Latin ECE and improve SEP hallucination-detection AUROC compared to standard English `WikiText2`/`C4` calibration?

#### 6. Hypotheses
* **H1:** Under English-calibrated 4-bit PTQ (`AWQ`/`GPTQ`), Expected Calibration Error (ECE) increases by $\ge 2\times$ more in non-Latin script languages (Bangla, Hindi, Arabic) than in English, driven by outlier activation clipping in under-calibrated script token embeddings.
* **H2:** Applying an FP16-trained Semantic Entropy Probe directly to a 4-bit quantized model degrades hallucination AUROC significantly in non-Latin scripts, whereas layer-wise quantization-aware probe fitting or temperature scaling recovers $>90\%$ of FP16 AUROC.
* **H3:** Quantizing 7B–8B models (`Qwen2.5-7B-Instruct`, `Llama-3.1-8B-Instruct`, `Aya-Expanse-8B`) using a 256-sample script-balanced `FLORES-200` calibration set significantly improves both generative accuracy (`MKQA`/`MGSM`) and uncertainty calibration (ECE / SEP AUROC) in non-Latin scripts without sacrificing English performance ($p < 0.01$).

#### 7. Potential Contribution
1. First empirical characterization of the **accuracy–calibration–hallucination triad** under 4-bit/8-bit quantization across Latin and non-Latin script languages.
2. Evaluation of **cross-lingual Semantic Entropy Probes (SEPs)** under model compression.
3. A zero-overhead **Script-Balanced PTQ Calibration protocol** for `AWQ`/`GPTQ` that improves multilingual trustworthiness on consumer GPUs.

#### 8. Research Method
1. **Model Quantization Matrix (1 GPU):** Take 3 open-weights multilingual 7B–8B models (`Qwen/Qwen2.5-7B-Instruct`, `meta-llama/Llama-3.1-8B-Instruct`, `CohereForAI/aya-expanse-8b`). Using `AutoAWQ`, `AutoGPTQ`, and `bitsandbytes` (`llmc` [51]), generate 6 variants per model: (i) `FP16` (reference), (ii) `INT8`, (iii) `NF4`, (iv) `GPTQ-4bit (English WikiText2)`, (v) `AWQ-4bit (English Pile)`, and (vi) **Proposed `AWQ-4bit` & `GPTQ-4bit (Script-Balanced FLORES-200)`**.
2. **Multilingual Uncertainty & Hallucination Evaluation:** Evaluate across 5 languages (**English, Spanish, Bangla, Hindi, Arabic**) on 3 benchmarks: `Global-MMLU` (500 parallel questions/lang [50]), `MKQA` (500 parallel open-domain QA queries/lang), and `MGSM` (250 parallel math reasoning problems/lang).
3. **Semantic Entropy & Hidden-State Probing:** Following Farquhar et al. [52] and Kossen et al. [53], sample $M=5$ responses at temperature $T=0.8$ on `MKQA`/`MGSM`, cluster semantic equivalence via exact answer matching + multilingual NLI (`mDeBERTa-v3-base-xnli`), and extract single-pass hidden states at the Token-Before-Generation (TBG) and Last-Token positions (layers $L/2$ to $L$) to train L2-regularized Logistic Regression `SEPs`.

#### 9. Datasets and Resources
* **Benchmarks:** `CohereForAI/Global-MMLU` ([HuggingFace](https://huggingface.co/datasets/CohereForAI/Global-MMLU)), `apple/ml-mkqa` ([GitHub](https://github.com/apple/ml-mkqa)), `juletxara/mgsm` ([HuggingFace](https://huggingface.co/datasets/juletxara/mgsm)), and `facebook/flores` (`FLORES-200` for calibration set construction).
* **Open-Source Codebases:** Oxford OATML `semantic-entropy-probes` ([https://github.com/OATML/semantic-entropy-probes](https://github.com/OATML/semantic-entropy-probes)), Tsinghua `llmc` ([https://github.com/ModelTC/llmc](https://github.com/ModelTC/llmc)), `AutoAWQ`, `vLLM`, `scikit-learn`.
* **Compute Requirements:** **100% training-free LLM inference + 30-minute PTQ calibration + CPU linear probe fitting.** Runs entirely on a **single 16–24 GB VRAM GPU** (Google Colab T4/L4, Kaggle T4$\times$2, or a university RTX 3090/4090).

#### 10. Evaluation
* **Baselines:** (1) Token-level Sequence Log-Probability / Perplexity, (2) Maximum Softmax Probability (MSP), (3) Verbalized Confidence prompting [54], (4) Multi-sample Semantic Entropy ($5\times$ compute cost [52]), and (5) English-calibrated `AWQ`/`GPTQ` [50, 51].
* **Metrics:** Task Accuracy / Exact Match / chrF++; Expected Calibration Error (**ECE**, 15 bins) and **Brier Score**; Hallucination Detection **AUROC** and **PR-AUC**; and **Area Under the Accuracy-Rejection Curve (AUARC)** for selective abstention.
* **Statistical Tests:** Paired bootstrap (10,000 iterations) for 95% confidence intervals on AUROC, ECE, and AUARC; DeLong's test for paired ROC curves; McNemar's test for accuracy differences.

#### 11. Expected Findings (Including Null-Hypothesis Value)
* **Positive Outcome:** Demonstrates that 4-bit PTQ severely degrades non-Latin calibration and SEP probe transferability when calibrated on English, and that Script-Balanced AWQ calibration + probe layer selection restores calibration and hallucination detection.
* **If Hypothesis Is Not Supported (Null Outcome):** If Script-Balanced PTQ calibration only partially recovers non-Latin degradation because the base tokenizer produces $3\times\text{--}4\times$ more subword fragments for Bangla/Hindi (`byte-level BPE fragmentation`), **proving that quantization degradation in non-Latin scripts is fundamentally driven by sequence-length/subword fragmentation rather than calibration-set statistics** is an equally valuable, publishable empirical finding for ACL/EMNLP/ICLR.

#### 12. Risks and Fallback Plan
* *Risk:* Running 5-sample generation across 3 models $\times$ 6 quantization settings $\times$ 5 languages on slow free-tier GPUs could take ~80–100 GPU hours.
* *Fallback Plan:* Restrict the full 6-variant matrix to **2 models (`Qwen2.5-7B-Instruct` and `Aya-Expanse-8B`) across 3 languages (English, Bangla, Hindi)** on 400 prompts per dataset using `vLLM` continuous batching, which completes all inference runs in **$<18$ GPU hours total** on a single T4/L4 GPU.

---

### Shortlisted Topic 4 [Domain 1: Internet of Things (IoT), Edge Systems & TinyML]

#### 1. Proposed Thesis Title
*Label-Efficient On-Device Continual Learning for TinyML Under Real-World Sensor Drift and Microcontroller Memory Constraints*

#### 2. Research Problem
TinyML models deployed on bare-metal microcontrollers (`ESP32-S3`, `STM32`, `RP2040` with $\le 512\text{ KB}$ SRAM) suffer severe accuracy decay after deployment due to physical sensor aging, temperature fluctuations, and mounting changes (concept and covariate drift). Existing TinyML On-Device Learning (ODL) methods overwhelmingly evaluate adaptation in Python simulators under the unrealistic assumption that **100% of streaming samples arrive with immediate ground-truth labels**, without quantifying the accuracy–memory–energy trade-offs of label-scarce adaptation on actual MCU hardware.

#### 3. Research Background
Lin et al. (NeurIPS 2022 [6]) demonstrated that sparse compile-time backpropagation (*Tiny Training Engine*) can update CNN layers under 256 KB SRAM on an STM32F746. Disabato & Roveri (IEEE TNNLS 2024 [7]) introduced *TML-CD*, pairing a frozen quantized CNN feature extractor with an adaptive $k$-NN classifier and a Page-Hinkley drift detector, while Kopparapu et al. (2022 [8]) demonstrated last-layer C/C++ updates (*TinyOL* / *TinyFedTL*) on a 256 KB SRAM nRF52840 board. Meanwhile, Custode et al. (SenSys 2024 [11]) showed ultra-fast decision-tree/ensemble inference (*Fast-Inf*) on constrained MCUs.

#### 4. Research Gap
In their 2026 comprehensive survey of ~70 TinyML On-Device Learning papers (*"What changes after deployment?"*, `arXiv:2605.31226` [9]), Pavan et al. identified a glaring **simulator-to-deployment reality gap**: over $80\%$ of TinyML ODL studies assume continuous, noise-free ground-truth supervision during post-deployment drift and evaluate solely in floating-point Python simulations. How an ultra-constrained MCU ($<512\text{ KB}$ SRAM) can adapt to gradual and abrupt sensor drift under **strict label scarcity ($\le 1\%\text{--}5\%$ active label queries or unsupervised confidence-gated prototype updates)**—and what the exact **millijoule ($\text{mJ}$) energy, SRAM (KB), and latency (ms)** costs are on commodity dual-core MCUs—remains a core unresolved problem in edge systems.

#### 5. Research Questions
* **RQ1 (Quantization & Drift Sensitivity):** How does INT8 post-training quantization of frozen feature backbones (`TFLite Micro`) versus lightweight C-compiled tree/linear extractors (`emlearn`) affect feature separability and calibration when time-series sensors experience gradual and abrupt covariate/concept drift?
* **RQ2 (Label-Scarce On-Device Drift Adaptation):** Under strict label budgets ($0\%$, $1\%$, and $5\%$ ground-truth labels), how does a **Confidence-Gated Prototype + Latent-Replay Continual Learner (triggered by Page-Hinkley / ADWIN drift detection)** compare against standard `TinyOL` (online SGD [8]) and `TML-CD` (adaptive $k$-NN [7]) in post-drift accuracy recovery and catastrophic-forgetting prevention?
* **RQ3 (Hardware Systems Pareto Frontier):** What are the exact peak SRAM (KB), Flash (KB), inference/update cycle latency (ms), and energy consumption ($\text{mJ}$ per 1,000 streaming windows) trade-offs of these adaptation mechanisms when executed in bare-metal C/C++ on an **ESP32-S3** (or **RP2040** / **STM32**) microcontroller?

#### 6. Hypotheses
* **H1:** Naive self-training (`TinyOL` with uncalibrated pseudo-labels) suffers catastrophic error accumulation ("confirmation bias") under gradual sensor drift, dropping below the frozen static baseline within 500 windows.
* **H2:** Combining a Page-Hinkley feature-distribution drift detector with **Mahalanobis/cosine prototype updates, a tiny 64-vector INT8 latent replay buffer ($<8\text{ KB}$ SRAM), and uncertainty-triggered active querying ($\le 5\%$ label budget)** recovers $\ge 85\%$ of fully supervised oracle accuracy across abrupt and gradual drift regimes.
* **H3:** Prototype/centroid + sparse last-layer adaptation executes $\ge 8\times$ faster and consumes $\ge 75\%$ less energy ($\text{mJ}$) on an `ESP32-S3` than full sliding-window backpropagation while fitting comfortably inside $<128\text{ KB}$ SRAM.

#### 7. Potential Contribution
1. A realistic, multi-regime **TinyML Sensor Drift Benchmark** (abrupt, gradual, and recurring drift under $0\%$, $1\%$, $5\%$, and $100\%$ label budgets).
2. A lightweight C/C++ **Confidence-Gated Prototype & Latent-Replay ODL engine** requiring $<32\text{ KB}$ extra SRAM for adaptation.
3. End-to-end hardware systems telemetry (exact SRAM, Flash, clock cycles, and $\text{mJ}$ energy measured via `INA219` current sensing and `Renode` emulation).

#### 8. Research Method
1. **Drift Stream Construction:** Use three public real-world sensor drift datasets: (a) **UCI Gas Sensor Array Drift Dataset** (13,910 measurements over 36 months of real physical chemical sensor aging), (b) **WISDM / PAMAP2 / UCI-HAR IMU Activity Datasets** partitioned by cross-subject and cross-sensor-placement shifts, and (c) **MIMII / ToyADMOS Acoustic Anomaly Detection** (MLPerf Tiny benchmark) with non-stationary factory background noise.
2. **Algorithmic Design (Python $\rightarrow$ C99/C++):** Implement a frozen INT8 1D-CNN / DS-CNN feature extractor in `TensorFlow Lite for Microcontrollers (TFLite Micro)` that outputs a compact 32- or 64-dimensional INT8 embedding $z \in \mathbb{Z}_{8}^{64}$. On top of $z$, implement in portable C++:
   * *Drift Monitor:* Page-Hinkley test on the cosine distance / energy score of incoming embeddings $z_t$ relative to class prototypes $\{\mu_c\}$.
   * *Label-Efficient Updater:* High-confidence samples ($\text{margin} > \tau_{\text{high}}$) update exponential moving-average class prototypes and a diagonal covariance matrix unsupervisedly; ambiguous drift-flagged samples ($\text{margin} < \tau_{\text{low}}$) trigger a budget-capped active query ($\le 5\%$ rate) and update a 64-slot ring buffer of INT8 latent vectors for bias-corrected last-layer updates.
3. **Hardware Deployment & Energy Profiling:** Flash the compiled binary via `ESP-IDF` onto a $\$10$ **ESP32-S3-DevKitC-1** (512 KB SRAM, Xtensa LX7 with SIMD vector instructions) and/or $\$4$ **Raspberry Pi Pico (RP2040)**. Stream test datasets over UART/SPI (and optionally live IMU data from a $\$4$ `MPU6050`), measuring exact execution microseconds (`esp_timer_get_time()`), static/dynamic SRAM heap (`heap_caps_get_free_size()`), and power draw via an **INA219 I2C current sensor** ($1\text{ kHz}$ sampling).

#### 9. Datasets and Resources
* **Public Datasets:**
  * **UCI Gas Sensor Array Drift Dataset at Different Concentrations:** [https://archive.ics.uci.edu/dataset/270/gas+sensor+array+drift+dataset+at+different+concentrations](https://archive.ics.uci.edu/dataset/270/gas+sensor+array+drift+dataset+at+different+concentrations) (CC-BY 4.0).
  * **UCI HAR / WISDM Smartphone & Smartwatch Activity Drift:** [https://archive.ics.uci.edu/dataset/240/human+activity+recognition+using+smartphones](https://archive.ics.uci.edu/dataset/240/human+activity+recognition+using+smartphones).
  * **MLPerf Tiny / ToyADMOS Audio Anomaly Benchmark:** [https://github.com/mlcommons/tiny](https://github.com/mlcommons/tiny).
* **Software & Emulators:** `TensorFlow Lite Micro`, `ESP-IDF` / `Arduino-CLI`, `emlearn` (`https://github.com/emlearn/emlearn`), **Renode MCU Emulator** (`https://renode.io/`), and **FIT IoT-LAB** (`https://www.iot-lab.info/`, free academic remote access to real STM32/nRF52 boards).
* **Hardware Cost (Readily available in Dhaka tech markets like TechShopBD / RoboticsBD):** `ESP32-S3` board ($\sim 1,000\text{ BDT} / \$9$) + `MPU6050` IMU ($\sim 250\text{ BDT} / \$2$) + `INA219` current sensor ($\sim 300\text{ BDT} / \$3$) = **$<\$15$ ($\sim 1,550\text{ BDT}$) total**.

#### 10. Evaluation
* **Baselines:** (1) Static Frozen INT8 TFLite Micro model (0% adaptation), (2) `TinyOL` online last-layer SGD (100% oracle labels vs. naive pseudo-labels [8]), (3) `TML-CD` Adaptive $k$-NN + Page-Hinkley (Disabato & Roveri, IEEE TNNLS 2024 [7]), and (4) `emlearn` C-compiled Random Forest / Hoeffding Tree [11].
* **Metrics:** Pre-drift, during-drift, and post-drift **Prequential (Test-Then-Train) Macro-F1 and Accuracy**; **Backward Transfer (BWT)** (measuring catastrophic forgetting on recurring regimes); **Adaptation Recovery Delay** (samples needed to recover $90\%$ accuracy); **Peak SRAM (KB)**, **Flash (KB)**, **Latency per window (ms)**, and **Energy per 1,000 inferences/updates ($\text{mJ}$)**.
* **Statistical Tests:** Friedman test with Nemenyi / Holm-Bonferroni post-hoc test across streaming datasets and drift seeds; Wilcoxon signed-rank test across label budgets ($0\%, 1\%, 5\%, 10\%, 100\%$).

#### 11. Expected Findings (Including Null-Hypothesis Value)
* **Positive Outcome:** Demonstrates that Confidence-Gated Prototype + Latent-Replay adaptation under a $2\%\text{--}5\%$ label budget recovers $>85\%$ of oracle accuracy while using $<20\text{ KB}$ extra SRAM and $10\times$ less energy than backpropagation.
* **If Hypothesis Is Not Supported (Null Outcome):** Even if purely unsupervised prototype updates fail under severe abrupt drift without at least $5\%\text{--}10\%$ true labels, **quantifying the exact minimum label-rate threshold ($L_{\min}$) and hardware energy cost required to prevent confirmation bias on an MCU** directly answers the open question posed by Pavan et al. (2026 [9]) and is highly publishable at IEEE IoT Journal, ACM SenSys/IPSN workshops, or EWSN.

#### 12. Risks and Fallback Plan
* *Risk:* Physical hardware debugging or sensor wiring delays.
* *Fallback Plan:* **100% Hardware-Independent Fallback:** Stream the public UCI Gas Drift and HAR datasets directly over serial/memory buffers into the **Renode** cycle-accurate MCU emulator (`renode.io`) or remotely execute on **FIT IoT-LAB**'s public Cortex-M nodes, which requires zero physical soldering or local hardware purchases.

---

### Shortlisted Topic 5 [Domain 2: Human-Computer Interaction (HCI), Usable Security & Human-AI Interaction]

#### 1. Proposed Thesis Title
*Calibrating Trust Across Scripts: Designing Low-Friction Verification Interfaces to Mitigate Human Over-Reliance on Bilingual (Bangla/Banglish/English) LLM Outputs*

#### 2. Research Problem
Users in multilingual and diglossic regions like Bangladesh routinely query Large Language Models across three linguistic modalities: **Standard Bangla script**, **Romanized "Banglish"**, and **English**. While LLMs hallucinate factual errors at significantly higher rates in Bangla and Banglish than in English, users frequently exhibit **over-reliance** (accepting incorrect AI outputs as true) due to a combination of authoritative AI tone, language prestige bias, and high **cross-lingual verification friction** (the cognitive burden of translating a Bangla/Banglish claim into English to fact-check it via web search).

#### 3. Research Background
Vasconcelos et al. (PACM HCI / CSCW 2023 [17]) established a foundational **cognitive cost-benefit framework** across $N=731$ participants, proving that humans verify AI outputs only when the cognitive effort of verification is lower than the perceived utility of accuracy. Kabir et al. (CHI 2024 [19]) found that $52\%$ of ChatGPT programming answers contained misinformation, yet users overlooked errors $39\%$ of the time due to polite, authoritative prose. Kim et al. (FAccT 2024 [18]) showed that first-person uncertainty hedging (*"I'm not sure, but..."*) reduces over-reliance in English information seeking. Meanwhile, CHI studies in Bangladesh by Sultana et al. (CHI 2023 [29]) and Mim et al. (CHI 2024 [30]) demonstrated that Bangladeshi users face severe Bangla-to-English translation friction and interpret risk/uncertainty cues differently from Western crowdworkers.

#### 4. Research Gap
Existing Human-AI reliance interventions (such as Kim et al.'s linguistic hedging [18] or standard XAI explanations [17]) have been tested almost exclusively on monolingual English tasks with US crowdworkers. They ignore two critical mechanisms in bilingual Global South interaction:
1. **Script & Prestige Asymmetry:** Does receiving an answer in English vs. formal Bangla script vs. informal Banglish alter users' baseline trust and blindness to hallucinations?
2. **Cross-Lingual Verification Friction:** Even when an LLM hedges its confidence in Bangla (*"আমি নিশ্চিত নই, তবে..."*), verifying a complex technical, health, or legal claim often requires cross-lingual search in English where authoritative sources reside. No study has evaluated whether a **low-friction cross-lingual verification interface** (combining atomic claim-uncertainty highlighting with a 1-click parallel Bangla + English evidence side-drawer) reduces over-reliance more effectively than linguistic hedging across scripts.

#### 5. Research Questions
* **RQ1 (Effect of Script & Linguistic Modality on Over-Reliance):** In a standard chat interface, how does the linguistic modality of the interaction (*Bangla script* vs. *Romanized Banglish* vs. *English*) affect bilingual users' over-reliance rate on plausible LLM hallucinations and their spontaneous external verification rate?
* **RQ2 (Efficacy of Low-Friction Cross-Lingual Verification UI):** Compared to (a) Standard Chat (Control) and (b) Calibrated First-Person Uncertainty Hedging (Kim et al., 2024 [18]), does a **Low-Friction Cross-Lingual Verification Interface (*BornoVerify*)** significantly reduce over-reliance and increase **Appropriate Reliance (RAIR / RSR)** across all three scripts?
* **RQ3 (Cognitive Workload & Sensemaking Dynamics):** How does *BornoVerify* impact subjective cognitive load (NASA-TLX), decision time, and user mental models of AI authority across Bangla, Banglish, and English?

#### 6. Hypotheses
* **H1:** In the baseline Control interface, users exhibit significantly higher over-reliance (and lower spontaneous verification) on Bangla/Banglish tasks than on English tasks due to the cognitive friction of formulating cross-lingual verification searches ($p < 0.05$).
* **H2:** While Linguistic Hedging [18] modestly reduces blind acceptance, *BornoVerify* (which eliminates manual translation and tab-switching via 1-click bilingual evidence cards) achieves a significantly larger reduction in Over-Reliance Rate ($\ge 25\%$ absolute reduction) and higher Relative Self-Reliance (RSR) without reducing reliance on genuinely correct AI answers (RAIR) ($p < 0.01$, binomial GLMM).
* **H3:** *BornoVerify* increases verification engagement by $\ge 2.5\times$ while maintaining equal or lower NASA-TLX mental workload scores compared to manual web-search verification.

#### 7. Potential Contribution
1. Empirical evidence quantifying how **script modality (Bangla vs. Banglish vs. English)** and **language prestige/translation friction** shape human over-reliance on LLM hallucinations.
2. Design and open-source implementation of **BornoVerify**, an interaction paradigm that operationalizes Vasconcelos et al.'s (2023 [17]) cognitive cost-benefit theory for multilingual users.
3. A rigorous mixed-methods human-subject evaluation ($N=36$) offering design guidelines for safe AI deployment in low-resource/bilingual regions.

#### 8. Research Method
1. **Experimental Artifact (*BornoVerify* Web Platform):** Build a clean React/Next.js + FastAPI experimental web app logging all mouse clicks, hover dwell times, search queries, and decision timestamps. Implement three interface conditions:
   * *C1 (Control):* Standard ChatGPT-style interface + embedded search tab.
   * *C2 (Linguistic Hedging Baseline [18]):* Uncertain claims are prefaced with calibrated first-person hedging in the active script (*"I'm not completely sure, but..."* / *"আমি পুরোপুরি নিশ্চিত নই, তবে..."* / *"Ami puro sure na, tobe..."*).
   * *C3 (BornoVerify Intervention):* Uncertain atomic claims are underlined in amber; clicking any claim opens an instant **Bilingual Evidence Card** in the right sidebar showing the auto-translated English + Bangla search query and top 2 verified reference snippets (from Wikipedia / `.gov.bd` / official docs) alongside any contradiction warning.
2. **Pre-Cached Deterministic Task Bank (18 Scenarios):** To ensure **100% experimental control, zero live API latency, and zero API cost failure during user sessions**, curate 18 verified decision-making tasks across 3 relatable domains (6 tasks per UI condition: **3 with factually correct AI responses + 3 with realistic, seeded AI hallucinations**):
   * *Domain A:* Everyday Health, Nutrition & First-Aid Myths in Bangladesh.
   * *Domain B:* Bangladesh Digital/Consumer/Financial Regulations (MFS rules, cyber laws, passport/NID procedures).
   * *Domain C:* Computer Science / Software Troubleshooting & Technical Facts.
3. **Counterbalanced Within-Subjects Study ($N=36$):** Recruit $N=36$ bilingual Bangladeshi participants (university students across multiple departments + young professionals). Use a $3 \text{ (UI Condition)} \times 3 \text{ (Script: Bangla, Banglish, English)}$ Latin-Square counterbalanced design ($45\text{--}50$ minutes per session), followed by NASA-TLX, Jian Trust Scale, and a 10-minute exit interview.

#### 9. Datasets and Resources
* **Task Grounding:** Verified factual questions adapted from Bangladeshi public service portals (`bangladesh.gov.bd`), WHO/DGHS public health advisories, and Kabir et al. (CHI 2024 [19]) / TruthfulQA [51] items localized into Bangla, Banglish, and English.
* **Software Stack:** Next.js / React, TailwindCSS, SQLite/PostgreSQL event logger, R (`lme4`, `lmerTest`, `emmeans`) or Python (`statsmodels`, `pingouin`, `scipy.stats`).
* **Participant & Ethics Requirements:** Departmental ethics/supervisor clearance (standard low-risk behavioral study with informed consent and post-session debriefing of seeded hallucinations); $N=36$ campus/local participants (zero paid crowdworker fees required).

#### 10. Evaluation
* **Baselines:** Standard Chat UI (C1) and Calibrated First-Person Uncertainty Hedging UI (C2, replicating Kim et al., FAccT 2024 [18]).
* **Metrics:**
  * *Primary Behavioral:* **Over-Reliance Rate** ($P(\text{User accepts AI} \mid \text{AI is wrong})$), **Under-Reliance Rate** ($P(\text{User rejects AI} \mid \text{AI is right})$), **Appropriate Reliance (RAIR & RSR)**, **Complementary Team Accuracy**, **Verification Click-Through Rate (%)**, and **Verification Dwell Time (s)**.
  * *Secondary Subjective & Qualitative:* **NASA-TLX** workload (6 items), **Trust in Automation** (7-point Likert), and reflexive thematic coding of exit interviews.
* **Statistical Tests:** **Generalized Linear Mixed-Effects Models (GLMM)** with a binomial logit link (`OverReliance ~ UI_Condition * Script + (1 | Participant_ID) + (1 | Task_ID)`), reporting Odds Ratios (OR), 95% Confidence Intervals, and Wald $z$-test $p$-values; Repeated-Measures ANOVA / Friedman + Holm-Bonferroni Wilcoxon tests for NASA-TLX and Likert scales.

#### 11. Expected Findings (Including Null-Hypothesis Value)
* **Positive Outcome:** Demonstrates that *BornoVerify* cuts over-reliance in Bangla/Banglish by $>25\%$ over Control and $>15\%$ over Linguistic Hedging by eliminating cross-lingual search translation friction.
* **If Hypothesis Is Not Supported (Null Outcome):** If users in certain scripts (e.g., English) still exhibit high over-reliance despite 1-click evidence cards due to *English prestige bias* or *banner blindness*, **empirically isolating "Prestige-Induced Verification Bypass" in bilingual users** is a novel, high-impact theoretical finding for CHI, CSCW, or FAccT.

#### 12. Risks and Fallback Plan
* *Risk:* Recruiting 36 diverse participants or managing live LLM API rate limits.
* *Fallback Plan:* (1) Because all 18 task prompts, AI responses (in all 3 scripts), and bilingual evidence cards are **pre-generated and cached as static JSON** in Semester 1, the study requires **zero live LLM API calls** during Semester 2 user testing; (2) $N=30\text{--}36$ participants can be recruited entirely on campus within 2–3 weeks via classroom announcements and student clubs.

---

### Shortlisted Topic 6 [Domain 3: Bioinformatics Algorithms & Reproducible Systems]

#### 1. Proposed Thesis Title
*Tiered Adaptive $k$-mer Sketching for Low-Memory ($\le 8\text{ GB}$ RAM) Joint Taxonomic and Antimicrobial Resistome Profiling in Metagenomics*

#### 2. Research Problem
Clinical and environmental metagenomic pathogen surveillance requires rapidly identifying both **bacterial species** and **mobile antimicrobial resistance genes (ARGs)** from raw sequencing reads. However, gold-standard exact $k$-mer profilers (`Kraken2`) require $>64\text{--}150\text{ GB}$ RAM for comprehensive databases, while recent low-memory FracMinHash sketching tools (`sylph`, Shaw & Yu, *Nature Biotechnology* 2024 [47]) use a uniform $k$-mer subsampling rate ($c=200$) that works for whole bacterial chromosomes ($3\text{--}5\text{ Mbp}$) but fails on short mobile ARGs ($800\text{--}1,500\text{ bp}$ in `CARD`), where sampling $1/200$th of $k$-mers retains only $4\text{--}7$ $k$-mers per gene.

#### 3. Research Background
The `CAMI II` challenge (Meyer et al., *Nature Methods* 2022 [48]) showed that metagenomic profilers face a steep trade-off between reference database completeness, RAM consumption, and precision/recall on closely related strains and plasmids. In late 2024, Shaw & Yu (*Nature Biotechnology* 2024 [47]) introduced **sylph**, which uses FracMinHash sketching ($1/c$ subsampling of canonical $k$-mers) combined with a zero-inflated Poisson coverage model to estimate genome-to-metagenome containment Average Nucleotide Identity (ANI) in ~15 GB RAM at $>10\times$ the speed of `Kraken2`. Meanwhile, `CARD 2023` (Alcock et al., NAR 2023 [40]) provides $>5,000$ curated resistance determinants, typically profiled via slow read alignment (`RGI bwt` / `Bowtie2` / `KMA`).

#### 4. Research Gap
As proven mathematically in `sylph` [47], a uniform subsampling rate $c=200$ requires target genomes to be tens of kilobases long to accumulate enough sketched $k$-mers for low-variance Poisson containment estimation. For short mobile genetic elements—such as $\beta$-lactamase ($bla_{\text{NDM}}$, $bla_{\text{KPC}}$, $bla_{\text{CTX-M}}$) or colistin resistance (*mcr-1*) genes in `CARD` ($800\text{--}1,500\text{ bp}$)—uniform sketching at $c=200$ suffers catastrophic false negatives at low-to-moderate sequencing coverage ($1\times\text{--}5\times$), while lowering $c$ globally to $c=10$ across all 85,000 `GTDB` bacterial genomes would blow up RAM beyond 100 GB. No existing tool implements a **Tiered Adaptive-Rate FracMinHash Index** that pairs sparse chromosomal sketching ($c=250\text{--}400$) with dense, homology-de-duplicated ARG/plasmid sketching ($c=10\text{--}20$) and gene-length-corrected Poisson confidence intervals inside a strict **$\le 8\text{ GB}$ RAM** budget for laptop-grade pathogen surveillance.

#### 5. Research Questions
* **RQ1 (Mathematical & Empirical Breakdown of Uniform Sketching on Short Genes):** How does the recall, precision, and ANI estimation variance of uniform FracMinHash sketching (`sylph` / `sourmash`) degrade as a function of target sequence length ($L \in [500\text{ bp}, 50\text{ kb}]$), subsampling rate ($c \in \{10, 25, 50, 100, 200\}$), and sequencing depth ($0.5\times$ to $20\times$)?
* **RQ2 (Tiered Adaptive-Rate Index Design):** Can a two-tier FracMinHash sketching architecture—combining Tier 1 sparse sketches ($c=300$) of representative `GTDB`/`RefSeq` bacterial chromosomes with Tier 2 dense sketches ($c=10\text{--}20$) of CD-HIT/MMseqs2-clustered `CARD 2023` resistance gene families and plasmid markers—fit entirely within $\le 8\text{ GB}$ peak RAM while achieving $>10\times$ speedup over alignment-based resistome profilers (`RGI bwt`)?
* **RQ3 (Joint Species + Resistome Accuracy on CAMI II & Spiked Metagenomes):** How does the proposed tiered profiler compare against `sylph` (default $c=200$), `Kraken2-Mini (8GB)`, `sourmash gather`, and `CARD RGI bwt` in species-level F1, L1 abundance error, and ARG family detection F1 across `CAMI II` pathogen benchmarks and clinical/wastewater metagenomes?

#### 6. Hypotheses
* **H1:** At $\le 5\times$ coverage, default uniform sketching ($c=200$) exhibits $<35\%$ recall on `CARD` antimicrobial resistance genes shorter than $1,200\text{ bp}$ due to zero-hit Poisson dropout ($\lambda_{\text{sketch}} = \text{cov} \cdot (L - k + 1) / c < 5$).
* **H2:** Because the entire `CARD 2023` database ($\sim 5,000$ genes, $\sim 5\text{ Mbp}$ total sequence) is $10,000\times$ smaller in total base pairs than `GTDB` ($\sim 300\text{ Gbp}$), sketching `CARD` at a dense rate of $c=10$ adds **$<50\text{ MB}$ of index memory**, allowing a joint Tier-1 (`GTDB` at $c=300$) + Tier-2 (`CARD` at $c=10$) index to run in **$<6.5\text{ GB}$ peak RAM**.
* **H3:** Pairing Tier-2 dense sketches with a shared-$k$-mer reassignment / Expectation-Maximization (EM) step across homologous `CARD` allele families achieves $\ge 0.90$ F1-score for drug-class and gene-family resistome profiling at $5\times$ coverage, matching `RGI bwt` alignment accuracy in $<1/10$th of the CPU time.

#### 7. Potential Contribution
1. Analytical and empirical characterization of the **length-vs-subsampling sensitivity limit** of FracMinHash sketching on mobile genetic elements.
2. An open-source, laptop-runnable ($\le 8\text{ GB}$ RAM) **Tiered Taxonomic + Resistome Profiler** (implemented in Rust/Python on top of `sylph`/`sourmash` sketch formats).
3. A fully containerized **Nextflow/Snakemake Benchmarking Suite** evaluating accuracy, runtime, and peak RAM across `CAMI II` and `CARD` resistome benchmarks.

#### 8. Research Method
1. **Analytical Modeling & Simulation Benchmark:** Use `InSilicoSeq` / `ART` to simulate Illumina short reads and ONT long reads from synthetic communities combining 50 background human-gut/wastewater species (`CAMI II` [48]) spiked with 40 clinically critical `CARD` ARGs ($bla_{\text{NDM-1}}$, $bla_{\text{KPC-2}}$, $bla_{\text{CTX-M-15}}$, *mcr-1*, *vanA*, *tetM*, *mecA*) across coverage depths $\{0.5\times, 1\times, 2\times, 5\times, 10\times, 20\times\}$.
2. **Tiered Sketch Engine Implementation:** Modify/wrap the open-source `sylph` (`https://github.com/bluenote-1577/sylph`) or `sourmash` library so that:
   * *Tier 1 (Taxonomic Host Layer):* Sketches `GTDB-r214/r220` species representatives with $k=31, c=300$ ($\sim 5.2\text{ GB}$ RAM).
   * *Tier 2 (Resistome/Plasmid Layer):* Clusters `CARD 2023` homologs at $90\%$ identity into gene-family pan-sketches with $k=31, c=10$ ($\sim 40\text{ MB}$ RAM), applying a length-adjusted zero-inflated Poisson test ($\text{ANI}_{\text{adj}}$ with minimum unique $k$-mer threshold $m_{\min} = \max(3, \lceil 0.15 L / c \rceil)$) and greedy/EM $k$-mer deduplication to prevent false-positive cross-hits among $\beta$-lactamase alleles.
3. **Reproducible Resource Profiling:** Execute all tools inside a Snakemake pipeline that logs exact wall-clock seconds, CPU user/system time, and Peak Resident Set Size (`Maximum resident set size (kbytes)` via `/usr/bin/time -v`) under a hard `ulimit -v` / Docker `--memory=8g` constraint.

#### 9. Datasets and Resources
* **Datasets:** **CAMI II Clinical Pathogen & Strain Madness Datasets** ([https://data.cami-challenge.org/](https://data.cami-challenge.org/)), **CARD 2023 Reference Sequences** ([https://card.mcmaster.ca/download](https://card.mcmaster.ca/download)), **GTDB Pre-built Sketches** ([https://github.com/bluenote-1577/sylph](https://github.com/bluenote-1577/sylph)), and 15 real clinical/wastewater metagenomes from **NCBI SRA** (e.g., Dhaka/South Asian sewage & clinical surveillance runs).
* **Software & Hardware:** `sylph` (Rust/CLI), `sourmash` (Python/Rust), `Kraken2` + `Bracken` (`MiniKraken2_v2_8GB`), `CARD RGI` (`rgi bwt`), `OPAL` taxonomic evaluator, `Snakemake`. Runs **100% on a standard CPU laptop with 8–16 GB RAM** (zero GPU required).

#### 10. Evaluation
* **Baselines:** (1) `sylph` uniform default ($c=200$ [47]), (2) `sourmash gather` ($c=1000$ / $c=100$), (3) `Kraken2` + `Bracken` (8 GB Mini database), and (4) `CARD RGI bwt` / `KMA` alignment baseline [40].
* **Metrics:** Taxonomic Precision, Recall, F1, and L1 Abundance Distance (`OPAL` [48]); Resistome Gene-Family & Drug-Class Precision, Recall, F1, and RPKM abundance correlation (Spearman's $\rho$); **Peak RAM (MB)**; and **Throughput (MB of FASTQ / second)**.
* **Statistical Tests:** Paired Wilcoxon signed-rank test across coverage depths and samples; bootstrap 95% confidence intervals on F1 and L1 error across 20 simulated + 15 real metagenomic samples.

#### 11. Expected Findings (Including Null-Hypothesis Value)
* **Positive Outcome:** Achieves $>0.92$ species F1 and $>0.88$ ARG gene-family F1 at $\ge 3\times$ coverage in $<6.5\text{ GB}$ RAM and $<2\text{ minutes}$ per sample—outperforming uniform `sylph` ($c=200$) by $>45\%$ recall on short ARGs and running $15\times$ faster than `RGI bwt`.
* **If Hypothesis Is Not Supported (Null Outcome):** If point-mutation-mediated resistance (e.g., single-nucleotide mutations in *gyrA* or *rpoB* housekeeping genes) causes high false-positive hits in $k$-mer sketches due to conserved chromosomal flanking regions, **formally delineating the boundary between acquired gene-presence resistomes (sketchable at $c=10$) vs. housekeeping point-mutation resistomes (requiring local alignment)** is a vital algorithmic contribution for *Bioinformatics* or *Genome Biology*.

#### 12. Risks and Fallback Plan
* *Risk:* Modifying `sylph`'s internal Rust data structures may have a steep learning curve if the student is primarily proficient in Python/C++.
* *Fallback Plan:* `sylph` already supports custom `-c` (compression/subsampling factor) flags at database build time (`sylph sketch -c 10` vs. `sylph sketch -c 300`) and outputs structured TSV profiles! The entire Tier-1 + Tier-2 multi-resolution indexer, length-aware Poisson post-filter, and EM allele resolver can be implemented in **clean Python/Cython orchestrating multi-rate `sylph`/`sourmash` sketch banks**, requiring zero low-level Rust rewrite if needed.

---

## 3. Novelty and Academic Value Assessment (Section 7)

Not every undergraduate thesis needs to invent a brand-new mathematical optimization algorithm from scratch; top conferences and graduate admissions committees strongly value **rigorous evaluation novelty, diagnostic audits, and principled domain/systems adaptations**. Below, we decompose the novelty and academic value of all 6 shortlisted candidates across five orthogonal dimensions:

| Shortlisted Topic | 1. Problem Novelty | 2. Method Novelty | 3. Evaluation Novelty | 4. Empirical Contribution | 5. Application Novelty | Credible Target Venues (Workshops / Conferences / Journals) |
|---|---|---|---|---|---|---|
| **Topic 1: Sink-Centric Slicing & Contrastive Commit Learning (`PrimeVul`)** | **High:** Addresses the newly exposed $<10\%$ `P-C` paired-patch failure in ICSE 2025 (`Ding et al.` [59]). | **Moderate-High:** Combines static sink-centric PDG slicing (`Joern`/`Tree-sitter`) with pair-wise commit contrastive LoRA loss. | **High:** Evaluates `P-C`, `VD-S` ($\text{FPR} \le 0.5\%$), project-disjoint `DiverseVul` transfer, and Integrated Gradients diff attribution. | Quantifies which CWEs are resolved by intra-procedural slicing vs. those requiring inter-procedural context. | Applies neuro-symbolic commit-pair verification to realistic C/C++ security patching. | *MSR*, *ICSE / FSE / ISSTA (Main or Workshops)*, *IEEE Access*, *Empirical Software Engineering (EMSE)* |
| **Topic 2: Auditing & Mitigating Phylogenetic/Geographic Leakage in AMR ML** | **High:** Exposes clonal and North-to-South geographic generalization failure in Gram-negative AMR ML. | **Moderate:** Extends `PRPS` convergent-evolution weighting [38] with regulatory context features [37] and Clade-Group-DRO. | **Very High:** Establishes a 4-tier leakage hierarchy (`Random` $\rightarrow$ `DataSAIL` $\rightarrow$ `Clade-Blocked` $\rightarrow$ `Cross-Geography`) + `CARD` SHAP precision. | Separates passenger-mutation memorization from true causal AMR prediction across 3 priority pathogens. | Evaluates transferability to underrepresented South Asian / Global South pathogen isolates. | *Bioinformatics*, *Briefings in Bioinformatics*, *BMC Bioinformatics*, *ISMB / RECOMB Workshops* |
| **Topic 3: Calibration & Hallucination Probes in Quantized Multilingual LLMs** | **High:** First study examining how 4-bit PTQ affects internal uncertainty probes (`SEPs`) and ECE across scripts. | **Moderate:** Introduces Script-Balanced PTQ activation calibration (`FLORES-200`) + quantization-aware probe recalibration. | **High:** Jointly measures generative accuracy, ECE/Brier calibration, AUARC abstention, and cross-lingual `SEP` AUROC. | Reveals whether 4-bit quantization induces disproportionate overconfidence in non-Latin scripts (Bangla, Hindi, Arabic). | Enables trustworthy, calibrated 4-bit LLM deployment for low-resource languages on consumer GPUs. | *ACL / EMNLP / NAACL (Main or Findings)*, *ACL BLP Workshop*, *TACL*, *ICLR TinyPapers / Workshops* |
| **Topic 4: Label-Efficient On-Device Continual Learning for TinyML Under Drift** | **High:** Directly tackles the #1 unresolved gap in Pavan et al.'s (2026 [9]) survey of 70 TinyML ODL papers (label scarcity on MCUs). | **Moderate-High:** Confidence-gated prototype + 64-slot INT8 latent-replay continual learner with Page-Hinkley drift trigger in C++. | **High:** Measures prequential accuracy recovery vs. exact MCU SRAM (KB), latency (ms), and `INA219` energy ($\text{mJ}$) across $0\%\text{--}5\%$ label budgets. | Establishes the minimum supervision threshold and hardware energy cost needed to prevent confirmation bias on an MCU. | Deploys adaptive drift-resilient intelligence on $<\$10$ `ESP32-S3` / `RP2040` edge sensor nodes. | *IEEE IoT Journal*, *ACM SenSys / IPSN Workshops (e.g., TinyML/EdgeSys)*, *IEEE TNNLS*, *EWSN* |
| **Topic 5: Low-Friction Cross-Lingual Verification UI for Bilingual LLM Reliance** | **High:** Investigates how script modality (Bangla vs. Banglish vs. English) and cross-lingual search friction drive LLM over-reliance. | **Moderate:** Designs *BornoVerify* (claim-level uncertainty highlighting + 1-click bilingual evidence side-drawer). | **High:** Counterbalanced $3 \times 3$ within-subjects study ($N=36$) analyzed via binomial GLMM for Over-Reliance, RAIR, and RSR. | Extends Vasconcelos et al.'s [17] cognitive cost-benefit model and Kim et al.'s [18] hedging to diglossic Global South users. | Mitigates misinformation acceptance in everyday Bangladeshi health, legal, and technical LLM queries. | *ACM CHI*, *ACM CSCW (`PACM HCI`)*, *ACM COMPASS*, *ACM FAccT* |
| **Topic 6: Tiered Adaptive $k$-mer Sketching for $\le 8\text{ GB}$ RAM Resistome Profiling** | **High:** Solves the short-sequence ($<1.5\text{ kb}$) sensitivity failure of uniform FracMinHash sketching (`sylph` [47]) on `CARD` ARGs. | **Moderate-High:** Two-tier multi-resolution FracMinHash index ($c=300$ host + $c=10$ resistome) with length-corrected Poisson + EM deduplication. | **High:** Strict $\le 8\text{ GB}$ RAM containerized benchmark across `CAMI II`, simulated depth gradients ($0.5\times\text{--}20\times$), and real sewage/clinical SRA reads. | Maps the Pareto frontier of RAM, runtime, and recall for laptop-scale joint pathogen + resistome surveillance. | Enables rapid metagenomic AMR surveillance on standard 8 GB RAM laptops in low-resource public health labs. | *Bioinformatics*, *Genome Biology*, *ISMB / WABI*, *NAR Genomics and Bioinformatics* |

> **Note on Realism & Graduate Admissions:** None of these topics guarantees acceptance at a top-tier venue—acceptance depends on execution quality, statistical rigor, and writing clarity. However, **all six topics are explicitly designed around verifiable 2023–2026 baseline codebases and falsifiable empirical hypotheses**, which is the strongest possible signal of research maturity for US/European Master's and PhD applications.

---

## 4. Two-Semester Feasibility & Risk Analysis (Section 8)

> **Provisional Calendar Assumption:** Following Section 8 instructions, we assume a standard **two-semester undergraduate thesis spanning ~14–16 teaching weeks per semester** (28–32 weeks total), with **Semester 1 culminating in a Proposal & Pre-Defence (including preliminary baseline results)** and **Semester 2 culminating in Full Evaluation, Thesis Writing, and Final Defence**. *Adjust week numbers if your Bangladeshi university follows a 12-week trimester or different examination schedule.*

### 4.1 Proposal Feasibility vs. Completed-Thesis Feasibility Matrix
Many undergraduate students pick topics that are **easy to propose in Semester 1** (e.g., *"We will collect 10,000 hospital patient records / build a custom IoT smart-grid testbed and train a deep model"*) that **collapse in Semester 2** due to IRB blocks, hardware delays, or compute bottlenecks. Below, we evaluate all 6 shortlisted topics across 10 operational constraints:

| Feasibility Dimension | Topic 1: Code Security (`PrimeVul` Slicing) | Topic 2: CompBio (AMR Leakage Audit) | Topic 3: AI/ML (Quantized LLM Calibration) | Topic 4: IoT/TinyML (MCU Drift Adaptation) | Topic 5: HCI (*BornoVerify* Bilingual Study) | Topic 6: CompBio ($\le 8\text{ GB}$ Tiered Sketching) |
|---|---|---|---|---|---|---|
| **1. Programming Complexity** | Moderate (Python, PyTorch/PEFT, `Tree-sitter`/`Joern` CLI) | Low-Moderate (Python, `scikit-learn`, `XGBoost`, `Snakemake`) | Low-Moderate (Python, HuggingFace, `AutoAWQ`, `scikit-learn`) | Moderate-High (Python + Embedded C/C++ on `ESP-IDF`/`TFLite Micro`) | Moderate (React/Next.js + FastAPI + R/Python GLMM stats) | Moderate (Python/Rust CLI orchestration + `Snakemake`) |
| **2. Mathematical Background** | Contrastive metric learning, graphs (AST/PDG), classification stats | Phylogenetic trees, parsimony/PRPS, Group-DRO, ROC/PR stats | Quantization (INT4/NF4), Shannon/Semantic Entropy, ECE/Brier | Streaming statistics (Page-Hinkley), Mahalanobis distance, INT8 arithmetic | Experimental design (Latin Square), Binomial GLMM, ANOVA | Hash functions (MinHash), Zero-inflated Poisson distributions, EM |
| **3. Domain Knowledge Needed** | C/C++ memory bugs (CWEs) & basic compiler/AST concepts (taught in CSE) | Basic bacterial genetics (genes/SNPs)—easily learned in 2 weeks | Transformer architecture & multilingual tokenization (core CSE) | Microcontroller memory hierarchy (SRAM/Flash) & I2C sensors (core CSE) | Human factors, survey scales (NASA-TLX), qualitative coding | $k$-mers & FASTQ reads—easily treated as string algorithms |
| **4. Compute / Hardware Needed** | 1 GPU (16 GB VRAM: Colab/Kaggle) + 16 GB RAM CPU | **Zero GPU needed** (16–32 GB RAM laptop/PC) | 1 GPU (16–24 GB VRAM: Colab/Kaggle/Lab PC) | **$<\$15$ (`ESP32-S3` + `INA219`)** + standard laptop | Standard laptop (zero GPU needed with pre-cached responses) | **Zero GPU needed** (specifically built for an 8–16 GB RAM laptop) |
| **5. Data Acquisition Risk** | **Zero Risk:** `PrimeVul` & `DiverseVul` are 100% public on GitHub/HF | **Zero Risk:** `BV-BRC` & `CARD` are 100% public via FTP/CLI | **Zero Risk:** `Global-MMLU`, `MKQA`, `MGSM`, `FLORES` are 100% public | **Zero Risk:** UCI Gas Drift, HAR, & MIMII are 100% public | **Low Risk:** 18 task scenarios authored & cached in Semester 1 | **Zero Risk:** `CAMI II`, `CARD`, & `GTDB` sketches are 100% public |
| **6. Ethics / IRB & Recruitment Risk** | None (public source code) | None (public bacterial genomes) | None (public NLP benchmarks) | None (public sensor streams / benchtop IMU) | **Moderate:** Requires $N=36$ campus participants & dept. consent form | None (public metagenomic reads) |
| **7. Semester 1 Pre-Defence Deliverable** | Working `Tree-sitter`/`Joern` slicer + `LineVul`/`UniXcoder` baseline `P-C` numbers on `PrimeVul-Paired` | Curated 2,000-genome `BV-BRC` cohort + Random vs. `DataSAIL` vs. Clade-Blocked drop results | FP16 vs. 4-bit PTQ accuracy & ECE audit on 1 model across English, Bangla, and Hindi | Python simulation of Page-Hinkley + Prototype learner on UCI Gas Drift vs. `TML-CD` | Working *BornoVerify* prototype + 18 cached bilingual tasks + $N=6$ pilot user test | Mathematical simulation + uniform `sylph` ($c=200$) recall breakdown curve on `CARD` genes |
| **8. Semester 2 Completion Risk** | **Low** (LoRA fine-tuning on 25k sliced functions takes $<1\text{ hr/run}$) | **Very Low** (Tabular ML + SHAP runs in minutes once features are extracted) | **Low** (Extracting hidden states & fitting linear `SEPs` takes hours, not weeks) | **Low-Moderate** (C++ debugging on MCU; mitigated by `Renode` emulator) | **Moderate** (Scheduling 36 45-min sessions takes 3 full weeks) | **Low** (`sylph`/`sourmash` sketching runs in minutes per sample on CPU) |
| **9. Supervisor Expertise Fit in Bangladesh** | Fits any SE, Systems, Security, or ML faculty | Fits any Bioinformatics, ML, or Algorithms faculty | Fits any NLP, AI/ML, or Deep Learning faculty | Fits any Embedded Systems, IoT, Networking, or ML faculty | Fits any HCI, Software Eng., or AI faculty | Fits any Algorithms, Bioinformatics, or Systems faculty |

---

## 5. Explicit Quantitative Ranking Framework (Section 9)

Each of the 6 shortlisted candidates is scored out of 10 across the 9 mandatory criteria using the exact weights specified in Section 9.

### 5.1 Weighted Scoring Table

| Criterion (Weight) | Topic 1: SE/Security (`PrimeVul` Slicing) | Topic 2: CompBio (AMR Leakage Audit) | Topic 3: AI/ML (Quantized LLM Calibration) | Topic 4: IoT/TinyML (MCU Drift Learning) | Topic 5: HCI (*BornoVerify* Reliance UI) | Topic 6: CompBio ($\le 8\text{ GB}$ Sketching) |
|---|---:|---:|---:|---:|---:|---:|
| **1. Strength of evidence-backed research gap (20%)** | 9.5 *(1.90)* | 9.5 *(1.90)* | 9.0 *(1.80)* | 9.0 *(1.80)* | 8.8 *(1.76)* | 8.8 *(1.76)* |
| **2. Novelty relative to existing research (15%)** | 8.8 *(1.32)* | 8.8 *(1.32)* | 9.0 *(1.35)* | 8.8 *(1.32)* | 8.8 *(1.32)* | 8.5 *(1.28)* |
| **3. Academic & future research relevance (10%)** | 9.5 *(0.95)* | 9.2 *(0.92)* | 9.5 *(0.95)* | 9.0 *(0.90)* | 9.0 *(0.90)* | 8.8 *(0.88)* |
| **4. Evaluation clarity & reproducibility (10%)** | 9.5 *(0.95)* | 9.5 *(0.95)* | 9.2 *(0.92)* | 8.8 *(0.88)* | 8.5 *(0.85)* | 9.5 *(0.95)* |
| **5. Dataset & resource accessibility (10%)** | 9.8 *(0.98)* | 9.5 *(0.95)* | 9.5 *(0.95)* | 8.8 *(0.88)* | 8.5 *(0.85)* | 9.5 *(0.95)* |
| **6. Technical feasibility (10%)** | 9.0 *(0.90)* | 9.2 *(0.92)* | 9.2 *(0.92)* | 8.2 *(0.82)* | 8.8 *(0.88)* | 8.8 *(0.88)* |
| **7. Two-semester completion feasibility (15%)** | 9.2 *(1.38)* | 9.4 *(1.41)* | 9.2 *(1.38)* | 8.4 *(1.26)* | 8.2 *(1.23)* | 9.0 *(1.35)* |
| **8. Credible academic contribution / publication potential (5%)** | 9.2 *(0.46)* | 9.2 *(0.46)* | 9.0 *(0.45)* | 9.0 *(0.45)* | 9.0 *(0.45)* | 8.8 *(0.44)* |
| **9. Relevance to Master's/PhD admissions (5%)** | 9.5 *(0.48)* | 9.2 *(0.46)* | 9.5 *(0.48)* | 9.2 *(0.46)* | 9.0 *(0.45)* | 9.0 *(0.45)* |
| **TOTAL WEIGHTED SCORE (out of 10.00)** | **9.32** | **9.29** | **9.20** | **8.77** | **8.69** | **8.94** |
| **Rank** | **#1** | **#2** | **#3** | **#5** | **#6** | **#4** |
| **Evidence Confidence Level** | **High** | **High** | **High** | **High** | **Moderate-High** | **High** |

### 5.2 Justification of Scores, Domain Balance, and Override Risks
1. **Why Topics 1, 2, and 3 Rank in the Top 3 (With Topic 4/5/6 as Domain Champions):**
   * **Topic 1 (Software Engineering & Code Security — 9.32/10):** Scores highest on Evaluation Clarity (9.5) and Dataset Accessibility (9.8) because `PrimeVul-Paired` (`Ding et al., ICSE 2025` [59]) provides an exact, indisputable benchmark (`P-C` $<10\%$) and ~1,100 paired functions that can be evaluated in minutes on a single GPU, with zero human recruitment risk and zero hardware procurement risk.
   * **Topic 2 (Bioinformatics / AMR Leakage & Generalization — 9.29/10):** Virtually tied at #2. Requires **zero GPU and zero wet-lab access**, directly builds on 2025–2026 *Nature Communications* (`DataSAIL` [34]) and *Bioinformatics* (`ALPAR` [36]) tools, and guarantees a publishable thesis whether the ML models recover under PRPS weighting or fail compared to `CARD RGI` (a high-value audit finding).
   * **Topic 3 (AI/ML Quantization Calibration & Hallucination Probes — 9.20/10):** Scores highest on Novelty (9.0) and Graduate Admissions Relevance (9.5) for AI/NLP tracks by uniting `Marchisio et al. (EMNLP 2024)` [50] and `Kossen/Farquhar et al. (Nature 2024)` [52, 53] on a single GPU with zero LLM pretraining.
   * **Why Topic 4 (IoT/TinyML — 8.77) and Topic 5 (HCI — 8.69) have slightly lower feasibility scores despite equal scientific quality:** We did **not** penalize IoT or HCI for their domain methods; rather, their Technical/Two-Semester Feasibility scores reflect realistic operational dependencies: Topic 4 requires cross-compiling C/C++ onto an MCU (or emulator) and wiring an `INA219` power sensor, while Topic 5 requires scheduling and running $N=36$ human-subject sessions in Semester 2. If a student specifically wants an **IoT/Embedded Systems** or **HCI** profile for graduate school, Topic 4 or Topic 5 is an outstanding choice!
2. **Fatal / High-Impact Feasibility Risks That Would Override Scores:**
   * **For Topic 1:** Attempting to train on all 235,000 functions of `PrimeVul` with a 7B model without downsampling benign functions or using LoRA $\rightarrow$ *Override Mitigation:* Train on `PrimeVul-Paired` + a 1:5 stratified benign sample (~25,000 functions) using `UniXcoder-base` (125M) + `StarCoder2-3B` LoRA.
   * **For Topic 2:** Attempting de-novo read assembly from raw NCBI SRA FASTQ files for 5,000 isolates $\rightarrow$ *Override Mitigation:* Use pre-assembled FASTA genomes and pre-annotated feature tables from `BV-BRC` FTP.
   * **For Topic 5:** Waiting until Month 3 of Semester 2 to start participant recruitment $\rightarrow$ *Override Mitigation:* Complete the cached task bank by Week 10 of Semester 1 and begin recruitment in Week 1 of Semester 2.

---

## 6. Shortlist of Attractive-Looking but Unsuitable Topics (Section 10 Requirement)

During our search, we encountered several popular thesis ideas that frequently trap undergraduate students. Below, we explain why you should **reject** them:

| Unsuitable Topic Idea | Primary Failure Category | Detailed Evidence-Backed Reason for Rejection |
|---|---|---|
| **1. "Fine-Tuning BanglaBERT / LLaMA for Bangla Sentiment, Fake News, or Cyberbullying Detection on Social Media"** | **Too Saturated & Low Novelty** | Dozens of undergraduate theses and regional IEEE papers in Bangladesh between 2021 and 2025 have already scraped 5,000–10,000 Facebook/YouTube comments and fine-tuned `BanglaBERT`, `mBERT`, or `XLM-R`. Admissions committees view this as a standard course project rather than novel research. |
| **2. "A Novel CNN-BiLSTM-Attention Architecture for 99.9% Intrusion Detection on CICIoT2023 / TON_IoT"** | **Methodologically Flawed (Data Leakage) & Saturated** | As proven by Arp et al. (USENIX Security 2022 [1]) and Cantone et al. (2024 [4]), achieving $99\%$ accuracy on a random 80/20 split of `CICIoT2023` is an artifact of 100-packet window/session leakage [2]. Without a cross-dataset or streaming drift audit, reviewers at reputable security venues immediately desk-reject these papers. |
| **3. "Building a RAG-Based AI Chatbot for University Admissions / Bangladesh Legal Advice / Medical Triage"** | **Application Development (Not Research)** | Connecting `LangChain`/`LlamaIndex` + `ChromaDB` + an LLM API over local PDFs is a software engineering capstone project, not a scientific thesis. It lacks a falsifiable hypothesis, controlled baselines, or theoretical contribution. |
| **4. "Pretraining or Continual Pretraining a Sovereign Bangla Large Language Model from Scratch"** | **Resource-Intensive & Computationally Infeasible** | Pretraining even a 1B–3B parameter LLM on tens of billions of tokens requires multi-node A100/H100 GPU clusters costing thousands of dollars, which is impossible within a two-semester undergraduate budget and already done by funded groups (`TituLLM`, `TigerLLM`). |
| **5. "Clinical Disease Diagnosis from Private Hospital X-Rays / EHRs in Bangladesh"** | **Fatal Data Acquisition & Ethics Delay Risk** | Negotiating hospital MoUs, ethics board approvals, and manual radiologist annotations in Bangladesh routinely takes 6–12 months—consuming your entire two-semester timeline before a single experiment can run. |
| **6. "Blockchain-Based Secure Healthcare / Supply-Chain / Smart-Home IoT Architecture"** | **Outdated & Poorly Supported by Evidence** | A 2018–2021 trend that rarely solves a real systems bottleneck in resource-constrained IoT (where consensus overhead violates MCU energy/latency budgets) and typically results in superficial smart-contract latency plots on a local Ganache simulator. |
| **7. "Full Repository-Scale Autonomous Multi-Agent Coding on the Complete 2,294-Instance SWE-bench"** | **Too Broad & Compute/API Expensive** | Running multi-turn agent loops across 2,294 Docker environments requires terabytes of disk storage and hundreds or thousands of dollars in LLM API tokens. Scope specifically to `PrimeVul-Paired` (Topic 1) or small dual-oracle benchmarks instead. |

