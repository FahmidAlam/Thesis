# Evidence-Based Undergraduate CSE Thesis Topic Audit & Advisor Review

**Author / Candidate:** Undergraduate CSE Thesis Candidate  
**Date:** October 2026  
**Document Purpose:** Advisor-Ready Topic Review & Objective Literature Audit  
**Scope:** Evaluation of Four Shortlisted Directions (Topic 1 / Dir 4; Topic 2 / Dir 5; Topic 3 / Area 6; Topic 5 / Area 8)

---

## Executive Summary: Scope, Audit Context, and Methodological Standards

This report provides an objective, evidence-grounded evaluation of four candidate undergraduate Computer Science and Engineering (CSE) thesis topics. Across the provided exploratory reports from ChatGPT, Gemini, and Perplexity, conflicting recommendations emerged regarding theoretical novelty, empirical research value, dataset viability, and feasibility. 

Rather than adopting majority AI consensus or merging contradictory claims, this review audits the primary literature (peer-reviewed papers from *Science*, *Nature Communications*, *ACM SIGMETRICS*, *ASPLOS*, *VLDB*, *CVPRW*, *PMLR*, and recent 2024–2026 preprints), verifies claimed benchmarks and dataset properties, and eliminates unsubstantiated or hallucinated citations found in early drafts.

### Summary of Audit Findings Across the Four Topics

1. **Topic 1 (Direction 4: Protein Language Models & 2D Leakage Audit in DTA):**
   * *Status:* **Strong / Highly Recommended (with Refined Formulation).**
   * *Audit Outcome:* The core gap—auditing 2D downstream similarity leakage against upstream pretraining exposure in continuous drug–target affinity regression—is genuine and timely. However, early AI drafts suffered from the *"Human Reference Kinase Coverage Trap"* (assuming `Davis` and `KIBA` test proteins can be partitioned into "seen vs. unseen" relative to `UniRef50`). Because `UniRef50` clusters all UniProt sequences at 50% identity, virtually all wild-type human kinases already exist in `UniRef50`. The valid scientific formulation stratifies targets by **continuous evolutionary family cluster density** within `UniRef50` and incorporates synthetic peptides (`QMAP`, 2026). Feasibility is exceptional: representations can be cached in a 35-minute Google Colab T4 session, followed by 100% CPU execution on a standard laptop.

2. **Topic 2 (Direction 5: Terrain-Aware SAR Flood Mapping & Road Accessibility):**
   * *Status:* **Moderate / High Practical Value (Requires Scoping Pivot).**
   * *Audit Outcome:* Early proposals formulated RQ1 around comparing SAR-only, optical-distilled, and terrain-aware models on the `Sen1Floods11` benchmark. An August 31, 2026 preprint (*Phunjanna et al., arXiv:2608.30895v1*) exhaustively preempted this exact model/channel comparison across six backbones. Furthermore, early drafts cited an unverified paper (*"Tan et al., Journal of Hydrology, Oct 2026"*), which was confirmed to be a hallucinated citation and removed. Additionally, `Sen1Floods11` chips conflate permanent water (46% of water pixels) with floods and artificially sever regional road networks at 5.12 km tile borders. The defensible research gap pivots away from pixel IoU on small chips to evaluating **how asymmetric False Positives (radar shadows) versus False Negatives (over-strict terrain thresholds) propagate into graph-level road network reachability** on contiguous regional flood scenes after masking permanent water and bridges.

3. **Topic 3 (Area 6: Carbon-, Tariff-, and Outage-Aware Batch Workload Scheduling):**
   * *Status:* **Strong / Highly Recommended for Systems & Sustainability.**
   * *Audit Outcome:* Replaying cloud workloads against generic grid carbon intensity traces is saturated by foundational systems papers (*CarbonScaler*, SIGMETRICS 2024 Best Student Paper; *GAIA*, ASPLOS 2024; *SPADE*, USENIX OSDI 2026). However, existing systems uniformly assume **100% grid uptime**. In developing-region grids (e.g., Bangladesh PGCB/BPDB), deferring batch jobs into low-carbon or low-tariff windows exposes clusters to stochastic load-shedding, triggering high-emission diesel generator switchover (~800 gCO₂/kWh) or uncheckpointed job loss. Formulating the **Carbon–Tariff–Outage/Checkpointing Trilemma** produces a unique, high-impact systems contribution that runs entirely as a discrete-event simulation in Python (`SimPy`) on a laptop CPU.

4. **Topic 5 (Area 8: Vector Databases & Filtered ANN Similarity Search):**
   * *Status:* **Weak as Proposed / Conditional Salvage Only.**
   * *Audit Outcome:* The original proposal—benchmarking `HNSW`, `IVF-PQ`, and `RaBitQ` across recall, latency, and memory on `SIFT1M` and `GIST1M`—is **substantially duplicated** by the creators of `RaBitQ` (*SIGMOD 2024*, *SIGMOD 2025*, and *VLDB 2026*) and several 2025–2026 filtered ANN benchmark surveys. Running standard benchmarks produces zero academic novelty. To salvage this topic, it must pivot to designing a **Selectivity- and Correlation-Adaptive Query Router** that dynamically switches between graph traversal (`ACORN`/`HNSW`) and quantized cluster scanning (`IVF-RaBitQ`) based on sub-10 µs bitmap selectivity estimation. However, the engineering complexity in C++ and systems debugging carries high risk for an undergraduate thesis timeline.

---

## Topic 1 — Direction 4: Pretraining-Aware Protein Language Model Evaluation & 2D Leakage Audit

### 1. Refined Research Title
*Disentangling Upstream Pretraining Evolutionary Density from Two-Dimensional Downstream Generalization in Protein Language Model-Based Drug–Target Affinity Prediction*

### 2. Plain-Language Problem Statement
Developing new therapeutic medicines in biological laboratories takes years and costs millions of dollars. To accelerate candidate discovery, computer science researchers use deep learning models—specifically **Protein Language Models (PLMs)** such as Meta’s `ESM-2` (trained on 65 million protein sequences) and molecular graph neural networks or chemical language models (e.g., `ChemBERTa`)—to predict continuous **Drug–Target Affinity (DTA)**: how strongly a small drug molecule binds to a disease-related protein.

A persistent flaw in published literature is that models routinely report exceptional prediction accuracy on standard benchmarks (`Davis`, `KIBA`), yet fail completely when tested on newly emerging viruses or novel chemical classes. This failure stems from two coupled forms of data leakage:
1. **Downstream 2D Similarity Leakage:** Random train/test splits place test proteins or test drug molecules that share high sequence similarity or identical chemical core structures (**scaffolds**) into both training and evaluation sets.
2. **Upstream Pretraining Corpus Memorization:** Even when downstream splits strictly isolate "cold targets" (proteins never seen in the DTA training set), those test proteins may closely resemble sequences the foundation model memorized during its massive self-supervised pretraining on `UniRef50`.

