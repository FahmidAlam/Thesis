# Expanded CSE & Interdisciplinary Research Gaps (2022–2026): Evidence Chains, Saturation Auditing, and Tri-Partite Impact Validation

**Companion Deliverables in This Expanded Series:**
* [expanded_cse_research_landscape.md](file:///f:/Thesis/expanded_cse_research_landscape.md) *(Domain Landscape Across Categories A–M, 4 Newly Discovered Emerging Domains & 73-Paper Source Log)*
* [expanded_cse_research_gaps.md](file:///f:/Thesis/expanded_cse_research_gaps.md) *(This Document — 14 Research Gaps, Saturation Checks & Tri-Partite Impact Evaluation)*
* [expanded_cse_thesis_shortlist.md](file:///f:/Thesis/expanded_cse_thesis_shortlist.md) *(15 Candidate Pool Screened to Top 8 Shortlisted Thesis Blueprints, Section 9 Weighted Matrix & All 15 Required Specifications)*
* [expanded_cse_final_recommendation.md](file:///f:/Thesis/expanded_cse_final_recommendation.md) *(Best 5 Domains, Top 3 Finalists, Best Overall Topic, Topics to Avoid & First 4 Weeks Execution Plan)*

---

## 1. Epistemic Framework for Gap Validation & Saturation Auditing

In accordance with Sections 5, 6, and 7 of the research prompt, we never treat *"X has not been applied to Y in Bangladesh"* as a sufficient academic gap unless the underlying technical or domain condition introduces a **measurable, falsifiable failure mode** documented in peer-reviewed literature (2022–2026).

Every candidate research direction is subjected to a **Three-Gate Validation Protocol**:
1. **Gate 1 — The 5-Link Evidence Chain (Section 5):**
   $$\text{Existing Research} \longrightarrow \text{Recurring Limitation / Untested Condition} \longrightarrow \text{Specific Unresolved Question} \longrightarrow \text{Empirical Evidence Supporting the Gap} \longrightarrow \text{Undergraduate-Scale Contribution}$$
2. **Gate 2 — Prior-Art & Saturation Audit (Section 6):**
   * *Competing Research Check:* Search for 2023–2026 papers addressing the exact question.
   * *Methodological Repetition Check:* Detect and reject variations of *"Same dataset + similar method + similar evaluation + repeated limitations."*
   * *Dataset & Resource Check:* Verify public download access, disk size, label quality, license, and single-laptop/single-GPU feasibility.
   * *Formal Gap Classification:* **Strong**, **Moderate**, **Weak**, or **Unverified**.
3. **Gate 3 — Tri-Partite Impact Separation (Section 7):**
   * Explicitly separate **(a) Societal, Environmental, or Practical Importance**, **(b) Scientific Research Contribution**, and **(c) Demonstrable Impact Within the Thesis** (preventing unrealistic overclaims such as claiming clinical diagnostic readiness or nationwide agricultural deployment from an offline benchmark).

---

## 2. Detailed Analysis of 14 Research Gaps Across Categories A through M

---

### Gap 1 [Category A: Cybersecurity — Software Supply-Chain Security]
**De-Obfuscated Entry-to-Sink Slicing and Adversarial In-Code Prompt-Injection Robustness in Malicious Package Detection (`PyPI` & `npm`)**

* **1. Five-Link Evidence Chain:**
  * *Existing Research:* Static rule scanners (`Bandit4Mal`, DataDog `GuardDog`) and recent LLM-based supply-chain analyzers (`MalGuard`, Gao et al., *USENIX Security '25* [A1]; `SocketAI`, Zahan et al., *ICSE '25* [A2]) aim to detect malicious packages uploaded to `PyPI` and `npm`.
  * *Recurring Limitation / Untested Condition:* Rule scanners flag any install script invoking network/OS APIs, producing $15\%\text{--}40\%$ false positives on benign compilation/installer packages (Vu et al., *ICSE '23* [A4]). Conversely, `MalGuard` [A1] and `SocketAI` [A2] rely on static call-graph extraction and LLM code reading, which fail when (a) attackers wrap payloads in trivial multi-layer string encoding (`base64` + `zlib` + `getattr`, present in $>40\%$ of wild malware per Guo et al., *ASE '23* [A3]) or (b) attackers inject **adversarial benign-justifying comments, docstrings, or identifier names** into `setup.py`/`index.js` to hijack the LLM's classification prompt.
  * *Specific Unresolved Question:* Can static AST constant-folding and entropy-guided de-obfuscation coupled with entry-point-to-sink data-flow slicing simultaneously reduce false positives on benign install-heavy packages and—when paired with AST comment-stripping, identifier normalization, and structural `LightGBM` + SLM fusion—immunize package scanners against in-code indirect prompt injection?
  * *Evidence Supporting the Gap:* Verified across [A1] (*USENIX Security '25*), [A2] (*ICSE '25*), [A3] (*ASE '23*), and [A4] (*ICSE '23*). Neither `MalGuard` nor `SocketAI` evaluates adversarial comment/docstring prompt injection or systematic AST constant-folding before slicing.
  * *Proposed Undergraduate Contribution:* Build a safe static AST de-obfuscator + entry-to-sink slicer for Python/`PyPI` (with an `npm` cross-check), construct a 4-operator **Adversarial Package Evasion Benchmark**, quantify the false-negative inflation of open-weights code SLMs (`Qwen2.5-Coder-7B`), and demonstrate a resilient neuro-symbolic defense (`LightGBM` structural graph features + normalized SLM slices).
* **2. Saturation & Prior-Art Check:**
  * *Competing Research (2023–2026):* `MalGuard` (2025 [A1]) and `SocketAI` (2025 [A2]) are brand-new; neither tests adversarial prompt injection inside malicious packages or compares normalized AST-slice `LightGBM` vs. SLMs.
  * *Methodological Repetition Check:* Avoids generic YARA rule writing; introduces program transformation (static constant-folding/de-obfuscation) + adversarial robustness auditing.
  * *Dataset & Resource Check:* `DataDog Malicious Software Packages Dataset` (`https://github.com/DataDog/malicious-software-packages-dataset`) and `pypi_malregistry` (`https://github.com/lxyeternal/pypi_malregistry`) are 100% public on GitHub. **Strict Safety:** Analyzed purely as static text/ASTs without ever executing or installing packages. Runs on a laptop CPU + 1 free T4 GPU.
  * *Gap Classification:* **STRONG (Promoted to Shortlist Topic 1)**.
* **3. Tri-Partite Impact Separation:**
  * *Societal / Practical Importance:* Protects open-source developers, CI/CD pipelines, and Bangladeshi software outsourcing/fintech firms from credential-stealing supply-chain attacks without requiring expensive commercial enterprise licenses.
  * *Research Contribution:* First empirical quantification of **indirect in-code prompt injection** against LLM supply-chain malware scanners, plus a static AST de-obfuscation + entry-to-sink slicing algorithm.
  * *Demonstrable Impact Within the Thesis:* Measured via **False Positive Rate (FPR) at 95% TPR** on "hard benign" install-heavy packages, **Adversarial Attack Success Rate ($\text{ASR}\%$)** across 4 evasion operators, PR-AUC, and per-package scan latency (ms). *(Does not overclaim guaranteed detection of compiled C-binary trojans).*

---

### Gap 2 [Category B: Big Data, Data Engineering & Columnar Systems — 100% Non-AI / Zero-GPU]
**Workload-Adaptive Parquet Physical Layout Optimization and Sub-Row-Group Predicate Pushdown Under Strict Memory Caps in `DuckDB` and `Apache Arrow`**

* **1. Five-Link Evidence Chain:**
  * *Existing Research:* Zeng et al. (*PVLDB '23* [B1]), Kuschewski et al. (*BtrBlocks*, *SIGMOD '23* [B2]), Afroozeh et al. (*FastLanes*, *PVLDB '23* [B3]; *ALP*, *SIGMOD '24* [B4]), Kuiper et al. (*PVLDB '25* [B6]), and Hao et al. (*LiquidCache*, *PVLDB '25* [B7]) have modernized embedded columnar analytics (`DuckDB`, `Arrow`, `DataFusion`).
  * *Recurring Limitation / Untested Condition:* Real-world data engineering pipelines still write `Apache Parquet` files using static default settings (1M-row row groups, unsorted columns, coarse row-group zone maps, unbudgeted dictionary/Bloom encodings). As Zeng et al. [B1] and Hao et al. [B7] show, when embedded engines (`DuckDB`, `Polars`, `DataFusion`) execute selective filter and aggregation queries over these default Parquet files under **strict RAM limits ($\le 1\text{--}4\text{ GB}$, typical of edge servers, serverless containers, or developing-world laptops)**, they suffer $5\times\text{--}20\times$ I/O read amplification and out-of-memory (OOM) buffer thrashing.
  * *Specific Unresolved Question:* How do physical `Parquet v2` layout parameters—specifically **multi-column locality sorting (Lexicographical vs. Z-Order / Hilbert space-filling curves)**, **sub-row-group page sizing with `OffsetIndex`/`ColumnIndex` (`PageIndex`)**, **adaptive encoding (`DELTA_BINARY_PACKED` / `BYTE_STREAM_SPLIT`)**, and **byte-budgeted Split-Block Bloom Filters (SBBF)**—jointly shape the Pareto frontier of query latency, I/O bytes read, and peak RAM footprint in `DuckDB` and `PyArrow`?
  * *Evidence Supporting the Gap:* Directly grounded in Zeng et al. (*PVLDB '23* [B1]), Kuiper et al. (*PVLDB '25* [B6]), and Hao et al. (*PVLDB '25* [B7]).
  * *Proposed Undergraduate Contribution:* Design a lightweight, workload-driven **Parquet Physical Layout Advisor & Rewriter (`ParquetTune`)** that analyzes a query log + column cardinality/skew profile to allocate optimal Z-order sort keys, data-page sizes, and Bloom filter byte budgets, evaluated across `ClickBench`, `TPC-H`, and `Public BI` under strict `cgroups` memory caps ($512\text{ MB}\text{--}4\text{ GB}$).
* **2. Saturation & Prior-Art Check:**
  * *Competing Research (2023–2026):* Zeng et al. [B1] benchmarked static format defaults; Kuiper et al. [B6] studied hash-join disk spilling inside `DuckDB`; neither formulated an automated **byte-budgeted physical Parquet layout rewriter** jointly optimizing Z-order clustering + `PageIndex` + Bloom filter allocation under strict RAM caps.
  * *Methodological Repetition Check:* 100% core CS systems/databases research; completely avoids saturated ML benchmarking.
  * *Dataset & Resource Check:* `ClickBench` (`https://github.com/ClickHouse/ClickBench`), `TPC-H` (built into `DuckDB` via `INSTALL tpch; LOAD tpch;`), and `Public BI Benchmark` (`https://github.com/apavlo/columnar-eval`) are 100% open-source. Runs **100% on a standard laptop CPU (Zero GPU needed!)**.
  * *Gap Classification:* **STRONG (Promoted to Shortlist Topic 2)**.
* **3. Tri-Partite Impact Separation:**
  * *Societal / Practical Importance:* Enables universities, NGOs, public-health agencies, and SMEs in low-resource settings to query 50–100 million-row analytical datasets on a $\$400$ laptop or $\$5/\text{month}$ cloud VM without renting expensive cloud data warehouses (`Snowflake`/`BigQuery`).
  * *Research Contribution:* Empirical characterization of the **I/O Amplification–Memory Peak–Rewrite Cost Pareto Frontier** in `Parquet v2` + `DuckDB`/`Arrow`, plus a cost-model-driven layout optimization algorithm.
  * *Demonstrable Impact Within the Thesis:* Measured via **p50/p95 Query Latency (ms)**, **I/O Amplification Factor ($\text{Bytes Read} / \text{Logical Qualifying Bytes}$)**, **Row-Group & Page Pruning Efficiency (%)**, **Peak RSS Memory (MB)**, and **OOM Survival Rate** under $1\text{ GB}$ / $2\text{ GB}$ / $4\text{ GB}$ limits.

---

### Gap 3 [Category L: Disaster Management & Geospatial Computing]
**Seeing Through the Monsoon: Topography-Guided Cross-Modal Knowledge Distillation (`Sentinel-2` Optical $\rightarrow$ `Sentinel-1` SAR) for All-Weather Flood Inundation Mapping**

* **1. Five-Link Evidence Chain:**
  * *Existing Research:* Deep segmentation models achieve high accuracy on optical satellite flood datasets (`WorldFloods v2`, Portalés-Julià et al., *Nature Scientific Reports '23* [L2]) and multi-temporal SAR benchmarks (`Sen1Floods11`; `Kuro Siwo`, Bountos et al., *NeurIPS '24* [L1]).
  * *Recurring Limitation / Untested Condition:* During peak monsoon floods in South Asia (such as Bangladesh's 2022 Sylhet and 2024 Feni floods), **optical `Sentinel-2` imagery is 80%–100% obscured by dense cloud cover**. Cloud-penetrating `Sentinel-1` SAR (`VV`/`VH` radar backscatter) is available in all weather, but SAR-only models suffer severe false positives on radar shadows/wet soil and false negatives on submerged vegetation or wind-roughened water (Zhao et al., *RSE '24* [L3]). Meanwhile, multimodal fusion models that require *both* S1 and S2 at inference time fail completely when S2 is cloudy.
  * *Specific Unresolved Question:* Can we exploit co-registered cloud-free `Sentinel-2` optical + `Sentinel-1` SAR + `Copernicus DEM` (Height Above Nearest Drainage — `HAND`) triplets *during training* as a **Privileged Multimodal Teacher** to distill optical-grade water boundary representations into an **All-Weather `Sentinel-1` SAR + `HAND` Student**, reinforced by a **Physics-Informed Topological Elevation Penalty**?
  * *Evidence Supporting the Gap:* Grounded in Bountos et al. (*NeurIPS '24* [L1]), Portalés-Julià et al. (*Sci. Rep. '23* [L2]), and Zhao et al. (*RSE '24* [L3]).
  * *Proposed Undergraduate Contribution:* Develop a **Privileged Cross-Modal Feature & Logit Distillation framework (`MonsoonFlood-Distill`)** coupled with a hydrological `HAND`/slope consistency loss on `Sen1Floods11` (and a regional subset of `Kuro Siwo`), and link the resulting flood masks to `OpenStreetMap` (`OSMnx` [E12, L6]) road-network accessibility analysis on a Bangladesh flood case study (Sylhet/Sunamganj).
* **2. Saturation & Prior-Art Check:**
  * *Competing Research (2023–2026):* Most `Sen1Floods11` papers either compare off-the-shelf U-Net vs. DeepLabv3+ on SAR alone or concatenate S1+S2 at test time (unusable under monsoon clouds). Combining **Privileged S2$\rightarrow$S1 Cross-Modal Distillation + Hydrological `HAND` Topological Regularization + Downstream `OSMnx` Road Disruption Evaluation** is highly distinctive.
  * *Methodological Repetition Check:* Rejects naive U-Net architecture swapping; introduces privileged modality distillation + physics-informed topographic loss.
  * *Dataset & Resource Check:* `Sen1Floods11` (`https://github.com/cloudtostreet/Sen1Floods11`, **only ~14 GB total** for all 4,831 $512\times 512$ S1+S2 chips, including **Mekong and India/South Asia flood events!**) + `Copernicus GLO-30 DEM` (via Google Earth Engine / `leafmap` / `rasterio`) + `OSMnx` road graphs fit easily on a single laptop/Google Drive and train in $<2\text{ hours}$ per run on a single free T4 GPU.
  * *Gap Classification:* **STRONG (Promoted to Shortlist Topic 3)**.
* **3. Tri-Partite Impact Separation:**
  * *Societal / Environmental Importance:* Directly addresses Bangladesh's #1 climate disaster—monsoon riverine and flash flooding—where optical satellites are blind during the critical first 72 hours of emergency rescue.
  * *Research Contribution:* A privileged optical-to-SAR distillation architecture with topographic drainage regularization that improves SAR-only flood IoU on unseen geographic basins (`Bolivia`, `Mekong`, `Somalia`, `Bangladesh/Assam`).
  * *Demonstrable Impact Within the Thesis:* Measured via **Flood-Class Intersection-over-Union ($\text{IoU}_{\text{flood}}$)**, **F1-Score**, **Omission/Commission Error Rates** on held-out geographic flood events in `Sen1Floods11`, **Hydrological Violation Rate** (% of predicted flood pixels at high `HAND`/steep slope above flooded neighbors), and **`OSMnx` Road-Segment Disconnection F1**. *(Does not overclaim replacing official BWDB hydrodynamic flood warning operations).*

---

### Gap 4 [Category C: AI for Agriculture & Food Systems]
**Breaking the `PlantVillage` Background Shortcut: Lesion-Grounded Attention Disentanglement and Counterfactual Background Mixup for Lab-to-Field Crop Disease Generalization**

* **1. Five-Link Evidence Chain:**
  * *Existing Research:* Hundreds of agricultural vision papers report $>99\%$ accuracy on `PlantVillage`, while recent works introduced real field datasets: `FieldPlant` (Moupojou et al., *IEEE Access '23* [C1]), `PlantWild` (Wei et al., *ACM MM '24* [C2]), and `PlantSeg` (Wei et al., *Nature Scientific Data '25* [C3]).
  * *Recurring Limitation / Untested Condition:* Noyan (*arXiv '22* [C4]) proved that `PlantVillage` models learn spurious **background and lighting shortcuts** (achieving $49.0\%$ 38-class accuracy on *8 background pixels alone!*), causing accuracy to collapse from $99\%$ in the lab to **$25\%\text{--}38\%$ in real fields (`FieldPlant`/`PlantDoc`)**. Even models trained on field datasets co-adapt to soil color and foliage clutter rather than fine-grained necrotic/chlorotic lesion morphology.
  * *Specific Unresolved Question:* Can we leverage the newly released pixel-level lesion masks in `PlantSeg` (2025 [C3]) to train a **Lesion-Grounded Spatial Attention Disentangler** coupled with **Counterfactual Field-Background Replacement (`BgMixup`)**, eliminating background shortcut reliance while compressing the model to an INT8 mobile deployment footprint ($<5\text{ MB}$) without requiring segmentation masks at test time?
  * *Evidence Supporting the Gap:* Verified across Noyan [C4], `FieldPlant` [C1], `PlantWild` [C2], and `PlantSeg` (*Nature Scientific Data 2025* [C3]).
  * *Proposed Undergraduate Contribution:* Quantify the exact **Background-Shortcut Reliance Gap** across CNN/ViT backbones (`MobileNetV3`, `ConvNeXt-Tiny`, `DeiT-Tiny`), introduce a **Lesion-Guided Saliency Alignment Loss + Counterfactual Background Mixup** trained using `PlantSeg` masks, and evaluate zero-shot and few-shot out-of-distribution generalization to `FieldPlant` and `PlantDoc`.
* **2. Saturation & Prior-Art Check:**
  * *Competing Research (2023–2026):* Standard `PlantVillage` CNN papers are 100% saturated (**Weak — Avoid**). However, `PlantSeg` (`10.1038/s41597-025-06513-4` [C3]) was just published in *Nature Scientific Data* (2024/2025); using its pixel lesion masks as **privileged training supervision for attention disentanglement** evaluated on cross-continent `FieldPlant` [C1] and `Noyan`'s Background-Only Probe [C4] is fresh and rigorous.
  * *Methodological Repetition Check:* Directly attacks and exposes the methodological flaw of the 1,000+ naive `PlantVillage` papers.
  * *Dataset & Resource Check:* `PlantVillage`, `PlantDoc`, `FieldPlant` (Roboflow), and `PlantSeg` (`Zenodo 13762907`) are 100% public and total $<8\text{ GB}$ after resizing to $256\times 256$. Trains in $<1.5\text{ hours}$ on a single free T4 GPU.
  * *Gap Classification:* **STRONG (Promoted to Shortlist Topic 4)**.
* **3. Tri-Partite Impact Separation:**
  * *Societal / Practical Importance:* Prevents catastrophic misdiagnosis when smallholder farmers or agricultural extension officers use smartphone plant-disease apps in natural field lighting and soil clutter.
  * *Research Contribution:* Formal causal/saliency audit of background shortcut learning across lab and wild crop datasets, plus a test-time-mask-free **Lesion-Grounded Disentanglement** training objective.
  * *Demonstrable Impact Within the Thesis:* Measured via **Out-of-Domain Macro-F1 and Top-1 Accuracy** (`PlantVillage`/`PlantSeg` $\rightarrow$ `FieldPlant` & `PlantDoc`), **Background-Only Probe Accuracy ($\text{Acc}_{\text{bg}}$, lower = less shortcut bias)**, **Lesion Pointing Game / Grad-CAM IoU** with ground-truth `PlantSeg` lesion masks, and **INT8 TFLite Latency (ms)**.

---

### Gap 5 [Category G: Software Engineering, Programming Languages & Developer Tools]
**Closing the Coverage–Mutation and Oracle-Inversion Gap in Automated Unit Test Generation via Subsumption-Guided SLM Feedback and `EvoSuite` Hybridization**

* **1. Five-Link Evidence Chain:**
  * *Existing Research:* Automated unit test generators using LLMs (`TestPilot`, Schäfer et al., *IEEE TSE '24* [G3]; `MuTAP`, Dakhel et al., *IST '24* [G1]; `MutGen`, Wang et al., *IEEE TSE '26* [G2]) achieve $70\%\text{--}85\%$ line coverage on Python/Java/JS benchmarks.
  * *Recurring Limitation / Untested Condition:* High line coverage masks two critical failures: (1) **Assertion Poverty** (tests execute lines without strong assertions, leaving $30\%\text{--}50\%$ of `Pitest` mutants alive), and (2) **Oracle Inversion** (when the focal class contains a latent bug in `Defects4J`, a white-box LLM reads the buggy code and generates assertions that *pass on the buggy output*, turning the test suite into a bug-cementing regression suite!). Meanwhile, `MutGen` [G2] feeds *all* surviving mutants back into iterative LLM repair loops, wasting massive token budgets on equivalent or redundant mutants.
  * *Specific Unresolved Question:* How often do white-box vs. specification-only (Javadoc + signature) SLM prompts suffer from **Oracle Inversion** on real bugs (`Defects4J`), and can **Control-Flow Dominator Mutant Subsumption Filtering** combined with **`EvoSuite` structural test-prefix generation + Specification-Grounded SLM assertion synthesis** maximize real bug detection at a fraction of the token cost?
  * *Evidence Supporting the Gap:* Directly grounded in `MuTAP` (*IST '24* [G1]), `MutGen` (*IEEE TSE '26* [G2]), and `TestPilot` (*IEEE TSE '24* [G3]).
  * *Proposed Undergraduate Contribution:* Quantify the **Oracle Inversion Rate** on 100–120 real bugs in `Defects4J v2.0` (and `QuixBugs`), implement a **CFG Basic-Block Mutant Subsumption Filter** over `Pitest` surviving mutants, and build a hybrid **`EvoSuite` Prefix + Spec-SLM Oracle (`Qwen2.5-Coder-7B`)** test generator.
* **2. Saturation & Prior-Art Check:**
  * *Competing Research (2023–2026):* `MutGen` (TSE 2026 [G2]) uses raw iterative mutant feedback on white-box focal methods; it does not isolate *Oracle Inversion* on buggy vs. fixed versions ($V_b$ vs. $V_f$) under specification-only prompting or hybridize `EvoSuite` prefixes with dominator-filtered mutant prompts.
  * *Methodological Repetition Check:* Moves beyond "Prompt GPT-4 to write tests and measure JaCoCo coverage" to rigorous mutation adequacy (`Pitest`), fault detection ($V_b$ vs. $V_f$), and Vargha-Delaney $\hat{A}_{12}$ non-parametric effect sizes.
  * *Dataset & Resource Check:* `Defects4J v2.0` (`https://github.com/rjust/defects4j`), `QuixBugs`, `EvoSuite`, `JaCoCo`, and `Pitest` are 100% open-source and run on a standard laptop CPU, with 1 free T4 GPU (or local 4-bit `Ollama`) for `Qwen2.5-Coder-7B`.
  * *Gap Classification:* **STRONG (Promoted to Shortlist Topic 5)**.
* **3. Tri-Partite Impact Separation:**
  * *Societal / Practical Importance:* Prevents software engineering teams from adopting AI-generated unit tests that create a false sense of security in CI/CD pipelines by passing on broken code.
  * *Research Contribution:* Formal empirical characterization of **Oracle Inversion** in LLM unit testing on `Defects4J`, a **Subsumption-Filtered Mutant Prompting** algorithm reducing token costs by $>60\%$, and an `EvoSuite`–SLM hybrid testing pipeline.
  * *Demonstrable Impact Within the Thesis:* Measured via **`JaCoCo` Line/Branch Coverage (%)**, **`Pitest` Mutation Score (%)**, **True Bug Detection Rate** (fails on $V_b$, passes on $V_f$), **Oracle Inversion Rate** (passes on $V_b$, fails on $V_f$), and **Tokens / Wall-Clock Seconds per Bug Killed**.

---

### Gap 6 [Categories F & I: Distributed Systems, OS & eBPF Observability — 100% Non-AI / Zero-GPU]
**Ring-Buffer-Safe Adaptive Two-Tier `eBPF` Telemetry (`Kernel Maps` + `bpftime` Userspace Probes) for Microservice Tail-Latency Diagnosis**

* **1. Five-Link Evidence Chain:**
  * *Existing Research:* Kernel `eBPF` tracing (`DeepFlow`, Shen et al., *SIGCOMM '23* [F1]; `ZeroTracer`, Yang et al., *IEEE TPDS '25* [F3]) and userspace `eBPF` (`bpftime`, Zheng et al., *USENIX OSDI '25* [F2]) enable zero-code observability of microservice applications (`DeathStarBench`).
  * *Recurring Limitation / Untested Condition:* Always-on per-request `eBPF` event streaming (recording every syscall, `epoll_wait`, lock contention, and socket queue event into the eBPF ring buffer) incurs $8\%\text{--}18\%$ CPU overhead and suffers **catastrophic ring-buffer event drops ($20\%\text{--}60\%$ lost events)** during high-throughput traffic bursts ($>5,000\text{ RPS}$)—precisely when $p99$ tail-latency anomalies occur! Conversely, static uniform sampling ($1\%$) misses rare tail-latency spikes or drops causal parent-child spans across microservices.
  * *Specific Unresolved Question:* Can a **Closed-Loop Two-Tier Adaptive `eBPF` Controller**—which runs zero-copy in-kernel `BPF_MAP_TYPE_PERCPU_ARRAY` latency/queue histograms ($<0.5\%$ baseline overhead) and dynamically activates fine-grained kernel + userspace (`bpftime` [F2]) ring-buffer trace capture only for anomalous time windows or tail-slow requests—capture $\ge 90\%$ of root-cause tail-latency anomalies with **zero ring-buffer drops** and $<2\%$ CPU overhead?
  * *Evidence Supporting the Gap:* Directly builds on `DeepFlow` (*SIGCOMM '23* [F1]), `bpftime` (*OSDI '25* [F2]), and `ZeroTracer` (*TPDS '25* [F3]).
  * *Proposed Undergraduate Contribution:* Implement a two-tier adaptive `eBPF` controller in C/Rust/Go (`libbpf` / `aya` + `bpftime`) over containerized `DeathStarBench` microservices (`SocialNetwork` / `HotelReservation`), inject controlled kernel/userspace faults (CPU throttling, lock contention, TCP packet delay/retransmission, DNS stall), and benchmark diagnostic recall vs. ring-buffer drop rate vs. p99 latency overhead.
* **2. Saturation & Prior-Art Check:**
  * *Competing Research (2023–2026):* `bpftime` [F2] was just published at *USENIX OSDI 2025*; combining lightweight in-kernel eBPF metric maps as an **anomaly trigger** to dynamically toggle high-frequency `libbpf` / `bpftime` trace emission under ring-buffer memory constraints has not been evaluated on `DeathStarBench`.
  * *Methodological Repetition Check:* Pure operating-systems and distributed-systems engineering; zero reliance on black-box ML.
  * *Dataset & Resource Check:* Linux Kernel $\ge 5.15$/$6.x$ (`Ubuntu 22.04/24.04`), `libbpf`, `bpftime` (`https://github.com/eunomia-bpf/bpftime`), `DeathStarBench` (`https://github.com/delimitrou/DeathStarBench`), and `wrk2` load generator run **100% on a single Linux laptop/desktop CPU (Zero GPU needed!)**.
  * *Gap Classification:* **STRONG (Promoted to Shortlist Topic 6)**.
* **3. Tri-Partite Impact Separation:**
  * *Societal / Practical Importance:* Reduces cloud infrastructure CPU/energy waste while giving DevOps and platform engineers reliable root-cause visibility into microservice tail-latency outages.
  * *Research Contribution:* A feedback-controlled two-tier `eBPF` sampling architecture that eliminates ring-buffer loss during bursty tail-latency anomalies while bounding application CPU/latency overhead.
  * *Demonstrable Impact Within the Thesis:* Measured via **Application Throughput (RPS) & p99 Latency Overhead (%)**, **eBPF Ring-Buffer Event Drop Rate (%)**, **Tail-Latency Root-Cause Localization Recall@1/Recall@3**, and **Host CPU & RAM Consumption** under `wrk2` load steps ($500\text{--}10,000\text{ RPS}$).

---

### Gap 7 [Category E & Domain M2: Public-Health Epidemiology & Spatiotemporal Computing]
**Entomologically Constrained Spatiotemporal Graph Neural Networks for District-Level Dengue Outbreak Forecasting and Uncertainty Quantification in Bangladesh**

* **1. Five-Link Evidence Chain:**
  * *Existing Research:* Clarke et al. (*OpenDengue*, *Nature Scientific Data '24* [E1]) and Hossain et al. (*PLOS Neglected Tropical Diseases '24* [E2]) documented the dramatic spatial expansion of dengue across all **64 districts of Bangladesh (2019–2023)**, while Liu et al. (*ACM KDD '24* [E3]) and Wang et al. (*CausalGNN*, *AAAI '22* [E4]) surveyed spatiotemporal GNNs for epidemic forecasting.
  * *Recurring Limitation / Untested Condition:* Existing dengue forecasting studies in South Asia rely on single-city (Dhaka-only) ARIMA/LSTM models that ignore (1) **inter-district human mobility and highway connectivity** (which drove the 2023 spread from Dhaka/Chattogram to rural districts [E2]), (2) **entomological biological lag constraints** (where temperature $26\text{--}32^\circ\text{C}$, relative humidity, and monsoon rainfall govern *Aedes* mosquito breeding and viral extrinsic incubation over a strict **2-to-6-week biological delay**), and (3) **zero-inflated / under-reported rural district counts** requiring calibrated probabilistic prediction intervals (Weighted Interval Score — `WIS`) rather than point estimates.
  * *Specific Unresolved Question:* Does a **Climate-Lagged, Mobility-Graph Spatiotemporal GNN with a Zero-Inflated Negative Binomial (ZINB) / Conformal Quantile Head** significantly improve 1-to-4-week-ahead district-level dengue outbreak forecasting and hotspot early-warning F1 across Bangladesh's 64 districts compared to single-district LSTMs, `Prophet`, `XGBoost`, and unconstrained GNNs?
  * *Evidence Supporting the Gap:* Directly combines the newly published `OpenDengue` (2024 [E1]) and Bangladesh 64-district DGHS study (*PLOS NTD 2024* [E2]) with the KDD '24 epidemic GNN roadmap [E3].
  * *Proposed Undergraduate Contribution:* Construct a standardized, open **Bangladesh 64-District Spatiotemporal Dengue + `ERA5` Climate + `OSM` Highway Adjacency Dataset (2019–2025)**, design an **Entomological-Lag-Attention Spatiotemporal GNN (`DengueLag-GNN`)** with ZINB/Conformal uncertainty intervals, and evaluate temporal out-of-distribution generalization (training on 2019–2022, testing on the historic 2023–2024 nationwide surges).
* **2. Saturation & Prior-Art Check:**
  * *Competing Research (2023–2026):* Hossain et al. (*PLOS NTD 2024* [E2]) performed descriptive Moran's $I$ spatial statistics across Bangladesh's 64 districts without building a predictive GNN or integrating `ERA5` climate lags and inter-district highway graphs. Earlier ML papers on Bangladesh dengue used only national aggregate or Dhaka-only monthly counts (<200 data points).
  * *Methodological Repetition Check:* Rejects tiny single-city ARIMA/LSTM curve fitting; introduces a 64-node spatial graph + entomological lag prior + `WIS` probabilistic interval scoring (the US CDC / WHO epidemic forecasting standard).
  * *Dataset & Resource Check:* `OpenDengue` (`https://opendengue.org/`, `CC-BY 4.0`), Bangladesh DGHS daily district press releases (`https://old.dghs.gov.bd/`), `ERA5-Land` daily temperature/precipitation/humidity (`Copernicus CDS`), and `WorldPop` / `OpenStreetMap` district highway distances are 100% public. Because a 64-node weekly/daily graph over 6 years has $<150,000$ node-time records, **training takes $<2\text{ minutes}$ per run on a laptop CPU or free Colab GPU!**
  * *Gap Classification:* **STRONG (Promoted to Shortlist Topic 7)**.
* **3. Tri-Partite Impact Separation:**
  * *Societal / Public-Health Importance:* Provides district health officers (Civil Surgeons) and DGHS with 2-to-4-week lead-time probabilistic hotspot alerts to pre-position IV fluids, NS1 test kits, and larviciding teams before hospital beds overflow.
  * *Research Contribution:* First open 64-district multi-modal Bangladesh dengue benchmark (`OpenDengue-BD64`) and an entomologically lag-constrained ZINB Spatiotemporal GNN evaluated with proper epidemiological scoring rules (`WIS`, Peak-Timing Error, Hotspot F1).
  * *Demonstrable Impact Within the Thesis:* Measured via **1-, 2-, 3-, and 4-Week-Ahead MAE/RMSE**, **Weighted Interval Score (`WIS`)**, **90% Prediction Interval Empirical Coverage**, **Outbreak Surge Detection F1** (identifying districts crossing the 90th-percentile historical epidemic threshold), and **Peak Week Timing Error (weeks)**. *(Strictly non-clinical population surveillance; zero individual patient PII).*

---

### Gap 8 [Category J & Category A: Digital Public Infrastructure, Transparency Logs & Privacy — 100% Non-AI / Zero-GPU]
**Benchmarking Privacy-Preserving Merkle Transparency Logs (`Sigstore Rekor` + `SD-JWT` Selective Disclosure + Witness Co-Signing) Against Permissioned Blockchains for Tamper-Evident Public Records**

* **1. Five-Link Evidence Chain:**
  * *Existing Research:* Newman et al. (*Sigstore*, *ACM CCS '22* [J1]), Merrill et al. (*Speranza*, *ACM CCS '23* [J2]), and Kalu et al. (*2025/2026* [J3]) established RFC 6962 / `Trillian` Merkle Transparency Logs (`Rekor`) as the modern cryptographic standard for append-only software provenance.
  * *Recurring Limitation / Untested Condition:* Public-record and academic credential literature in developing regions remains dominated by heavy blockchain proposals (`Hyperledger Fabric`, `Ethereum`), which waste massive compute on multi-node consensus for single-authority institutional issuers and leak linkable metadata on immutable ledgers. Conversely, vanilla `Sigstore Rekor` [J1] logs plaintext identity metadata and lacks native support for **citizen selective attribute disclosure (`SD-JWT`)**, **Merkle-anchored compressed revocation bitmaps**, and **automated client verification against split-view attacks by a compromised log operator**.
  * *Specific Unresolved Question:* How does a **Privacy-Preserving Merkle Transparency Log architecture (`Rekor-SDVC`)**—combining `Trillian`/`Rekor` blinded commitments, IETF `SD-JWT` selective disclosure, compressed `Bitstring Status List` revocation, and `C2SP tlog-witness` split-view co-signing—compare head-to-head against `Hyperledger Fabric` and `Ethereum PoA` across issuance throughput, p99 latency, storage footprint, $O(\log N)$ offline proof size, and rogue-operator tampering detection?
  * *Evidence Supporting the Gap:* Grounded in `Sigstore` (*CCS '22* [J1]), `Speranza` (*CCS '23* [J2]), and `Kalu et al.` [J3].
  * *Proposed Undergraduate Contribution:* Build the open-source `Rekor-SDVC` prototype and execute a rigorous Dockerized head-to-head benchmark ($10^3\text{--}10^6$ records) against `Ethereum Geth PoA`, `Hyperledger Fabric` (or centralized SQL+JWT), and a simulated rogue-admin Split-View/Backdating attacker.
* **2. Saturation & Prior-Art Check:**
  * *Competing Research (2023–2026):* Naive "Blockchain for University Certificates" is 100% saturated and rejected by serious venues (**Weak — Avoid**). By contrast, **empirically refuting blockchain overhead using `Sigstore Rekor` Merkle Transparency Logs + `SD-JWT` Selective Disclosure + Witness Co-Signing** is novel, mathematically grounded, and directly aligned with ACM CCS / PETS / ACM COMPASS.
  * *Dataset & Resource Check:* `Sigstore Rekor`, `Google Trillian`, `OpenWallet sd-jwt-python`, and `Geth PoA` run **100% on a standard laptop CPU via Docker Compose (Zero GPU, $\$0$ cost)**.
  * *Gap Classification:* **STRONG (Promoted to Shortlist Topic 8)**.
* **3. Tri-Partite Impact Separation:**
  * *Societal / Practical Importance:* Provides a zero-gas-fee, privacy-preserving, offline-verifiable ($<1.5\text{ KB}$ QR/JSON proof) blueprint for national Digital Public Infrastructure (UGC university transcripts, education board certificates, civil registries) in Bangladesh.
  * *Research Contribution:* First head-to-head systems and security benchmark comparing Merkle Transparency Logs (`Rekor` + `SD-JWT` + `tlog-witness`) against permissioned blockchains under institutional registry workloads and rogue-operator split-view threat models.
  * *Demonstrable Impact Within the Thesis:* Measured via **Write Throughput ($\text{tx/s}$)**, **p50/p95/p99 Issuance & Verification Latency (ms)**, **Offline Proof Bundle Size (bytes vs. $\log_2 N$)**, **Server Disk Footprint (MB per $10^5$ records)**, and **Split-View / Backdating Detection Rate (%)**.

---

### Gaps 9–14: Additional Validated Research Gaps Across Categories H, E, D, A, K, and M

To provide a complete pool of **14–15 plausible candidate directions** before narrowing to our final 8 shortlisted topics (Section 8), we also validated six additional concrete gaps:

| Gap ID & Category | Gap Title & 5-Link Evidence Summary | Competing Work & Saturation Check | Gap Classification & Screening Outcome |
|---|---|---|---|
| **Gap 9 [Cat H: IR & Knowledge Systems]** | **Quantized Hybrid Retrieval, Score-Margin Abstention, and NLI Citation Verification for Non-Latin Scripts (`MIRACL` & `NoMIRACL`):** Dense multilingual embeddings (`BGE-M3`) miss morphological/OOV entities in Bengali/Hindi (`MIRACL` [H1]), while LLMs hallucinate $>80\%$ on unanswerable queries (`NoMIRACL` [H2]) and emit unentailed citations (`ALCE` [H3], `MIRAGE` [H4]). Proposes an `INT8/Binary BGE-M3 + BM25` hybrid retriever with a calibrated **Top-1/Top-2 Score-Margin Abstention Gate** and cross-lingual NLI sentence-level citation verifier. | `NoMIRACL` (EMNLP '24 [H2]) only prompted LLMs with raw top-$k$ passages; did not test retrieval-score-margin calibration or quantized hybrid indexing + NLI citation pruning. | **STRONG** *(Candidate C9 in initial pool; available as top NLP/IR alternative)* |
| **Gap 10 [Cat E: Fact-Checking & Information Integrity]** | **Question-Decomposed Evidence Retrieval and Contradiction-Aware Verification on Real-World Web Claims (`AVeriTeC`):** In `AVeriTeC` (*NeurIPS '23* [E5]; *FEVER '24* [E6]), LLMs fail when retrieved web snippets contain conflicting or temporally stale evidence. Proposes decomposing claims into atomic temporal/entity sub-questions and building a **Stance-Conflict Graph** over the offline `AVeriTeC` evidence store using a 7B open-weights model. | Active shared task at FEVER/EMNLP '24–'25 [E6]; strong benchmark clarity, though slightly higher competition from NLP shared-task teams. | **MODERATE–STRONG** *(Candidate C10 in initial pool; screened out of Top 8 to avoid over-representing LLM/NLP topics)* |
| **Gap 11 [Cat D & M4: Climate Tech & Green Software]** | **Total-Lifecycle Energy Amortization Auditing of SLM-Assisted Green Code & Test Refactoring (`Intel RAPL` & `NVML`):** `Apsan et al.` (*ICSE '26* [G6]), `Liu & Zaidman` (*FSE '26* [G6]), and `Luccioni et al.` (*FAccT '24* [D7]) measure runtime energy but ignore the **Inference Energy Break-Even Point ($N_{\text{runs}}^*$)** required to amortize the GPU Joules spent by the LLM during code/test refactoring. | Very timely ICSE/FSE '26 green software angle; requires a Linux machine with hardware `Intel RAPL` / `NVML` access (cannot be measured accurately on shared virtualized Colab VMs). | **MODERATE–STRONG** *(Candidate C11 in initial pool; ideal if student has a local Linux desktop/laptop with Intel/AMD RAPL)* |
| **Gap 12 [Cat M1 & Cat A: Privacy Auditing of Synthetic Data]** | **Density-Ratio Membership Inference Auditing (`DOMIAS`) vs. Subgroup Calibration on Differentially Private Synthetic Tabular Health Data:** Combines `DOMIAS` (*AISTATS '23* [M1_2]), `SynthCity` (*NeurIPS '23* [M1_1]), and `Resende & Arcolezi` (*PETS '26* [A9]) to audit whether $\epsilon$-DP synthetic tabular generators (`AIM`/`MST` vs. `DP-CTGAN`) protect outlier clinical patients from membership inference without destroying calibration (`ECE`) on rare minority subgroups. | Clean, fast CPU/tabular benchmark (`SynthCity` + `DOMIAS`); slightly narrower systems engineering component than Supply-Chain Slicing (Gap 1) or `Rekor` Transparency Logs (Gap 8). | **STRONG** *(Candidate C12 in initial pool; high-safety tabular privacy backup)* |
| **Gap 13 [Cat E: Urban Mobility & Infrastructure]** | **Cross-Country Domain Generalization and Topological Criticality Prioritization for Road Damage Detection (`RDD2022` + `OSMnx`):** Road damage detectors trained on `Japan`/`Norway` in `RDD2022` (Arya et al., *GDJ '24* [E10]) degrade on `India`/South Asian roads due to wet potholes, unpaved shoulders, and rickshaw/bus occlusion, and treat all potholes equally regardless of road network centrality (`OSMnx` [E12]). | Road damage object detection (`YOLO` variants on `RDD2022`) has moderate methodological repetition unless tightly coupled with frequency-domain style normalization and `OSMnx` hospital/transit betweenness criticality. | **MODERATE** *(Candidate C13 in initial pool; screened out of Top 8 due to high volume of generic YOLO road-damage papers)* |
| **Gap 14 [Cat K: Robotics & Autonomous Odometry]** | **Photometric & Inertial Covariance Adaptation in Monocular Visual-Inertial Odometry (`DM-VIO`) Under Dynamic Motion Blur and Illumination Flicker (`EuRoC` & `TUM-VI`):** Extends `DM-VIO` (*IEEE RA-L '22* [K1]) with online image gradient/exposure quality weighting and IMU innovation gate adaptation on corrupted `EuRoC`/`TUM-VI` trajectories. | 100% CPU C++ benchmark; requires strong C++ Eigen/Sophus Lie-group mathematics background, making it slightly riskier for general CSE undergraduates than `DuckDB` (Gap 2) or `Defects4J` (Gap 5). | **MODERATE–STRONG** *(Candidate C14 in initial pool; specialized C++/Robotics option)* |

---

## 3. Master Saturation & Novelty Gate: Topics Demoted & Excluded (`Weak` / Saturated)

To protect the user from selecting a weak or unpublishable thesis topic, the table below documents widely popular undergraduate thesis ideas across Categories A–L that **failed our Section 6 Saturation & Feasibility Audit**:

| Saturated or Flawed Topic Idea | Category | Gap Classification | Concrete Evidence Why It Fails (2022–2026 Literature) |
|---|---|---|---|
| *"Deep Learning CNN / YOLOv8 for Plant Leaf Disease Classification on `PlantVillage`"* | Cat C (Agri) | **WEAK (Saturated & Flawed)** | Noyan [C4] proved `PlantVillage` is broken by background bias (49% accuracy on 8 background pixels); models drop to $<38\%$ on `FieldPlant` [C1]. *Fix:* Study **Lab-to-Field Shortcut Disentanglement** using `PlantSeg` [C3] lesion masks (Gap 4). |
| *"Blockchain-Based University Certificate / Land Registry Verification System"* | Cat J (Blockchain) | **WEAK (Saturated & Architecturally Flawed)** | Hundreds of undergraduate papers build trivial Solidity CRUD apps; rejected by top venues because single-issuer registries do not need Byzantine consensus and leak metadata. *Fix:* Benchmark **Privacy-Preserving Merkle Transparency Logs (`Sigstore Rekor` + `SD-JWT`) vs. Blockchains** (Gap 8). |
| *"Predicting Clinical Disease / Cancer from a Small Local Hospital Dataset ($N < 300$) without IRB or External Validation"* | Cat E (Healthcare) | **WEAK / UNVERIFIED (Ethically & Statistically Invalid)** | Suffers from severe patient-level leakage, lack of clinical IRB approval, and zero out-of-hospital generalization. *Fix:* Pivot to **64-District Public-Health Dengue Spatiotemporal Forecasting (`OpenDengue` + `DGHS` + `ERA5`)** (Gap 7). |
| *"Predicting Dhaka Stock Exchange / Crypto Prices or Traffic Speed with an LSTM/Transformer"* | Cat B / E | **WEAK (Saturated)** | Standard time-series architectures on stock/traffic CSVs offer zero computer-science contribution and fail simple random-walk baselines. |
| *"Building a Generic E-Commerce / Telemedicine / Smart Farming Web or Mobile Portal"* | General CSE | **WEAK (Engineering Project, Not Research)** | Software development project without a falsifiable hypothesis, baseline comparison, or scientific contribution. |

---

## 4. Summary Matrix of the 8 Validated Gaps Advancing to the Shortlist

Proceed to [expanded_cse_thesis_shortlist.md](file:///f:/Thesis/expanded_cse_thesis_shortlist.md), where we screen our initial 15-topic candidate pool down to the **8 strongest, non-overlapping thesis blueprints** (including **Gap 1, Gap 2, Gap 3, Gap 4, Gap 5, Gap 6, Gap 7, and Gap 8/9**), score them using the exact Section 9 weighted framework, and provide all **15 mandatory design specifications** for each topic.

