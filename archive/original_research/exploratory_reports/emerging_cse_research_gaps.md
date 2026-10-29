# Critical Literature & Research-Gap Analysis Across CSE Domains (2022–2026)

**Companion Deliverable to:** [emerging_cse_research_landscape.md](file:///f:/Thesis/emerging_cse_research_landscape.md)  
**Purpose:** A rigorous, evidence-backed critique of recurring methodological flaws, dataset weaknesses, evaluation gaps, and saturation levels across Internet of Things (IoT) & Edge Systems, Human-Computer Interaction (HCI) & Usable Security, Bioinformatics & Computational Biology, Artificial Intelligence & Machine Learning (AI/ML), and Software Engineering & Cybersecurity.

---

## 1. Cross-Domain Analysis of Repeated Limitations (Section 5.A)

A systematic synthesis of the 69 verified studies (2022–2026) in our source log reveals that many high-visibility subfields suffer from structural blind spots. Below, we categorize twelve recurring limitations and **explicitly separate (i) Author-Acknowledged Limitations** (stated in the papers' discussion/limitations sections) from **(ii) Methodologically Inferred Limitations** (uncovered through independent replication audits, cross-study comparison, or inspection of experimental protocols).

### 1.1 Taxonomy Table: Author-Acknowledged vs. Methodologically Inferred Limitations

| Limitation Category | Domain(s) Affected | Author-Acknowledged Limitations (Stated by Authors) | Methodologically Inferred Limitations (Exposed by Audits / Protocol Analysis) | Supporting Citations |
|---|---|---|---|---|
| **1. Data Snooping & Partition Leakage** | IoT NIDS, Bioinformatics, Software Eng. | Neto et al. [2] note class imbalance in `CICIoT2023`; Ren et al. [39] note dataset size limits in *E. coli* WGS. | Random 80/20 splits mix consecutive 100-packet windows from the *same continuous attack run* (`CICIoT2023`), clonal bacterial isolates from the *same outbreak* (`BV-BRC`), or near-duplicate C/C++ functions (`Big-Vul`/`Devign`), inflating F1 to $90\%\text{--}99\%$ while real-world performance collapses. | Arp et al. [1], Cantone et al. [4], Joeres et al. [34], Bernett et al. [46], Croft et al. [62], Ding et al. [59] |
| **2. Shortcut Learning (Spurious Correlations)** | IoT NIDS, Code Security, CompBio PPI | Fu & Tantithamthavorn [63] suggest attention weights approximate vulnerable lines in `LineVul`. | Integrated Gradients (`Steenhoek et al. [61]`) and paired commit audits (`Ding et al. [59]`) prove models trigger on variable names, logging strings, hub-protein degrees (`Bernett et al. [46]`), or fixed testbed TTL/window sizes (`Neto et al. [2]`). | Arp et al. [1], Steenhoek et al. [61], Ding et al. [59], Bernett et al. [46] |
| **3. Limited Cross-Dataset / Cross-Region Generalization** | IoT NIDS, Bioinformatics AMR, Code Security | Sarhan et al. [3] and Cheon et al. [37] note accessory-genome and testbed shifts across datasets. | Models trained on `CIC-IDS` or North American/European bacterial genomes drop by $25\text{--}50$ percentage points when evaluated zero-shot on another network (`Cantone et al. [4]`), unseen software project (`Chen et al. [60]`), or Global South clinical isolates (`Olson et al. [41]`). | Sarhan et al. [3], Cantone et al. [4], Chen et al. [60], Cheon et al. [37] |
| **4. Simulator-Only Evaluation & Unrealistic Supervision** | TinyML & On-Device Learning | Lin et al. [6] and Disabato & Roveri [7] note memory bounds and delayed feedback constraints. | Over $80\%$ of TinyML On-Device Learning papers simulate streaming weight updates in Python assuming **100% immediate ground-truth labels** arrive after every sample and omit millijoule ($\text{mJ}$) hardware energy profiling (`Pavan et al. [9]`). | Lin et al. [6], Disabato & Roveri [7], Pavan et al. [9] |
| **5. WEIRD Participant Bias & Artificial Tasks** | HCI, Usable Security, Human-AI Interaction | Vasconcelos et al. [17] and Kim et al. [18] acknowledge US crowdworker samples and synthetic tasks (mazes/mock search). | Findings on English linguistic uncertainty hedging (`Kim et al. [18]`) fail to account for **language prestige bias** and **cross-lingual verification friction** when bilingual Global South users interact in Bangla or Romanized "Banglish". | Vasconcelos et al. [17], Kim et al. [18], Sultana et al. [29], Mim et al. [30] |
| **6. Missing Human-in-the-Loop Validation in Tool Papers** | Accessibility, Bangla NLP, Code Repair | Fathallah et al. [24] (`AccessGuru`), Chen et al. [27], and Hasan & Dipta [33] (`BanglaTalk`) report automated benchmark metrics only. | Automated WCAG checkers (`WAVE`/`Axe`) catch $<40\%$ of real screen-reader traversal failures (`Zhong et al. [21]`), and static dark-pattern audits (`Chen et al. [27]`) do not test whether human developers actually notice or fix LLM-injected flaws during coding. | Zhong et al. [21], Fathallah et al. [24], Aljedaani et al. [25], Chen et al. [27], Hasan & Dipta [33] |
| **7. Ethnographies Without Functional Interventions** | Global South HCI & Usable Security | Sharma et al. [28], Sultana et al. [29], and Nowshin et al. [31] frame their contributions as formative qualitative understandings. | Purely interview-based studies ($N=15\text{--}54$) identify severe F-commerce fraud, ad scams, and visual literacy barriers in Bangladesh, but stop short of engineering and experimentally testing defensive software interfaces. | Sharma et al. [28], Sultana et al. [29], Nowshin et al. [31], Rahman et al. [32] |
| **8. Excessive Memory & Compute Footprints** | Metagenomics, Single-Cell & Protein Models | Meyer et al. [48] (`CAMI II`) and Lin et al. [43] (`ESM-2`) report high RAM ($>64\text{--}150\text{ GB}$) and multi-GPU requirements. | Many complex foundation models (`scGPT`, `Geneformer`) are outperformed zero-shot by lightweight classical baselines (`HVG+PCA`, `scVI`, `Kedzierska et al. [49]`), while uniform $k$-mer sketching (`sylph`, $c=200$, `Shaw & Yu [47]`) misses short $<1.5\text{ kb}$ AMR genes. | Shaw & Yu [47], Meyer et al. [48], Kedzierska et al. [49] |
| **9. Single-Oracle Evaluation (Functionality vs. Security Split)** | Software Eng. (Code Gen & APR) | Siddiq & Santos [65] (`SecurityEval`) and Xia et al. [68] note benchmark scope boundaries. | Security benchmarks (`SecurityEval`, `CyberSecEval` [66]) check static CWE rules *without* running unit tests (`Pass@k`), while repair benchmarks (`Defects4J`, `SWE-bench` [69]) run unit tests *without* checking if patches introduce security vulnerabilities ("patch overfitting"). | Pearce et al. [64], Siddiq & Santos [65], Bhatt et al. [66], Xia et al. [68], Jimenez et al. [69] |
| **10. Discriminative Metrics Masking Generative & Calibration Collapse** | AI/ML Quantization & LLM Judges | Marchisio et al. [50] and Li et al. [51] note discrepancies between perplexity/MMLU and open-ended generation. | A $1.7\%$ drop on multiple-choice `mMMLU` under 4-bit quantization masks a **$16.0\%$ collapse in human-judged generative quality** in non-Latin scripts (`Marchisio et al. [50]`) and severe overconfidence/miscalibration (`Li et al. [51]`). | Marchisio et al. [50], Li et al. [51], Geng et al. [54], Hada et al. [56] |

---

## 2. Analysis of Methodological Repetition (Section 5.B)

Across CSE literature, thousands of papers follow repetitive, low-insight templates that follow the pattern:
> **Same Dataset + Similar Method + Similar Evaluation + Repeated Limitations**

Identifying these patterns is critical for an undergraduate researcher: **avoiding** a saturated template prevents wasted effort, while **auditing or fixing** the methodological flaw inside a repetitive template creates a high-impact thesis.

### Pattern 1: The "Random-Split Tabular IoT NIDS" Template
* **The Repetitive Formula:** Take `CICIoT2023` [2], `TON_IoT`, or `BoT-IoT` CSV files $\rightarrow$ apply SMOTE/ADASYN oversampling + MinMax scaling $\rightarrow$ train a hybrid `1D-CNN + BiLSTM + Self-Attention` or `TabNet/XGBoost` classifier on a random 80/20 split $\rightarrow$ report $99.2\%\text{--}99.8\%$ Accuracy and F1-score $\rightarrow$ claim "lightweight real-time edge security" without running on an MCU/gateway or testing cross-dataset transfer.
* **Why It Fails & The Research Opportunity:** Because `CICIoT2023` slices continuous attack PCAPs into 100-packet windows [2], a random 80/20 split places window $t$ in training and window $t+1$ (milliseconds later from the exact same `hping3` flood) in testing. This is textbook data snooping [1]. **Opportunity:** Instead of proposing yet another neural architecture on random splits, a thesis that **re-benchmarks `CICIoT2023` and `NF-ToN-IoT` [3] under strict chronological/session-disjoint, device-disjoint, and cross-dataset splits**—and pairs domain-invariant feature pruning [5] with online concept-drift adaptation [7] on a real edge device—directly answers an unresolved systems security question.

### Pattern 2: The "Clonal-Split Genomic/Proteomic Classifier" Template
* **The Repetitive Formula:** Download bacterial SNP/k-mer matrices from `BV-BRC/PATRIC` [41] or protein pairs from `UniProt` $\rightarrow$ encode sequences via k-mers, FCGR [39], or frozen `ESM-2` embeddings [43] $\rightarrow$ run standard 5-fold random cross-validation $\rightarrow$ report $>0.92$ ROC-AUC $\rightarrow$ list top feature importances without checking for clonal passenger mutations or sequence homology overlap.
* **Why It Fails & The Research Opportunity:** Bacteria reproduce clonally and proteins evolve via duplication and divergence. Random 5-fold CV places nearly identical strains or homologous proteins ($>50\%$ identity) in both train and test folds [34, 35, 46]. **Opportunity:** Using `DataSAIL` [34], `GraphPart` [35], and phylogenetic clade blocking [36, 37, 38] to quantify how much accuracy is driven by clonal/homology leakage versus true causal resistance mechanisms—and testing whether **Phylogeny-Related Parallelism Scores (PRPS)** [38] or **regulatory features** [37] improve cross-clade and cross-continent generalization.

### Pattern 3: The "Whole-Function Flat Transformer Vulnerability Detector" Template
* **The Repetitive Formula:** Take `Big-Vul`, `Devign`, or `DiverseVul` [60] $\rightarrow$ fine-tune `CodeBERT` (`LineVul` [63]), `GraphCodeBERT`, or `CodeT5` on raw function text $\rightarrow$ evaluate on a random split using binary F1 $\rightarrow$ claim superior vulnerability detection.
* **Why It Fails & The Research Opportunity:** Croft et al. [62] showed $20\%\text{--}71\%$ of `Big-Vul`/`Devign` labels are noisy, and Ding et al. [59] (`PrimeVul`) proved that when tested on **paired vulnerable and patched functions ($f_{\text{vuln}}$ vs. $f_{\text{patch}}$)** from the same security commit, flat function-level models achieve **$<10\%$ Pair-wise Correct (`P-C`)** accuracy because 98% of the tokens in both functions are identical boilerplate. **Opportunity:** A thesis that extracts **compact static data-/control-flow program slices around security sinks** (`Joern`/`Tree-sitter`) and applies **pair-wise contrastive LoRA training** evaluated on `PrimeVul-Paired` [59] directly addresses a top ICSE/FSE priority.

### Pattern 4: The "Monolingual Crowdworker AI Reliance / Static Audit" Template
* **The Repetitive Formula:** Either (a) recruit 100–400 US-based English crowdworkers on Prolific to solve artificial tasks with a mock AI advisor [17, 18], OR (b) run an automated script (`WAVE`/`Axe` or a static rubric) over LLM-generated text/HTML with zero human participants [24, 27, 33].
* **Why It Fails & The Research Opportunity:** Automated audits miss how human developers and end-users actually interact with AI outputs, while Western monolingual crowdworker studies miss the **bilingual/diglossic friction (Bangla script vs. Banglish vs. English)** and local developer practices in South Asia [29, 30, 31]. **Opportunity:** Combining a **functional software intervention (browser/IDE plugin or bilingual verification workspace)** with a **controlled $N=30\text{--}36$ human-in-the-loop experiment** in Bangladesh bridges both methodological camps.

---

## 3. Dataset, Benchmark, and Resource Weaknesses (Section 5.C)

To ensure an undergraduate thesis does not inherit fatal data flaws, we audited the primary public datasets across all five domains and identified concrete, accessible remedies:

| Dataset / Resource | Official Source / Access | Identified Weaknesses & Biases | Concrete Remedy for an Undergraduate Thesis |
|---|---|---|---|
| **`CICIoT2023`** [2] | [UNB CIC Portal](https://www.unb.ca/cic/datasets/iotdataset-2023.html) (Public PCAP & CSV) | (1) Default CSVs aggregate 100-packet windows (or 10-packet windows for sparse attacks), leaking attack type via window duration/count; (2) $>90\%$ DDoS/DoS class imbalance; (3) Random splitting leaks session continuity. | Re-parse timestamped flows from raw PCAPs (using `NFStream` / `Zeek`) or group CSV records strictly by **attack session timestamp and device MAC/IP**, and cross-validate against **`NF-ToN-IoT-v2`** [3]. |
| **`Big-Vul` & `Devign`** [62, 63] | Public GitHub / Google Drive | Croft et al. [62] found $20\%\text{--}71\%$ noisy commit-heuristic labels and high cross-split code clone duplication. | Replace `Big-Vul` as the primary test set with **`PrimeVul` / `PrimeVul-Paired`** (`columbia-sec/PrimeVul` [59]) and **`DiverseVul` project-disjoint splits** [60]. |
| **`SecurityEval` [65] & `CyberSecEval` [66]** | [SecurityEval GitHub](https://github.com/s2e-lab/SecurityEval) / [PurpleLlama GitHub](https://github.com/meta-llama/PurpleLlama) | Measure static CWE rules (`Bandit`/`CodeQL`/`ICD`) without executable functional unit tests; models can achieve $100\%$ security score by generating empty/refusal stubs. | Pair `SecurityEval` / `CyberSecEval` prompts with **executable functional unit test assertions** (or audit **`SWE-bench Lite`** [69] patches with `CodeQL`/`Semgrep`) to measure joint **`Secure-Pass@k`**. |
| **`BV-BRC` (formerly PATRIC)** [41] | [BV-BRC Portal & FTP](https://www.bv-brc.org/) (Public, no login required) | Strong geographic skew toward North American/European clinical isolates; clonal outbreak over-representation; drug class imbalance. | Explicitly stratify metadata by **isolation country, collection year, and core-genome sequence type (ST)**; use **`DataSAIL`** [34] and **`TreeCluster`** for clade-blocked and cross-continent splits, anchored by **`CARD 2023`** [40]. |
| **`GTDB` & `CAMI II`** [47, 48] | [CAMI Portal](https://data.cami-challenge.org/) / [GTDB](https://gtdb.ecogenomic.org/) | Full `Kraken2` indices require $>64\text{--}150\text{ GB}$ RAM; default `sylph` sketching ($c=200$) loses sensitivity on sequences $<2,000\text{ bp}$ (`CARD` ARGs). | Use **`sylph` / `sourmash` FracMinHash sketches** with a **tiered subsampling rate** ($c=200$ for `GTDB` representative chromosomes $<5\text{ GB}$ RAM; $c=10\text{--}20$ for `CARD` resistance genes $<500\text{ MB}$ RAM). |
| **`Global-MMLU` [50] & `MT-Bench` [55]** | HuggingFace (`CohereForAI/Global-MMLU`, `lmsys/mt_bench_human_judgments`) | Multiple-choice `Global-MMLU` underestimates generative degradation under 4-bit PTQ [50]; static benchmarks suffer pretraining contamination [57, 58]. | Pair `Global-MMLU` with open-ended **`MKQA`**, **`MGSM`**, and **`Microsoft Multilingual-LLM-Eval`** [56], and run **`Min-K% Prob`** [57] contamination checks alongside human/NLI semantic equivalence clustering [52, 53]. |
| **`AccessGuru` [24] & `DECEPTICON` [26]** | [AccessGuru GitHub](https://github.com/nadeenfathallah/AccessGuru) | English-centric DOM datasets; lack mixed-script (Bangla + English) mobile/web components and developer-in-the-loop interaction logs. | Curate a localized benchmark of **Bangladeshi web/mobile UI components** (e-government `.gov.bd`, MFS payment modals, F-commerce checkouts) and pair automated `Axe-Playwright` + LLM checks with a **human developer/user study ($N=30\text{--}36$)**. |

---

## 4. Critique of Evaluation and Performance Quality (Section 5.D)

Across the reviewed literature, four evaluation flaws repeatedly undermine published claims:
1. **Inappropriate Primary Metrics Under Class Imbalance and Operational Constraints:**
   * In IoT NIDS (`CICIoT2023` [2]) and vulnerability detection (`Big-Vul` [63]), reporting overall Accuracy or standard F1-score hides unusable False Positive Rates (the *base-rate fallacy*, Arp et al. [1]). In a code repository where $99\%$ of functions are benign, an FPR of $10\%$ produces ratusan false alarms per commit. Modern rigorous evaluation requires **VD-S** (False Negative Rate at $\text{FPR} \le 0.5\%$, Ding et al. [59]), **Pair-wise Correctness (`P-C`)** [59], or clinical **Very Major Error (VME: false-susceptible rate)** in AMR prediction [37].
2. **Absence of Statistical Significance & Uncertainty Quantification:**
   * Over half of reviewed empirical ML and systems papers report single-seed point estimates without confidence intervals, paired bootstrap tests, McNemar's test, or multiple-comparison corrections (e.g., Holm-Bonferroni). As Steenhoek et al. [61] demonstrated for vulnerability detectors, changing the random seed alone shifts F1 scores by more than the claimed improvement of several published architectures.
3. **Missing Hardware & Systems Telemetry in "Edge/Lightweight" Claims:**
   * Papers in IoT and TinyML frequently claim a model is "lightweight" based solely on parameter count or FLOPs in PyTorch, without compiling to C/C++ (`TFLite Micro`, `emlearn`, or `connectedhomeip`) and measuring **peak SRAM (KB), Flash (KB), inference/update latency (ms), and energy per operation ($\text{mJ}$)** [6, 9, 11].
4. **Lack of Ablations and Negative/Failure Error Analysis:**
   * As Kedzierska et al. [49] and Bernett et al. [46] demonstrated in computational biology, complex deep foundation models are frequently published without trivial baselines (such as node-degree lookup in PPI networks [46], $k$-NN sequence similarity [34], or PCA on Highly Variable Genes [49]). A credible undergraduate thesis must include simple, strong baselines and a dedicated error-taxonomy section explaining *where and why* the proposed method fails.

---

## 5. Saturation Checks & Formal Classification of 12 Candidate Research Gaps (Section 5.E)

A research gap is **not credible** merely because a paper mentions it in a "Future Work" paragraph. Below, we subject **12 candidate gaps** across our investigated domains to a strict saturation and prior-work audit, tracing the required 5-part evidentiary chain:
> **Existing Research $\rightarrow$ Recurring Limitation $\rightarrow$ Specific Unresolved Question $\rightarrow$ Evidence Supporting the Gap $\rightarrow$ Proposed Contribution**

Each gap is classified as:
* **STRONG:** Supported by multiple independent 2023–2026 empirical audits/benchmarks; clear methodological flaw in prior work; not yet solved by existing implementations; 100% feasible within two semesters.
* **MODERATE:** Supported by recent literature with a viable thesis scope, but either faces partial competition from recent 2025/2026 preprints or carries moderate hardware/recruitment/engineering dependencies.
* **WEAK / SATURATED (Rejected for Shortlist):** Overcrowded with hundreds of nearly identical papers, relies on noisy/leaked evaluation protocols, or requires inaccessible compute/wet-lab resources.

---

### Gap 1 [Domain 5 — Software Engineering & Code Security]
**Neuro-Symbolic Paired Vulnerability Detection via Sink-Centric Program Slicing and Contrastive Commit Learning**
* **Classification:** **STRONG** (Independent Verification: Verified across 5 independent ICSE/RAID/MSR studies [59, 60, 61, 62, 63]).
* **Existing Research:** Transformer and LLM vulnerability detectors (`LineVul` [63], `CodeBERT`, `StarCoder2`, `CodeLlama`) report $60\%\text{--}91\%$ F1 on random splits of `Big-Vul` and `Devign`, while `DiverseVul` [60] and `PrimeVul` [59] established clean, project-disjoint and paired-commit benchmarks.
* **Recurring Limitation:** On `PrimeVul-Paired` (vulnerable function $f_{\text{vuln}}$ paired with its exact patched commit $f_{\text{patch}}$), all evaluated code models collapse to **$<3\%\text{--}10\%$ Pair-wise Correct (`P-C`)** accuracy, predicting both functions identically $>80\%$ of the time [59] because whole-function token sequences drown out the 1–5 lines modified by a security fix and models latch onto spurious variable names [61].
* **Specific Unresolved Question:** *Does isolating static backward/forward data-flow and control-flow program slices around CWE-sensitive sinks (via `Joern`/`Tree-sitter`) combined with pair-wise contrastive LoRA fine-tuning significantly increase Pair-wise Correct (`P-C`) detection and reduce VD-S on `PrimeVul` and unseen `DiverseVul` projects, while remaining invariant to identifier renaming?*
* **Evidence Supporting the Gap:** Ding et al. (ICSE 2025 [59]) explicitly demonstrated the $<10\%$ `P-C` failure on whole-function inputs; Steenhoek et al. (ICSE 2023 [61]) proved spurious token reliance via Integrated Gradients; Croft et al. (ICSE 2023 [62]) proved label noise in prior benchmarks.
* **Proposed Contribution:** An open-source sink-centric slicing + contrastive LoRA framework benchmarked on `PrimeVul-Paired` and `DiverseVul` project-disjoint splits on a single GPU, reporting `P-C`, `VD-S`, and Integrated Gradients attribution shift before and after semantics-preserving code transformations.

---

### Gap 2 [Domain 3 — Bioinformatics & Computational Biology]
**Auditing and Mitigating Phylogenetic, Clonal, and Geographic Data Leakage in ML for Antimicrobial Resistance (AMR)**
* **Classification:** **STRONG** (Independent Verification: Verified across 7 independent studies in *Nature Communications*, *Bioinformatics*, *Briefings in Bioinformatics*, and *NAR* [34, 35, 36, 37, 38, 39, 41]).
* **Existing Research:** WGS-based AMR classifiers (Ren et al. [39]; BV-BRC baselines [41]) report $>0.90\text{--}0.96$ ROC-AUC on random cross-validation folds. Recently, `DataSAIL` [34], `GraphPart` [35], `PRPS` [38], `ALPAR` [36], and Cheon et al. [37] introduced similarity-aware splitting and phylogenetic parallelism scoring.
* **Recurring Limitation:** In plasmid- and HGT-rich Gram-negative ESKAPE pathogens (*K. pneumoniae*, *E. coli*, *S. enterica*), standard models memorize clonal sequence-type (ST) passenger mutations and North American/European sampling biases. When evaluated on unseen phylogenetic clades or underrepresented geographic regions (e.g., South Asia/Africa), accuracy drops sharply and clinically dangerous false-susceptible **Very Major Errors (VME)** spike [36, 37, 41].
* **Specific Unresolved Question:** *How severely do standard k-mer, SNP, and gene-presence AMR classifiers degrade across a 4-tier leakage hierarchy (Random CV $\rightarrow$ `DataSAIL` similarity split $\rightarrow$ Core-Genome Clade-Blocked split $\rightarrow$ Cross-Geography Leave-One-Region-Out), and can combining PRPS convergent-evolution weighting with regulatory/contextual gene features [37] reduce VME rates on unseen clades?*
* **Evidence Supporting the Gap:** Joeres et al. (*Nature Communications* 2025 [34]), Yurtseven et al. (*Bioinformatics* 2026 [36]; *BMC Microbiology* 2023 [38]), and Cheon et al. (*Briefings in Bioinformatics* 2026 [37]) independently confirm clonal leakage and genotype–phenotype discordance.
* **Proposed Contribution:** A reproducible, 100% dry-lab multi-pathogen benchmark and PRPS + regulatory-feature weighting pipeline over 3,000–4,000 `BV-BRC` genomes and `CARD 2023` determinants, runnable on a standard 16–32 GB RAM workstation.

---

### Gap 3 [Domain 4 — AI/ML Efficiency, Trustworthiness & Multilingual Robustness]
**Auditing and Mitigating Calibration and Semantic-Entropy-Probe Degradation in Quantized Multilingual LLMs**
* **Classification:** **STRONG** (Independent Verification: Cross-verified across *Nature* [52], ICML 2024 [51], EMNLP 2024 [50], NAACL 2024 [54], and Oxford OATML [53]).
* **Existing Research:** Marchisio et al. (EMNLP 2024 [50]) proved 4-bit Post-Training Quantization (`AWQ`, `GPTQ`, `NF4`) disproportionately degrades non-Latin script languages (`Bangla`, `Hindi`, `Arabic`, `Japanese`). Li et al. (ICML 2024 [51]) showed 4-bit PTQ harms English self-calibration (ECE). Kossen et al. (2024 [53]) introduced linear *Semantic Entropy Probes (SEPs)* on full-precision hidden states to detect hallucinations in a single pass.
* **Recurring Limitation:** PTQ algorithms (`AWQ`, `GPTQ`) calibrate layer quantization scales using exclusively English text (`WikiText2`/`C4`), distorting activation distributions for non-Latin scripts. No study has evaluated whether single-pass hallucination probes (`SEPs`) and logit calibration (ECE) survive 4-bit quantization across scripts, or whether **script-balanced PTQ calibration sets** fix both generation quality and uncertainty calibration.
* **Specific Unresolved Question:** *To what extent does 4-bit/8-bit PTQ degrade Expected Calibration Error (ECE) and Semantic Entropy Probe (SEP) hallucination-detection AUROC in non-Latin script languages compared to English, and does curating a script-balanced multilingual PTQ calibration set restore calibration and cross-lingual probe transferability?*
* **Evidence Supporting the Gap:** Directly bridges the empirical findings of Marchisio et al. [50], Li et al. [51], Farquhar et al. [52], and Kossen et al. [53] using their released open-source toolkits (`llmc` and `semantic-entropy-probes`).
* **Proposed Contribution:** A single-GPU empirical audit and script-balanced PTQ calibration method evaluated across 3 open 7B–8B LLMs (`Qwen2.5-7B`, `Llama-3.1-8B`, `Aya-Expanse-8B`) on `Global-MMLU`, `MKQA`, and `MGSM`.

---

### Gap 4 [Domain 1 — IoT, Edge Systems & TinyML]
**Label-Efficient On-Device Continual Learning for TinyML Under Real-World Sensor Drift and MCU Resource Constraints**
* **Classification:** **STRONG** (Independent Verification: Verified across NeurIPS 2022 [6], IEEE TNNLS 2024 [7], SenSys 2022/2024 [10, 11], and the 2026 TinyML ODL Survey [9]).
* **Existing Research:** Frameworks like `TinyEngine` [6], `TinyFedTL` [8], and `TML-CD` (Frozen CNN + Adaptive $k$-NN + Page-Hinkley drift detector [7]) enable on-device adaptation on microcontrollers (`STM32`, `ESP32`, `nRF52840`).
* **Recurring Limitation:** Pavan et al.'s (2026 [9]) survey of ~70 TinyML ODL papers reveals that $>80\%$ of studies evaluate online learning in Python simulators assuming **100% immediate ground-truth labels** arrive for every streaming sample, without measuring real MCU SRAM, Flash, latency, and millijoule ($\text{mJ}$) energy costs or INT8 quantization drift sensitivity.
* **Specific Unresolved Question:** *How effectively can a bare-metal MCU (`ESP32-S3` / `RP2040` with $<512\text{ KB}$ SRAM) recover classification accuracy under gradual and abrupt sensor drift when ground-truth labels are restricted to $\le 5\%$ (via confidence-gated pseudo-labeling + prototype/latent replay and Page-Hinkley drift detection), and what is the exact energy ($\text{mJ}$)-latency-accuracy Pareto frontier?*
* **Evidence Supporting the Gap:** Explicitly identified as the central unresolved bottleneck in TinyML On-Device Learning by Pavan et al. (2026 [9]) and Disabato & Roveri (2024 [7]).
* **Proposed Contribution:** A C/C++ label-efficient continual drift-adaptation runtime deployed on a $\$10$ `ESP32-S3` (and `Renode` emulator) benchmarked on public sensor-drift datasets (`UCI Gas Sensor Drift`, `WISDM IMU`, `MIMII`) with hardware current profiling (`INA219`).

---

### Gap 5 [Domain 2 — HCI, Human-AI Interaction & Low-Resource Languages]
**Mitigating Human Over-Reliance on Bilingual (Bangla/Banglish/English) LLM Outputs via Low-Friction Cross-Lingual Verification Interfaces**
* **Classification:** **STRONG** (Independent Verification: Verified across CSCW 2023 [17], FAccT 2024 [18], CHI 2024 [19, 30], and CHI 2023 [29]).
* **Existing Research:** Vasconcelos et al. (CSCW 2023 [17]) proved human verification of AI outputs is governed by a cognitive cost-benefit trade-off; Kabir et al. (CHI 2024 [19]) showed users miss $39\%$ of ChatGPT hallucinations due to authoritative tone; Kim et al. (FAccT 2024 [18]) showed first-person uncertainty hedging reduces over-reliance in English.
* **Recurring Limitation:** Existing reliance studies test only monolingual English tasks. In diglossic Global South environments (Bangladesh), users query LLMs in **Bangla script, Romanized Banglish, and English**, where models hallucinate more often in low-resource scripts while users face high **cross-lingual verification friction** (having to translate Bangla claims into English search queries to fact-check them) and **language prestige bias**.
* **Specific Unresolved Question:** *How does linguistic modality (Bangla script vs. Banglish vs. English) affect user over-reliance on LLM hallucinations, and does a low-friction cross-lingual verification UI (atomic claim highlighting + 1-click bilingual evidence drawer) reduce over-reliance more effectively than linguistic uncertainty hedging [18]?*
* **Evidence Supporting the Gap:** Directly synthesizes the cognitive cost-benefit theory of Vasconcelos et al. [17] and uncertainty hedging of Kim et al. [18] with the bilingual prompting/sensemaking challenges in Bangladesh documented by Mim et al. [30] and Sultana et al. [29].
* **Proposed Contribution:** The *BornoVerify* experimental web workspace and a counterbalanced $3 \times 3$ within-subjects human study ($N=36$ bilingual participants in Bangladesh) analyzed via Generalized Linear Mixed-Effects Models (GLMM).

---

### Gap 6 [Domain 1 — IoT Security & Privacy (Matter & Thread Protocols)]
**Energy- and Latency-Aware Defenses Against Encrypted Traffic Fingerprinting and Node Cloning in Matter Smart Homes**
* **Classification:** **STRONG** (Independent Verification: Verified across IEEE CNS 2023 [12], NDSS 2025 [13], and two 2026 Matter security studies [14, 15]).
* **Existing Research:** Schlett et al. (2026 [14]) demonstrated that passive eavesdroppers can identify device types ($\ge 88\%$) and user interactions ($>95\%$) in encrypted Matter traffic using packet size and timing metadata. Nino et al. (2026 [15]) and Wang et al. (NDSS 2025 [13]) demonstrated physical credential cloning and multi-admin control vulnerabilities in Matter fabrics.
* **Recurring Limitation:** Prior studies demonstrate the attacks on `connectedhomeip` or propose conceptual countermeasures, but **none implement or benchmark the energy ($\text{mWh}$), latency ($\text{ms}$), and SRAM overhead of adaptive packet padding/morphing and continuous session-counter attestation on resource-constrained Matter-over-Wi-Fi/Thread MCUs (`ESP32-C6`/`H2`)**.
* **Specific Unresolved Question:** *Can a cluster-aware adaptive packet padding and scheduled chaffing defense inside the open-source Matter SDK (`connectedhomeip`) defeat encrypted interaction fingerprinting ($<25\%$ attacker F1) while keeping command latency overhead $<25\text{ ms}$ and battery energy overhead $<10\%$ on an `ESP32-C6` Matter node?*
* **Evidence Supporting the Gap:** Directly follows up on the open countermeasures identified by Schlett et al. (2026 [14]) and Nino et al. (2026 [15]).
* **Proposed Contribution:** Transport-layer privacy and clone-detection extensions for `connectedhomeip` evaluated on Linux virtual Matter fabrics and `$8` `ESP32-C6` hardware nodes.

---

### Gap 7 [Domain 3 — Bioinformatics Algorithms & Metagenomics]
**Tiered Adaptive $k$-mer Sketching for Low-Memory ($\le 8\text{ GB}$ RAM) Joint Taxonomic and Resistome Profiling**
* **Classification:** **STRONG** (Independent Verification: Verified across *Nature Biotechnology* 2024 [47], *Nature Methods* 2022 [48], and *NAR* 2023 [40]).
* **Existing Research:** `sylph` (Shaw & Yu, *Nature Biotechnology* 2024 [47]) uses FracMinHash sketching ($c=200$) and zero-inflated Poisson statistics to profile whole bacterial genomes in ~15 GB RAM, vastly outperforming `Kraken2` ($>64\text{--}150\text{ GB}$ RAM [48]).
* **Recurring Limitation:** Uniform subsampling ($c=200$) samples too few $k$-mers on short sequences ($<2,000\text{ bp}$), causing high variance and false negatives when profiling mobile antimicrobial resistance genes (`CARD 2023` [40], typically $800\text{--}1,500\text{ bp}$) and small plasmids directly from metagenomic reads.
* **Specific Unresolved Question:** *Can a two-tier FracMinHash sketching index—combining sparse sketches ($c=200\text{--}400$) for chromosomal host species (`GTDB`) with dense sketches ($c=10\text{--}25$) and length-corrected Poisson estimators for `CARD` resistance genes—accurately profile both pathogen species and resistomes within a strict $\le 8\text{ GB}$ RAM laptop budget?*
* **Evidence Supporting the Gap:** Shaw & Yu [47] explicitly derive the mathematical sequence-length lower bound of uniform FracMinHash subsampling $c$; Meyer et al. (`CAMI II` [48]) and Alcock et al. (`CARD 2023` [40]) highlight the memory and alignment bottlenecks of resistome profiling.
* **Proposed Contribution:** An open-source, laptop-scale ($\le 8\text{ GB}$ RAM) joint species + resistome profiler and Nextflow/Snakemake benchmark evaluated on `CAMI II` clinical pathogen reads and simulated ARG-spiked metagenomes.

---

### Gap 8 [Domain 2 — HCI, Accessibility & Developer Usable Security]
**Preventing "Dual-Harm" (WCAG Accessibility Violations + Deceptive Dark Patterns) in LLM-Generated Front-End UI Code**
* **Classification:** **STRONG** (Independent Verification: Verified across ASSETS 2025 [24], W4A 2024 [25], CCS 2023 [20], and two 2025 Dark Pattern AI studies [26, 27]).
* **Existing Research:** Aljedaani et al. (2024 [25]) showed $84\%$ of ChatGPT-generated web pages violate WCAG accessibility guidelines; Fathallah et al. (`AccessGuru`, ASSETS 2025 [24]) showed taxonomy-guided prompting repairs HTML accessibility violations; Chen et al. (2025 [27]) showed $>33\%$ of LLM-generated e-commerce components contain deceptive dark patterns.
* **Recurring Limitation:** All prior studies on LLM-generated accessibility errors [24, 25] and LLM-generated dark patterns [27] audited static generated code **without a human developer in the loop**, and treated accessibility and deceptive design in isolation rather than as co-occurring front-end harms during AI-assisted "vibe coding".
* **Specific Unresolved Question:** *What proportion of LLM-injected WCAG accessibility violations and deceptive dark patterns do CSE developers fail to notice during front-end coding tasks, and does an in-situ browser/IDE auditing assistant with 1-click corrective re-prompting significantly reduce both harms before deployment?*
* **Evidence Supporting the Gap:** Directly combines the automated findings of Chen et al. (2025 [27]) and Fathallah et al. (ASSETS 2025 [24]) with the human developer-in-the-loop experimental paradigm of Perry et al. (CCS 2023 [20]).
* **Proposed Contribution:** A 240-component localized audit dataset + the *FairA11y-Copilot* tool evaluated in a counterbalanced within-subjects developer study ($N=32\text{--}36$ CSE students/web developers).

---

### Gap 9 [Domain 5 — Software Engineering: Automated Program Repair & Code Security]
**Closing the Functionality–Security Loop in Iterative LLM Code Generation and Repair (`Secure-Pass@k`)**
* **Classification:** **MODERATE-TO-STRONG** (Verified across IEEE S&P 2022 [64], `SecurityEval` [65], `CyberSecEval` [66], ICSE 2023 [68], and ICLR 2024 [69]).
* **Existing Research:** `SecurityEval` [65] and `CyberSecEval` [66] measure static CWE vulnerability rates in LLM code generation, while `Defects4J` [68] and `SWE-bench` [69] measure unit-test pass rates (`Pass@k`).
* **Recurring Limitation:** Evaluating security without functional unit tests allows degenerate/refusal code to score $100\%$ secure, while optimizing purely for unit tests produces "patch overfitting" [68] or introduces new CWE vulnerabilities. Naive multi-turn SAST feedback often breaks functional unit tests while trying to silence static warnings.
* **Specific Unresolved Question:** *How often do functionally passing LLM patches (`Pass@k`) introduce or retain CWE vulnerabilities, and can a data-flow-guided dual-oracle self-repair loop (`Unit Tests + CodeQL/Semgrep/ICD`) maximize joint `Secure-Pass@k` without degrading functional accuracy?*
* **Evidence Supporting the Gap:** Directly addresses the evaluation split between `SecurityEval`/`CyberSecEval` [65, 66] and `APR`/`SWE-bench` [68, 69]. Classified as Moderate-to-Strong because several 2024–2025 workshops explore SAST-in-the-loop prompting, requiring careful baseline comparison.
* **Proposed Contribution:** A unified Dual-Oracle benchmark (`SecurityEval-Tests` + `SWE-bench Lite` security audit) and a data-flow-guided repair pipeline evaluated on 7B open-weights coding models on 1 GPU.

---

### Gap 10 [Domain 1 — IoT Network Intrusion Detection Systems (NIDS)]
**Leakage-Free Cross-Environment Benchmarking and Streaming Drift Adaptation for Edge IoT Intrusion Detection**
* **Classification:** **MODERATE-TO-STRONG** (Verified across USENIX Security 2022 [1], *Sensors* 2023 [2], *Mobile Networks & Apps* 2022 [3], *IEEE Access* 2024 [4] & 2026 [5]).
* **Existing Research:** `CICIoT2023` [2] and `NF-ToN-IoT` [3] are widely used to train IoT IDS classifiers, and Kılıç & Şengül (2026 [5]) recently applied SHAP-guided feature pruning for cross-dataset NIDS transfer.
* **Recurring Limitation:** Standard `CICIoT2023` evaluations suffer from severe 100-packet window and session leakage [1, 2], and static SHAP feature selection [5] cannot adapt to dynamic temporal concept drift on an edge gateway.
* **Specific Unresolved Question:** *How much do state-of-the-art IoT IDS models degrade when moving from random splits to strict session-disjoint, device-disjoint, and cross-dataset (`CICIoT2023` $\leftrightarrow$ `NF-ToN-IoT`) splits, and can combining domain-invariant SHAP pruning [5] with lightweight streaming drift adaptation [7] restore detection accuracy on a Raspberry Pi / edge gateway?*
* **Evidence Supporting the Gap:** Grounded in Arp et al. [1], Cantone et al. [4], and Kılıç & Şengül [5]. Classified as Moderate-to-Strong because IoT IDS is a heavily populated literature area, so the thesis *must* foreground the leakage audit + real edge hardware streaming adaptation to distinguish itself from generic NIDS papers.
* **Proposed Contribution:** A sanitized, session-/device-disjoint split benchmark for `CICIoT2023` + streaming edge gateway evaluation (`River` / `TML-CD` / `emlearn`).

---

### Gap 11 [Domain 3 — Bioinformatics & Protein Language Models]
**Homology-Aware Benchmarking of Quantized & PEFT Protein Language Models (`ESM-2` / `SaProt`)**
* **Classification:** **MODERATE** (Verified across *Science* 2023 [43], NeurIPS 2023 [42], *Nature Communications* 2024 [44], *PNAS* 2024 [45], and *NAR Genom Bioinform* 2023 [35]).
* **Existing Research:** Schmirler et al. (2024 [44]) and Sledzieski et al. (2024 [45]) showed LoRA fine-tuning of `ESM-2` boosts protein prediction on a single GPU.
* **Recurring Limitation:** Existing PEFT benchmarks rarely evaluate how 4-bit/8-bit quantization (`QLoRA`) and low-rank adapters interact with strict sequence-identity partitioning (`GraphPart` $<30\%$ identity [35]) vs. contiguous mutation splits (`ProteinGym` [42]).
* **Specific Unresolved Question:** *Does 4-bit QLoRA or structure-token augmentation (`SaProt-35M`) preserve out-of-family generalization better than full-precision LoRA on larger sequence-only `ESM-2` models under strict `GraphPart` homology splits?*
* **Evidence Supporting the Gap:** Extends Schmirler et al.'s (2024 [44]) public Zenodo codebase with `GraphPart` [35]. Classified as Moderate because protein PEFT is an active, fast-moving space where empirical results may show modest differences across quantization bit-widths.
* **Proposed Contribution:** A single-GPU Pareto benchmark of `ESM-2` (8M–650M) and `SaProt` across `FLIP` and `ProteinGym` under `GraphPart` homology splits.

---

### Gap 12 [Domain 4 — AI/ML Evaluation Reliability & Multilingual NLP]
**Auditing and Debiasing Open-Weights LLM-as-a-Judge Evaluators Under Code-Mixing, Verbosity Perturbations, and Contamination**
* **Classification:** **MODERATE** (Verified across NeurIPS 2023 [55], EACL 2024 [56], and ICLR 2024 [57, 58]).
* **Existing Research:** Zheng et al. (`MT-Bench` [55]) and Hada et al. (EACL 2024 [56]) documented position, verbosity, and multilingual positivity biases in GPT-4 judges, while Shi et al. (`Min-K% Prob` [57]) quantified pretraining contamination.
* **Recurring Limitation:** Open-weights 7B–8B judge models (`Prometheus-2-7B`, `Llama-3.1-8B`) are increasingly used to evaluate South Asian / low-resource NLP without auditing their vulnerability to code-mixing (Banglish/Hinglish), verbosity padding, and memorization bias (`Min-K% Prob`).
* **Specific Unresolved Question:** *How severely do verbosity padding, code-mixing, and pretraining likelihood (`Min-K% Prob`) bias open-weights 7B–8B LLM judges compared to human raters [56], and can rubric decomposition + post-hoc calibration reduce this bias?*
* **Evidence Supporting the Gap:** Supported by Hada et al. [56] and Zheng et al. [55]. Classified as Moderate because constructing or validating high-quality human preference annotations in Bangla/Banglish requires careful inter-annotator reliability checks alongside public datasets (`Microsoft Multilingual-LLM-Eval`).
* **Proposed Contribution:** A perturbation audit suite and debiased calibration wrapper for open-weights multilingual LLM judges on 1 GPU.

---

### Summary of Rejected / Weak / Saturated Gaps (Do Not Select)
To protect your two-semester timeline, we explicitly classify the following common undergraduate ideas as **WEAK / SATURATED**:
1. **Standard Bangla Sentiment / Fake-News / Cyberbullying Classification with Fine-Tuned BERT/LLMs:** Saturated with dozens of regional conference papers using identical scraping + `BanglaBERT` fine-tuning pipelines and offering zero methodological novelty.
2. **Generic CNN/LSTM/Transformer Architecture Tweaks on Random Splits of `CICIoT2023`, `TON_IoT`, or `NSL-KDD`:** Methodologically flawed due to session/window data leakage [1, 2]; already saturated with hundreds of papers claiming $>99\%$ accuracy.
3. **Building a Domain-Specific RAG Chatbot (e.g., for University Rules, Legal PDFs, or Medical Q&A):** An engineering integration project rather than an academic thesis unless paired with a rigorous diagnostic evaluation of retrieval/hallucination failure modes or a controlled human-subject study.
4. **Blockchain-Based IoT Access Control or Smart Agriculture Dashboard Prototyping:** Over-explored in 2018–2022; lacks a falsifiable scientific hypothesis or credible empirical baseline for 2026 graduate admissions.