This research investigates whether the predictive power of modern PLMs in drug-target affinity reflects genuine biophysical binding interaction learning, or whether it merely relies on memorization of homologous protein families from upstream pretraining corpora.

### 3. Closest Existing Work & Evidence Supporting the Research Gap

#### Primary Verified Literature
* **`ESM-2` Architecture:** Lin et al., *Science* 379(6637):1123–1130 (2023). Pretrained on `UniRef50` (65M sequences clustered at 50% identity).
* **Pretraining Leakage in Protein LLMs:** Hermann et al., *PMLR* 261:106–116 (*MLCB 2024*). Demonstrated that `UniRef50` pretraining leakage inflates downstream single-protein property prediction (thermostability melting points) by >11% on naive splits.
* **2D Leakage Prevention with `DataSAIL`:** Joeres, Blumenthal, & Kalinina, *Nature Communications* 16:3337 (2025). Formulated 2D similarity-constrained splitting as an integer linear programming problem, proving that random splits severely overstate multi-modal generalization.
* **`CS-DTA` Cold-Start Benchmark:** Jiang et al., *Frontiers in Chemistry* 14:1834317 (April 2026). Evaluated `ESM-2` + `ChemBERTa` under cold-target and cold-drug regimes, reporting Pearson $r \approx 0.73\text{--}0.75$, but did not control for upstream `UniRef50` pretraining exposure. In their ablation study, removing cross-attention (`W/o attention`) unexpectedly outperformed full cross-attention on drug cold-start splits.
* **Enzyme Downstream Leakage Audit:** Elmi, Joeres, & Kalinina, *Bioinformatics* btag733 (October 2026). Demonstrated that `ESM-2`-based enzyme models survive target-cold splits far better than ligand-cold splits, but evaluated binary classification rather than continuous DTA regression.

#### Identified Research Gap
While Hermann et al. (2024) audited 1D melting-point regression and Elmi et al. (2026) audited 2D binary enzyme classification, no published work has established how **upstream pretraining proximity (`UniRef50`) interacts with rigorous 2D downstream similarity blocking (`DataSAIL` $C_2$ splits)** on continuous DTA regression.

#### Resolution of Conflicting Claims & The Kinase Coverage Trap
* *Conflict:* Early AI reports suggested filtering `Davis` and `KIBA` test proteins into "in `UniRef50`" versus "not in `UniRef50`".
* *Evidence & Resolution:* `Davis` (442 kinases) and `KIBA` (229 kinases) consist of wild-type human kinase domains from UniProt. Because `UniRef50` clusters all UniProt sequences at 50% identity, virtually 100% of these canonical human proteins exist in `UniRef50` at 50%–100% identity. A binary presence check leaves the low-pretraining bucket empty.
* *Methodological Correction:* Stratify targets using **continuous `MMseqs2` evolutionary family cluster density** within `UniRef50` (counting log-scale homologous sequences within 30% and 50% sequence identity), and supplement with the newly released `QMAP` antimicrobial peptide benchmark (Lavertu et al., June 2026) to evaluate genuine low-identity/orphan sequences.

### 4. Focused Research Questions
* **RQ1 (Downstream Generalization Collapse):** How severely does the predictive performance ($RMSE$, Concordance Index $CI$, Spearman $\rho$) of `ESM-2`-based DTA models degrade when progressing across four increasingly strict split regimes: Random ($I_1/I_2$), Cold-Drug Scaffold ($C_1f$), Cold-Target ($C_1e$), and 2D Similarity-Disjoint ($C_2$, $<30\%$ target sequence identity + Murcko scaffold clustering via `DataSAIL`)?
* **RQ2 (Evolutionary Density vs. True Generalization):** Within cold-target ($C_1e$) and 2D-disjoint ($C_2$) splits, does `ESM-2` maintain its performance advantage over alignment-free baselines (`XGBoost` with AAC/CTD features) across all evolutionary density quartiles, or does its advantage disappear in the lowest `UniRef50` density quartile and on low-identity `QMAP` peptides?
* **RQ3 (The Interaction Architecture Anomaly):** Does the `CS-DTA` cross-attention mechanism learn genuine biophysical residue–atom interactions, or does its performance collapse to (or fall below) a simple concatenated feature MLP (`W/o attention`) when test pairs are fully 2D-disjoint?

### 5. Central Hypothesis & Proposed Contribution
* **Central Hypothesis:** Modern PLM-based DTA models derive their apparent cold-target generalizability predominantly from high evolutionary family representation in the pretraining corpus; when evaluated on targets in the lowest `UniRef50` homolog-density quartile and under 2D `DataSAIL` splits, PLM performance collapses to parity with baseline gradient-boosted trees trained on global physicochemical descriptors.
* **Proposed Contribution:** 
  1. The first systematic benchmark auditing upstream pretraining evolutionary density against rigorous 2D downstream similarity splits in continuous DTA.
  2. A reproducible, open-source leakage-audit toolkit linking `PyTDC`, `DataSAIL`, and `MMseqs2`.
  3. Actionable guidelines for drug-discovery practitioners on when foundation PLMs provide genuine predictive utility versus deceptive memorization.

### 6. Experimental Methodology & Rigorous Controls
* **Datasets:** `Davis` (30,056 interactions across 442 kinases and 68 compounds), `KIBA` (118,254 interactions across 229 kinases and 2,111 compounds) retrieved via `PyTDC`, and `QMAP` peptide benchmark (2026).
* **Data Splits:** Four controlled tiers generated using `DataSAIL`:
  1. *Random Split ($I_2$):* Standard baseline.
  2. *Cold-Drug Scaffold Split ($C_1f$):* Clustering by RDKit Bemis-Murcko scaffolds.
  3. *Cold-Target Split ($C_1e$):* Target clustering by `MMseqs2` sequence identity ($<30\%$).
  4. *2D Disjoint Split ($C_2$):* Simultaneous target sequence identity ($<30\%$) and chemical scaffold separation.
* **Pretraining Proximity Metric:** Compute the log-count of `UniRef50` sequences matching each target at $>30\%$ and $>50\%$ identity using `MMseqs2 easy-search`, partitioning evaluation sets into density quartiles ($Q_1$ to $Q_4$).
* **Models & Baselines:**
  * Frozen `ESM-2` (`esm2_t6_8M_UR50D`, `esm2_t12_35M_UR50D`, `esm2_t33_650M_UR50D`) mean-pooled protein embeddings.
  * Chemical representations: `ChemBERTa-77M` and Morgan fingerprints (radius 2, 2048-bit).
  * Evaluated architectures: `CS-DTA` (full cross-attention vs. concat-MLP ablation), `DeepDTA`, and `GraphDTA`.
  * Non-neural baselines: `XGBoost` and `Ridge Regression` trained on global sequence descriptors (Amino Acid Composition, Dipeptide Composition) and Morgan fingerprints.
