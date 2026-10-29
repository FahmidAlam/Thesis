# Expanded CSE Final Thesis Recommendation: Best 5 Domains, Top 3 Finalists, Best Overall Direction, Topics to Avoid, and First 4 Weeks Execution Plan

**Companion Deliverables in This Expanded Series:**
* [expanded_cse_research_landscape.md](file:///f:/Thesis/expanded_cse_research_landscape.md) *(Domain Landscape Across Categories A–M, 4 Newly Discovered Emerging Domains & 73-Paper Source Log)*
* [expanded_cse_research_gaps.md](file:///f:/Thesis/expanded_cse_research_gaps.md) *(14 Concrete Research Gaps, Saturation Checks & Tri-Partite Impact Analysis)*
* [expanded_cse_thesis_shortlist.md](file:///f:/Thesis/expanded_cse_thesis_shortlist.md) *(15 Candidate Pool Screened to Top 8 Shortlisted Thesis Blueprints, Section 9 Weighted Matrix & All 15 Required Specifications)*
* [expanded_cse_final_recommendation.md](file:///f:/Thesis/expanded_cse_final_recommendation.md) *(This Document — Best 5 Domains, Top 3 Finalists, Best Overall Topic, Topics to Avoid & First 4 Weeks Plan)*

**Preserved Prior-Series Deliverables (IoT, HCI, Bioinformatics, Core AI/ML):**
* [emerging_cse_research_landscape.md](file:///f:/Thesis/emerging_cse_research_landscape.md) | [emerging_cse_research_gaps.md](file:///f:/Thesis/emerging_cse_research_gaps.md) | [undergrad_thesis_topic_shortlist.md](file:///f:/Thesis/undergrad_thesis_topic_shortlist.md) | [final_thesis_direction.md](file:///f:/Thesis/final_thesis_direction.md)

---

## 1. Best 5 Domains to Investigate Further

Out of the 13+ domains and newly discovered interdisciplinary areas investigated in [expanded_cse_research_landscape.md](file:///f:/Thesis/expanded_cse_research_landscape.md), the following **five domains** offer the highest ratio of **real-world importance, verified 2023–2026 research gaps, open-data accessibility, and two-semester undergraduate feasibility**:

| Rank | Domain & Category | Why It Is a Top-5 Domain for a Bangladeshi CSE Undergrad | Anchor 2023–2026 Papers & Public Benchmarks | GPU Needed? |
|---:|---|---|---|:---:|
| **1** | **Disaster Management, Geospatial Computing & Climate Adaptation (Category L)** | Combines **urgent national relevance to Bangladesh** (all-weather monsoon flood mapping & hydrological forecasting) with compact, gold-standard satellite benchmarks (`Sen1Floods11` is only ~14 GB; `Caravan` is tabular) and high appeal to top US/EU Climate-AI and Earth Observation labs. | Bountos et al. (*Kuro Siwo*, *NeurIPS '24* [L1]); Portalés-Julià et al. (*WorldFloods v2*, *Nature Sci. Rep. '23* [L2]); Zhao et al. (*RSE '24* [L3]); Nearing et al. (*Nature '24* [L5]). | 1 Free T4 GPU |
| **2** | **Cybersecurity: Software Supply-Chain Security & Trusted Provenance (Categories A & J)** | Open-source registry malware (`PyPI`/`npm`) and cryptographic transparency logs (`Sigstore Rekor`) are top-funded global security priorities. All data (`DataDog`, `pypi_malregistry`, `Rekor`) is 100% open on GitHub, and static AST analysis + Dockerized log benchmarking require zero expensive hardware. | Gao et al. (*MalGuard*, *USENIX Security '25* [A1]); Zahan et al. (*SocketAI*, *ICSE '25* [A2]); Newman et al. (*Sigstore*, *CCS '22* [J1]); Merrill et al. (*Speranza*, *CCS '23* [J2]). | Laptop CPU (+ 1 Free T4 for SLM) |
| **3** | **Big Data, Columnar Storage Engines & Embedded Analytics (Category B)** | **The strongest 100% Non-AI / Zero-GPU domain.** Modern single-node analytical engines (`DuckDB`, `Apache Arrow`, `DataFusion`) and columnar layouts (`Parquet v2`, `FastLanes`, `ALP`) produce fast, deterministic systems measurements on a single laptop that directly mirror *VLDB/SIGMOD* papers. | Zeng et al. (*Columnar Eval*, *PVLDB '23* [B1]); Kuschewski et al. (*BtrBlocks*, *SIGMOD '23* [B2]); Afroozeh et al. (*ALP*, *SIGMOD '24* [B4]); Kuiper et al. (*DuckDB*, *PVLDB '25* [B6]). | **NO (100% CPU)** |
| **4** | **Software Engineering: Mutation-Guided Automated Testing & Program Analysis (Category G)** | Directly addresses the **Oracle Inversion** and **Coverage–Mutation Gap** in AI-generated tests using rock-solid open benchmarks (`Defects4J v2.0`, `QuixBugs`, `EvoSuite`, `Pitest`). High prestige for North American/European SE PhD admissions (*ICSE/FSE/ISSTA*). | Wang et al. (*MutGen*, *IEEE TSE '26* [G2]); Dakhel et al. (*MuTAP*, *IST '24* [G1]); Schäfer et al. (*TestPilot*, *IEEE TSE '24* [G3]); Reyes et al. (*BUMP*, *SANER '24* [G5]). | Laptop CPU + 1 Free T4 |
| **5** | **AI for Agriculture (Lab-to-Field Vision) & Public-Health Epidemiology (Categories C, E & M2)** | Both subfields just received landmark *Nature Scientific Data* benchmarks (`PlantSeg 2025` pixel lesion masks [C3] and `OpenDengue 2024` + Bangladesh 64-district DGHS series [E1, E2]), enabling rigorous causal/physics-constrained modeling of problems affecting millions of citizens in Bangladesh. | Wei et al. (*PlantSeg*, *Nature Sci. Data '25* [C3]); Moupojou et al. (*FieldPlant*, *IEEE Access '23* [C1]); Clarke et al. (*OpenDengue*, *Nature Sci. Data '24* [E1]); Hossain et al. (*PLOS NTD '24* [E2]). | 1 Free T4 (or CPU for Dengue) |

---

## 2. The Strongest 3 Thesis Topics Across All Explored Areas

To ensure you have the best choice regardless of whether you prefer **Interdisciplinary Societal/Climate Computing**, **Cybersecurity & Program Analysis**, or **Pure Non-AI Database/Storage Systems**, here are the **top 3 finalists** from [expanded_cse_thesis_shortlist.md](file:///f:/Thesis/expanded_cse_thesis_shortlist.md):

```mermaid
flowchart TD
    Top3["Strongest 3 Thesis Topics Across Expanded Domains"] --> F1["Finalist #1 (Score: 9.48/10 — Interdisciplinary & Climate Flagship)\nTopic 1: Optical-to-SAR Cross-Modal Distillation & HAND\nTopographic Regularization for Monsoon Flood Mapping"]
    Top3 --> F2["Finalist #2 (Score: 9.43/10 — Cybersecurity & SE Flagship)\nTopic 2: De-Obfuscated Entry-to-Sink Slicing & Adversarial\nPrompt-Injection Auditing for Malicious Packages (PyPI/npm)"]
    Top3 --> F3["Finalist #3 (Score: 9.38/10 — 100% Non-AI / Zero-GPU Systems Flagship)\nTopic 3: Workload-Adaptive Parquet Layout Optimization &\nSub-Row-Group Pushdown under RAM Caps in DuckDB & Arrow"]
```

### Finalist #1: *Seeing Through the Monsoon: Topography-Guided Cross-Modal Knowledge Distillation (`Sentinel-2` Optical $\rightarrow$ `Sentinel-1` SAR) for All-Weather Flood Inundation Mapping* (Topic 1 — Score: 9.48 / 10)
* **Why It Is #1 for Interdisciplinary & Global/National Impact:** Solves the critical failure mode of satellite disaster response in Bangladesh: optical satellites (`Sentinel-2`) are $80\%\text{--}100\%$ blinded by monsoon clouds during peak flooding, while radar (`Sentinel-1` SAR) penetrates clouds but suffers from radar shadows and speckle false alarms. By using co-registered `Sentinel-2` optical + `Sentinel-1` SAR + `Copernicus DEM HAND` during training as a **Privileged Teacher** to distill cloud-free water boundaries into an **All-Weather SAR + `HAND` Student** (and linking predictions to `OSMnx` road network disruption in Sylhet/Feni), this thesis combines deep methodological novelty with immediate humanitarian value.

### Finalist #2: *De-Obfuscated Install-to-Sink Program Slicing and Adversarial Prompt-Injection Auditing for Malicious Package Detection in Open-Source Registries (`PyPI` and `npm`)* (Topic 2 — Score: 9.43 / 10)
* **Why It Is #1 for Cybersecurity & Software Engineering:** Directly extends two landmark 2025 papers—`MalGuard` (*USENIX Security '25* [A1]) and `SocketAI` (*ICSE '25* [A2])—by exposing and fixing their two biggest blind spots: (1) static call-graph evasion via trivial `Base64`/`hex`/`zlib`/`chr` string obfuscation (`pypi_malregistry` [A3]), and (2) **in-code indirect prompt injection** (where malicious packages inject benign-sounding developer comments or variable names to trick LLM analyzers). 100% safe static AST analysis on public GitHub archives (`DataDog`, `pypi_malregistry`).

### Finalist #3: *Memory-Bounded Columnar Analytics on Commodity Hardware: Workload-Adaptive Parquet Physical Layout Optimization and Sub-Row-Group Predicate Pushdown in DuckDB and Apache Arrow* (Topic 3 — Score: 9.38 / 10)
* **Why It Is #1 for Pure Non-AI Systems & Zero-GPU Execution:** Directly builds on CMU (`Pavlo`, *PVLDB '23* [B1]) and CWI (`Boncz`/`Mühleisen`, *PVLDB '23–'25* [B3, B4, B6]) columnar database research. Requires **zero GPUs**, executes 100% deterministically inside memory-capped Docker containers (`512 MB` to `4 GB`) on any laptop using `DuckDB`, `PyArrow`, `ClickBench`, `TPC-H`, and `Public BI`, and investigates how Z-order multi-column clustering, `PageIndex` sub-row-group skipping, and Knapsack-budgeted Split-Block Bloom Filters eliminate I/O read amplification and OOM crashes.

### Quick-Selector Guide: Which of the Top 3 Should You Pick?
* **Choose Finalist #1 (Topic 1 — Monsoon Flood SAR Distillation)** if you want the **best overall combination of real-world Bangladesh impact, climate/geospatial AI novelty, visual thesis defence impact, and interdisciplinary scholarship appeal** (Fulbright, Erasmus, Climate/Vision PhD labs).
* **Choose Finalist #2 (Topic 2 — Supply-Chain Malware Slicing & Adversarial Audit)** if you want to specialize in **Cybersecurity, Program Analysis, or Software Engineering** and target security/SE PhD labs (*USENIX Security / ICSE / CCS*).
* **Choose Finalist #3 (Topic 3 — `DuckDB`/`Parquet` Columnar Systems)** if you want a **100% Non-AI, Zero-GPU, hardcore Computer Systems & Database Engineering thesis** targeting *VLDB/SIGMOD* database/systems labs. *(Note: If you want an ultra-fast, high-impact Bangladesh public-health thesis that also trains in <2 minutes on CPU, **Topic 6: 64-District Dengue Spatiotemporal GNN** is your best epidemiological runner-up).*

---

## 3. Best Overall Topic Recommendation (Section 11 Deep Justification)

If you want the **single strongest overall thesis topic** from this expanded investigation—balancing **urgent real-world impact for Bangladesh, indisputable methodological novelty, compact open data, clear baselines, and high publication & graduate-school value**—we recommend **Topic 1**:

> ### **Best Overall Topic:** *Seeing Through the Monsoon: Topography-Guided Cross-Modal Knowledge Distillation from Optical (`Sentinel-2`) to Radar (`Sentinel-1` SAR) Satellite Imagery for All-Weather Flood Inundation Mapping*

Below are the **7 mandatory justifications** required by Section 11:

### 3.1 Why This Topic Stands Out
Most undergraduate theses either work on a toy dataset disconnected from reality (like studio leaves in `PlantVillage`) or attempt an unfeasible deployment project without a scientific hypothesis. This topic stands out because it solves a **life-or-death computational bottleneck in Bangladesh**—mapping monsoon flood inundation when $80\%\text{--}100\%$ cloud cover blinds optical satellites—using a clean, mathematically principled machine learning paradigm (**Learning Using Privileged Information / Cross-Modal Knowledge Distillation + Physics-Informed Topographic Constraints**) on a standardized 14 GB international benchmark (`Sen1Floods11`). Every professor on a thesis defence committee in Bangladesh or a PhD admissions committee at MIT, Stanford, ETH Zurich, or Cambridge immediately understands why optical satellites fail during monsoons and why teaching a cloud-penetrating radar (`Sentinel-1` SAR) student network using a cloud-free optical (`Sentinel-2`) teacher + hydrological terrain (`HAND`) prior is both clever and high-impact.

### 3.2 What Makes It Novel
Existing satellite flood mapping papers fall into two flawed camps:
1. **SAR-Only models** (`Sen1Floods11` / `Kuro Siwo` baselines [L1]) that train only on `Sentinel-1` (`VV`, `VH`) backscatter and suffer heavy false positives on radar shadows, wet soil, and flat paved surfaces, and false negatives on flooded vegetation.
2. **Naive Multimodal Fusion models** (Zhao et al., *RSE '24* [L3]) that concatenate `Sentinel-1` + `Sentinel-2` at both training and test time—which works in paper benchmarks on cloud-free days, **but fails completely during real monsoons when `Sentinel-2` is 100% cloudy**.

Your thesis introduces a **three-part methodological novelty**:
1. **Privileged Cross-Modal Feature & Logit Distillation (`S1 + S2 + HAND` Teacher $\rightarrow$ `S1 + HAND` Student):** Exploiting the fact that historical training archives (`Sen1Floods11`) have co-registered cloud-free `Sentinel-2` (`NDWI`, `MNDWI`, `SWIR`) and `Sentinel-1` SAR chips, you train a privileged multimodal teacher and distill its multi-scale spatial feature representations and class logits into a lightweight student that requires **only `Sentinel-1` SAR + static `DEM` at inference time**.
2. **Differentiable Hydrological `HAND` & Drainage-Consistency Loss:** Using `Copernicus GLO-30 DEM` and **Height Above Nearest Drainage (`HAND`)**, you penalize radar-shadow false alarms on steep slopes and penalize physically impossible predictions where higher-elevation pixels are labeled flooded while lower-elevation connected drainage pixels are labeled dry.
3. **End-to-End Disaster Actionability via `OSMnx` Road Graph Overlay:** Rather than stopping at pixel IoU, you overlay the predicted $10\text{ m}$ SAR flood rasters onto `OpenStreetMap` road networks (`OSMnx` [E12, L6]) for a real Bangladesh monsoon flood case study (2022 Sylhet or 2024 Feni flood) to measure how accurately the distilled model identifies severed road links and isolated emergency shelters.

### 3.3 Why It Is More Than a Software Project
A software project builds a web dashboard displaying existing flood maps. This thesis is a **rigorous scientific investigation** with three falsifiable hypotheses, controlled ablation experiments (isolating the exact $\Delta\text{IoU}_{\text{flood}}$ gain from (a) `HAND` topographic inputs, (b) spatial feature distillation, (c) logit distillation, and (d) hydrological drainage regularization), strict **out-of-distribution geographic generalization tests** (evaluating on completely held-out flood basins in `Sen1Floods11` such as `Mekong`, `Bolivia`, and `Somalia`), and non-parametric statistical significance testing (Wilcoxon signed-rank test and paired bootstrap 95% confidence intervals).

### 3.4 Why It Is Feasible Within Two Semesters
* **Compact, Pre-Aligned Public Data (~14 GB Total):** Unlike raw satellite archives that require terabytes of storage, **`Sen1Floods11`** (`https://github.com/cloudtostreet/Sen1Floods11`) provides **4,831 pre-cropped, co-registered $512\times 512$ $10\text{ m}$ GeoTIFF patches** containing both `Sentinel-1` and `Sentinel-2` bands and expert flood masks (`~14 GB` total).
* **Fast Single-GPU Training (~45–90 Minutes per Model):** Training a `SegFormer-B0` or `MobileNetV3-UNet` / `ResNet34-UNet` on 4,831 $512\times 512$ chips takes **less than 90 minutes on a single free Google Colab T4 or Kaggle T4$\times$2 GPU**. You can run 20+ full ablation experiments in two weeks!
* **Zero Hardware Cost & Zero Human-Subject IRB Delay:** Everything is 100% open-access (`CC-BY 4.0`) and runs in Python (`PyTorch`, `segmentation_models_pytorch`, `rasterio`, `osmnx`).

### 3.5 What the Minimum Publishable Outcome Looks Like
Even at the end of **Semester 1 (Pre-Defence)**—or if the `OSMnx` road-network extension is kept brief—a complete empirical study on `Sen1Floods11` showing:
1. Quantitative cross-basin tables comparing `Otsu` SAR thresholding, SAR-Only U-Net/`SegFormer`, `SAR + HAND`, Privileged `S1+S2+HAND` Teacher, and your **Cross-Modally Distilled + `HAND`-Regularized `S1+HAND` Student** across held-out geographic flood events (`IoU_flood`, Macro-F1, Commission Error, Omission Error, Hydrological Violation Rate);
2. Paired Wilcoxon $p$-values and bootstrap confidence intervals; and
3. Visual error-map comparisons demonstrating suppression of radar-shadow false positives and recovery of flooded vegetation
constitutes a **complete, self-contained paper ready for submission to *IEEE Geoscience and Remote Sensing Letters (GRSL)*, *IEEE JSTARS*, *IGARSS*, or *ACM COMPASS***.

### 3.6 What Could Go Wrong and How to Recover (Concrete Risk Recovery Matrix)

| Potential Failure Mode | Early Warning Sign | Concrete Recovery / Pivot Action |
|---|---|---|
| **Risk 1: Cross-modal feature distillation (`L2` between S2 Teacher and S1 Student) is noisy because S1 speckle differs structurally from S2 optical texture.** | Student `IoU_flood` with intermediate feature L2 matching is no better than logit-only KD. | Replace raw L2 feature matching with **(a) Masked Flood-Region Cosine Affinity / Contrastive Relational Distillation** (aligning pairwise pixel similarity matrices only on high-confidence teacher pixels) and **(b) Teacher-Guided Spatial Attention Distillation + Logit KD**. |
| **Risk 2: Fetching `HAND` (Height Above Nearest Drainage) for all 4,831 chips via Google Earth Engine takes longer than expected.** | GEE batch export quotas throttle downloads during Week 3. | Compute **Local Relative Elevation Above Minimum (`REAM` / local drainage percentile within $k\times k$ windows)** and **Slope ($\nabla E$)** directly from the `Copernicus GLO-30` / `SRTM` elevation tiles in Python (`scipy.ndimage` / `richdem`) in **under 5 minutes offline**! |
| **Risk 3: Null-Hypothesis Outcome — Adding `DEM/HAND` topography provides $+6\%$ IoU while S2$\rightarrow$S1 distillation adds $+1.5\%$ IoU.** | Topographic prior dominates the accuracy gain over cross-modal distillation. | **Embrace the finding!** Frame the paper as a rigorous **Ablation & Attribution Study**: *"Topography vs. Cross-Modal Distillation in All-Weather SAR Flood Mapping: Where Do the Gains Actually Come From?"*—which reviewers at *Remote Sensing of Environment* and *IEEE GRSL* value highly. |

---

## 4. Concrete First Four Weeks Plan (Weeks 1–4 Kickoff Roadmap)

Regardless of whether you start with **Topic 1 (Monsoon Flood SAR Distillation)**, **Topic 2 (Supply-Chain Malware Slicing)**, or **Topic 3 (`DuckDB`/`Parquet` Columnar Analytics)**, follow this exact **4-week execution schedule** to lock in your baseline before Week 5:

### Week 1: Environment Setup, Literature Matrix & Data Acquisition
* **Days 1–2 (Core Paper Deep-Read):** Read the 5 anchor papers for your chosen finalist (for Topic 1: `Sen1Floods11`, `Kuro Siwo` [L1], `WorldFloods v2` [L2], `Zhao et al. RSE '24` [L3], and `Mitropoulos IJDRR '25` [L6]; for Topic 2: `MalGuard` [A1], `SocketAI` [A2], `Guo et al. ASE '23` [A3], `Vu et al. ICSE '23` [A4]; for Topic 3: `Zeng et al. PVLDB '23` [B1], `ALP SIGMOD '24` [B4], `Kuiper et al. PVLDB '25` [B6]).
* **Days 3–5 (Dataset Download & Verification):**
  * *For Topic 1:* Clone `https://github.com/cloudtostreet/Sen1Floods11`, download the `v1.1` `hand_labeled` (446 chips: `S1Hand`, `S2Hand`, `LabelHand`) split first (**<1.5 GB!**) to verify your pipeline immediately, then stage the `weakly_labeled` split.
  * *For Topic 2:* Clone `https://github.com/DataDog/malicious-software-packages-dataset` and `https://github.com/lxyeternal/pypi_malregistry` into an isolated data folder (strictly read-only archive parsing).
  * *For Topic 3:* Install `duckdb` (`v1.1+`) and `pyarrow` (`v17+`), run `CALL dbgen(sf=10)` in `DuckDB` to generate `TPC-H`, and download `ClickBench` `hits.parquet`.
* **Days 6–7 (Data Sanity Script):** Write `scripts/01_verify_dataset.py` to inspect tensor shapes, CRS/projection metadata, missing-pixel masks (`-9999` / `255` ignore index in `Sen1Floods11`), and class balance. **Deliverable:** 1-page dataset summary table.

### Week 2: End-to-End Baseline Pipeline & Evaluation Harness
* **Days 1–3 (Evaluation Metrics Harness):** Write `src/evaluate.py` implementing the exact primary metrics (`IoU_flood`, Macro-F1, Omission/Commission Error,ECE, and paired bootstrap CI for Topic 1; `PR-AUC`, `FPR@95%TPR`, and `ASR%` for Topic 2; `p50/p95 Latency`, `Physical Bytes Read`, and `Peak RSS` for Topic 3). **Rule:** Lock the evaluation script first so every baseline and proposed model is judged by identical code.
* **Days 4–7 (First Working Baselines):**
  * *For Topic 1:* Run Baseline 1 (`Otsu` SAR backscatter thresholding) and Baseline 2 (SAR-Only `ResNet-34 U-Net` via `segmentation_models_pytorch`) on the `Sen1Floods11` `hand_labeled` train/val/test splits (`Bolivia` + held-out geographic test set).
  * *For Topic 2:* Run `Bandit4Mal` and DataDog `GuardDog` on 500 malicious and 500 benign install-heavy PyPI packages to measure baseline False Positive Rate.
  * *For Topic 3:* Run the 43 `ClickBench` queries on default `Parquet` (`1M` row group, `SNAPPY`) inside Docker (`--memory=1g` and `--memory=2g`) to record baseline OOMs and I/O amplification.
* **Deliverable:** First working baseline numbers recorded in `results/week2_baselines.csv`.

### Week 3: Privileged / Structural Feature Extraction & Upper-Bound Diagnostics
* **Days 1–4:**
  * *For Topic 1:* Extract `Copernicus GLO-30 DEM` elevation, slope, and `HAND` / `REAM` channels for the `Sen1Floods11` chips and train the **Privileged Multimodal Teacher (`S1 + S2 + NDWI/MNDWI + HAND`)** to establish the cloud-free upper-bound $\text{IoU}_{\text{flood}}$.
  * *For Topic 2:* Build the Python `ast` Constant-Folder (`Base64`/`hex`/`zlib`/`chr` unroller) and Entry-to-Sink Slicer (`setup.py` $\rightarrow$ network/OS sinks).
  * *For Topic 3:* Implement vectorized Z-Order (Morton code) multi-column sorting and `PageIndex` (`ColumnIndex`/`OffsetIndex`) Parquet rewriting.
* **Days 5–7:** Verify the gap quantitatively (e.g., showing that the Privileged `S1+S2+HAND` Teacher beats SAR-Only `S1` by $>12\%$ $\text{IoU}_{\text{flood}}$ on `Sen1Floods11`, proving the exact supervision gap available for distillation!).

### Week 4: Pilot Method Prototype & Thesis Proposal Lock-In
* **Days 1–4:** Run a pilot experiment of your core contribution (for Topic 1: first Logit + Feature Distillation run from `S1+S2+HAND` Teacher to `S1+HAND` Student; for Topic 2: first de-obfuscated slice + `LightGBM` & adversarial comment injection test; for Topic 3: first Z-Order + Split-Block Bloom Filter benchmark).
* **Days 5–7 (Proposal Document):** Draft your formal **10-page Undergraduate Thesis Proposal** containing: (1) Problem Statement & Motivation, (2) 2022–2026 Literature Review Table, (3) Formal Research Questions (RQ1–RQ3) & Hypotheses (H1–H3), (4) System Architecture Diagram, (5) Preliminary Week 2–4 Pilot Results Table proving feasibility, and (6) Two-Semester Gantt Chart.

---

## 5. Topics to Avoid: Saturated, Infeasible, or Low-Novelty Traps Discovered During the Search

When finalizing your proposal with your supervisor, **strictly avoid** the following seven common traps across Categories A–M:

1. **The "99% Accuracy on `PlantVillage`" Trap (Category C — Saturated & Scientifically Invalid):**
   * *Why to avoid:* Noyan [C4] proved that `PlantVillage` can be classified with 49% accuracy using only 8 background pixels, and models trained on it collapse to $<38\%$ on real field datasets (`FieldPlant` [C1]). Unless you specifically study **lab-to-field shortcut disentanglement using `PlantSeg` lesion masks (Topic 4)**, avoid generic leaf disease classification.
2. **The "Blockchain for University Certificates / Land Registry / E-Voting" Trap (Category J — Saturated & Architecturally Flawed):**
   * *Why to avoid:* Hundreds of undergraduate theses write a basic Solidity CRUD smart contract and claim "decentralized security." Systems and security reviewers reject these immediately because single-issuer institutional registries do not need Byzantine consensus and leak linkable metadata. If you work in Category J, **benchmark Privacy-Preserving Merkle Transparency Logs (`Sigstore Rekor` + `SD-JWT`) *against* blockchains (Topic 7)**.
3. **The "Small Local Hospital Clinical Diagnosis ($N < 500$)" Trap (Category E — Ethically & Statistically Unsafe):**
   * *Why to avoid:* Collecting 200 X-rays or patient records from a local clinic without formal clinical trial registration, multi-center external validation, and IRB oversight violates medical AI standards and leads to severe patient-level leakage. Instead, work on **population-level public-health epidemiology (`OpenDengue` 64-district Bangladesh forecasting — Topic 6)**, which uses 100% open aggregate surveillance data and has zero clinical/IRB risk.
4. **The "Generic YOLOv8 / YOLOv11 on a Custom Scraped Dataset" Trap (Categories C, E, K — Methodological Repetition):**
   * *Why to avoid:* Training off-the-shelf YOLO variants on 1,000 scraped images of potholes, trash, or traffic vehicles and reporting `mAP@50` is a class project, not a research thesis.
5. **The "Live Social-Media Scraper Without an Offline Benchmark" Trap (Categories E & M3 — High Execution Risk):**
   * *Why to avoid:* Theses that depend entirely on scraping Facebook, TikTok, or X/Twitter APIs frequently fail in Semester 2 when platforms block scrapers or change DOM layouts. Always anchor misinformation or retrieval research on **permanent public benchmarks (`AVeriTeC` [E5], `MIRACL` [H1], `NoMIRACL` [H2])**.
6. **The "Custom Multi-Sensor Hardware Drone / Agricultural Robot Fabrication" Trap (Categories C & K — Hardware Delay Trap):**
   * *Why to avoid:* Sourcing LiDAR/multispectral UAV payloads in Bangladesh costs $>\$1,500$ and stalls on flight permissions and mechanical repairs, leaving only 2 weeks at the end of Semester 2 for trivial data analysis.
7. **The "Wrapper Around Commercial OpenAI / Gemini APIs" Trap (All Categories — Zero Reproducibility & High Cost):**
   * *Why to avoid:* Relying on closed-source commercial APIs makes your thesis non-reproducible when API versions deprecate, drains personal funds, and hides internal model logits/saliency needed for scientific evaluation. Use **open-weights models (`Qwen2.5-Coder-7B`, `BGE-M3`, `SegFormer`, `DeBERTa`) or 100% CPU systems tools (`DuckDB`, `eBPF`, `Sigstore Rekor`, `Defects4J`)**.

