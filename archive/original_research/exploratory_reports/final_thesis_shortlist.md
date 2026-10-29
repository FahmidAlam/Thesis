# Final Undergraduate Thesis Shortlist: Five Validated, High-Differentiation Research Directions

## 1. Candidate Screening Matrix (Applying the 8-Criterion Weighted Rubric)

Before selecting the final 5 thesis directions, we evaluated the **12 strongest unique candidates** synthesized from your 30 workspace reports against our independent 2022–2026 literature verification ([thesis_candidate_validation.md](file:///F:/Thesis/thesis_candidate_validation.md)) and the 56-topic previous batch baseline ([previous_batch_topic_analysis.md](file:///F:/Thesis/previous_batch_topic_analysis.md)).

### Weighted Scoring Formula
$$\text{Weighted Score} = 0.20(\text{Gap}) + 0.15(\text{Novelty}) + 0.15(\text{Significance}) + 0.15(\text{Feasibility}) + 0.10(\text{Methodology}) + 0.10(\text{Resources}) + 0.10(\text{Publication}) + 0.05(\text{Grad/Scholarship})$$

| Rank | Candidate Direction | Domain | Gap (20%) | Novelty vs Batch & Global (15%) | Significance (15%) | 2-Sem Feasibility (15%) | Method Rigor (10%) | Data & Tools (10%) | Pub Potential (10%) | Grad Value (5%) | **Weighted Total (/10)** | Status |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **1** | **Direction 1: Memory-Bounded `Parquet` Layout, `PageIndex`, & Knapsack Bloom Filters in `DuckDB` & `Arrow`** | Data Systems & Storage (Non-AI) | 9.2 | 9.6 | 9.0 | 9.5 | 9.4 | 9.8 | 8.8 | 9.4 | **9.30** | **SHORTLISTED #1** |
| **2** | **Direction 2: Sink-Centric Program Slicing (`Tree-sitter` vs `Joern`) & Contrastive Commit Learning on `PrimeVul-Paired`** | Software Eng. & Code Security | 8.8 | 9.4 | 9.3 | 9.0 | 9.3 | 9.6 | 9.2 | 9.6 | **9.20** | **SHORTLISTED #2** |
| **3** | **Direction 3: 4-Bit Quantization (`AWQ`/`GPTQ`) Impact on `Semantic Entropy Probes` & Calibration in Multilingual LLMs** | Core AI/ML & Multilingual NLP | 9.2 | 9.3 | 9.1 | 9.0 | 9.2 | 9.5 | 9.0 | 9.2 | **9.15** | **SHORTLISTED #3** |
| **4** | **Direction 4: Disentangling `ESM-2` Pretraining Overlap (`UniRef50`) + 2D `DataSAIL` Leakage in Peptide/DTI Prediction** | Bioinformatics & AI-for-Science | 9.0 | 9.1 | 9.0 | 9.2 | 9.1 | 9.4 | 8.6 | 9.2 | **9.05** | **SHORTLISTED #4** |
| **5** | **Direction 5: Topography-Guided (`HAND`) Optical-to-SAR (`S2`$\to$`S1`) Distillation & `OSMnx` Flood Network Disruption** | Climate CV & Disaster AI | 8.6 | 8.8 | 9.6 | 8.8 | 8.9 | 9.2 | 8.8 | 9.0 | **8.95** | **SHORTLISTED #5** |
| *6* | *Reserve A: AST De-Obfuscation & In-Code Prompt-Injection Defense for `PyPI`/`npm` Malware* | Supply-Chain Security | 8.0 | 9.0 | 9.2 | 8.8 | 8.7 | 9.0 | 8.5 | 8.8 | *8.68* | *Validated Reserve* |
| *7* | *Reserve B: Calibrating Developer Reliance in AI Code Review (`CHI`/`CSCW`)* | Human-Computer Interaction | 8.5 | 9.2 | 8.8 | 8.0 | 8.8 | 8.5 | 8.6 | 9.0 | *8.63* | *Validated Reserve* |
| *8* | *Reserve C: `TabPFN v2` vs. GBDTs under Joint MNAR Missingness, Shift & Abstention* | Tabular AI/ML | 8.0 | 8.5 | 8.4 | 9.5 | 8.8 | 9.6 | 8.0 | 8.4 | *8.59* | *Validated Reserve* |
| *9* | *4-Tier Bacterial Whole-Genome AMR Leakage Audit (`BV-BRC` + `ALPAR`)* | Bioinformatics | 8.0 | 7.6 *(Batch #28)* | 9.2 | 8.4 | 8.8 | 8.8 | 8.4 | 9.0 | *8.39* | *Subsumed by Dir. 4* |
| *10* | *Cross-Dataset IoT IDS on Physical `ESP32` (`emlearn` vs `TFLite Micro`)* | IoT Edge Security | 6.0 *(Scooped '26)* | 7.2 | 8.0 | 8.8 | 8.2 | 9.0 | 6.5 | 7.5 | *7.45* | *Downgraded (Scooped)* |
| *11* | *Automated `WCAG 2.2` `axe-core` UI Repair Loop* | HCI / Web | 6.5 *(FeedA11y '26)* | 8.2 | 8.0 | 8.6 | 7.8 | 8.8 | 6.8 | 7.6 | *7.66* | *Downgraded (Scooped)* |
| *12* | *64-District Bangladesh Dengue Spatiotemporal GNN* | Public Health AI | 8.2 | **1.0 *(Batch #22)*** | 9.2 | 9.0 | 8.6 | 9.0 | 7.0 | 8.0 | *7.34* | **REJECTED (Collision)** |

---

## 2. Deep Specification of the Five Shortlisted Thesis Directions (Sections A–O)

---

# SHORTLISTED DIRECTION 1: Data Engineering, Columnar Storage & Analytical Database Systems (100% Non-AI / Zero-GPU)

### A. Proposed Thesis Title
* **Primary Academic Title:** *Memory-Bounded Columnar Analytics on Commodity Hardware: Workload-Adaptive Parquet Physical Layout Optimization and Sub-Row-Group Predicate Pushdown in DuckDB and Apache Arrow*
* **Alternative Title 1 (Slightly Broader):** *Optimizing Open Columnar Storage Layouts for Out-of-Core Analytical Query Processing Under Strict Memory Constraints*
* **Alternative Title 2 (Slightly Narrower):** *Evaluating Z-Order Clustering, Sub-Row-Group Page Indexes, and Budgeted Split-Block Bloom Filters for Memory-Constrained Analytics in DuckDB and PyArrow*

### B. Research Field and Subfield
* **Primary Research Domain:** Big Data, Data Engineering, and Analytical Database Systems (`VLDB` / `SIGMOD` / `ICDE` track).
* **Secondary Subfield:** Columnar Storage Formats (`Apache Parquet`), Out-of-Core Query Execution, and Physical Database Design.
* **Interdisciplinary / Cross-Area Links:** Systems Performance Engineering, Operating Systems Memory Management, and Sustainable/Low-Resource Data Infrastructure.

### C. Plain-Language Problem Explanation
Modern data science and analytics pipelines store massive tabular datasets in **columnar file formats**—most notably **Apache Parquet**—and query them directly on laptops or small cloud VMs using embedded in-process analytical engines like **DuckDB** and **Apache Arrow (`PyArrow Acero`)**. 

However, a major operational problem occurs when a dataset (`10–50 GB` across tens of millions of rows) is queried on a machine with limited RAM (`512 MB` to `4 GB`, typical of student laptops, free cloud containers, and edge servers). By default, data engineers write Parquet files with large, unsorted **Row Groups** (`128 MB` to `512 MB` or `1 million` rows) and rely only on coarse **Min/Max ZoneMaps**. When a query filters on secondary attributes or high-cardinality strings/UUIDs, the Min/Max bounds overlap across almost every row group. The engine is forced to decompress entire row groups into RAM, blowing past the memory limit and triggering either **Out-of-Memory (OOM) crashes** or heavy **out-of-core disk spilling** during joins and aggregations.

### D. Why This Problem Matters Now and in the Next 5–10 Years
* **Technical Importance:** The industry is rapidly shifting from expensive distributed clusters (`Spark` on 20 nodes) to **"scale-up/single-node data lakes"** (`DuckDB`, `Polars`, `Apache Arrow`, `Apache Iceberg`) running directly over Parquet files. Making single-node analytical engines survive strict memory caps via smarter file layouts is a central systems challenge for the next decade.
* **Academic Relevance:** Storage format efficiency (`Zeng et al., PVLDB 2023`; `BtrBlocks, SIGMOD 2023`; `ALP, SIGMOD 2024`) and out-of-core memory management (`Kuiper et al., PVLDB 2025`) are flagship topics at `VLDB` and `SIGMOD`.
* **Bangladesh & Developing-Country Relevance:** Organizations, researchers, and startups in Bangladesh routinely operate under constrained cloud budgets (small `1–4 GB` VPS containers or commodity `8 GB` laptops) rather than enterprise Snowflake/Databricks clusters. Lowering the memory ceiling of analytical queries by $3\text{--}5\times$ without buying new hardware has immediate local engineering utility.

### E. Existing Research and Current State of the Field
1. **Zeng et al. (`PVLDB 2023`, [`10.14778/3626292.3626298`](https://doi.org/10.14778/3626292.3626298)):** *An Empirical Evaluation of Columnar Storage Formats.* Conducted a landmark empirical dissection of `Parquet` and `ORC`, showing that encoding interactions, dictionary sizing, and row-group layout dominate scan speed on modern SSDs/NVMe.
2. **Kuschewski et al. (`SIGMOD 2023`, [`10.1145/3589263`](https://doi.org/10.1145/3589263)):** *BtrBlocks: Efficient Columnar Compression for Data Lakes.* Demonstrated cascading lightweight compression schemes for fast decompression throughput.
3. **Afroozeh et al. (`SIGMOD 2024`, [`10.1145/3626717`](https://doi.org/10.1145/3626717)):** *ALP: Adaptive Lossless floating-Point Compression.* Showed how vectorized columnar encodings reduce memory bandwidth pressure.
4. **Kuiper et al. (`PVLDB 2025`, [`10.14778/3742728.3742762`](https://doi.org/10.14778/3742728.3742762)) & (`ICDE 2023`, [`10.1109/ICDE55515.2023.00167`](https://doi.org/10.1109/ICDE55515.2023.00167)):** *Saving Private Hash Join* & *These Rows Are Made for Sorting.* Engineered `DuckDB`'s external memory management and disk spilling for joins and sorts when intermediate state exceeds buffer-pool RAM.
* **Where Existing Studies Stop:** Zeng et al. (`PVLDB 2023`) evaluated `Parquet` in **unconstrained server RAM (`64–128 GB`)** on simple scan predicates, while Kuiper et al. (`PVLDB 2025`) treated the input `Parquet` file layout as fixed and optimized only the execution engine's internal hash-join spilling.

### F. The Actual Research Gap
Our independent technical validation uncovered a **sharp, undocumented cross-engine and physical-design gap**:
1. **The Engine Asymmetry in Sub-Row-Group Skipping:** While `Apache Parquet`'s specification includes `PageIndex` (`ColumnIndex` and `OffsetIndex`) for skipping individual `8–64 KB` data pages *inside* a row group, `DuckDB`'s native Parquet writer does not emit `PageIndex` structures by default, whereas `Apache Arrow` (`PyArrow` with `write_page_index=True`) does. Meanwhile, `DuckDB v1.2+` natively reads and writes Parquet `Split-Block Bloom Filters` (for high-cardinality point lookups).
2. **The Unstudied Interaction Between Physical Layout and Out-of-Core Spilling:** No published study has investigated how **workload-adaptive Parquet physical layout**—jointly tuning (a) row-group granularity (`64K` to `1M` rows), (b) multi-column **Morton Z-order space-filling curves** vs. lexicographical sorting, (c) `PyArrow`-emitted sub-row-group `PageIndex` skipping, and (d) a **0/1 Knapsack-budgeted Split-Block Bloom Filter allocator** (constrained to $\le 1\text{--}5\%$ file-size overhead)—reduces **peak buffer-pool RAM (`Peak RSS`), external disk spill volume, and p95 tail latency** in `DuckDB` and `Apache Arrow Acero` under strict commodity RAM caps (`512 MB`, `1 GB`, `2 GB`, `4 GB`).

### G. Concrete Research Questions
* **RQ1 (Granularity & Sub-Row-Group `PageIndex` Pushdown Under RAM Caps):** Under strict memory limits (`512 MB`, `1 GB`, `2 GB`, `4 GB`), how do Parquet row-group size (`64K`, `122K`, `512K`, `1M` rows) and `PyArrow`-emitted `PageIndex` (`ColumnIndex`/`OffsetIndex`) structures affect peak resident memory (`Peak RSS`), out-of-core disk spill volume, OOM survival rate, and p95 latency across `DuckDB` and `PyArrow Acero`?
* **RQ2 (Multi-Attribute Morton Z-Order vs. Lexicographical Clustering):** For workloads with multi-dimensional range and equality predicates, how much does linearizing rows along a **2D/3D Morton Z-order curve** reduce row-groups/pages scanned and downstream join/aggregation memory footprint compared to single-key sorting and unsorted layouts?
* **RQ3 (0/1 Knapsack Split-Block Bloom Filter Allocation):** Given a strict storage-overhead budget $B \in \{1\%, 2\%, 5\%\}$ of base Parquet file size, does formulating column-level Split-Block Bloom Filter sizing (bits-per-key / false-positive rate $p$) as a **workload-weighted 0/1 Knapsack optimization problem** significantly outperform uniform Bloom filter allocation and ZoneMaps on high-cardinality string/UUID predicates?

### H. Proposed Methodology and Experimental Design
1. **Architecture (`ParquetLayoutBench` & Layout Advisor):**
   * **Step 1 (Workload Profiler):** Parse a representative SQL query log (`ClickBench` / `TPC-H` / `NYC TLC` queries) to extract column filter frequencies, equality vs. range selectivity, and column NDV (Number of Distinct Values).
   * **Step 2 (Physical Layout Generator):** Using `PyArrow` (`v17+`) and `DuckDB` (`v1.2+`), rewrite base datasets under controlled physical layouts:
     * *Ordering:* Unsorted $\to$ Primary-Key Lexicographical $\to$ 2D/3D Interleaved Morton Z-Order (`pymorton` / bitwise interleaving of rank-normalized integer keys).
     * *Granularity & Indexes:* Row-group sizes $\in \{64\text{K}, 122\text{K}, 512\text{K}, 1\text{M}\}$ with and without `write_page_index=True`.
     * *Knapsack Bloom Allocator:* Solve $\max \sum_c w_c \cdot \text{PruneGain}(c, b_c) \text{ s.t. } \sum_c \text{Bytes}(b_c) \le B \cdot \text{FileSize}$ via dynamic programming to assign optimal Bloom filter bits-per-value $b_c$ to high-cardinality equality-filtered columns.
   * **Step 3 (Memory-Capped Execution Harness):** Execute queries inside resource-capped Docker containers (`--memory=512m | 1g | 2g | 4g --memory-swap=...`) and `DuckDB` (`SET memory_limit='...'`, `SET temp_directory='...'`).
2. **Metrics & Statistical Validation:**
   * **Metrics:** Query execution time (p50, p95 across 10 cold-cache and warm-cache runs), **Peak RSS (MB)**, **Disk Spill Volume Written (MB)**, **Row-Groups & Pages Pruned (%)**, **I/O Read Amplification ($\text{Bytes Read} / \text{Logical Qualifying Bytes}$)**, and **File Size Overhead (%)**.
   * **Statistical Tests:** Non-parametric Wilcoxon signed-rank test with Holm-Bonferroni correction across query templates; 95% bootstrap confidence intervals for latency and memory reduction ratios.

### I. Datasets, Tools, Simulators, and Computing Resources
* **Exact Public Datasets (100% Free & Open):**
  1. **`ClickBench` (`hits.parquet`):** Official ClickHouse analytical benchmark (100M rows; use 20M–50M stratified slice, ~4–8 GB on disk) — [benchmark.clickhouse.com](https://benchmark.clickhouse.com/).
  2. **`NYC TLC Trip Record Data`:** Official New York Taxi yellow/HVFHV Parquet files (e.g., 2023–2024, 30M–50M rows) — [nyc.gov/site/tlc](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page).
  3. **`TPC-H` (`SF=10` & `SF=20`):** Generated locally in seconds via `DuckDB`'s built-in `INSTALL tpch; LOAD tpch; CALL dbgen(sf=10);` (**zero download needed!**).
* **Software & Hardware:** `DuckDB` (`v1.2+`), `Apache Arrow / PyArrow` (`v17+`), `psutil`, Docker / Linux `cgroups` (or WSL2 on Windows). **Runs 100% on a standard laptop CPU (`8–16 GB RAM`, 100 GB SSD free space) with ZERO GPU required.**

### J. Expected Contribution (Including Null-Hypothesis Value)
1. **Empirical Discovery:** First systematic quantification of how `Parquet` physical layout and sub-row-group metadata (`PageIndex` + Z-order + Bloom filters) interact with out-of-core memory spilling in `DuckDB` and `Apache Arrow` under strict commodity RAM limits.
2. **Algorithmic Artifact:** A lightweight, open-source **Knapsack Bloom Filter & Z-Order Layout Advisor** (`ParquetLayoutBench`).
3. **Null-Hypothesis Value:** Even if Z-order clustering or `PageIndex` degrades scan throughput on certain low-selectivity queries due to reduced Run-Length Encoding (`RLE`) compression ratios (a classic systems trade-off!), **quantifying the exact crossover threshold in selectivity and NDV where Z-order/Bloom filters switch from helping to hurting** is a high-value `VLDB`/`SIGMOD`-style systems result.

### K. Novelty and Comparison Against Previous Batch Topics
* **Closest Previous Batch Topics:** **None ($0/56$).** Not a single group in the previous batch worked on database storage engines, columnar formats, query optimization, or `DuckDB`/`Apache Arrow`.
* **Nature of Differentiation:** **100% Domain, Methodological, and Architectural Differentiation.** While $89.5\%$ of research theses in the previous batch trained supervised ML classifiers, this thesis is a pure, deterministic **Computer Systems & Data Engineering** study.

### L. Future Academic, Scholarship, and Graduate-Study Value
* **MSc/PhD Admissions Impact:** **Outstanding.** Data Systems, Cloud Infrastructure, and Database groups (e.g., CMU, MIT, UW-Madison, CWI Amsterdam, TUM Munich, ETH Zurich, Simon Fraser, Waterloo) struggle to find undergraduate applicants who have done real storage-engine and memory-hierarchy benchmarking rather than generic ML notebooks.
* **Target Venues:** `VLDB` (Experiments & Analysis track / PhD Workshop), `ACM SIGMOD` (DaMoN / Undergrad Research Competition), `IEEE ICDE`, or `Information Systems` (Elsevier Q1).

### M. Two-Semester Feasibility Plan
* **Semester 1 (Pre-Defence):**
  * *Weeks 1–3:* Literature review (`Zeng PVLDB '23`, `BtrBlocks SIGMOD '23`, `ALP SIGMOD '24`, `Kuiper PVLDB '25`); generate local `TPC-H SF=10` and download `ClickBench` subset.
  * *Weeks 4–7:* Build the Python layout generator (`PyArrow` + `DuckDB`) supporting row-group tuning, `write_page_index=True`, and single-key vs. Morton Z-order sorting.
  * *Weeks 8–12:* Build the memory-capped execution harness (`512 MB–4 GB`) and run **RQ1 & RQ2 baseline experiments** on `TPC-H` and `NYC TLC`.
  * *Weeks 13–15:* Compile preliminary latency, Peak RSS, and disk-spill curves; complete **Semester 1 Pre-Defence**.
* **Semester 2 (Final Thesis & Defence):**
  * *Weeks 1–4:* Implement and evaluate the **0/1 Knapsack Split-Block Bloom Filter allocator** (RQ3) across `ClickBench` high-cardinality string/UUID columns.
  * *Weeks 5–8:* Conduct cross-engine comparison (`DuckDB` vs. `PyArrow Acero`) and RLE compression-ratio trade-off ablations.
  * *Weeks 9–13:* Package `ParquetLayoutBench` on GitHub and write the complete thesis manuscript.
  * *Weeks 14–15:* Finalize slides and deliver **Semester 2 Final Defence**.

### N. Key Risks, Limitations, and Fallback Scope (MVT)
* **Main Risk:** Sorting a 100M-row `ClickBench` file on an 8 GB RAM laptop can itself spill to disk during file generation.
* **Minimum Viable Thesis (MVT) Fallback:** Use `TPC-H SF=10` (`60M` lineitem rows, generated locally in 15 seconds) and a `20M`-row slice of `NYC TLC` (`~1.5 GB` Parquet file). Even on a single engine (`DuckDB`) with `PyArrow`-written files, evaluating the $3 \times 3$ factorial grid (`Row-Group Size` $\times$ `Z-Order` $\times$ `Knapsack Bloom Filters`) across 4 RAM caps (`512 MB–4 GB`) is 100% self-contained and academically complete.

### O. Evaluation Score Breakdown
* **Research Gap Strength (20%):** `9.2 / 10` (Confirmed open gap between `Zeng PVLDB '23` and `Kuiper PVLDB '25`)
* **Novelty & Differentiation (15%):** `9.6 / 10` ($0\%$ overlap with previous batch; novel `PyArrow` `PageIndex` vs. `DuckDB` Bloom/spilling angle)
* **Academic & Practical Significance (15%):** `9.0 / 10` (Directly reduces RAM/cloud cost for commodity analytics)
* **Two-Semester Feasibility (15%):** `9.5 / 10` (Zero GPU, zero human recruitment, fast deterministic execution)
* **Methodological & Evaluation Rigor (10%):** `9.4 / 10` (Exact hardware/OS metrics: Peak RSS, spill bytes, p95 latency, pages pruned)
* **Dataset, Tool & Resource Accessibility (10%):** `9.8 / 10` (`TPC-H` generates locally via 1 SQL command; `NYC TLC` & `ClickBench` 100% open)
* **Publication Potential (10%):** `8.8 / 10` (Strong fit for Systems/DB workshops and Q1 journals)
* **MSc/PhD & Scholarship Relevance (5%):** `9.4 / 10` (Rare systems profile among South Asian applicants)
* **Weighted Total Score:** **`9.30 / 10`**

---

# SHORTLISTED DIRECTION 2: Software Engineering, Program Analysis & AI for Code Security

### A. Proposed Thesis Title
* **Primary Academic Title:** *Sink-Centric Program Slicing and Contrastive Commit Learning for Paired Vulnerability Detection in C/C++*
* **Alternative Title 1 (Slightly Broader):** *Overcoming Context Dilution and Identifier Shortcuts in Deep Learning Vulnerability Detection via Static Program Slicing and Pair-Wise Contrastive Fine-Tuning*
* **Alternative Title 2 (Slightly Narrower):** *Evaluating Tree-Sitter vs. Joern Sink Slicing with Commit-Contrastive Encoders on the PrimeVul-Paired Benchmark*

### B. Research Field and Subfield
* **Primary Research Domain:** Software Engineering (`ICSE` / `FSE` / `ISSTA` / `ASE` track) and Systems/Software Security.
* **Secondary Subfield:** Static Program Analysis, Neuro-Symbolic Vulnerability Detection, and Source Code Representation Learning.
* **Interdisciplinary / Cross-Area Links:** Programming Languages (ASTs, Control/Data Flow Graphs), Applied Machine Learning for Code (`CodeLM`), and Automated Security Auditing.

### C. Plain-Language Problem Explanation
For years, dozens of papers claimed that Deep Learning and Large Language Models (LLMs) could detect security vulnerabilities (like buffer overflows or use-after-free bugs in C/C++) with $70\text{--}90\%$ accuracy. However, a landmark **ICSE 2025** study (`PrimeVul` by Ding et al.) exposed a shocking flaw: when these same models are given a **real vulnerable C/C++ function ($f_{\text{vuln}}$) alongside its exact developer-patched version ($f_{\text{patch}}$)**—where the developer changed only 1 to 5 lines to fix the bug—**every single model collapses below $10\%$ Pair-wise Correct (`P-C`) accuracy!** Over $80\%$ of the time, the AI predicts the exact same label for both the buggy code and the fixed code.

Why? Because a typical C/C++ function is 150–300 lines long, so $f_{\text{vuln}}$ and $f_{\text{patch}}$ share $>95\%$ identical tokens. Standard code models truncate after 512 tokens, drown the 2-line security fix in 200 lines of unchanged boilerplate, and memorize project-specific variable/function names instead of reasoning about the security sink.

### D. Why This Problem Matters Now and in the Next 5–10 Years
* **Technical Importance:** As AI-generated code proliferates, automated vulnerability detection in C/C++ infrastructure (Linux kernel, browsers, embedded firmware, OpenSSL) is critical. A detector that cannot tell whether a security patch actually fixed a vulnerability (`P-C < 10%`) is unusable in CI/CD pipelines.
* **Academic Relevance:** Directly answers the flagship open challenge posed at **ICSE 2025** (`PrimeVul`) and **ICSE 2023** (`Steenhoek et al.`; `Croft et al.`).
* **Bangladesh & Global Relevance:** Equips local software engineering researchers and security auditors with a lightweight, single-GPU neuro-symbolic vulnerability verification pipeline without needing `$1,000/month` commercial SAST licenses or massive LLM APIs.

### E. Existing Research and Current State of the Field
1. **Ding et al. (`ICSE 2025`, [`arXiv:2403.18624`](https://arxiv.org/abs/2403.18624)):** *Vulnerability Detection with Code Language Models: How Far Are We? (`PrimeVul`).* Constructed a rigorously de-duplicated, chronological dataset of `6,968` vulnerable and `228,800` benign C/C++ functions (`5,480` matched pairs in `PrimeVul-Paired`) and proved that `UniXcoder`, `CodeT5+`, `StarCoder2`, and `GPT-4` achieve $<10\%$ `P-C`.
2. **Chen et al. (`RAID 2023`, [`10.1145/3607199.3607242`](https://doi.org/10.1145/3607199.3607242)):** *DiverseVul.* Demonstrated severe accuracy collapse when evaluating models on unseen open-source C/C++ projects.
3. **Steenhoek et al. (`ICSE 2023`, [`10.1109/ICSE48619.2023.00188`](https://doi.org/10.1109/ICSE48619.2023.00188)):** Used Integrated Gradients to prove that whole-function vulnerability models rely on spurious variable names rather than causal vulnerability statements.
4. **Croft et al. (`ICSE 2023`, [`10.1109/ICSE48619.2023.00022`](https://doi.org/10.1109/ICSE48619.2023.00022)):** Proved that $20\text{--}71\%$ of labels in legacy datasets (`Big-Vul`, `Devign`) were noisy or duplicated.
5. **Affan et al. (`arXiv Sept 2026`, `SemVul`):** Applied `Joern` CPG extraction and GNNs for standard binary classification on `PrimeVul`, but did *not* address `Tree-sitter` vs. `Joern` slicing robustness or pair-wise commit contrastive loss (`P-C` vs. `P-R`) on compact sequence encoders (`UniXcoder`/`CodeT5+`).

### F. The Actual Research Gap
No published study has systematically evaluated whether combining **(1) CWE-sink-centric backward/forward static program slicing** (comparing fast, syntax-tolerant `Tree-sitter` def-use slicing against full `Joern` PDG slicing) with **(2) a pair-wise commit contrastive objective** (explicitly pushing matched $(s_{\text{vuln}}, s_{\text{patch}})$ slice embeddings apart while classifying each) breaks the `<10% P-C` barrier on `PrimeVul-Paired` using compact `125M–220M` code encoders (`UniXcoder-base`, `CodeT5+-220m`) and preserves invariance under semantics-preserving identifier renaming.

### G. Concrete Research Questions
* **RQ1 (Sink-Centric Slicing vs. Context Dilution):** How does replacing raw whole-function inputs with $k$-hop ($k \in \{1, 2, 3\}$) backward/forward program slices anchored on CWE-sensitive sinks (`Tree-sitter` AST def-use vs. `Joern` PDG) affect **Slice Patch-Line Recall**, **Pair-wise Correct (`P-C`)** accuracy, and **Vulnerability Detection Score (`VD-S` at $\text{FPR} \le 0.5\%$)** on `PrimeVul-Paired`?
* **RQ2 (Pair-Wise Commit Contrastive Learning):** Does training compact code encoders (`UniXcoder-base` 125M, `CodeT5+-220m`, and `Qwen2.5-Coder-1.5B` LoRA) with a joint **Binary Cross-Entropy + Pair-Wise Margin/Cosine Contrastive Loss** over $(s_{\text{vuln}}, s_{\text{patch}})$ significantly reduce identical-label predictions (`P-V` + `P-B`) and Pair-wise Reversed (`P-R`) errors compared to standard unpaired cross-entropy?
* **RQ3 (Identifier-Shortcut Invariance & Cross-Project Generalization):** To what extent does sink-slicing + pair-wise contrastive learning maintain `P-C` and `PR-AUC` under (a) adversarial AST variable/function renaming (`VAR_0`, `FUNC_0`) and (b) zero-shot cross-project transfer to `DiverseVul`?

### H. Proposed Methodology and Experimental Design
1. **Static Sink Slicer (`Tree-sitter` vs. `Joern`):**
   * Identify CWE-sensitive sink statements in each C/C++ function: pointer dereferences (`*p`, `p->f`), array subscripts (`buf[i]`), memory/string APIs (`memcpy`, `strcpy`, `malloc`, `free`, `realloc`, `snprintf`), and arithmetic inside bounds checks.
   * Extract $k$-hop intra-procedural variable def-use and control-dependence slices around each sink using both `tree-sitter-c`/`cpp` (100% parse success on partial code) and `Joern` CPGs.
2. **Contrastive Commit Fine-Tuning ($2 \times 2$ Factorial Design):**
   * Train `UniXcoder-base` (125M) and `CodeT5+-220m` across four factorial regimes:
     1. *Whole Function + Unpaired BCE* (`PrimeVul` baseline)
     2. *Sink Slice + Unpaired BCE*
     3. *Whole Function + Paired Contrastive Loss*
     4. *Sink Slice + Paired Contrastive Loss*:
        $$\mathcal{L} = \mathcal{L}_{\text{BCE}}(s_{\text{vuln}}, 1) + \mathcal{L}_{\text{BCE}}(s_{\text{patch}}, 0) + \lambda \max\big(0, m - (1 - \cos(z_{\text{vuln}}, z_{\text{patch}}))\big)$$
3. **Evaluation Metrics & Statistical Validation:**
   * **Metrics:** Official `PrimeVul` pair-wise metrics (`P-C`, `P-V`, `P-B`, `P-R`), `VD-S` (FNR at $\text{FPR} \le 0.5\%$), `MCC`, `PR-AUC`, **Slice Patch-Line Recall (%)**, and **Integrated Gradients (`Captum`) Patch-Line Attribution Overlap (`Recall@10`)**.
   * **Statistical Tests:** McNemar's test on paired `P-C` outcomes; 10,000-iteration paired bootstrap for `VD-S` and `PR-AUC`.

### I. Datasets, Tools, Simulators, and Computing Resources
* **Exact Public Datasets:**
  1. **`PrimeVul` & `PrimeVul-Paired` (`ICSE 2025`):** `5,480` matched vulnerable/patched C/C++ pairs + chronological splits — [github.com/DLVulDet/PrimeVul](https://github.com/DLVulDet/PrimeVul).
  2. **`DiverseVul` (`RAID 2023`):** Cross-project transfer evaluation — [github.com/wagner-group/diversevul](https://github.com/wagner-group/diversevul).
* **Software & Hardware:** `tree-sitter` (`py-tree-sitter`), `Joern` CLI, `PyTorch`, HuggingFace `transformers` (`microsoft/unixcoder-base`, `Salesforce/codet5p-220m`), `peft`, `captum`. **Runs on a standard laptop CPU (slicing takes $<10$ minutes with `Tree-sitter`) + 1 free Google Colab T4 / Kaggle $2\times$ T4 GPU (~25 minutes per epoch for `UniXcoder-base`).**

### J. Expected Contribution (Including Null-Hypothesis Value)
1. **Methodological & Empirical Contribution:** First direct $2 \times 2$ ablation isolating how much of the `<10% P-C` collapse on `PrimeVul-Paired` is caused by **input context dilution** (solved by sink slicing) vs. **unpaired objective shortcuts** (solved by commit contrastive loss).
2. **Systems Comparison:** Quantitative parse-rate, speed, and accuracy comparison between lightweight `Tree-sitter` def-use slicing and heavy `Joern` CPG slicing on real-world incomplete C/C++ commits.
3. **Null-Hypothesis Value:** For CWE categories where intra-procedural slicing + contrastive loss still fails to improve `P-C` (e.g., cross-function race conditions or macro/struct definition changes outside the function body), **formally quantifying the intra-procedural visibility ceiling across CWE classes** is itself a highly publishable `ICSE`/`MSR` empirical finding.

### K. Novelty and Comparison Against Previous Batch Topics
* **Closest Previous Batch Topics:** **#2** (*LLM vs. Human Coding on Competitive Programming*) and **#45** (*Automated Vulnerability Repair in Blockchain EHR Smart Contracts via QLoRA*).
* **Why Meaningfully Different:** Batch #2 evaluated competitive programming problem solving, and Batch #45 fine-tuned an LLM on Solidity smart contracts. **Zero ($0/56$)** previous batch topics worked on **C/C++ systems vulnerability detection, static program slicing (`Tree-sitter`/`Joern`), or paired commit contrastive learning (`PrimeVul-Paired`)**.

### L. Future Academic, Scholarship, and Graduate-Study Value
* **MSc/PhD Admissions Impact:** **Exceptional.** Software Engineering, Programming Languages, and Systems Security PhD admissions committees (e.g., UIUC, CMU, Purdue, Waterloo, UC Davis, CISPA, ETH, NUS) strongly favor candidates who combine **static program analysis (`AST`/`CFG`/`PDG`) with machine learning**.
* **Target Venues:** `ICSE` / `FSE` / `ASE` / `ISSTA` (Main track or New Ideas/nier), `MSR` (Mining Software Repositories), `Empirical Software Engineering (EMSE)`, or `Journal of Systems and Software (JSS)`.

### M. Two-Semester Feasibility Plan
* **Semester 1 (Pre-Defence):**
  * *Weeks 1–3:* Literature review (`Ding ICSE '25`, `Steenhoek ICSE '23`, `Croft ICSE '23`, `SemVul '26`); download `PrimeVul-Paired`.
  * *Weeks 4–7:* Implement the `Tree-sitter` C/C++ sink identifier and $k$-hop backward/forward def-use slicer; measure **Slice Patch-Line Recall** against git diffs across all `5,480` pairs.
  * *Weeks 8–12:* Fine-tune `UniXcoder-base` (`125M`) on whole functions vs. 2-hop sink slices under standard BCE (RQ1 baseline).
  * *Weeks 13–15:* Present **Semester 1 Pre-Defence** with verified `<10% P-C` baseline reproduction and initial RQ1 slicing gains.
* **Semester 2 (Final Thesis & Defence):**
  * *Weeks 1–4:* Implement and train the **Pair-Wise Commit Contrastive Loss** across `UniXcoder-base` and `CodeT5+-220m` / `Qwen2.5-Coder-1.5B` LoRA (RQ2).
  * *Weeks 5–8:* Run AST variable-renaming robustness experiments, `Joern` vs. `Tree-sitter` comparison, and `DiverseVul` cross-project transfer (RQ3).
  * *Weeks 9–13:* Compute `Captum` Integrated Gradients patch-line attribution overlap, run McNemar/bootstrap tests, and write the thesis.
  * *Weeks 14–15:* Finalize slides and deliver **Semester 2 Final Defence**.

### N. Key Risks, Limitations, and Fallback Scope (MVT)
* **Main Risk:** `Joern` CPG generation can fail or hang on C/C++ functions with complex unexpanded preprocessor macros, and training on all `228,800` benign `PrimeVul` functions takes too many GPU hours.
* **Minimum Viable Thesis (MVT) Fallback:** Use **`tree-sitter-c`/`cpp` exclusively** for deterministic, millisecond-speed AST/def-use slicing, and train `UniXcoder-base` (`125M`) on the official **`PrimeVul-Paired` (`5,480` pairs = `10,960` functions) + a 1:3 stratified benign sample (`~25,000` functions total)**, which trains in $<25$ minutes per epoch on a free Google Colab T4 GPU.

### O. Evaluation Score Breakdown
* **Research Gap Strength (20%):** `8.8 / 10` (Targets the flagship `<10% P-C` failure mode from `ICSE 2025`; cleanly differentiated from `SemVul 2026`)
* **Novelty & Differentiation (15%):** `9.4 / 10` ($0\%$ overlap with previous batch on C/C++ program analysis)
* **Academic & Practical Significance (15%):** `9.3 / 10` (Crucial for trustworthy automated security code review)
* **Two-Semester Feasibility (15%):** `9.0 / 10` (100% public data; fast training with `UniXcoder-base` + `Tree-sitter`)
* **Methodological & Evaluation Rigor (10%):** `9.3 / 10` (`P-C`, `P-R`, `VD-S`, metamorphic variable renaming, `Captum` attribution)
* **Dataset, Tool & Resource Accessibility (10%):** `9.6 / 10` (`PrimeVul` and `DiverseVul` are open on GitHub/HuggingFace)
* **Publication Potential (10%):** `9.2 / 10` (Directly aligned with `MSR`, `ICSE`, `ISSTA`, `EMSE`)
* **MSc/PhD & Scholarship Relevance (5%):** `9.6 / 10` (Gold-standard Neuro-Symbolic SE + Security profile)
* **Weighted Total Score:** **`9.20 / 10`**

---

# SHORTLISTED DIRECTION 3: Core AI/ML, Efficient Foundation Models & Multilingual NLP

### A. Proposed Thesis Title
* **Primary Academic Title:** *Compressed and Overconfident? Auditing and Mitigating Calibration and Hallucination-Probe Degradation in 4-Bit Quantized Multilingual LLMs Across Scripts*
* **Alternative Title 1 (Slightly Broader):** *Evaluating Uncertainty Calibration and Internal Hallucination Detection in Post-Training Quantized Multilingual Language Models*
* **Alternative Title 2 (Slightly Narrower):** *Do Semantic Entropy Probes Survive 4-Bit AWQ and GPTQ Quantization in Non-Latin Scripts? A Cross-Lingual Study on Bangla, Hindi, Arabic, and English*

### B. Research Field and Subfield
* **Primary Research Domain:** Artificial Intelligence & Machine Learning (`ICLR` / `NeurIPS` / `ICML` track) and Natural Language Processing (`ACL` / `EMNLP` track).
* **Secondary Subfield:** Efficient Foundation Model Compression (Post-Training Quantization), Uncertainty Calibration, and Mechanistic Hallucination Detection (`Semantic Entropy Probes`).
* **Interdisciplinary / Cross-Area Links:** AI Safety & Alignment, Multilingual Equity, and Resource-Constrained Edge/Local LLM Deployment.

### C. Plain-Language Problem Explanation
To run modern 7B–8B parameter Large Language Models (`Qwen-2.5-7B`, `Llama-3.1-8B`, `Aya-Expanse-8B`) on affordable hardware (such as a single consumer GPU with `8–16 GB VRAM`), developers compress model weights from 16-bit floating point (`FP16`) down to **4-bit integers (`AWQ`, `GPTQ`, `NF4`)**. 

Recent research at **EMNLP 2024** (Marchisio et al.) revealed that 4-bit quantization hurts **non-Latin script languages (`Bangla`, `Hindi`, `Arabic`)** much more severely than English, because activation-aware quantizers (`AWQ`/`GPTQ`) calibrate their clipping scales using English-only text (`WikiText2`/`C4`) and non-Latin scripts require $2\text{--}4\times$ more subword tokens per word ("high token fertility"), compounding rounding errors at every layer. Simultaneously, a landmark **Nature 2024** study (Farquhar, Kossen et al.) showed that linear **Semantic Entropy Probes (`SEPs`)** attached to an LLM's internal hidden states can cheaply detect when the model is about to hallucinate. **However, nobody knows whether 4-bit quantization makes LLMs dangerously overconfident in Bangla/Hindi/Arabic or destroys the internal hidden-state geometry that `Semantic Entropy Probes` rely on to catch hallucinations!**

### D. Why This Problem Matters Now and in the Next 5–10 Years
* **Technical Importance:** Real-world AI deployments in developing regions rely on **quantized (`4-bit`) open-weight models** running on local GPUs, where preventing uncalibrated hallucinations is just as important as raw accuracy.
* **Academic Relevance:** Connects two of the hottest 2024–2026 research threads in AI: **Multilingual Quantization Fairness** (`Marchisio et al., EMNLP 2024`; `Li et al., ICML 2024`) and **Internal Hidden-State Uncertainty Probing** (`Farquhar et al., Nature 2024`; `Kossen et al., 2024`).
* **Bangladesh & Global Relevance:** Leverages your native expertise in **Bangla** alongside Hindi, Arabic, Spanish, and English to solve a fundamental representation-learning and AI-safety problem rather than building another black-box Bangla classifier.

### E. Existing Research and Current State of the Field
1. **Farquhar, Kossen, Kuhn, & Gal (`Nature 2024`, [`10.1038/s41586-024-07421-0`](https://doi.org/10.1038/s41586-024-07421-0)):** *Detecting hallucinations in large language models using semantic entropy.* Established semantic uncertainty over meaning-equivalent generation clusters.
2. **Kossen, Han, Razzak, Schut, Malik, & Gal (`2024`, [`arXiv:2406.15927`](https://arxiv.org/abs/2406.15927)):** *Semantic Entropy Probes (`SEPs`): Robust and Cheap Hallucination Detection in LLMs.* Trained linear probes on single-pass hidden states (`TBG` and `SLT` token positions) to predict semantic entropy with zero multi-sample generation overhead.
3. **Marchisio et al. (`EMNLP Findings 2024`, [`10.18653/v1/2024.findings-emnlp.935`](https://doi.org/10.18653/v1/2024.findings-emnlp.935)):** *How Does Quantization Affect Multilingual LLMs?* Proved that 4-bit quantization disproportionately degrades non-Latin scripts.
4. **Li et al. (`ICML 2024`, [`arXiv:2402.18158`](https://arxiv.org/abs/2402.18158)):** *Evaluating Quantized Large Language Models (`llmc`).* Audited English calibration drops under PTQ.
* **Where Existing Studies Stop:** Marchisio et al. (`2024`) never measured probabilistic calibration (`ECE`), selective abstention (`AURC`), or internal hidden-state probes (`SEPs`), while Kossen et al. (`2024`) tested `SEPs` exclusively on **unquantized (`FP16`) English** models.

### F. The Actual Research Gap
Our independent 2024–2026 literature verification confirmed **zero published papers** at the intersection of **post-training quantization (`AWQ`/`GPTQ`/`NF4`)**, **non-Latin script tokenization fertility (`Bangla`/`Hindi`/`Arabic`)**, and **hidden-state hallucination probing (`Semantic Entropy Probes`)**. Specifically, it is unknown: (1) whether 4-bit activation drift destroys the linear subspace used by `SEPs` in high-fertility scripts, (2) whether an English-trained `SEP` can transfer zero-shot to quantized Bangla/Hindi hidden states, and (3) whether replacing English-only `WikiText2` PTQ calibration with a **256-sample Script-Balanced `FLORES-200` Calibration Set** restores both `ECE` and `SEP` hallucination detection.

### G. Concrete Research Questions
* **RQ1 (Multilingual Calibration & Abstention Collapse Under PTQ):** How do `FP16`, `INT8`, `4-bit NF4`, `4-bit GPTQ`, and `4-bit AWQ` affect task accuracy, Expected Calibration Error (`ECE`), Brier Score, and Area Under the Risk-Coverage Curve (`AURC`) in high-fertility non-Latin scripts (`Bangla`, `Hindi`, `Arabic`) versus Latin scripts (`English`, `Spanish`)?
* **RQ2 (Survival & Cross-Lingual Transfer of Semantic Entropy Probes):** How severely does 4-bit quantization degrade the hallucination-detection `AUROC` of hidden-state `Semantic Entropy Probes (SEPs)` across layers, and how well do `SEPs` trained on `FP16` or `English` hidden states transfer zero-shot to `4-bit` `Bangla`, `Hindi`, and `Arabic` representations?
* **RQ3 (Mitigation via Script-Balanced Activation Calibration):** Does calibrating `AWQ-4bit` and `GPTQ-4bit` scaling factors on a compact 256-sample **Script-Balanced Multilingual Calibration Set (`FLORES-200`)** significantly reduce non-Latin `ECE` inflation and recover `SEP` hallucination-detection `AUROC` compared to standard English `WikiText2`/`C4` calibration?

### H. Proposed Methodology and Experimental Design
1. **Model & Quantization Matrix (Zero LLM Backpropagation Needed!):**
   * Select 2 strong open-weight 7B–8B multilingual models: `Qwen-2.5-7B-Instruct` and `CohereForAI/aya-expanse-8b` (plus optional `Llama-3.1-8B-Instruct`).
   * Evaluate 5 precision configurations per model: `FP16` (reference), `INT8`, `NF4`, `AWQ-4bit (English WikiText2 calibrated)`, `GPTQ-4bit (English WikiText2 calibrated)`, and our intervention **`AWQ/GPTQ-4bit (Script-Balanced FLORES-200 calibrated)`**.
2. **Hidden-State Extraction & `SEP` Probing (`OATML/semantic-entropy-probes`):**
   * Run parallel prompts (400 items per language across `English`, `Spanish`, `Bangla`, `Hindi`, `Arabic`) on `Belebele` (`ACL 2024`), `Global-MMLU` (`Cohere 2024`), and `MKQA` / `MGSM`.
   * Extract hidden states **only at the Token-Before-Generation (`TBG`) and Last-Token (`SLT`) positions across 8 representative layers** (keeping disk footprint `<200 MB`!).
   * Train regularized logistic regression `SEPs` (`scikit-learn` on CPU) to predict semantic uncertainty / factual incorrectness under (a) In-Language In-Precision, (b) Cross-Precision (`FP16`-trained probe applied to `4-bit` hidden states), and (c) Cross-Lingual (`English`-trained probe applied to `Bangla`/`Hindi`/`Arabic` hidden states).
3. **Evaluation Metrics & Statistical Tests:**
   * **Metrics:** Accuracy, `ECE` (15 bins), `Brier Score`, `AURC` (Selective Abstention), `SEP` Hallucination Detection `AUROC`, and **Cosine Activation Drift ($\cos(h_{\text{FP16}}, h_{\text{INT4}})$ vs. Subword Fertility)**.
   * **Statistical Tests:** DeLong's test for paired `AUROC` differences; 10,000-iteration paired bootstrap for `ECE` and `AURC`; Spearman correlation between subword fertility (tokens/word) and `ECE`/`SEP` degradation.

### I. Datasets, Tools, Simulators, and Computing Resources
* **Exact Public Datasets:**
  1. **`Belebele` (`ACL 2024`):** Parallel reading comprehension across 122 languages including `ben_Beng`, `hin_Deva`, `arb_Arab`, `eng_Latn`, `spa_Latn` — [huggingface.co/datasets/facebook/belebele](https://huggingface.co/datasets/facebook/belebele).
  2. **`Global-MMLU` (`Cohere 2024`):** Culturally sensitive & parallel multilingual MMLU — [huggingface.co/datasets/CohereForAI/Global-MMLU](https://huggingface.co/datasets/CohereForAI/Global-MMLU).
  3. **`MKQA` & `MGSM`:** Multilingual open-domain QA and math reasoning — [github.com/apple/ml-mkqa](https://github.com/apple/ml-mkqa) & [huggingface.co/datasets/juletxara/mgsm](https://huggingface.co/datasets/juletxara/mgsm).
  4. **`FLORES-200`:** Parallel calibration corpus — [huggingface.co/datasets/facebook/flores](https://huggingface.co/datasets/facebook/flores).
* **Software & Hardware:** `OATML/semantic-entropy-probes` ([GitHub](https://github.com/OATML/semantic-entropy-probes)), `AutoAWQ` / `AutoGPTQ` / `ModelTC/llmc`, `vLLM` / `HuggingFace accelerate`, `scikit-learn`. **Requires ZERO LLM fine-tuning or gradient backpropagation; runs entirely via forward-pass inference on 1 free Google Colab T4 / Kaggle $2\times$ T4 GPU (`16 GB VRAM`).**

### J. Expected Contribution (Including Null-Hypothesis Value)
1. **Empirical Discovery:** First cross-lingual characterization of how 4-bit weight/activation quantization affects both output calibration (`ECE`) and internal hidden-state hallucination probes (`SEPs`) across Latin vs. non-Latin scripts.
2. **Practical Mitigation:** A zero-inference-overhead **Script-Balanced PTQ Calibration Protocol** that prevents non-Latin activation clipping during `AWQ`/`GPTQ` compression.
3. **Null-Hypothesis Value:** If mid-layer `SEPs` prove surprisingly resilient to 4-bit quantization even when final-layer softmax probabilities (`ECE`) become severely miscalibrated, **proving that internal hidden-state probes outperform softmax logits under extreme quantization** is a major finding for `ACL`/`EMNLP`/`ICLR`.

### K. Novelty and Comparison Against Previous Batch Topics
* **Closest Previous Batch Topics:** **#4** (*Adaptive BanglaRAG*), **#9** (*Bangla Cyber Threat LLM*), **#16** (*Bangla Sentiment*), and **#48** (*Robustness of PEFT in Domain-Specific LLMs*).
* **Why Meaningfully Different:** Whereas #4, #9, and #16 are task-specific Bangla applications and #48 studied `LoRA`/`PEFT` fine-tuning, **zero ($0/56$)** previous batch topics investigated **Post-Training Quantization (`AWQ`/`GPTQ`), hidden-state mechanistic probing (`Semantic Entropy Probes`), or cross-script calibration (`ECE`/`AURC`)**.

### L. Future Academic, Scholarship, and Graduate-Study Value
* **MSc/PhD Admissions Impact:** **Outstanding for AI/ML, NLP, and AI Safety Labs.** Demonstrates mastery of LLM internals (hidden-state extraction, linear probing, activation quantization, calibration theory) rather than superficial prompt engineering.
* **Target Venues:** `ACL`, `EMNLP`, `NAACL`, `EACL` (Main conference or Findings), `ICLR` / `NeurIPS` Workshops on Trustworthy/Efficient ML, or `TACL`.

### M. Two-Semester Feasibility Plan
* **Semester 1 (Pre-Defence):**
  * *Weeks 1–3:* Literature review (`Farquhar Nature '24`, `Kossen '24`, `Marchisio EMNLP '24`, `Li ICML '24`); set up `OATML/semantic-entropy-probes` and `AutoAWQ`.
  * *Weeks 4–7:* Curate parallel 400-item evaluation splits across `EN`, `ES`, `BN`, `HI`, `AR` from `Belebele`, `Global-MMLU`, and `MKQA`.
  * *Weeks 8–12:* Run **RQ1 experiments** (`FP16`, `INT8`, `NF4`, `AWQ-4bit` on `Qwen-2.5-7B`), measuring Accuracy, `ECE`, `Brier Score`, and subword fertility correlations.
  * *Weeks 13–15:* Deliver **Semester 1 Pre-Defence** with complete RQ1 cross-script calibration curves.
* **Semester 2 (Final Thesis & Defence):**
  * *Weeks 1–4:* Extract 8-layer `TBG`/`SLT` hidden states and train/evaluate in-language, cross-precision, and cross-lingual `Semantic Entropy Probes` (RQ2); extend to `Aya-Expanse-8B`.
  * *Weeks 5–8:* Construct the 256-sample **Script-Balanced `FLORES-200` calibration set**, re-quantize via `AWQ`/`GPTQ`, and evaluate `ECE` and `SEP` AUROC recovery (RQ3).
  * *Weeks 9–13:* Run DeLong/bootstrap statistical tests, layer-wise cosine drift ablations, and write the thesis manuscript.
  * *Weeks 14–15:* Finalize slides and complete **Semester 2 Final Defence**.

### N. Key Risks, Limitations, and Fallback Scope (MVT)
* **Main Risk:** Multi-sample (`M=5` or `M=10`) semantic entropy generation across 5 languages can take 30+ GPU hours if computed from scratch on long free-form outputs.
* **Minimum Viable Thesis (MVT) Fallback:** Use Kossen et al.'s (**binarized correctness / single-pass `SEP` protocol**) on `Belebele` and `Global-MMLU` + short-answer `MKQA` across 2 models (`Qwen-2.5-7B-Instruct` and `Aya-Expanse-8B`) and 4 languages (`English`, `Bangla`, `Hindi`, `Arabic`). This requires only **1 single forward pass per prompt**, completing all inference in **$<6$ GPU hours total** on free Kaggle/Colab T4 GPUs!

### O. Evaluation Score Breakdown
* **Research Gap Strength (20%):** `9.2 / 10` (Confirmed unclaimed intersection of `Nature 2024` `SEPs` + `EMNLP 2024` multilingual quantization)
* **Novelty & Differentiation (15%):** `9.3 / 10` ($0\%$ overlap with previous batch on PTQ or hidden-state probes)
* **Academic & Practical Significance (15%):** `9.1 / 10` (Directly impacts safe deployment of compressed LLMs in non-Latin languages)
* **Two-Semester Feasibility (15%):** `9.0 / 10` (Zero LLM training/backprop; `<6–15` GPU hours of forward-pass inference)
* **Methodological & Evaluation Rigor (10%):** `9.2 / 10` (`ECE`, `Brier`, `AURC`, `SEP AUROC`, DeLong's test, cosine activation drift)
* **Dataset, Tool & Resource Accessibility (10%):** `9.5 / 10` (`Belebele`, `Global-MMLU`, `FLORES-200`, and `OATML` code are 100% open)
* **Publication Potential (10%):** `9.0 / 10` (Prime fit for `ACL`/`EMNLP`/`EACL` Main or Findings)
* **MSc/PhD & Scholarship Relevance (5%):** `9.2 / 10` (Strong AI Safety + Efficient ML + Multilingual NLP profile)
* **Weighted Total Score:** **`9.15 / 10`**

---

# SHORTLISTED DIRECTION 4: Bioinformatics, Computational Biology & AI-for-Science (100% Dry-Lab / Zero Wet-Lab)

### A. Proposed Thesis Title
* **Primary Academic Title:** *Disentangling Pretraining Overlap, Sequence-Homology, and Scaffold Leakage in Protein Language Model (`ESM-2`) Peptide and Drug-Target Prediction*
* **Alternative Title 1 (Slightly Broader):** *How Much Do Protein Language Models Actually Generalize? Auditing Upstream Pretraining Memorization and Downstream Split Leakage in Therapeutic Discovery*
* **Alternative Title 2 (Slightly Narrower):** *Evaluating ESM-2 Across a Four-Tier Homology and Pretraining-Overlap Hierarchy in Antimicrobial Peptide (`DBAASP`) and Drug-Target Affinity (`PyTDC`) Benchmarks*

### B. Research Field and Subfield
* **Primary Research Domain:** Bioinformatics and Computational Biology (`ISMB` / `RECOMB` / `ECCB` / *Bioinformatics* / *Briefings in Bioinformatics* track).
* **Secondary Subfield:** Protein Language Models (`ESM-2`), Cheminformatics / Drug-Target Interaction (`DTI`), Antimicrobial Peptides (`AMPs`), and Methodological Leakage Auditing.
* **Interdisciplinary / Cross-Area Links:** AI-for-Science, Trustworthy Machine Learning, and Graph/Combinatorial Data Splitting (`DataSAIL`).

### C. Plain-Language Problem Explanation
In modern computational biology, hundreds of papers use **Protein Language Models (`ESM-2`)**—pretrained by Meta AI on `65 million` proteins in `UniRef50`/`UniRef90`—to predict whether a candidate drug binds to a disease protein (**Drug-Target Interaction, DTI**) or whether a short peptide kills antibiotic-resistant bacteria without lysing human red blood cells (**Antimicrobial & Hemolytic Peptides, AMP**). These papers routinely claim $90\text{--}95\%$ accuracy and "zero-shot generalization to unseen biological targets."

However, two hidden forms of **data leakage** invalidate these claims:
1. **Downstream Split Leakage:** Standard random or 1D cold splits place evolutionary homologs ($>40\text{--}80\%$ sequence identity) or chemically similar drug scaffolds (`Bemis-Murcko` cores) in both training and test sets (Joeres et al., `DataSAIL`, *Nature Communications* 2025).
2. **Upstream Pretraining Contamination:** Even when a downstream test protein or peptide is held out from the downstream training set, **that exact test protein/peptide was often already inside `UniRef50` when `ESM-2` was pretrained!** As Hermann et al. (*PMLR MLCB* 2024) showed on single-protein thermostability, `ESM-2` memorizes `UniRef50` sequences. Nobody has separated how much of `ESM-2`'s performance in DTI (`PyTDC`) and AMP (`DBAASP v3`) comes from **upstream `UniRef50` memorization + downstream homology leakage** versus true biological generalization!

### D. Why This Problem Matters Now and in the Next 5–10 Years
* **Technical Importance:** AI-for-Science (`AlphaFold3`, `ESM-2`, `ESM3`) is transforming computational biology, but wet-lab synthesis fails when dry-lab models are evaluated on leaky splits and overconfident probabilities.
* **Academic Relevance:** Directly unites **Hermann et al. (`PMLR 2024`)** on upstream PLM pretraining leakage with **Joeres et al. (`Nature Communications 2025`, `DataSAIL`)** on 2D similarity-blocked splitting.
* **Strategic Advantage Over Bacterial Whole-Genome AMR:** As documented in [thesis_candidate_validation.md](file:///F:/Thesis/thesis_candidate_validation.md), **Previous Batch #28** already worked on *Explainable ML for Antimicrobial Susceptibility Prediction*, and **`ALPAR` (*Bioinformatics* 2026)** just automated `DataSAIL` + `PRPS` for bacterial genomes. By focusing on **Protein Language Models (`ESM-2`) in Peptide (`DBAASP v3`) and Drug-Target (`PyTDC`) discovery**, you achieve **zero overlap with Previous Batch #28**, avoid the `ALPAR` 2026 overlap, and work with lightweight sequence/SMILES tables (`<500 MB`) instead of `50 GB` bacterial genome assemblies!

### E. Existing Research and Current State of the Field
1. **Hermann, Fiedler, Nguyen, Nowicka, & Bartoszewicz (`PMLR MLCB 2024`, [URL](https://proceedings.mlr.press/v261/hermann24a.html)):** *Beware of Data Leakage from Protein LLM Pretraining.* Proved that overlap between downstream test sets and `UniRef50` pretraining inflates `ESM-2` thermostability metrics by ~11.1%.
2. **Joeres, Blumenthal, & Kalinina (`Nature Communications 2025`, [`10.1038/s41467-025-58606-8`](https://doi.org/10.1038/s41467-025-58606-8)):** *Data splitting to avoid information leakage with DataSAIL.* Formulated 1D and 2D similarity-aware splitting via integer linear programming.
3. **Lin et al. (`Science 2023`, [`10.1126/science.ade2574`](https://doi.org/10.1126/science.ade2574)):** *Evolutionary-scale prediction of atomic-level protein structure with a language model (`ESM-2`).* Released `ESM-2` (`8M`, `35M`, `150M`, `650M`, `3B`, `15B`).
4. **Huang et al. (`Nature Chemical Biology 2022`, [`10.1038/s41589-022-01131-2`](https://doi.org/10.1038/s41589-022-01131-2)):** *Therapeutics Data Commons (`PyTDC`: `Davis`, `KIBA`, `BindingDB`).*
5. **Pirtskhalava et al. (`Nucleic Acids Research 2021`, [`10.1093/nar/gkaa991`](https://doi.org/10.1093/nar/gkaa991)):** *`DBAASP v3` database of antimicrobial and hemolytic peptides.*

### F. The Actual Research Gap
No published study has jointly audited **upstream `UniRef50` pretraining overlap** and **downstream 2D `DataSAIL` (sequence homology $\times$ chemical scaffold / negative-sampling) leakage** across `ESM-2` model scales (`8M` $\to$ `35M` $\to$ `150M` $\to$ `650M`) in Drug-Target Affinity (`PyTDC` `Davis`/`KIBA`) and Multi-Task Antimicrobial/Hemolytic Peptide (`DBAASP v3`) prediction, nor evaluated whether scaling `ESM-2` improves genuine out-of-family generalization or merely amplifies pretraining memorization and probabilistic overconfidence (`ECE`).

### G. Concrete Research Questions
* **RQ1 (Decoupling Downstream Homology/Scaffold Leakage from Upstream `UniRef50` Memorization):** Across `PyTDC` (`Davis`, `KIBA`) and `DBAASP v3` (AMP + Hemolysis), how severely do `PR-AUC`, `MCC`, Concordance Index (`CI`), and Virtual Screening Enrichment ($\text{EF}_{1\%}$) degrade across a **4-Tier Leakage Hierarchy**:
  * *Tier 1:* Standard Random Split
  * *Tier 2:* 1D Cold-Target / Sequence Cluster Split (`CD-HIT` / `MMseqs2` $<40\%$)
  * *Tier 3:* 2D `DataSAIL` Split (Joint Protein Homology $\times$ Drug Murcko Scaffold / Hard-Negative matching)
  * *Tier 4:* Strict Zero-Pretraining-Overlap Split (Test proteins/peptides with $<30\%$ sequence identity to `UniRef50` `ESM-2` training sequences)?
* **RQ2 (Does Scaling `ESM-2` Help Generalization or Just Memorization?):** When scaling frozen `ESM-2` backbones from `8M` $\to$ `35M` $\to$ `150M` $\to$ `650M` parameters vs. classical alignment-free physicochemical/Morgan fingerprint baselines (`RDKit` + `modlAMP` + `XGBoost`), does larger `ESM-2` capacity improve *Tier 3/4* out-of-distribution generalization, or are its gains confined to `UniRef50`-contaminated *Tier 1/2* test points?
* **RQ3 (Uncertainty Calibration & Safe Selective Abstention on Novel Targets):** How badly does probabilistic calibration (`ECE`) degrade on *Tier 3/4* novel targets/scaffolds, and can **Ensemble Temperature Scaling / Deep CORAL regularization** restore reliable selective abstention (`AURC`) and Safe-AMP Precision@100?

### H. Proposed Methodology and Experimental Design
1. **4-Tier Split Construction (`MMseqs2` + `DataSAIL` + `RDKit`):**
   * Use `MMseqs2` (`easy-search` / `easy-cluster`) to compute sequence identity among all `Davis`/`KIBA` targets and `DBAASP v3` peptides, and query test sequences against `UniRef50` reference headers/clusters to partition test instances into *In-UniRef50 (`\ge 50%` identity)* vs. *Novel (`<30%` identity)*.
   * Use `RDKit` to extract `ECFP4` (2048-bit Morgan fingerprints) and Bemis-Murcko scaffolds for drugs, and `DataSAIL` (`pip install datasail`) to generate 2D cold splits.
2. **Model Benchmarking & Multi-Task Head:**
   * Extract frozen embeddings from `ESM-2` (`esm2_t6_8M_UR50D`, `esm2_t12_35M_UR50D`, `esm2_t30_150M_UR50D`, `esm2_t33_650M_UR50D`) **once** and cache them to disk as `.npy` / `.parquet` files (`<1.5 GB` total).
   * Compare: (a) Classical `XGBoost`/`LightGBM` on `RDKit ECFP4` + 45 `peptides`/`modlAMP` biophysical descriptors, (b) `ESM-2` + Regularized Concat-MLP, (c) `ESM-2` + Bilinear Cross-Attention, and (d) Hybrid `ESM-2` + Biophysical Descriptors with `Deep CORAL` domain-invariant regularization and Temperature Scaling.
3. **Evaluation Metrics & Statistical Validation:**
   * **Metrics:** `PR-AUC`, `AUROC`, `MCC`, Concordance Index (`CI`), Mean Squared Error (`MSE`), Virtual Screening Enrichment Factor ($\text{EF}_{1\%}$), `ECE`, and `AURC`.
   * **Statistical Tests:** 5-seed paired Wilcoxon signed-rank test and 10,000-iteration bootstrap confidence intervals across all 4 split tiers.

### I. Datasets, Tools, Simulators, and Computing Resources
* **Exact Public Datasets (100% Free & Immediate Python Download):**
  1. **`PyTDC` (`Davis` 30,056 pairs; `KIBA` 118,254 pairs):** Installed via `pip install PyTDC` — [tdcommons.ai](https://tdcommons.ai/).
  2. **`DBAASP v3`:** ~15,000 curated monomeric antimicrobial & hemolytic peptides — [dbaasp.org](https://dbaasp.org/).
  3. **`UniRef50` cluster metadata / `MMseqs2` database:** For upstream overlap verification — [uniprot.org](https://www.uniprot.org/) / [github.com/soedinglab/MMseqs2](https://github.com/soedinglab/MMseqs2).
* **Software & Hardware:** `DataSAIL` ([github.com/kalininalab/DataSAIL](https://github.com/kalininalab/DataSAIL)), `fair-esm` / HuggingFace `esm`, `RDKit`, `peptides`, `xgboost`, `PyTorch`. **One-time `ESM-2` embedding extraction takes $<45$ minutes on a free Google Colab T4 GPU; all downstream training and 4-tier split experiments run in minutes on a standard laptop CPU!**

### J. Expected Contribution (Including Null-Hypothesis Value)
1. **Methodological Benchmark (`PLM-LeakAudit`):** First benchmark in computational pharmacology/peptidomics that separates **upstream PLM pretraining memorization (`UniRef50`)** from **downstream 2D split leakage (`DataSAIL`)**.
2. **Scaling Law Audit:** Empirical test of whether larger `ESM-2` models genuinely learn transferable biophysics or simply memorize more of `UniRef50`—and whether simple biophysical descriptors (`RDKit`/`modlAMP` + `XGBoost`) match or beat `ESM-2` in the strict zero-overlap regime.
3. **Null-Hypothesis Value:** Whether `ESM-2` retains an edge on *Tier 4* or collapses to the level of classical physicochemical `XGBoost`, **either finding is a high-impact, immediately publishable result** for *Bioinformatics* or *Briefings in Bioinformatics*.

### K. Novelty and Comparison Against Previous Batch Topics
* **Closest Previous Batch Topic:** **#28** (*Explainable Machine Learning for Antimicrobial Susceptibility Prediction*).
* **Why Meaningfully Different:** Batch #28 applied standard classifiers + `SHAP` to tabular bacterial susceptibility data (without auditing split leakage). Our thesis operates in a completely different molecular modality (**Protein Language Models `ESM-2` on Drug-Target Binding Affinity `PyTDC` and Peptide Sequences `DBAASP`**) and solves a **foundational ML-for-Science validity problem** (disentangling upstream pretraining contamination from 2D homology/scaffold leakage).

### L. Future Academic, Scholarship, and Graduate-Study Value
* **MSc/PhD Admissions Impact:** **Exceptional for Bioinformatics, Computational Biology, Cheminformatics, and AI-for-Science Labs.** Directly references the exact tools (`ESM-2`, `DataSAIL`, `PyTDC`, `MMseqs2`, `RDKit`) used daily in top US/European computational biology groups (e.g., Helmholtz HIPS / Kalinina Lab, Harvard Zitnik Lab, MIT Jameel Clinic, Oxford, ETH,Toronto).
* **Target Venues:** *Bioinformatics* (Oxford Q1), *Briefings in Bioinformatics* (Oxford Q1), *JCIM* (ACS), `MLCB` (Machine Learning in Computational Biology), or `ISMB`/`ECCB`.

### M. Two-Semester Feasibility Plan
* **Semester 1 (Pre-Defence):**
  * *Weeks 1–3:* Literature review (`Hermann PMLR '24`, `Joeres Nat Comms '25`, `Lin Science '23`, `Huang Nat Chem Bio '22`); install `PyTDC`, `DataSAIL`, `RDKit`, `MMseqs2`.
  * *Weeks 4–7:* Download `Davis`, `KIBA`, and `DBAASP v3`; extract and cache frozen `ESM-2` (`8M`, `35M`, `150M`, `650M`) embeddings and `RDKit` / biophysical features.
  * *Weeks 8–12:* Construct the 4 progressive split tiers (`Random`, `1D Cluster`, `2D DataSAIL`, `Strict Zero-UniRef50-Overlap`) and run **RQ1 & RQ2 baseline models (`XGBoost` vs. `ESM-2` Concat-MLP)**.
  * *Weeks 13–15:* Present **Semester 1 Pre-Defence** with the 4-tier performance degradation curves and `ESM-2` scaling comparison.
* **Semester 2 (Final Thesis & Defence):**
  * *Weeks 1–4:* Implement Cross-Attention vs. Hybrid Biophysical + `ESM-2` models and `Deep CORAL` domain alignment.
  * *Weeks 5–8:* Conduct **RQ3 calibration (`ECE`) and selective abstention (`AURC` / $\text{EF}_{1\%}$)** experiments under Temperature Scaling.
  * *Weeks 9–13:* Package the reproducible `PLM-LeakAudit` repository and write the complete thesis manuscript.
  * *Weeks 14–15:* Finalize slides and deliver **Semester 2 Final Defence**.

### N. Key Risks, Limitations, and Fallback Scope (MVT)
* **Main Risk:** Downloading and searching the full `UniRef50` FASTA (`~12 GB` compressed) locally on a slow internet connection.
* **Minimum Viable Thesis (MVT) Fallback:** Run the `MMseqs2` / `UniProt` API sequence-identity check against `UniRef50` directly inside a Google Colab / Kaggle notebook (which has gigabit cloud bandwidth) or use `UniProt` release-date / taxonomy-family partitioning + `DataSAIL` 2D splitting on `PyTDC Davis` (`30k` pairs) and `DBAASP v3` (`15k` peptides) using `ESM-2` (`8M`, `35M`, `150M`). Everything caches into `<500 MB` of `.parquet` embeddings on your laptop!

### O. Evaluation Score Breakdown
* **Research Gap Strength (20%):** `9.0 / 10` (Unclaimed synthesis of `Hermann PMLR '24` upstream leakage + `Joeres Nat Comms '25` 2D `DataSAIL`)
* **Novelty & Differentiation (15%):** `9.1 / 10` (Zero overlap with Batch #28's bacterial AST classification; distinct molecular modality & audit focus)
* **Academic & Practical Significance (15%):** `9.0 / 10` (Crucial for preventing false discovery claims in AI-driven drug/peptide screening)
* **Two-Semester Feasibility (15%):** `9.2 / 10` (Cached embeddings run in minutes on a laptop CPU; 100% dry-lab)
* **Methodological & Evaluation Rigor (10%):** `9.1 / 10` (4-tier split hierarchy, `CI`, `PR-AUC`, $\text{EF}_{1\%}$, `ECE`, `AURC`)
* **Dataset, Tool & Resource Accessibility (10%):** `9.4 / 10` (`pip install PyTDC datasail rdkit fair-esm`)
* **Publication Potential (10%):** `8.6 / 10` (High appeal for *Bioinformatics*, *Briefings in Bioinformatics*, *JCIM*, `MLCB`)
* **MSc/PhD & Scholarship Relevance (5%):** `9.2 / 10` (Top-tier AI-for-Science & Computational Biology credential)
* **Weighted Total Score:** **`9.05 / 10`**

---

# SHORTLISTED DIRECTION 5: Climate Tech, Satellite Remote Sensing CV & Disaster Resilience

### A. Proposed Thesis Title
* **Primary Academic Title:** *Seeing Through the Monsoon: Topography-Guided Cross-Modal Knowledge Distillation (`Sentinel-2` Optical to `Sentinel-1` SAR) and Downstream Road-Network Disruption Analysis for All-Weather Flood Mapping*
* **Alternative Title 1 (Slightly Broader):** *Physics-Guided Cross-Modal Distillation for Cloud-Penetrating Synthetic Aperture Radar Flood Segmentation and Infrastructure Vulnerability Assessment*
* **Alternative Title 2 (Slightly Narrower):** *Augmenting Optical-to-SAR Flood Knowledge Distillation with Differentiable HAND Topographic Regularization on Sen1Floods11 and Sylhet Monsoon Scenes*

### B. Research Field and Subfield
* **Primary Research Domain:** Computer Vision & Earth Observation / Climate Tech (`CVPR EarthVision` / `IGARSS` / *IEEE TGRS* / *Environmental Data Science* track).
* **Secondary Subfield:** Cross-Modal Knowledge Distillation (Privileged Information Learning), Physics/Topography-Guided Segmentation, and Spatial Network Vulnerability (`OSMnx`).
* **Interdisciplinary / Cross-Area Links:** Hydrology (`HAND` terrain modeling), Disaster Management, and Transportation Graph Resilience.

### C. Plain-Language Problem Explanation
During catastrophic monsoon floods in Bangladesh (such as the 2022 and 2024 Sylhet, Sunamganj, and Feni floods), optical satellites (`Sentinel-2`) cannot see the ground because **monsoon clouds block $>80\text{--}95\%$ of optical images** during the critical first 5–10 days. Emergency responders must rely on **Synthetic Aperture Radar (`Sentinel-1` SAR)**, which penetrates clouds day and night.

However, SAR radar images are notoriously noisy (speckle noise) and suffer from severe **false positives and false negatives**: radar shadows behind hills/embankments, smooth wet sandy soils, and wind-rippled water look nearly identical in SAR backscatter (`VV`/`VH`). In 2023, Google Research (Garg et al., *Environmental Data Science*) proposed training a "Teacher" model on clear `Sentinel-2` optical flood images and distilling its knowledge into a `Sentinel-1` SAR "Student" (`Sen1Floods11`). **Yet Garg et al.'s distillation is purely appearance-based—it has zero knowledge of terrain elevation or gravity (`HAND`: Height Above Nearest Drainage), so the SAR student still predicts water clinging to uphill slopes and fails to quantify which actual roads and hospital routes (`OSMnx`) are severed on the ground!**

### D. Why This Problem Matters Now and in the Next 5–10 Years
* **Technical Importance:** Learning with Privileged Information (`LUPI` / cross-modal distillation where high-fidelity sensors are available at training time but missing at test time) combined with physical/topographic constraints (`Physics-Informed CV`) is a major frontier in multimodal AI.
* **Academic Relevance:** Directly extends **Garg et al. (`Environmental Data Science 2023`)**, **Bonafilia et al. (`CVPRW 2020`, `Sen1Floods11`)**, and **Bountos et al. (`NeurIPS 2024`, `Kuro Siwo`)**.
* **Bangladesh & Global Relevance:** Flood inundation mapping in the Sylhet/Meghna/Feni basins is one of Bangladesh's highest national priorities. Pairing satellite segmentation with `OSMnx` road-network connectivity directly answers *"Which unions/upazilas are cut off from emergency hospitals right now?"*

### E. Existing Research and Current State of the Field
1. **Bonafilia et al. (`CVPRW 2020`, [`10.1109/CVPRW50498.2020.00113`](https://doi.org/10.1109/CVPRW50498.2020.00113)):** *`Sen1Floods11`.* Released `4,831` co-registered `Sentinel-1` (`SAR`) and `Sentinel-2` (`Optical`) $512 \times 512$ chips (`10m` resolution) across 11 global flood events, including `446` expert hand-labeled test chips.
2. **Garg et al. (`Environmental Data Science 2023`, [`10.1017/eds.2023.34`](https://doi.org/10.1017/eds.2023.34)):** *Cross-modal distillation for flood extent mapping.* Demonstrated that distilling a `Sentinel-2` optical teacher into a `Sentinel-1` SAR student on `Sen1Floods11` improves SAR IoU by $+4.15\%$ over noisy weak labels (**crucial baseline missed by earlier workspace reports**).
3. **Bountos et al. (`NeurIPS 2024`, [`10.52202/079017-1204`](https://doi.org/10.52202/079017-1204)):** *`Kuro Siwo`.* Multi-temporal global SAR flood benchmark paired with Digital Elevation Models (`DEM`).
4. **Portalés-Julià et al. (`Nature Scientific Reports 2023`, [`10.1038/s41598-023-47595-7`](https://doi.org/10.1038/s41598-023-47595-7)):** *`WorldFloods v2`.* Optical flood segmentation benchmark.
5. **Boeing (`CEUS 2017/2024`, [`10.1016/j.compenvurbsys.2017.05.004`](https://doi.org/10.1016/j.compenvurbsys.2017.05.004)):** *`OSMnx`.* Python toolkit for street-network graph extraction and topological vulnerability analysis.

### F. The Actual Research Gap
While Garg et al. (`2023`) established appearance-only `Sentinel-2` $\to$ `Sentinel-1` logit distillation on `Sen1Floods11`, **no 2023–2026 study has combined privileged Optical-to-SAR feature & logit distillation with a differentiable hydrological/topographic consistency loss (`HAND`: penalizing predicted flood probabilities that increase uphill of local drainage channels)**, nor evaluated how calibrated SAR flood probability maps propagate into **downstream road-network graph connectivity loss (`OSMnx` Giant Connected Component & travel-time isolation)** in monsoon basins.

### G. Concrete Research Questions
* **RQ1 (Topography-Guided Cross-Modal Distillation vs. Appearance-Only Distillation):** On `Sen1Floods11`'s held-out geographic flood events, how much does distilling a privileged `Sentinel-2 + Sentinel-1 + HAND` Teacher into a lightweight `Sentinel-1 + HAND` Student (`SegFormer-B0` / `MobileNetV3-UNet`) improve pixel-wise Flood `IoU`, `F1`, and false-positive rate compared to SAR-only training and Garg et al.'s (`2023`) appearance-only `S2`$\to$`S1` distillation?
* **RQ2 (Differentiable Hydrological Drainage Regularization):** Does adding a **differentiable Topographic Gravity Consistency Penalty ($\mathcal{L}_{\text{topo}}$)**—which penalizes adjacent pixel pairs where predicted flood probability $P(\text{water})$ increases uphill along positive `HAND` / `Copernicus DEM` gradients—significantly eliminate terrain-shadow false positives and uphill-water violations?
* **RQ3 (From Pixel IoU to `OSMnx` Infrastructure Graph Vulnerability):** When applied to `Sentinel-1` SAR scenes from the 2022/2024 Sylhet and Feni monsoon floods overlaid on `OSMnx` road graphs, how much does topography-guided distillation + uncertainty thresholding improve the accuracy of identifying severed road edges and isolated emergency shelters/hospitals compared to unregularized SAR segmentation?

### H. Proposed Methodology and Experimental Design
1. **Data Alignment (`Sen1Floods11` + `Copernicus GLO-30 DEM` / `HAND`):**
   * Augment each `512x512` `Sen1Floods11` chip (`S1 VV/VH` + `S2 13-band`) with co-registered `30m Copernicus DEM` elevation, slope, and pre-computed `HAND` (Height Above Nearest Drainage) rasters via Google Earth Engine / `rasterio`.
2. **Three-Component Training Pipeline:**
   * **Privileged Teacher ($T$):** Train `SegFormer-B2` / `DeepLabV3+ (ResNet-50)` on cloud-free `S2 + S1 + HAND` chips using curated + weak labels.
   * **All-Weather SAR Student ($S$):** Train lightweight `SegFormer-B0` / `U-Net (MobileNetV3)` taking **only `S1 (VV, VH, VV/VH ratio) + HAND/Slope`** at inference time.
   * **Joint Loss Function:**
     $$\mathcal{L} = \mathcal{L}_{\text{Dice+CE}}(y, \hat{p}_S) + \alpha T^2 \, \text{KL}(\hat{p}_T^{(T)} \parallel \hat{p}_S^{(T)}) + \beta \|f_T - \phi(f_S)\|_2^2 + \gamma \underbrace{\sum_{(i,j)\in\mathcal{N}} \max(0, \hat{p}_{S,i} - \hat{p}_{S,j}) \cdot \mathbb{I}(\text{HAND}_i > \text{HAND}_j + \tau)}_{\mathcal{L}_{\text{topo}}\text{ (Uphill Water Penalty)}}$$
3. **Downstream `OSMnx` Graph Impact Module:**
   * Extract Sylhet/Sunamganj and Feni road networks via `osmnx.graph_from_place()`. Intersect predicted flood polygons (at calibrated confidence thresholds $p \ge 0.5, 0.7, 0.9$) with road edges, remove inundated edges, and compute **Giant Connected Component (`GCC`) survival ratio** and **shortest-path hospital accessibility**.

### I. Datasets, Tools, Simulators, and Computing Resources
* **Exact Public Datasets (100% Free & Open):**
  1. **`Sen1Floods11` (`CVPRW 2020`):** `4,831` `S1`/`S2` chips (`~14 GB` total) — [github.com/cloudtostreet/Sen1Floods11](https://github.com/cloudtostreet/Sen1Floods11).
  2. **`Copernicus GLO-30 DEM` & Global `HAND`:** Free via Google Earth Engine / AWS Open Data (`rasterio`).
  3. **`OSMnx` Road Networks:** Downloaded in 5 lines of Python from OpenStreetMap — [github.com/gboeing/osmnx](https://github.com/gboeing/osmnx).
* **Software & Hardware:** `PyTorch`, `segmentation_models_pytorch` (`smp`), `transformers` (`SegFormer`), `rasterio`, `geopandas`, `osmnx`, `networkx`. **`Sen1Floods11` is only ~14 GB (`512x512` chips) and trains in `<45 minutes` per run on 1 free Google Colab T4 / Kaggle $2\times$ T4 GPU!**

### J. Expected Contribution (Including Null-Hypothesis Value)
1. **Methodological Contribution:** Advances Google Research's cross-modal flood distillation (`Garg et al., 2023`) by introducing **topography-guided (`HAND`) feature distillation and differentiable hydrological drainage regularization ($\mathcal{L}_{\text{topo}}$)**.
2. **Decision-Support Contribution:** Bridges pixel-level remote sensing segmentation with **graph-theoretic infrastructure vulnerability (`OSMnx`)** on real Bangladeshi monsoon floods.
3. **Null-Hypothesis Value:** Even if $\mathcal{L}_{\text{topo}}$ yields a modest $+1\text{--}2\%$ global pixel IoU gain, **demonstrating that it eliminates $>40\%$ of physically impossible uphill/terrain-shadow false positives that otherwise cause false road-closure alerts in `OSMnx`** is a compelling, decision-critical result.

### K. Novelty and Comparison Against Previous Batch Topics
* **Closest Previous Batch Topics:** **#40** (*Machine Learning-Based Flash Flood Early Warning System for Haor Ecosystems in Bangladesh*) and **#22** (*Dynamic GNNs with Satellite Information for Dengue Prediction in 64 Districts*).
* **Why Meaningfully Different:** While **we explicitly rejected the Dengue GNN candidate because it collided 100% with Batch #22**, this flood thesis is **completely different from Batch #40**:
  * Batch #40 was a **tabular meteorological/water-level early-warning classifier** for Haor flash floods.
  * Direction 5 is a **Computer Vision & Remote Sensing deep learning study** solving **privileged Optical-to-Radar (`Sentinel-2` $\to$ `Sentinel-1`) cross-modal knowledge distillation, differentiable topographic loss design, and `OSMnx` graph topology analysis**. Zero groups in the previous batch worked on Synthetic Aperture Radar (`SAR`), cross-modal knowledge distillation, or `Sen1Floods11`.

### L. Future Academic, Scholarship, and Graduate-Study Value
* **MSc/PhD Admissions Impact:** **Very High for Computer Vision, Climate AI, GeoAI, and Remote Sensing Labs**—and **#1 for Development/Climate Fellowships** (`Fulbright`, `Commonwealth Scholarship`, `Erasmus Mundus`, `DAAD`), where reviewers prize technical rigor applied to existential national climate challenges.
* **Target Venues:** `CVPR EarthVision` / `ICCV` / `ECCV` Workshops, `IEEE IGARSS`, *Environmental Data Science* (Cambridge Univ. Press), *IEEE Journal of Selected Topics in Applied Earth Observations and Remote Sensing (JSTARS)*, or *International Journal of Applied Earth Observation and Geoinformation (JAG)*.

### M. Two-Semester Feasibility Plan
* **Semester 1 (Pre-Defence):**
  * *Weeks 1–3:* Literature review (`Bonafilia CVPRW '20`, `Garg EDS '23`, `Bountos NeurIPS '24`); download `Sen1Floods11` (`~14 GB`).
  * *Weeks 4–7:* Co-register `Copernicus DEM` slope and `HAND` rasters with `Sen1Floods11` chips using `rasterio` / Google Earth Engine.
  * *Weeks 8–12:* Train the `S1`-only baseline (`U-Net`/`SegFormer-B0`), the `S2` Optical Teacher, and reproduce Garg et al.'s (`2023`) appearance-only `S2`$\to$`S1` distillation baseline on `Sen1Floods11` hand-labeled splits.
  * *Weeks 13–15:* Deliver **Semester 1 Pre-Defence** with baseline reproduction and `HAND` feature ablation.
* **Semester 2 (Final Thesis & Defence):**
  * *Weeks 1–4:* Implement and train the **Topography-Guided Feature Distillation + Differentiable Uphill Penalty ($\mathcal{L}_{\text{topo}}$)** (RQ1 & RQ2).
  * *Weeks 5–8:* Download 2022 Sylhet & 2024 Feni `Sentinel-1` scenes + `OSMnx` road graphs and run the **infrastructure connectivity & hospital isolation analysis** (RQ3).
  * *Weeks 9–13:* Run geographical biome holdout ablations, calibration (`ECE`) checks, and write the thesis manuscript.
  * *Weeks 14–15:* Finalize slides and complete **Semester 2 Final Defence**.

### N. Key Risks, Limitations, and Fallback Scope (MVT)
* **Main Risk:** Aligning external `Copernicus DEM` / `HAND` GeoTIFF projections (`CRS`) with `Sen1Floods11` chips can take extra preprocessing debugging.
* **Minimum Viable Thesis (MVT) Fallback:** Use Google Earth Engine's single-script batch export (which automatically reprojects `MERIT Hydro HAND` / `Copernicus DEM` to match `Sen1Floods11`'s exact bounding boxes and `CRS` in `<30` lines of code) on the `446` hand-labeled + `1,500` high-confidence `Sen1Floods11` chips, and perform the `OSMnx` graph analysis on a single well-documented district (**Sylhet Sadar / Sunamganj**).

### O. Evaluation Score Breakdown
* **Research Gap Strength (20%):** `8.6 / 10` (Directly advances `Garg et al. 2023` via differentiable `HAND` regularization + `OSMnx` graph impact)
* **Novelty & Differentiation (15%):** `8.8 / 10` (Distinct CV/SAR distillation modality vs. Batch #40's tabular warning system)
* **Academic & Practical Significance (15%):** `9.6 / 10` (Highest national and humanitarian significance for Bangladesh)
* **Two-Semester Feasibility (15%):** `8.8 / 10` (`Sen1Floods11` is compact at ~14 GB; trains in `<45 mins` on 1 T4 GPU)
* **Methodological & Evaluation Rigor (10%):** `8.9 / 10` (Geographic biome holdouts, pixel `IoU`, Uphill Violation Rate, `OSMnx` `GCC` loss)
* **Dataset, Tool & Resource Accessibility (10%):** `9.2 / 10` (`Sen1Floods11`, `GEE`, and `OSMnx` are 100% free and public)
* **Publication Potential (10%):** `8.8 / 10` (Strong fit for `EarthVision`, `IGARSS`, *Environmental Data Science*, *JSTARS*)
* **MSc/PhD & Scholarship Relevance (5%):** `9.0 / 10` (Unbeatable narrative for `Fulbright` / `Commonwealth` / GeoAI fellowships)
* **Weighted Total Score:** **`8.95 / 10`**

---

## 3. Consolidated Side-by-Side Comparison Table of the Five Shortlisted Directions

| Comparison Dimension | **Direction 1: `DuckDB`/`Arrow` Memory-Bounded `Parquet` Layout** | **Direction 2: `PrimeVul` C/C++ Sink Slicing & Commit Contrastive Learning** | **Direction 3: 4-Bit Quantized Multilingual LLMs & `Semantic Entropy Probes`** | **Direction 4: `ESM-2` Pretraining Overlap & 2D `DataSAIL` Leakage (`PyTDC`/`DBAASP`)** | **Direction 5: `Sentinel-2`$\to$`Sentinel-1` SAR Flood Distillation + `HAND` + `OSMnx`** |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Research Domain** | Big Data, Columnar Storage & DB Systems (**100% Non-AI**) | Software Engineering, Program Analysis & Code Security | Core AI/ML, Efficient Foundation Models & Multilingual NLP | Bioinformatics, Computational Biology & AI-for-Science | Climate Tech, Remote Sensing Computer Vision & Disaster AI |
| **2. Core Technical Focus** | `Parquet` row-group sizing, Morton `Z-Order`, `PageIndex`, & 0/1 Knapsack Bloom Filters under RAM caps (`512MB–4GB`) | `Tree-sitter` vs. `Joern` CWE-sink slicing + pair-wise commit contrastive loss (`UniXcoder` / `CodeT5+`) | 4-bit PTQ (`AWQ`/`GPTQ`) activation drift, `ECE`, hidden-state `SEPs`, & script-balanced `FLORES` calibration | Decoupling `UniRef50` pretraining overlap from 2D `DataSAIL` homology/scaffold leakage across `ESM-2` scales | Privileged `S2`$\to$`S1` feature/logit distillation + differentiable `HAND` uphill penalty + `OSMnx` road graph |
| **3. Main Novelty Source** | Exploits `PyArrow` `PageIndex` vs. `DuckDB` Bloom/spilling under strict RAM limits (`Zeng PVLDB '23` $\times$ `Kuiper PVLDB '25`) | Solves `ICSE '25` `<10% P-C` collapse via sink slicing + paired contrastive margin loss | Unites `Nature '24` `SEPs` with `EMNLP '24` multilingual quantization across non-Latin scripts (`BN, HI, AR`) | Unites `PMLR '24` upstream `ESM-2` pretraining leakage with `Nat Comms '25` 2D `DataSAIL` splitting | Advances `Garg EDS '23` `S2`$\to$`S1` distillation with physical `HAND` gravity loss + `OSMnx` impact |
| **4. Overlap with Previous Batch ($N=56$)** | **0% ($0/56$ topics)** — Zero DB/storage theses in batch | **Near-Zero** (#45 was Solidity EHR patching; $0\%$ on C/C++ slicing) | **Very Low** (#48 studied PEFT; $0\%$ on PTQ or hidden-state probes) | **Low / Cleanly Pivoted** (Avoids #28's bacterial AST by targeting `ESM-2` DTI/Peptides) | **Low Methodological Overlap** (#40 was tabular Haor warning; $0\%$ on SAR CV distillation) |
| **5. Global Saturation Risk** | **Very Low** (Single-node memory-capped `Parquet` layout is un-scooped) | **Low** (Must cite `SemVul '26` GNN preprint and emphasize `P-C` contrastive loss) | **Very Low** (Zero papers on `SEPs` under 4-bit multilingual quantization) | **Very Low** (Avoids `ALPAR '26` bacterial overlap; upstream $\times$ 2D split audit is open) | **Low-Moderate** (Must cite `Garg et al. '23` as baseline and highlight `HAND` + `OSMnx`) |
| **6. Required Technical Skills** | Python, SQL, `DuckDB`, `PyArrow`, Docker memory limits, basic DP | Python, `PyTorch`, `tree-sitter`, basic C/C++ syntax, HuggingFace | Python, `PyTorch`, `AutoAWQ`/`vLLM`, `scikit-learn` linear probes | Python, `PyTorch`, `RDKit`, `DataSAIL`, `MMseqs2`, `XGBoost` | Python, `PyTorch` (`smp`/`SegFormer`), `rasterio`, `GEE`, `OSMnx` |
| **7. Dataset / Tool Availability** | **10/10** (`TPC-H` local gen, `ClickBench`, `NYC TLC`) | **9.6/10** (`PrimeVul-Paired` & `DiverseVul` on GitHub) | **9.5/10** (`Belebele`, `Global-MMLU`, `FLORES-200`, `OATML` repo) | **9.4/10** (`pip install PyTDC datasail rdkit fair-esm`, `DBAASP`) | **9.2/10** (`Sen1Floods11` GitHub, `Copernicus DEM`, `OSMnx`) |
| **8. Compute / Hardware Needs** | **100% Laptop CPU (`8–16 GB RAM`) — ZERO GPU** | Laptop CPU + **1 Free Colab/Kaggle T4 GPU** (`<30m`/epoch) | **1 Free Colab/Kaggle T4 GPU** (Forward-pass inference only; **zero LLM training**) | **1 Free T4 GPU for 45 mins** (to cache `ESM-2` embeddings), then **100% Laptop CPU** | **1 Free Colab/Kaggle T4 GPU** (`Sen1Floods11` ~14 GB trains in `<45m`/run) |
| **9. Pre-Defence Readiness (Sem 1)** | **Very High** (`TPC-H` + `NYC TLC` RQ1 curves run in days) | **High** (`Tree-sitter` slicer + `UniXcoder` baseline in 3 weeks) | **Very High** (RQ1 `FP16` vs `AWQ-4bit` `ECE` curves need zero training) | **Very High** (`PyTDC Davis` 4-tier split + `XGBoost` vs `ESM-2-35M` runs in 1 week) | **High** (`Sen1Floods11` `S1` vs `S2` baseline reproduces quickly) |
| **10. Two-Semester Feasibility** | **9.5 / 10 (Fastest & Most Predictable)** | **9.0 / 10** | **9.0 / 10** | **9.2 / 10** | **8.8 / 10** |
| **11. Publication Potential** | `VLDB`/`SIGMOD` Workshops, `ICDE`, *Information Systems* (Q1) | `ICSE`/`FSE`/`ISSTA`/`MSR`, *EMSE*, *JSS* (Q1) | `ACL`/`EMNLP`/`NAACL`/`EACL` Findings or Main, `ICLR` Workshops | *Bioinformatics* (Q1), *Briefings in Bioinf.* (Q1), *JCIM*, `MLCB` | `CVPR EarthVision`, `IGARSS`, *Environmental Data Science*, *JSTARS* |
| **12. MSc/PhD Profile Value** | **Rare Systems/DB Credential** | **Top SE + Security Credential** | **Top AI Safety + NLP Credential** | **Top AI-for-Science Credential** | **Top Climate/GeoAI + Fellowship Story** |
| **13. Main Risk** | Sorting huge files on 8GB laptop | `Joern` failing on broken C++ macros | Slow multi-sample generation if not batched | Downloading full `UniRef50` locally | GeoTIFF `CRS` alignment across `DEM` & `S1` |
| **14. Fallback Flexibility (MVT)** | Use `TPC-H SF=10` + `20M NYC TLC` on `DuckDB` | Use `tree-sitter` only + `UniXcoder-125M` on `PrimeVul-Paired` | Use single-pass binarized `SEP` on `Belebele` + `Global-MMLU` (`<6` GPU hrs) | Run `UniRef` check on Colab + use cached `ESM-2-35M` on `Davis`/`DBAASP` | Export aligned `HAND` via GEE script + 1 district (`Sylhet`) in `OSMnx` |
| **15. Final Weighted Score** | **9.30 / 10 (Rank #1)** | **9.20 / 10 (Rank #2)** | **9.15 / 10 (Rank #3)** | **9.05 / 10 (Rank #4)** | **8.95 / 10 (Rank #5)** |

---

## 4. Final Decision-Support Guide: Answering the Nine Comparative Questions (Step Nine)

Use this direct comparative guide to select **your single final thesis topic** from the 5 shortlisted options above:

### 1. Which option is the strongest overall?
* **Winner:** **Direction 1 (*Memory-Bounded Columnar Analytics in `DuckDB` and `Apache Arrow`*, `9.30/10`)** for pure systems/data engineering, closely tied with **Direction 2 (*Sink-Centric Program Slicing & Contrastive Commit Learning on `PrimeVul-Paired`*, `9.20/10`)** if you want an AI + Software Engineering/Security thesis.
* **Why:** Both have **zero dependency on human participants, clinical IRBs, or physical hardware shipping**, zero overlap with your previous batch's 56 topics, and directly extend 2023–2025 flagship papers (`PVLDB 2023/2025` for Direction 1; `ICSE 2025` for Direction 2).

### 2. Which option is the safest to complete on time?
* **Winner:** **Direction 1 (`DuckDB`/`Arrow`/`Parquet`, `9.5/10` feasibility)** and **Direction 4 (`ESM-2` Leakage Audit on `PyTDC`/`DBAASP`, `9.2/10` feasibility)**.
* **Why:** In Direction 1, `DuckDB` generates the `TPC-H` dataset locally in 15 seconds with a single SQL command (`CALL dbgen(sf=10)`), and every query finishes in seconds on your laptop CPU. In Direction 4, `pip install PyTDC datasail` downloads the `Davis` dataset in 10 seconds, and once `ESM-2` embeddings are cached (`45 mins` on Colab), every model trains in `<2` minutes on your laptop CPU.

### 3. Which option has the highest publication potential?
* **Winner:** **Direction 2 (`PrimeVul` Slicing & Contrastive Commit Learning)** for Software Engineering (`MSR`, `ICSE`, `ISSTA`, *EMSE*) and **Direction 3 (4-Bit Quantized Multilingual `Semantic Entropy Probes`)** for AI/NLP (`ACL`, `EMNLP`, `EACL`, `ICLR` Workshops).
* **Why:** Both attack newly published 2024–2025 flagship benchmarks (`PrimeVul` from `ICSE 2025`; `Semantic Entropy Probes` from *Nature* `2024` + `EMNLP 2024`) where reviewers actively look for rigorous follow-up empirical and methodological studies.

### 4. Which option is most distinctive compared to the previous batch?
* **Winner:** **Direction 1 (`DuckDB`/`Arrow` Columnar Storage Optimization)**.
* **Why:** Out of 56 topics in your previous batch, **$89.5\%$ of research theses used ML/DL classification**, and **$0\%$ ($0/56$)** touched database storage engines, `Apache Parquet`, or out-of-core memory management. Walking into your thesis defence with a rigorous `VLDB`/`SIGMOD`-style systems benchmark will immediately stand out to every faculty member on the committee.

### 5. Which option is best if GPU/compute access is limited?
* **Winner:** **Direction 1 (`DuckDB`/`Arrow`/`Parquet` — 100% CPU, Zero GPU)**, followed by **Direction 4 (`ESM-2` Leakage Audit — 95% CPU after a 1-time 45-minute embedding cache)** and **Direction 3 (Quantized Multilingual `SEPs` — forward-pass inference only, zero backpropagation, $<6\text{--}15$ Colab T4 hours)**.

### 6. Which option is best for future Master's/PhD applications?
* **It depends on your target graduate track:**
  * *Targeting Systems, Databases, Cloud, or Data Engineering PhD/MSc:* **Direction 1 (`DuckDB`/`Arrow`/`Parquet`)**.
  * *Targeting Software Engineering, Cybersecurity, or Programming Languages PhD/MSc:* **Direction 2 (`PrimeVul` Program Slicing & Contrastive Learning)**.
  * *Targeting Core AI/ML, NLP, LLM Efficiency, or AI Safety PhD/MSc:* **Direction 3 (Quantized Multilingual `Semantic Entropy Probes`)**.
  * *Targeting Bioinformatics, Computational Biology, or AI-for-Science PhD/MSc:* **Direction 4 (`ESM-2` Pretraining & 2D Split Leakage)**.
  * *Targeting Computer Vision, Climate AI, Remote Sensing, or Fulbright/Commonwealth Scholarships:* **Direction 5 (`Sentinel-2`$\to$`Sentinel-1` SAR Flood Distillation + `HAND` + `OSMnx`)**.

### 7. Which option is best if my supervisor prefers applied systems research?
* **Winner:** **Direction 1 (`DuckDB`/`Arrow`/`Parquet` Layout Advisor)** or **Direction 2 (`Tree-sitter`/`Joern` Static Slicer + Vulnerability Detector)** (or **Reserve A: `PyPI`/`npm` AST De-Obfuscation & Malware Slicer**).

### 8. Which option is best if my supervisor prefers empirical evaluation or benchmarking?
* **Winner:** **Direction 3 (Multilingual Quantization & `SEP` Hallucination Benchmark)** or **Direction 4 (4-Tier `ESM-2` Leakage Benchmark)** (or **Reserve C: `TabPFN v2` vs. GBDTs under MNAR & Shift**).

### 9. What should I check with my potential supervisor before locking in the final choice?
Bring the **1-page Comparison Table (Section 3)** and the **Supervisor Pitches ([thesis_shortlist_defence_rationale.md](file:///F:/Thesis/thesis_shortlist_defence_rationale.md))** to your meeting and ask these four concrete questions:
1. *"Between a **deterministic Data Systems thesis (`Direction 1: DuckDB/Parquet`)**, a **Neuro-Symbolic Software Security thesis (`Direction 2: PrimeVul C/C++`)**, a **Multilingual LLM Internals/Quantization thesis (`Direction 3: SEPs`)**, a **Computational Biology Foundation-Model Audit (`Direction 4: ESM-2`)**, and a **Satellite SAR Flood Vision thesis (`Direction 5: Sen1Floods11`)**, which 1–2 areas align best with your current research interests and publication goals?"*
2. *"Do you prefer a thesis that combines an **empirical audit of a known failure mode with a targeted algorithmic/systems fix** (our default design across all 5 directions)?"*
3. *"For the **Semester 1 Pre-Defence**, do you agree that locking the dataset pipeline, reproducing the primary baseline, and completing **RQ1** is the right milestone boundary?"*
4. *"Which target venue style (e.g., IEEE/ACM conference vs. Q1 journal) should we format our experiments and statistical tests around from Day 1?"*