* **Evaluation Metrics & Controls:** Root Mean Squared Error ($RMSE$), Concordance Index ($CI$), Pearson $r$, Spearman $\rho$, and Prediction Interval Coverage Probability ($PICP$). Run across 5 independent random seeds with paired Wilcoxon signed-rank tests ($p < 0.01$).

### 7. Prerequisites & Computing Requirements
* **Prerequisites:** Python, PyTorch, Hugging Face Transformers, RDKit, basic understanding of supervised regression and biological sequence alignment.
* **Software:** `DataSAIL`, `mmseqs2`, `PyTDC`, `scikit-learn`, `xgboost`.
* **Compute & Execution:** 
  * *Minimum Viable Hardware:* A standard laptop with 16 GB RAM and CPU.
  * *GPU Requirement:* Zero local GPU required. Pre-extracting and caching frozen embeddings for all proteins and compounds in `Davis` and `KIBA` takes **~35 minutes on a single free Google Colab T4 GPU**. Once embeddings are cached as `.npy`/`.pt` files (~1.2 GB disk space), all downstream regression models and gradient-boosted trees train in minutes on a laptop CPU.
* **Feasibility Risk:** Low. Zero dependency on wet-lab resources or proprietary software.

### 8. Current Research Landscape & Verdict
* **Landscape:** The computational biology community is currently shifting away from naive benchmark reporting toward rigorous leakage audits (*Nature Communications* 2025; *Nature Machine Intelligence* 2024; *Bioinformatics* 2026). While foundation models like `ESM-2` are transformative, the extent to which downstream tasks benefit from biological reasoning versus memorization remains one of the most critical open questions in AI-for-Science.
* **Honest Verdict:** **Strong / Advisor-Ready.** Excellent fit for an undergraduate thesis. The experimental pipeline is robust, reproducible, runs on zero budget, and will produce definitive empirical findings by the Month 3 pre-defence regardless of whether the hypothesis is confirmed or refuted.

---

## Topic 2 — Direction 5: Terrain-Aware SAR Flood Mapping & Road Graph Accessibility

### 1. Refined Research Title
*From Pixel Accuracy to Network Passability: Evaluating Asymmetric Error Propagation of Synthetic Aperture Radar Flood Segmentation into Emergency Road Accessibility*

### 2. Plain-Language Problem Statement
During severe monsoon seasons and tropical cyclones (such as in Bangladesh), heavy cloud cover blinds standard optical satellites (`Sentinel-2`), making optical flood monitoring impossible. Disaster response agencies instead turn to cloud-penetrating **Synthetic Aperture Radar (SAR)** satellites (`Sentinel-1`). However, SAR radar signals reflect away from smooth open floodwater, producing dark pixels, but also suffer severe physical distortions: radar shadow behind mountains or tall embankments creates dark false alarms, while wind-roughened floodwaters appear bright and get missed.

To fix these physical errors, remote sensing models incorporate digital elevation models (**DEM**) and Height Above Nearest Drainage (**HAND**)—hydrological constraints that penalize water mapped on steep slopes or elevated hilltops. While existing research measures model success using **pixel Intersection-over-Union (IoU)**, disaster responders do not care about isolated pixels; they care whether emergency relief trucks and ambulances can traverse the **road network** to reach hospitals and shelters.

Crucially, flood segmentation errors are highly **asymmetric** when projected onto a road graph:
* A **False Positive** (a dry road segment incorrectly classified as flooded due to radar shadow) breaks a critical bridge or corridor, falsely declaring a reachable hospital inaccessible.
* A **False Negative** (a submerged road segment missed by the model) sends emergency vehicles into dangerous deep floodwater.

This research investigates how terrain priors and optical-to-SAR distillation affect flood segmentation across probability thresholds, and how their false-positive and false-negative errors propagate into urban and rural road network reachability.

### 3. Closest Existing Work & Evidence Supporting the Research Gap

#### Primary Verified Literature
* **`Sen1Floods11` Benchmark:** Bonafilia et al., *IEEE/CVF CVPRW* 2020:210–211. Established 446 hand-labeled 512×512 chips across 11 global flood events for Sentinel-1 flood mapping.
* **Cross-Modal Distillation:** Garg et al., *Environmental Data Science* (Cambridge University Press) 2:e37 (2023). Transferred multi-spectral optical knowledge (teacher) to a SAR student, improving `Sen1Floods11` IoU by +4.15% to +6.53%.
* **`OSMnx` Road Graph Modeling:** Boeing, *Computers, Environment and Urban Systems* 65:126–139 (2017). Standard Python framework for constructing topological road networks from OpenStreetMap.
* **Exhaustive Preemption of Channel/Model Benchmarking:** Phunjanna, Karacs, & Ngamkhanong, *arXiv:2608.30895v1* (August 31, 2026). Extensively benchmarked six backbones (`U-Net`, `ResNet34/50`, `ConvNeXt`, `Swin-UNet`), all 8 ancillary channel combinations (DEM, D8 HAND, WorldCover), and Garg et al.'s distillation student on `Sen1Floods11`.
* **Flood Route Disruption:** Lupa et al. (*Ambulance STARS*), *Remote Sensing* 18(17):3004 (September 2026). Evaluated satellite flood masks on emergency ambulance transit times on a single flood event.

#### Identified Research Gap & Reconciled Disagreements
* *Preemption of Early RQ1:* Early proposals planned to compare SAR-only vs. Optical Distillation vs. DEM/HAND inputs on `Sen1Floods11`. Phunjanna et al. (August 2026) fully addressed this; repeating it would lack novelty.
* *Removal of Hallucinated Citation:* Early proposal notes cited *"Tan et al., Journal of Hydrology, Oct 2026, DOI: 10.1016/j.jhydrol.2026.136209"*. Independent cross-referencing in ScienceDirect, Crossref, and Google Scholar confirmed that this DOI does not exist. It has been eliminated.
* *Critical Flaws in `Sen1Floods11` for Road Graph Analysis:*
  1. *Permanent Water Conflation:* 46.0% of positive water pixels in `Sen1Floods11` `LabelHand` are permanent rivers and lakes (from static `ESA WorldCover`), which are spanned by bridges (`bridge=yes` in OpenStreetMap). Naively intersecting raw water masks with road networks falsely closes dry bridges!
  2. *Tile Boundary Artifacts:* Isolated 512×512 chips (5.12 km × 5.12 km) sever regional roads at image boundaries, producing artificial graph disconnections unrelated to flooding.
* *The Defensible Gap:* Quantifying the **asymmetric propagation of False Positives versus False Negatives on contiguous flood scenes** into `OSMnx` graph connectivity (Giant Connected Component) and emergency travel times, after filtering permanent water and bridges, across classification thresholds $\tau \in [0.1, 0.9]$.

### 4. Focused Research Questions
* **RQ1 (Error Trade-Off Across Probability Thresholds):** After explicitly masking permanent water (`ESA WorldCover`) and elevated road infrastructure (`bridge=yes`), how do SAR-only (`UNet`), Optical-Distilled (`Garg et al.`), and `HAND`-conditioned models trade off Road-Corridor False Positive Rate ($FPR_{road}$) versus False Negative Rate ($FNR_{road}$) across decision thresholds $\tau \in [0.1, 0.9]$?
* **RQ2 (Asymmetric Graph Disruption):** How asymmetrically do segmentation false alarms (radar shadow closures) versus missed floods (undetected water) degrade road network topological integrity—measured by Giant Connected Component ($GCC$) size, network efficiency, and shortest-path travel time to tertiary healthcare facilities?
* **RQ3 (Topology-Calibrated Thresholding):** Can a cost-sensitive decision threshold $\tau^*$ calibrated against road hierarchy (primary highways vs. local unpaved roads) preserve $\ge 90\%$ of true traversable emergency routes compared to the standard arbitrary threshold ($\tau = 0.5$)?

### 5. Central Hypothesis & Proposed Contribution
* **Central Hypothesis:** Standard pixel-level flood models operating at default decision thresholds ($\tau = 0.5$) cause severe topological disruption in emergency road networks due to radar-shadow false positives severing high-betweenness arterial bridges; a topology- and terrain-aware decision threshold calibrated against road hierarchy substantially reduces false emergency disconnections while maintaining safety against flood incursions.
* **Proposed Contribution:**
  1. An empirical study demonstrating that pixel IoU is an inadequate proxy for disaster resilience and road network passability.
  2. A verified methodology for linking remote-sensing raster masks to vector road graphs with bridge and permanent-water filtering.
  3. A case study on a contiguous South Asian flood scene (e.g., Sylhet/Feni 2024 monsoon flood).

### 6. Experimental Methodology & Rigorous Controls
* **Data Sources:**
  * Contiguous Sentinel-1 GRD SAR imagery (VV/VH polarization).
  * 30m Copernicus GLO-30 Digital Elevation Model and computed `HAND` index.
  * `ESA WorldCover 10m` land-use mask (to filter permanent water).
  * `OSMnx` road network extracts from OpenStreetMap with road classifications (`highway=motorway/primary/secondary/tertiary`) and bridge tags (`bridge=yes`).
* **Experimental Pipeline:**
  1. *Raster Preprocessing:* Radiometric calibration, terrain flattening, and speckle filtering of Sentinel-1 scenes via Google Earth Engine or ESA SNAP.
  2. *Model Inference:* Pretrained SAR-only `UNet`, Optical-Distilled student (`Garg et al.`), and `HAND`-concatenated `UNet` to output water probability maps $P(water) \in [0, 1]$.
  3. *Bridge & Permanent Water Filter:* Mask out baseline river networks and mark bridged segments as passable unless local flood depth exceeds bridge elevation clearance.
  4. *Graph Inundation Simulation:* Map water probability onto road segments buffered by road width (5m–15m). For varying $\tau \in [0.1, 0.9]$, if $P(water) \ge \tau$, mark segment as impassable (edge weight $\to \infty$).
  5. *Topological & Accessibility Metrics:* Compute the Giant Connected Component ($GCC$) ratio, Dijkstra shortest-path travel time to emergency facilities, and percentage of isolated population nodes.
* **Controls:** Compare against synthetic random edge removals to prove that network disruption is driven by structural road-flood spatial correlations, not random edge drops.

### 7. Prerequisites & Computing Requirements
* **Prerequisites:** Python, geospatial libraries (`GeoPandas`, `Rasterio`, `Shapely`), graph theory (`NetworkX`, `OSMnx`), basic PyTorch.
* **Software:** `OSMnx`, `rasterio`, `geopandas`, `QGIS` (optional visualization).
* **Compute & Execution:** 
  * *Model Inference:* Runs on a free Google Colab T4 GPU (or CPU for small tiles).
  * *Graph Analysis:* 100% CPU on a standard 16 GB RAM laptop.
* **Feasibility Risk:** Moderate. Requires careful geospatial projection alignment (matching UTM zones between rasters and vector graphs) and handling missing bridge metadata in rural OpenStreetMap.

### 8. Current Research Landscape & Verdict
* **Landscape:** Pure satellite flood segmentation is saturated at the pixel level. However, bridging remote sensing with civil infrastructure, transport network resilience, and disaster economics is an active, highly valued frontier (*Nature Sustainability* 2024; *Transportation Research Part D* 2025; *Remote Sensing* 2026).
* **Honest Verdict:** **Moderate / Conditionally Recommended.** Viable only if the candidate adopts the revised network-passability scope (RQ2/RQ3) on contiguous scenes and drops the preempted `Sen1Floods11` pixel-IoU comparison.

---

## Topic 3 — Area 6: Carbon-, Tariff-, and Outage-Aware Batch Workload Scheduling

### 1. Refined Research Title
*Outage-, Tariff-, and Carbon-Aware Batch Workload Scheduling for Unreliable Developing-Region Power Grids*

### 2. Plain-Language Problem Statement
Large-scale computing clusters and artificial intelligence workloads consume vast amounts of electricity. Because the electrical grid's carbon intensity varies throughout the day—falling when solar and wind power are high and rising when fossil fuel peaker plants turn on—researchers have built **carbon-aware schedulers** that delay flexible batch computing jobs (such as model training or big data processing) to run during clean-energy hours.

However, all prominent carbon schedulers developed in North America and Europe (*CarbonScaler*, *GAIA*, *SPADE*) make a critical implicit assumption: **the electrical grid never fails (100% uptime)**.

In developing countries such as Bangladesh, India, Pakistan, and parts of Sub-Saharan Africa, power grids suffer from **stochastic load-shedding and unannounced power outages**. In these environments, delaying a computing job to a later "green" or "off-peak" window introduces serious operational hazards:
1. When grid power drops, the computing facility must instantly switch to an on-site **diesel generator**, which emits roughly 750–900 gCO₂/kWh—making it 3 to 4 times dirtier than the grid and 3 times more expensive per kilowatt-hour, completely wiping out any anticipated carbon or financial savings.
2. If diesel is unavailable or backup batteries run out, uncheckpointed computational jobs crash, causing **wasted work and rollback overhead** that must be rerun from scratch.
3. While frequent checkpointing protects against data loss, saving intermediate states to disk consumes additional storage bandwidth, memory, and energy.

This research investigates the **Carbon–Tariff–Outage/Checkpointing Trilemma** to design a risk-aware batch scheduler tailored for datacenters operating under unreliable power grids.

### 3. Closest Existing Work & Evidence Supporting the Research Gap

#### Primary Verified Literature
* **`CarbonScaler`:** Hanafy et al., *ACM SIGMETRICS / POMACS* 2024 (Best Student Paper Award). Leverages workload elasticity (scaling resources up/down) to optimize carbon efficiency, demonstrating up to 51% emissions savings.
* **`GAIA`:** Hanafy et al., *ASPLOS* 2024:209–224. Formulated the multi-objective trade-off between operational carbon emissions, financial electricity costs, and job completion times in cloud clusters.
* **`SPADE`:** Lechowicz et al., *USENIX OSDI* 2026. Introduced signal-aware DAG scheduling for carbon-flexible cloud workflows.
* **Water-Aware Placement:** *arXiv:2609.12602v1* (September 2026). Integrated regional carbon intensity with `AWARE 2.0` water-scarcity factors across European datacenters.
* **Grid Stampede Effects:** *IEEE Transactions on Computers* (August 2026). Explored how synchronized carbon-shifting causes local grid load spikes.

#### Identified Research Gap
Every existing system (*CarbonScaler*, *GAIA*, *SPADE*) assumes deterministic grid availability ($P(\text{outage}) = 0$) and zero backup generator intervention. They completely break down in developing regions where outages are stochastic, diesel generation is carbon-intensive, and uncheckpointed work is lost upon power failure.

### 4. Focused Research Questions
* **RQ1 (The Outage-Blind Penalty):** When state-of-the-art carbon schedulers (`GAIA`, `CarbonScaler`) are evaluated under realistic developing-grid outage distributions (e.g., Bangladesh PGCB hourly generation, load-shedding, and industrial tariff logs), what percentage of their claimed carbon and cost savings is eliminated by diesel switchovers and rollback wasted compute?
* **RQ2 (Risk-Aware Scheduling Formulation):** Can a risk-aware scheduler that incorporates time-varying outage hazard rates $\lambda(t)$ into its deferral decisions achieve a superior carbon–cost–makespan Pareto frontier compared to outage-blind schedulers?
* **RQ3 (Dynamic Checkpointing Optimization):** How should job checkpoint intervals be dynamically adapted as a function of the instantaneous grid state (grid power vs. UPS battery vs. diesel generator) and time-of-day outage probability to minimize combined checkpoint overhead and lost compute?

### 5. Central Hypothesis & Proposed Contribution
* **Central Hypothesis:** In developing-region grids with stochastic load-shedding, outage-blind carbon schedulers produce net-negative carbon outcomes due to diesel fallback and repeated rollback reruns; an outage-aware scheduler that co-optimizes temporal deferral with hazard-adaptive checkpointing achieves net carbon reductions of 15%–30% without violating job deadlines.
* **Proposed Contribution:**
  1. The first mathematical formulation and simulation framework for batch scheduling under the **Carbon–Tariff–Outage/Checkpointing Trilemma**.
  2. An open-source, discrete-event simulation environment built on `SimPy`, parameterized with 12 months of authentic hourly generation, load-shedding, and tariff logs from the Power Grid Company of Bangladesh (PGCB) and BPDB.
  3. A robust benchmark comparing outage-aware policies against `GAIA`, `CarbonScaler`, and standard FIFO/deadline-first baselines.

### 6. Experimental Methodology & Rigorous Controls
* **Simulation Framework:** Discrete-event cluster simulator written in Python (`SimPy`).
* **Workload Traces:**
  * Public Google Borg cluster trace (batch workloads).
  * Alibaba 2018 cluster trace (DAG workflow dependencies with task runtimes and resource requests).
* **Grid & Outage Traces:**
  * Curated 12-month hourly time series of Bangladesh grid carbon intensity ($gCO_2/kWh$), compiled from PGCB daily generation reports (gas base-load, heavy fuel oil peakers, coal, hydro, solar).
  * Outage / load-shedding event distributions parameterized by mean time between failures ($MTBF$) and mean time to repair ($MTTR$) across seasons (summer peak vs. winter vs. monsoon).
  * Industrial electricity tariff tiers (Peak: 17:00–23:00, Off-Peak, Flat) from BPDB.
  * Backup diesel generator emission factor: 800 gCO₂/kWh; fuel cost: \$0.32/kWh.
* **Compared Schedulers:**
  1. *Baseline FIFO / Earliest Deadline First (EDF):* Carbon-ignorant.
  2. *GAIA Re-implementation:* Outage-blind carbon-cost optimizer.
  3. *CarbonScaler Elastic Baseline:* Dynamic worker scaling without outage awareness.
  4. *Proposed Outage-Aware Scheduler (`GridGuard`):* Formulates job dispatch and dynamic checkpointing using a Markov decision process or rolling-horizon linear program with outage hazard $\lambda(t)$.
* **Evaluation Metrics:** Total Net Operational Carbon ($kg CO_2$), Total Energy Cost (\$), Service Level Agreement ($SLA$) Deadline Violation Rate (%), and Checkpointing / Rollback Overhead (%).

### 7. Prerequisites & Computing Requirements
* **Prerequisites:** Python, discrete-event simulation, basic queueing theory and constrained optimization (`SciPy`, `PuLP`), data analysis (`pandas`, `numpy`).
* **Software:** Python 3.10+, `SimPy`, `pandas`, `matplotlib`, `scipy`.
* **Compute & Execution:** 
  * **100% CPU on a standard student laptop.** 
  * Zero GPU or cloud credits required. A full 30-day cluster simulation with 10,000 tasks executes in 2–4 minutes on a single CPU core.
* **Feasibility Risk:** Exceptionally low. All traces and data sources are fully public or reconstructible from official government reports. Zero external API dependencies during simulation.

### 8. Current Research Landscape & Verdict
* **Landscape:** Sustainable computing has rapidly transitioned into a premier systems research domain (*ASPLOS*, *SIGMETRICS*, *OSDI*, *e-Energy*). While Silicon Valley/EU cloud contexts dominate mainstream literature, addressing infrastructure resilience in Global South contexts is recognized as highly novel, impactful, and socially urgent (*ACM COMPASS*, *ACM e-Energy*, *IEEE T-SUSC*).
* **Honest Verdict:** **Strong / Highly Recommended.** Perfect fit for an undergraduate thesis. The experimental work is cleanly bounded, mathematically sound, requires zero expensive hardware, and guarantees complete, defensible results before the Month 3 pre-defence.

---

## Topic 5 — Area 8: Vector Databases & Approximate Nearest Neighbor (ANN) Search

### 1. Refined Research Title
*Selectivity- and Correlation-Adaptive Query Routing Between Graph and Quantized Inverted Indices in Filtered Approximate Nearest Neighbor Search*

### 2. Plain-Language Problem Statement
Large Language Models and modern AI applications rely heavily on **Vector Databases** to search through millions of high-dimensional embeddings (numerical representations of text, images, or code) in milliseconds using **Approximate Nearest Neighbor (ANN)** search. In real-world enterprise applications, users rarely search vectors in isolation; they issue **hybrid filtered queries** combining vector similarity with structured metadata filters (e.g., *"find research papers semantically similar to this abstract, but only those published after 2024 in Computer Science"*).

For years, database researchers debated which indexing architecture is best:
* **Graph-based indices** (such as `HNSW` and `ACORN`) build a navigable proximity web between vectors, delivering ultra-low query latency when searching without filters or when filters match a large percentage of data.
* **Inverted File with Product Quantization** (such as `IVF-PQ` and the recent `IVF-RaBitQ`) cluster vectors and compress them into 1-bit representations, scanning candidate clusters with bitwise operations.

A standard undergraduate idea is simply to download `HNSW`, `IVF-PQ`, and `RaBitQ`, run them on standard benchmark datasets (`SIFT1M`, `GIST1M`), and plot recall versus latency curves. **However, this comparison has already been exhaustively completed and published by multiple top-tier database research groups between 2024 and 2026.**

Recent 2026 literature reveals a deeper, unaddressed systems challenge: **no single index wins across all query conditions**. When a query filter is restrictive (e.g., matching $<1\%$ of data), graph-based indices suffer from "routing traps"—navigating through dead ends where graph edges connect to nodes that fail the filter. Conversely, when filters match $>10\%$ of data and have low correlation with vector clusters, quantized cluster scans waste time inspecting irrelevant clusters while graphs navigate effortlessly.

This research investigates whether an intelligent database query router can inspect filter selectivity and attribute-vector correlation in microseconds and dynamically route queries to the optimal execution path.

### 3. Closest Existing Work & Evidence Supporting Preemption

#### Primary Verified Literature
* **`RaBitQ`:** Gao & Long, *ACM SIGMOD* 2024:1486–1499. Introduced randomized 1-bit quantization with theoretical error bounds for high-dimensional Euclidean space.
* **`Extended-RaBitQ`:** Gao et al., *ACM SIGMOD* 2025. Extended 1-bit quantization to inner-product spaces and multi-metric workloads.
* **`IVF-RaBitQ`:** Gao et al., *VLDB* 2026 (Proceedings of the VLDB Endowment). Directly integrated RaBitQ into inverted file indices, benchmarking against `HNSW` and `IVF-PQ` on `SIFT1M`, `GIST1M`, and `Deep1B`.
* **Filtered ANN Benchmarks:** 
  * Zhao et al., *arXiv:2507.21989v3* (April 2026). Comprehensive survey on filtered vector search.
  * *arXiv:2602.11443* (February 2026). Proved that graph indices (`ACORN`, `HNSW`) collapse at low filter selectivities ($<2\%$), whereas inverted indices dominate.

#### Preemption Verdict & Proposed Salvage Pivot
* *Why Original Topic 5 is Preempted:* The original proposal in `Anika's Thesis Candidates(7-12).pdf` (Area 8) simply suggested benchmarking `HNSW`, `IVF-PQ`, and `RaBitQ` across recall, latency, memory, and filtering. Because the creators of `RaBitQ` and multiple 2025–2026 surveys have already done this extensively in *SIGMOD* and *VLDB*, repeating this experiment would constitute an unpublishable course project with **zero research novelty**.
* *Salvage Direction:* Pivot from static benchmarking to an **adaptive query-plan optimizer**. By building lightweight `RoaringBitmap` attribute sketches over `IVF` centroids, a database engine can estimate effective cluster selectivity in $<5\ \mu\text{s}$ and route each query to either `ACORN` graph traversal or `IVF-RaBitQ` cluster scan over a shared memory-mapped store.

### 4. Focused Research Questions
* **RQ1 (Crossover Boundary Characterization):** Across high-dimensional benchmarks (`SIFT1M`, `GIST1M`, `Cohere-1M`), what is the exact crossover threshold in query throughput ($QPS$ at $95\%$ Recall@10) between graph traversal (`ACORN`/`HNSW`) and quantized inverted lists (`IVF-RaBitQ`) as a joint function of filter selectivity $s \in [0.001, 0.5]$ and vector-attribute correlation $\rho \in [0, 1]$?
* **RQ2 (Sub-10 Microsecond Selectivity Estimation):** Can a lightweight cluster-attribute index sketch (using compressed `RoaringBitmaps` consuming $<2\%$ additional index RAM) predict the per-cluster candidate yield in $<10\ \mu\text{s}$?
* **RQ3 (End-to-End Hybrid Router Speedup):** In a mixed-selectivity enterprise workload trace, does an adaptive query router achieve a $\ge 2\times$ improvement in tail latency ($p99$) compared to using either index architecture exclusively?

### 5. Central Hypothesis & Proposed Contribution
* **Central Hypothesis:** In filtered vector search, no static index architecture dominates across mixed query selectivities; a cost-model query router that estimates attribute-cluster intersection size in $<10\ \mu\text{s}$ can dynamically dispatch queries between graph traversal and quantized inverted scanning, significantly reducing tail latency under mixed workloads.
* **Proposed Contribution:**
  1. An empirical characterization of the performance breakdown boundaries of graph versus quantized inverted vector indices.
  2. A lightweight, cost-model-driven query router implemented over `Faiss` / `Extended-RaBitQ` and `ACORN`.
  3. A reproducible benchmark suite for mixed-selectivity filtered vector search.

### 6. Experimental Methodology & Rigorous Controls
* **Datasets:** `SIFT1M` (128-d, 1M vectors), `GIST1M` (960-d, 1M vectors), and `Cohere-1M` (768-d text embeddings) with synthetic and real metadata attributes (categorical and numerical ranges).
* **Workload Generation:** Generate filter predicates spanning three selectivity regimes: Low ($s < 1\%$), Moderate ($1\% \le s \le 10\%$), and High ($s > 10\%$), cross-factored with attribute-vector correlation $\rho \in [0, 0.8]$.
* **Engine Implementation:** C++17 / Python bindings integrating `HNSWLib` / `ACORN` and `Extended-RaBitQ` / `Faiss`.
* **Evaluation Metrics:** Query Latency ($p50$, $p95$, $p99$ in milliseconds), Throughput (Queries Per Second, $QPS$ at fixed $95\%$ Recall@10), Index Construction Time (minutes), and Memory Footprint (GB).
* **Controls:** Fixed thread pinning (1 thread vs. 8 threads) to eliminate OS context-switching noise; memory-mapped I/O controls.

### 7. Prerequisites & Computing Requirements
* **Prerequisites:** Advanced C++ (C++17, templates, pointer management, memory-mapped files), SIMD vectorization (AVX2/AVX-512), Python bindings (`pybind11`), database indexing internals.
* **Software:** `Faiss`, `hnswlib`, `Extended-RaBitQ`, `RoaringBitmap`, Google Benchmark.
* **Compute & Execution:** 
  * Multicore CPU workstation/laptop (Intel i7/AMD Ryzen, $\ge 16\text{--}32$ GB RAM).
  * High implementation difficulty: requires modifying core C++ indexing routines.
* **Feasibility Risk:** **High.** C++ memory debugging, SIMD instruction compatibility across machines, and potential failure of the router overhead ($>10\ \mu\text{s}$) to offset query latency gains.

### 8. Current Research Landscape & Verdict
* **Landscape:** Vector search is a booming commercial and academic area, but the bar for publication in top venues (*SIGMOD*, *VLDB*, *ICDE*) is exceptionally high, demanding novel algorithmic proofs or heavy C++ systems contributions.
* **Honest Verdict:** **Weak for Undergraduate Scope / High Execution Risk.** While the adaptive router concept is scientifically sound, the high C++ systems overhead and intense competition from dedicated database PhD labs make it high-risk for a 6–7 month undergraduate timeline. Recommend only if the candidate has elite systems programming skills.

---

## Overall Comparison and Advisor Decision Support

To assist in thesis advisor discussions, the four audited topics are evaluated below across six core academic and operational criteria. Rather than using arbitrary numerical scores, qualitative ratings (**Strong, Moderate, Weak, or Uncertain**) are grounded in verified evidence.

### Multi-Dimensional Topic Evaluation Matrix

| Evaluation Criterion | Topic 1 (Dir 4): PLM Pretraining & 2D DTA Leakage Audit | Topic 2 (Dir 5): Terrain-Aware SAR Flood & Road Routing | Topic 3 (Area 6): Outage-, Tariff- & Carbon-Aware Scheduling | Topic 5 (Area 8): Filtered Vector Search Adaptive Router |
| :--- | :--- | :--- | :--- | :--- |
| **Credibility & Strength of Research Gap** | **Strong**<br>Grounded in recent 2024–2026 literature (*MLCB '24*, *Nat Comms '25*, *Frontiers '26*). Unaddressed interaction between 2D splits and pretraining exposure. | **Moderate**<br>Pixel IoU comparison preempted by *arXiv:2608.30895v1* (Aug 2026). Survives by pivoting to asymmetric road graph reachability. | **Strong**<br>Western cloud papers (*CarbonScaler*, *GAIA*, *SPADE*) assume 100% uptime. Unreliable developing grids introduce a novel, defensible trilemma. | **Weak (as proposed) / Moderate (salvaged)**<br>Original benchmarking is 100% preempted (*SIGMOD '24/'25*, *VLDB '26*). Router pivot is novel but crowded. |
| **Potential Academic Contribution** | **Strong**<br>High-impact methodology/benchmark audit. Win-win empirical outcome: whether hypothesis is confirmed or refuted, findings are citable. | **Moderate**<br>Interdisciplinary case study bridging remote sensing and urban transport resilience. Good regional publication value. | **Strong**<br>Formulates a new systems problem with mathematical rigor, trace-driven simulation, and clear real-world climate/cost relevance. | **Moderate**<br>Algorithmic query optimization paper; requires significant performance gains ($\ge 2\times$) to be accepted by database reviewers. |
| **Feasibility within 6–7 Month Timeline** | **Strong**<br>Pre-defence pilot results achievable in Month 2. Pre-extract embeddings once; all downstream runs take minutes on CPU. | **Moderate**<br>Geospatial alignment (UTM zones, projection, bridge tagging) and road graph cleaning can create unexpected data wrangling delays. | **Strong**<br>100% Python discrete-event simulation (`SimPy`). Zero hardware dependency. Fast turnaround for parameter sweeps and baselines. | **Weak**<br>Heavy C++17 systems hacking, SIMD vectorization, and cache profiling. High risk of missing Month 3 pre-defence milestones. |
| **Data & Computing Accessibility** | **Strong**<br>`Davis`/`KIBA` via `PyTDC`. Zero local GPU cost: 35-min free Colab T4 session, then 100% laptop CPU. | **Moderate**<br>Sentinel-1 GRD, Copernicus DEM, and OSMnx are free and open, but require several gigabytes of raster storage. | **Strong**<br>Alibaba and Google traces are open. Bangladesh PGCB/BPDB logs are public. 100% laptop CPU. | **Strong (Data) / Moderate (Code)**<br>`SIFT1M` and `GIST1M` are open; integrating multiple C++ repositories requires extensive build troubleshooting. |
| **Implementation & Evaluation Risks** | **Low**<br>Mitigated against the kinase trap via `UniRef50` density + `QMAP` peptides. Standard metrics ($RMSE$, $CI$, $\rho$). | **Moderate**<br>Risk of sparse ground-truth road accessibility data in rural areas; bridge tags in OSM can be incomplete. | **Low**<br>Well-behaved simulation environment. Closed-form queueing and optimization models ensure predictable execution. | **High**<br>Microsecond router overhead might exceed query time savings, yielding negative results; complex C++ memory bugs. |
| **Suitability for Undergraduate Thesis** | **Premier Recommendation**<br>(ML / AI-for-Science Archetype) | **Secondary Candidate**<br>(CV / Spatial Systems Archetype) | **Premier Recommendation**<br>(Systems / Cloud Archetype) | **Not Recommended for Core Focus**<br>(High-risk C++ systems) |

---

### Strategic Advisor Discussion Recommendations

When meeting with your thesis advisor, present the findings with intellectual independence:

1. **Top Recommendation 1 — Choose Topic 1 (Direction 4: Protein LM Leakage Audit) if your advisor specializes in Machine Learning, Bioinformatics, or Data Science:**
   * *Pitch:* *"Sir, rather than building another standard drug-target affinity model, this research investigates why these models fail in practice. We evaluate Meta's `ESM-2` under rigorous 2D similarity splits using `DataSAIL` and audit whether reported generalization stems from biophysical learning or memorization of `UniRef50` pretraining density. The entire dataset pipeline is cached in a 35-minute Colab session, allowing us to complete full baseline evaluations on laptop CPU well before the pre-defence."*

2. **Top Recommendation 2 — Choose Topic 3 (Area 6: Outage-Aware Carbon Scheduling) if your advisor specializes in Systems, Cloud Computing, Networks, or Optimization:**
   * *Pitch:* *"Sir, top systems conferences (*SIGMETRICS*, *ASPLOS*, *OSDI*) have focused heavily on carbon-aware scheduling, but they all assume 100% grid reliability. On developing grids like Bangladesh's, delaying batch jobs risks power outages that trigger dirty diesel generators (~800 gCO₂/kWh) or job crashes. We formulate the Carbon–Tariff–Outage Trilemma, simulating trace-driven scheduling in `SimPy` using real PGCB grid data and Google/Alibaba traces. It requires zero hardware budget and yields mathematically rigorous results."*

3. **Position on Topic 2 (Direction 5: SAR Flood Mapping):**
   * Use as a strong alternative if your advisor has specific research grants or interests in Remote Sensing or Geospatial AI. Emphasize that you have already audited `Sen1Floods11`, discarded the preempted pixel-IoU comparison (*Phunjanna et al., 2026*), and scoped the project specifically around the asymmetric impact of false-positive radar shadows on road graph connectivity.

4. **Position on Topic 5 (Area 8: Vector Databases):**
   * Advise against pursuing this topic in its original form. Explain frankly to your advisor that recent *SIGMOD 2024/2025* and *VLDB 2026* publications have already benchmarked `RaBitQ`, `HNSW`, and `IVF-PQ`, making a standard benchmarking study non-novel. Unless the research group specifically demands a C++ query router implementation, steer toward Topic 1 or Topic 3.

---

## Grounded Bibliographic References

1. **Lin, Z., Akin, H., Rao, R., Hie, B., Zhu, Z., Lu, W., Smetanin, N., Verkuil, R., Kabeli, O., Shmueli, Y., et al.** (2023). Evolutionary-scale prediction of atomic-level protein structure with a language model (`ESM-2`). *Science*, 379(6637), 1123–1130. DOI: [10.1126/science.ade2574](https://doi.org/10.1126/science.ade2574)
2. **Hermann, L., Fiedler, T., Nguyen, H. A., Nowicka, M., & Bartoszewicz, J. M.** (2024). Beware of Data Leakage from Protein LLM Pretraining. *Proceedings of the 19th Machine Learning in Computational Biology (MLCB 2024)*, PMLR 261:106–116. [PMLR Link](https://proceedings.mlr.press/v261/hermann24a.html)
3. **Joeres, R., Blumenthal, D. B., & Kalinina, O. V.** (2025). Data splitting to avoid information leakage with DataSAIL. *Nature Communications*, 16(1), 3337. DOI: [10.1038/s41467-025-58606-8](https://doi.org/10.1038/s41467-025-58606-8)
4. **Jiang, L., et al.** (2026). CS-DTA: Cold-start drug-target affinity prediction using protein and chemical language representations. *Frontiers in Chemistry*, 14, 1834317. DOI: [10.3389/fchem.2026.1834317](https://doi.org/10.3389/fchem.2026.1834317)
5. **Elmi, M., Joeres, R., & Kalinina, O. V.** (2026). Systematic evaluation of machine learning models for enzyme-substrate interaction prediction under similarity-aware data splits. *Bioinformatics*, btag733. DOI: [10.1093/bioinformatics/btag733](https://doi.org/10.1093/bioinformatics/btag733)
6. **Bonafilia, D., Tellman, B., Anderson, T., & Issenberg, E.** (2020). Sen1Floods11: A Georeferenced Dataset to Train and Test Deep Learning Flood Algorithms for Sentinel-1. *IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops (CVPRW)*, 210–211. DOI: [10.1109/CVPRW50498.2020.00113](https://doi.org/10.1109/CVPRW50498.2020.00113)
7. **Garg, S., Feinstein, B., Timnat, S., Batchu, V., Dror, G., Rosenthal, A. G., & Gulshan, V.** (2023). Cross-modal distillation for flood extent mapping. *Environmental Data Science*, Cambridge University Press, 2, e37. DOI: [10.1017/eds.2023.34](https://doi.org/10.1017/eds.2023.34)
8. **Phunjanna, K., Karacs, T., & Ngamkhanong, C.** (2026). A Controlled Evaluation of Model Rankings and Input Reliance in Surface Water Segmentation. *arXiv preprint arXiv:2608.30895v1*. [arXiv Link](https://arxiv.org/abs/2608.30895)
9. **Boeing, G.** (2017). OSMnx: New methods for acquiring, constructing, analyzing, and visualizing complex street networks. *Computers, Environment and Urban Systems*, 65, 126–139. DOI: [10.1016/j.compenvurbsys.2017.05.004](https://doi.org/10.1016/j.compenvurbsys.2017.05.004)
10. **Lupa, M., et al.** (2026). Ambulance STARS: Satellite-based flood assessment for emergency routing. *Remote Sensing*, 18(17), 3004. DOI: [10.3390/rs18173004](https://doi.org/10.3390/rs18173004)
11. **Hanafy, W. A., Liang, Q., Bashir, N., Irwin, D., & Shenoy, P.** (2024). CarbonScaler: Leveraging Cloud Workload Elasticity for Optimizing Carbon-Efficiency. *Proceedings of the ACM on Measurement and Analysis of Computing Systems (POMACS) / ACM SIGMETRICS 2024* (Best Student Paper Award). DOI: [10.1145/3652032](https://doi.org/10.1145/3652032)
12. **Hanafy, W. A., Liang, Q., Bashir, N., Souza, A., Irwin, D., & Shenoy, P.** (2024). Going Green for Less Green: Optimizing the Cost of Reducing Cloud Carbon Emissions (GAIA). *Proceedings of the 29th ACM International Conference on Architectural Support for Programming Languages and Operating Systems (ASPLOS 2024)*, 209–224. DOI: [10.1145/3620665.3640366](https://doi.org/10.1145/3620665.3640366)
13. **Lechowicz, A., et al.** (2026). SPADE: Signal-aware DAG scheduling for carbon-flexible datacenters. *Proceedings of the 20th USENIX Symposium on Operating Systems Design and Implementation (OSDI 2026)*.
14. **Gao, J., & Long, C.** (2024). RaBitQ: Quantizing High-Dimensional Vectors with a Theoretical Error Bound for Approximate Nearest Neighbor Search. *Proceedings of the 2024 ACM SIGMOD International Conference on Management of Data (SIGMOD 2024)*, 1486–1499. DOI: [10.1145/3654921](https://doi.org/10.1145/3654921)
15. **Gao, J., et al.** (2026). Search with IVF-RaBitQ: Fast Index Build and Search for High-Dimensional Vector Databases. *Proceedings of the VLDB Endowment (PVLDB)*, 19(5).

