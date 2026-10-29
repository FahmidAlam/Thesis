# Expanded Undergraduate CSE Thesis Shortlist: 15-Candidate Screening, Weighted Ranking Matrix, and Complete 15-Point Specifications for Top 8 Topics

**Companion Deliverables in This Expanded Series:**
* [expanded_cse_research_landscape.md](file:///f:/Thesis/expanded_cse_research_landscape.md) *(Domain Landscape Across Categories A–M, 4 Newly Discovered Emerging Domains & 73-Paper Source Log)*
* [expanded_cse_research_gaps.md](file:///f:/Thesis/expanded_cse_research_gaps.md) *(14 Concrete Research Gaps, Saturation Checks & Tri-Partite Impact Analysis)*
* [expanded_cse_thesis_shortlist.md](file:///f:/Thesis/expanded_cse_thesis_shortlist.md) *(This Document — 15 Candidate Pool Screened to Top 8 Shortlisted Thesis Blueprints, Section 9 Weighted Matrix & All 15 Required Specifications)*
* [expanded_cse_final_recommendation.md](file:///f:/Thesis/expanded_cse_final_recommendation.md) *(Best 5 Domains, Top 3 Finalists, Best Overall Topic, Topics to Avoid & First 4 Weeks Execution Plan)*

---

## 1. Initial Pool of 15 Plausible Candidate Topics & Screening to the Top 8 (Section 8 Compliance)

In accordance with Section 8 of the research prompt, we generated an initial pool of **15 plausible, evidence-backed candidate topics** spanning Categories A through M and systematically filtered them down to the **8 strongest shortlisted candidates**. 

Our screening enforced four strict criteria:
1. **Zero Duplication of Prior Report:** None of the candidates repeat topics from our first report (`PrimeVul`, `BV-BRC`, `sylph`, Quantized LLM SEPs, `ESP32-S3` drift, `*BornoVerify*`, `CICIoT2023`).
2. **Preventing AI/ML Dominance:** Exactly **half of the shortlisted topics (Topics 2, 3, 5, 7, and 8)** come from **Cybersecurity/Supply-Chain Program Analysis, Big Data/Columnar Storage Engines (`DuckDB`/`Parquet`), Automated Software Testing (`Defects4J`/`Pitest`), Cryptographic Transparency Logs (`Sigstore Rekor`), and OS/Distributed Systems (`eBPF`/`DeathStarBench`)**—including **three 100% Zero-GPU topics**.
3. **High-Impact Interdisciplinary Science:** The remaining topics tackle urgent societal and environmental challenges in **Disaster Flood Remote Sensing (Topic 1)**, **Lab-to-Field Agricultural Computer Vision (Topic 4)**, and **64-District Public-Health Dengue Forecasting (Topic 6)**.
4. **Two-Semester Undergraduate Feasibility:** Every shortlisted topic uses 100% public, free datasets/tools and runs on a standard laptop CPU or a single free cloud GPU (`Google Colab T4` / `Kaggle T4x2`).

| Cand. ID | Candidate Thesis Title | Category & Domain | Linked Gap | Screening Decision | Primary Justification for Advancement or Filtering |
|---|---|---|---|---|---|
| **C1** | *Seeing Through the Monsoon: Topography-Guided Cross-Modal Knowledge Distillation (`Sentinel-2` Optical $\rightarrow$ `Sentinel-1` SAR) for All-Weather Flood Mapping* | **Cat L:** Disaster Management & Geospatial Computing | Gap 3 (Strong) | **SHORTLISTED (Topic 1)** | Solves the monsoon cloud-cover failure of optical flood mapping; `Sen1Floods11` is only ~14 GB; massive relevance to Bangladesh + top remote-sensing/AI venues. |
| **C2** | *De-Obfuscated Install-to-Sink Slicing and Adversarial Prompt-Injection Auditing for Malicious Package Detection in PyPI and npm* | **Cat A:** Cybersecurity & Supply-Chain Security | Gap 1 (Strong) | **SHORTLISTED (Topic 2)** | Directly extends *USENIX Security '25* (`MalGuard`) & *ICSE '25* (`SocketAI`); 100% safe static AST analysis on public `DataDog` & `pypi_malregistry` repos. |
| **C3** | *Memory-Bounded Columnar Analytics on Commodity Hardware: Workload-Adaptive Parquet Layout Optimization and Sub-Row-Group Pushdown in DuckDB & Arrow* | **Cat B:** Big Data, Data Engineering & Databases | Gap 2 (Strong) | **SHORTLISTED (Topic 3)** | **100% Non-AI / Zero-GPU systems thesis** building on *PVLDB '23–'25* (`DuckDB`/`ClickBench`/`Public BI`); fast, deterministic, high graduate-school prestige. |
| **C4** | *Breaking the PlantVillage Shortcut: Lesion-Grounded Foreground Disentanglement and Counterfactual Background Mixup for Lab-to-Field Crop Disease Generalization* | **Cat C:** AI for Agriculture & Food Systems | Gap 4 (Strong) | **SHORTLISTED (Topic 4)** | Uses brand-new *Nature Scientific Data '25* (`PlantSeg`) pixel lesion masks to solve the notorious `PlantVillage` $\rightarrow$ `FieldPlant` collapse (`Noyan`). |
| **C5** | *Coverage Is Not Enough: Closing the Mutation-Adequacy and Oracle-Inversion Gap in Automated Unit Test Generation via Subsumption-Guided SLM Feedback* | **Cat G:** Software Engineering & Developer Tools | Gap 5 (Strong) | **SHORTLISTED (Topic 5)** | Directly addresses *IEEE TSE '24–'26* (`MutGen`/`TestPilot`) *Oracle Inversion* and mutant explosion using `Defects4J v2.0`, `EvoSuite`, and `Pitest`. |
| **C6** | *Entomologically Constrained Spatiotemporal Graph Neural Networks with Conformal Calibration for 64-District Dengue Outbreak Forecasting in Bangladesh* | **Cat E & M2:** Public-Health Epidemiology & Spatiotemporal AI | Gap 7 (Strong) | **SHORTLISTED (Topic 6)** | Leverages *Nature Scientific Data '24* (`OpenDengue`) + *PLOS NTD '24* (64-district Bangladesh DGHS data) + `ERA5`; trains in $<2$ mins on CPU/1 GPU. |
| **C7** | *Beyond Blockchain Hype: Benchmarking Privacy-Preserving Merkle Transparency Logs (`Sigstore Rekor` + `SD-JWT`) Against Permissioned Blockchains for Public Records* | **Cat J & A:** Digital Public Infrastructure & Applied Crypto | Gap 8 (Strong) | **SHORTLISTED (Topic 7)** | **100% Non-AI / Zero-GPU** systems-crypto thesis extending *ACM CCS '22–'23* (`Sigstore Rekor`/`Speranza`) to replace wasteful blockchains for degree/public registries. |
| **C8** | *Ring-Buffer-Safe Adaptive Two-Tier `eBPF` Telemetry (`Kernel Maps` + `bpftime` Userspace Probes) for Microservice Tail-Latency Diagnosis* | **Cat F & I:** Distributed Systems, Cloud & OS | Gap 6 (Strong) | **SHORTLISTED (Topic 8 — Track 8A)** | **100% Non-AI / Zero-GPU** OS/cloud systems thesis extending *SIGCOMM '23* (`DeepFlow`) & *OSDI '25* (`bpftime`) on `DeathStarBench`. |
| **C9** | *Quantized Hybrid Retrieval, Score-Margin Abstention, and NLI Citation Verification for Non-Latin Scripts on `MIRACL` and `NoMIRACL`* | **Cat H:** Databases, IR & Knowledge Systems | Gap 9 (Strong) | **SHORTLISTED (Topic 8 — Track 8B)** | Paired with Topic 8 as a Database/IR alternative for students on Windows/macOS who prefer Multilingual IR (`MIRACL` Bengali) over Linux kernel `eBPF`. |
| **C10** | *Symbol-Extracted Hybrid Static-Dynamic Call-Graph Reachability for Pruning False-Positive SBOM Dependency Alerts (`OSV.dev` + `PyCG`)* | **Cat A & G:** Supply-Chain & Program Analysis | Gap 2b (Strong) | *Screened Out (Merged as Variant of Topic 2)* | Very strong, but overlaps in static call-graph tooling (`PyCG`/`Tree-sitter`) with Topic 2; retained as Topic 2's built-in scope variant. |
| **C11** | *Multi-Role Differential OpenAPI Fuzzing for Joint Detection of `BOLA` (`IDOR`) and Excessive Data Exposure (`BOPLA`) in REST Microservices* | **Cat A:** Web & API Security | Gap 1b (Strong) | *Screened Out (Retained as API Security Backup)* | Strong *CCS '24* / *ICSE '24* (`EDEFuzz`) lineage, but Topic 2 (Supply-Chain Malware) and Topic 7 (`Rekor` Transparency Logs) have cleaner benchmark reproducibility. |
| **C12** | *Missingness-Resilient Conformal Spatiotemporal GNNs for Joint Low-Cost Sensor Calibration and $\text{PM}_{2.5}$ Nowcasting (`OpenAQ` + `ERA5`)* | **Cat D:** Climate Tech & Environmental Sensing | Gap 4b (Moderate–Strong) | *Screened Out* | Strong environmental topic, but Topic 6 (64-District Dengue GNN) and Topic 1 (Monsoon Flood SAR Distillation) have richer multi-node spatial ground truth in Bangladesh. |
| **C13** | *Total-Lifecycle Energy Amortization Auditing of SLM-Assisted Green Code & JUnit Test Refactoring (`Intel RAPL` + `NVML`)* | **Cat D, G & M4:** Green Software Engineering | Gap 11 (Moderate–Strong) | *Screened Out* | Requires dedicated physical Linux hardware with `Intel RAPL` MSR access (cannot run on virtualized cloud VMs); incorporated as an evaluation metric inside Topic 5. |
| **C14** | *Density-Ratio Membership Inference Auditing (`DOMIAS`) vs. Minority Subgroup Calibration on Differentially Private Synthetic Tabular Data (`AIM` vs. `CTGAN`)* | **Cat M1 & A:** Privacy Auditing of Synthetic Data | Gap 12 (Strong) | *Screened Out* | Fast, clean tabular benchmark (*AISTATS '23* / *PETS '26*), but slightly narrower systems depth than our Top 8. |
| **C15** | *Photometric & Inertial Covariance Adaptation in Monocular Visual-Inertial Odometry (`DM-VIO`) Under Motion Blur and Illumination Flicker (`EuRoC`/`TUM-VI`)* | **Cat K:** Robotics & Autonomous Odometry | Gap 14 (Moderate–Strong) | *Screened Out* | Steep C++ Lie-algebra (`Sophus`/`Eigen`) learning curve makes 2-semester execution riskier for a general CSE student than Topics 1–8. |

---

## 2. Weighted Scoring and Ranking Matrix of the 8 Shortlisted Topics (Section 9 Compliance)

Every shortlisted topic is scored on a **1–10 scale** ($10 = \text{strongest/most favorable}$) using the **exact 8-criterion weighted formula specified in Section 9**:

$$\text{Weighted Score} = 0.20(\text{Gap}) + 0.15(\text{Impact}) + 0.10(\text{Lit}) + 0.15(\text{Data/Tools}) + 0.15(\text{Eval}) + 0.15(\text{Feasibility}) + 0.05(\text{Pub}) + 0.05(\text{Grad})$$

| Rank | Shortlisted Topic & Category | Gap & Novelty (20%) | Real-World & Academic Impact (15%) | Literature Foundation (10%) | Data, Tool & Resource Access (15%) | Experimental & Eval Clarity (15%) | Two-Semester Feasibility (15%) | Publication Potential (5%) | MS/PhD Portfolio Value (5%) | **Weighted Total (/ 10.00)** |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **#1** | **Topic 1 [Cat L — Disaster/Geospatial]:** *Seeing Through the Monsoon: Optical-to-SAR Distillation & `HAND` Topographic Regularization for Flood Mapping* | 9.5 | 10.0 | 9.5 | 9.5 | 9.5 | 9.0 | 9.5 | 9.5 | **9.48** |
| **#2** | **Topic 2 [Cat A — Cybersecurity]:** *De-Obfuscated Install-to-Sink Slicing & Adversarial Prompt-Injection Auditing for Malicious Packages (`PyPI`/`npm`)* | 9.5 | 9.5 | 9.5 | 9.5 | 9.5 | 9.0 | 9.5 | 9.5 | **9.43** |
| **#3** | **Topic 3 [Cat B — Big Data/DB Systems]:** *Memory-Bounded Columnar Analytics: Workload-Adaptive Parquet Layout & Pushdown in `DuckDB` & `Arrow` (Zero-GPU)* | 9.0 | 9.0 | 9.5 | 10.0 | 9.5 | 9.5 | 9.0 | 9.5 | **9.38** |
| **#4** | **Topic 4 [Cat C — Agri Vision]:** *Breaking the PlantVillage Shortcut: Lesion-Grounded Disentanglement & Counterfactual Mixup (`PlantSeg` $\rightarrow$ `FieldPlant`)* | 9.5 | 9.5 | 9.5 | 9.5 | 9.5 | 9.0 | 9.0 | 9.0 | **9.35** |
| **#5** | **Topic 5 [Cat G — Software Eng.]:** *Closing the Mutation-Adequacy & Oracle-Inversion Gap in Unit Test Generation (`Defects4J` + `EvoSuite` + `Pitest`)* | 9.5 | 9.0 | 9.5 | 9.5 | 9.5 | 8.5 | 9.5 | 9.5 | **9.28** |
| **#6** | **Topic 6 [Cat E/M2 — Public Health]:** *Entomologically Constrained Spatiotemporal GNNs for 64-District Dengue Forecasting in Bangladesh (`OpenDengue` + `ERA5`)* | 9.0 | 10.0 | 9.0 | 9.0 | 9.0 | 9.5 | 9.0 | 9.0 | **9.23** |
| **#7** | **Topic 7 [Cat J/A — Trusted DPI/Crypto]:** *Benchmarking Privacy-Preserving Merkle Transparency Logs (`Sigstore Rekor` + `SD-JWT`) vs. Blockchains (Zero-GPU)* | 9.0 | 9.0 | 9.0 | 9.5 | 9.0 | 9.0 | 8.5 | 9.0 | **9.05** |
| **#8** | **Topic 8 [Cat F/I/H — OS/eBPF or IR]:** *Track 8A: Adaptive Two-Tier `eBPF` Microservice Telemetry (`bpftime`/`DeathStarBench`)* OR *Track 8B: Quantized Hybrid IR & Abstention (`MIRACL`)* | 9.0 | 8.5 | 9.0 | 9.5 | 9.0 | 8.5 | 9.0 | 9.5 | **8.98** |

### Key Trade-Offs Behind the Rankings
* **Why Topic 1 (#1, 9.48) and Topic 2 (#2, 9.43) Lead Overall:** Topic 1 combines **maximum real-world urgency for Bangladesh** (mapping monsoon flood inundation through 100% cloud cover) with a crystal-clear ML/remote-sensing formulation (Privileged `Sentinel-2` Optical $\rightarrow$ `Sentinel-1` SAR distillation + `Copernicus DEM HAND` physical constraints on the compact 14 GB `Sen1Floods11` benchmark). Topic 2 represents the **highest-scoring core CS/Cybersecurity topic**, directly extending *USENIX Security '25* (`MalGuard`) and *ICSE '25* (`SocketAI`) on 100% open GitHub datasets (`DataDog`, `pypi_malregistry`).
* **Why Topic 3 (#3, 9.38) Is the Ultimate Zero-GPU / Non-AI Choice:** If you want a thesis with **zero deep-learning training variance, zero GPU dependency, and elite VLDB/SIGMOD systems rigor**, Topic 3 (`DuckDB` + `Apache Arrow/Parquet` layout optimization under RAM caps on `ClickBench`/`Public BI`) achieves a perfect $10.0$ in Resource Availability and $9.5$ in Two-Semester Feasibility.
* **Why Topic 4 (#4, 9.35) and Topic 6 (#6, 9.23) Excel for Interdisciplinary Impact:** Topic 4 turns the biggest flaw in agricultural AI (`PlantVillage` background bias) into a rigorous causal/saliency study using *Nature Scientific Data 2025* (`PlantSeg`) pixel masks, while Topic 6 solves district-level dengue forecasting across all 64 districts of Bangladesh in $<2\text{ minutes}$ of compute per run.

---

## 3. Complete 15-Section Specifications for Each of the 8 Shortlisted Thesis Topics (Section 10 Compliance)

Below, every shortlisted topic is specified across **all 15 mandatory dimensions** required by Section 10.

---

### Shortlisted Topic 1 [Rank #1 — Category L: Disaster Management, Geospatial Computing & Remote Sensing]

#### 1. Proposed Thesis Title
*Seeing Through the Monsoon: Topography-Guided Cross-Modal Knowledge Distillation from Optical (`Sentinel-2`) to Radar (`Sentinel-1` SAR) Satellite Imagery for All-Weather Flood Inundation Mapping*

#### 2. Domain and Subdomain
* **Primary Domain:** Category L — Disaster Management, Geospatial Computing, and Resilient Communities (bridging Category D: Climate Adaptation & Computer Vision / Remote Sensing).
* **Subdomain:** Multimodal Satellite Earth Observation (`Sentinel-1` C-Band SAR & `Sentinel-2` Multispectral Optical), Cross-Modal Knowledge Distillation (`Privileged Information`), Physics-Guided Topographic Regularization (`HAND`), and Flood Network Accessibility (`OSMnx`).

#### 3. Real-World Problem and Importance
During catastrophic monsoon floods in Bangladesh and South Asia (such as the June 2022 Sylhet/Sunamganj flash floods that inundated $>70\%$ of the division and the August 2024 Feni/Cumilla floods), emergency responders urgently need high-resolution ($10\text{ m}$) satellite flood inundation maps to route rescue boats and relief supplies. However, **optical satellites (`Sentinel-2`, `Landsat`) are 80%–100% blinded by opaque monsoon cloud cover during the entire peak flood window**. While Synthetic Aperture Radar (`Sentinel-1` SAR) penetrates clouds day and night, SAR-only segmentation models suffer severe **false positives** (mistaking wet soil, calm airport runways, or radar shadows behind trees/buildings for floodwater) and **false negatives** (missing floodwater beneath emergent rice paddies or wind-roughened water surfaces). Solving all-weather SAR flood segmentation without requiring cloud-free optical imagery at test time directly supports disaster resilience in the Ganges-Brahmaputra-Meghna delta.

#### 4. Academic Background
Portalés-Julià et al. (*WorldFloods v2*, *Nature Scientific Reports 2023* [L2]) demonstrated strong flood segmentation in `Sentinel-2` optical imagery using Short-Wave Infrared (`SWIR`) and Normalized Difference Water Index (`NDWI`) bands, but noted that thick monsoon clouds completely block optical reflectance. Conversely, Bonafilia et al. (`Sen1Floods11`) and Bountos et al. (*Kuro Siwo*, *NeurIPS 2024* [L1]) established global benchmarks for `Sentinel-1` SAR flood segmentation (`VV` and `VH` polarization backscatter). Recently, Zhao et al. (*Remote Sensing of Environment 2024* [L3]) showed that fusing SAR, Optical, and Digital Elevation Models (`DEM`) improves flood accuracy—**but standard multimodal fusion architectures require both SAR and Optical inputs at inference time**, rendering them useless when monsoon clouds obscure `Sentinel-2`.

#### 5. Specific Research Gap
* **The Validated Gap:** In historical flood archives (`Sen1Floods11` and `Kuro Siwo` [L1]), co-registered **cloud-free `Sentinel-2` (13 optical bands)**, **`Sentinel-1` (`VV`, `VH` radar)**, and **`Copernicus DEM` topography** exist simultaneously for training events. Yet at real-time monsoon deployment, **only `Sentinel-1` SAR + static `DEM` exist**. Existing literature has not systematically combined:
  1. **Privileged Cross-Modal Feature & Logit Distillation (`S1 + S2 + DEM` Teacher $\rightarrow$ `S1 + DEM` All-Weather Student)** so the SAR encoder learns optical-aligned water/vegetation representations without needing `Sentinel-2` at test time;
  2. **Physics-Guided Hydrological Regularization using Height Above Nearest Drainage (`HAND`) and Slope**, which explicitly penalizes radar-shadow false positives on steep terrain or elevated ridges; and
  3. **Downstream Topological Road-Network Impact Evaluation (`OSMnx` [E12, L6])**, evaluating whether improved pixel IoU actually translates into more accurate detection of flooded road segments and isolated hospital/shelter subgraphs in Bangladesh.

#### 6. Research Questions & Falsifiable Hypotheses
* **RQ1 (Privileged Optical-to-SAR Cross-Modal Distillation):** Does training an all-weather `Sentinel-1` (`VV`, `VH`, `VV/VH`) + `DEM` student network via multi-scale spatial feature alignment and temperature-scaled logit distillation from a privileged `Sentinel-1 + Sentinel-2 (NDWI/MNDWI/SWIR)` teacher significantly improve flood-class IoU ($\text{IoU}_{\text{flood}}$) on unseen geographic flood basins compared to SAR-only training?
  * *Hypothesis H1:* Cross-modal distillation improves $\text{IoU}_{\text{flood}}$ by $\ge 4.5\text{--}8.0$ percentage points on held-out `Sen1Floods11` geographic test splits (e.g., `Mekong`, `Bolivia`, `Somalia`) without adding a single parameter or millisecond of latency at inference time.
* **RQ2 (Topography-Guided Hydrological Regularization):** How effectively does incorporating static `Copernicus GLO-30 DEM` derivatives (**Height Above Nearest Drainage — `HAND`**, local slope, and topographic wetness index) alongside a differentiable **Drainage-Consistency Penalty** suppress SAR radar-shadow and wet-soil false positives?
  * *Hypothesis H2:* Conditioning on `HAND` + slope and penalizing uphill flood transitions reduces False Positive Rate (commission error) on non-flooded upland/shadow pixels by $\ge 30\%$ compared to unconstrained SAR segmentation.
* **RQ3 (Actionable Disaster Impact on Road Network Accessibility in Bangladesh):** When applied to `Sentinel-1` SAR imagery of the 2022 Sylhet/Sunamganj or 2024 Feni monsoon floods overlaid on `OpenStreetMap` road networks (`OSMnx`), how accurately do the distilled flood masks identify inundated road links and shelter travel-time disruptions compared to standard SAR thresholding (`Otsu`), SAR-only U-Net, and Copernicus EMS reference maps?
  * *Hypothesis H3:* The distilled + `HAND`-regularized student achieves $\ge 10\%$ higher F1-score in identifying severed road segments and flooded union parishads than SAR-only baselines.

#### 7. Proposed Methodology
```mermaid
flowchart LR
    subgraph Training["Training Phase (Cloud-Free Co-Registered S1 + S2 + DEM)"]
        T_In["Privileged Teacher Inputs:\nSentinel-2 (13 Bands + NDWI/MNDWI)\n+ Sentinel-1 (VV, VH) + HAND/Slope"] --> Teacher["Frozen/Co-Trained Teacher\n(SegFormer-B2 / ResNet50-UNet)"]
        S_In["All-Weather Student Inputs:\nSentinel-1 SAR (VV, VH, VV/VH)\n+ Copernicus DEM (HAND, Slope)"] --> Student["Lightweight All-Weather Student\n(SegFormer-B0 / MobileNetV3-UNet)"]
        Teacher -.->|"1. Multi-Scale Feature L2/Cosine Align\n2. Masked Flood Logit KD"| Student
        Student --> PhysLoss["3. Hydrological HAND & Uphill\nElevation Consistency Loss"]
    end
    subgraph Inference["Monsoon Deployment Phase (100% Cloud Cover — No S2 Needed)"]
        M_In["Real-Time Monsoon Inputs:\nSentinel-1 SAR + Static HAND/Slope"] --> M_Stu["Trained All-Weather Student"]
        M_Stu --> FloodMask["10m Flood Inundation Map"]
        FloodMask --> OSM["OSMnx Road Graph Overlay:\nFlooded Roads & Shelter Isolation"]
    end
```
1. **Data Preparation & Hydrological Feature Engineering:** Load the 4,831 $512\times 512$ co-registered `Sentinel-1` + `Sentinel-2` chips from `Sen1Floods11` (specifically using the 446 human-labeled expert polygons + 4,385 weakly labeled chips across 11 global flood events, including `Mekong` and `India`). Co-register 30m `Copernicus GLO-30 DEM` elevation, slope, and `HAND` layers via Google Earth Engine / `pysheds` / `rasterio`.
2. **Privileged Teacher Training:** Train a multimodal teacher (`ResNet-34/50 U-Net` or `SegFormer-B2`) taking stacked `S1 (VV, VH)` + `S2 (B2, B3, B4, B8, B11, B12, NDWI, MNDWI)` + `DEM (Elevation, Slope, HAND)` on the training flood events.
3. **Cross-Modal Distillation & Topographic Loss:** Train a compact all-weather student (`MobileNetV3-UNet` or `SegFormer-B0`) taking **only `S1 (VV, VH, VV-VH ratio)` + `DEM (Slope, HAND)`**. Optimize a composite loss:
   $$\mathcal{L}_{\text{total}} = \mathcal{L}_{\text{Dice+Focal}}(y, \hat{y}_S) + \lambda_{\text{KD}} \mathcal{L}_{\text{KL}}(\sigma(z_T/\tau), \sigma(z_S/\tau)) + \lambda_{\text{feat}} \|\phi_S(x_{\text{S1}}) - \phi_T(x_{\text{S1,S2}})\|_2^2 + \lambda_{\text{topo}} \mathcal{L}_{\text{HAND}}(\hat{y}_S, H, \nabla E)$$
   where $\mathcal{L}_{\text{HAND}}$ penalizes high flood probability on pixels with $\text{HAND} > h_{\max}$ and steep slope $\nabla E > 15^\circ$, as well as neighboring pixel pairs where a higher-elevation pixel is predicted flooded while its lower-elevation drainage neighbor is predicted dry.
4. **Bangladesh Monsoon Case Study & `OSMnx` Evaluation:** Export 2–3 real `Sentinel-1` SAR scenes + Copernicus EMS / UNOSAT reference flood extents from the **2022 Sylhet or 2024 Feni flood in Bangladesh** via Google Earth Engine (`GEE` Python API), overlay the predicted $10\text{ m}$ flood raster onto the district's `OpenStreetMap` road network using `OSMnx` [E12, L6], and compute severed road segments and hospital/cyclone-shelter reachability.

#### 8. Datasets, Tools, Simulators, or Hardware
* **Primary Benchmark Dataset:** **`Sen1Floods11`** ([https://github.com/cloudtostreet/Sen1Floods11](https://github.com/cloudtostreet/Sen1Floods11), CC-BY 4.0; **only ~14 GB total** on Google Cloud Storage, directly downloadable via `gsutil` or Python without approval). Contains 4,831 $512\times 512$ $10\text{ m}$ patches with paired `Sentinel-1`, `Sentinel-2`, and expert hand-labeled flood masks across 11 global flood events (including **India/Assam** and **Mekong/Cambodia**!).
* **Secondary Multi-Temporal SAR Benchmark (Optional/Extension):** **`Kuro Siwo`** ([https://github.com/Orion-AI-Lab/KuroSiwo](https://github.com/Orion-AI-Lab/KuroSiwo), *NeurIPS 2024* [L1]; provides pre-flood + post-flood `Sentinel-1` + `DEM` pairs).
* **Topography & Bangladesh Case Study Data:** **`Copernicus GLO-30 DEM`** & **`MERIT Hydro HAND`** (free via Google Earth Engine `ee.ImageCollection("COPERNICUS/DEM/GLO30")` and `MERIT/Hydro/v1_0_1`); **Copernicus EMS / UNOSAT Bangladesh 2022/2024 Flood Vector Maps** (`https://emergency.copernicus.eu/`); **OpenStreetMap (`OSMnx`)** (`pip install osmnx`).
* **Software & Compute Requirements:** Python, `PyTorch`, `segmentation_models_pytorch` (`smp`), `rasterio`, `geopandas`, `osmnx`, `earthengine-api`. **Compute:** Training 4,831 $512\times 512$ chips takes **~45–90 minutes per model on a single free Google Colab T4 or Kaggle T4$\times$2 GPU (16 GB VRAM)**. Cost: **$\$0$**.

#### 9. Baseline Methods and Evaluation Metrics
* **Baselines:**
  1. Classical SAR Thresholding (`Otsu` global/local bimodal backscatter thresholding on `VV`/`VH`).
  2. SAR-Only U-Net (`ResNet-34` / `MobileNetV3`) and SAR-Only `SegFormer-B0` (trained on `S1` only).
  3. SAR + DEM Concatenation (`S1 + HAND/Slope` without optical teacher distillation).
  4. Privileged Upper Bound (`S1 + S2 + DEM` Teacher evaluated when cloud-free optical is available).
* **Evaluation Metrics:**
  * *Pixel Segmentation (on strictly held-out geographic flood events in `Sen1Floods11`, e.g., `Bolivia` & `Mekong` test splits):* **Flood-Class Intersection-over-Union ($\text{IoU}_{\text{flood}}$)**, **Macro-F1**, **Omission Error Rate (False Negatives)**, **Commission Error Rate (False Positives)**, and **Expected Calibration Error (`ECE`)**.
  * *Physical Plausibility:* **Hydrological Violation Rate ($\text{HVR}\%$)**—percentage of predicted flood pixels violating local drainage/slope constraints.
  * *Disaster Network Impact:* **Flooded Road Segment F1-Score** and **Mean Emergency Travel-Time Error (minutes)** on the Sylhet/Feni `OSMnx` road graph.
* **Statistical Validation:** Paired bootstrap confidence intervals (1,000 resamples over test image chips) and Wilcoxon signed-rank test ($p < 0.01$ with Holm-Bonferroni correction) on chip-level $\text{IoU}_{\text{flood}}$ across baselines.

#### 10. Expected Contribution
* *Research Contribution vs. Software Project:* You are **not** building a generic GIS web dashboard. You are contributing: (1) a **Privileged Optical-to-SAR Knowledge Distillation framework** that transfers cloud-free multispectral water/vegetation discrimination into an all-weather radar student at zero inference cost, (2) a **Hydrological `HAND`/Drainage Regularizer** that eliminates radar-shadow false alarms, and (3) a reproducible **Flood-to-Road-Accessibility (`OSMnx`) evaluation pipeline** validated on South Asian monsoon floods.

#### 11. Main Risks and Limitations (Including Null-Result Publishability)
* *Risk 1 (Misalignment or temporal gap between `Sentinel-1` and `Sentinel-2` overpass dates):* In `Sen1Floods11`, all 4,831 chips are already pre-selected and co-registered for near-simultaneous S1/S2 flood acquisition!
* *Risk 2 (Null-Hypothesis Outcome — Feature Distillation vs. Topographic Priors):* Even if adding `Copernicus DEM HAND` + slope and the hydrological drainage penalty accounts for $70\%$ of the accuracy gain while S2$\rightarrow$S1 feature distillation adds a smaller $+2\%$ boost, **rigorously decoupling and quantifying how much of the SAR-Optical performance gap is closed by topographic priors vs. cross-modal representation distillation** is a highly publishable empirical remote-sensing contribution (*IEEE GRSL*, *JSTARS*, *IGARSS*, *ACM COMPASS*).

#### 12. Fallback Plan
* **If Google Earth Engine export or `Kuro Siwo` download is slow:** Run 100% of training, ablation, and cross-basin evaluation on **`Sen1Floods11` alone** (~14 GB total, which already includes multi-band `Sentinel-1` and `Sentinel-2` GeoTIFFs with global coordinates to fetch `SRTM`/`Copernicus DEM` in 10 minutes via `elevation`/`rasterio`), and run the `OSMnx` road-network overlay on a single $20\text{ km} \times 20\text{ km}$ bounding box of **Sylhet City / Sunamganj**.

#### 13. Two-Semester Timeline & Minimum Viable Thesis
* **Semester 1 (Weeks 1–15 — Literature, `Sen1Floods11` + `HAND` Pipeline & Baseline Benchmarks):**
  * *Weeks 1–3:* Literature review ([L1–L6]); download `Sen1Floods11` (`hand_labeled` + `weakly_labeled` splits) and append `Copernicus DEM` slope & `HAND` channels to each GeoTIFF chip.
  * *Weeks 4–7:* Implement data loaders and evaluate Baseline 1 (`Otsu`), Baseline 2 (SAR-Only U-Net/`SegFormer`), Baseline 3 (`S1 + HAND`), and the Privileged Teacher (`S1 + S2 + HAND`) on standard `Sen1Floods11` geographic holdout splits.
  * *Weeks 8–11:* Implement the **Logit + Spatial Feature Knowledge Distillation (`S2 Teacher -> S1 Student`)** pipeline (**RQ1**).
  * *Weeks 12–15:* Compile Semester 1 Pre-Defence report with complete `Sen1Floods11` cross-basin $\text{IoU}_{\text{flood}}$ tables and visual error maps (**Minimum Viable Thesis achieved**).
* **Semester 2 (Weeks 1–15 — Hydrological Loss, Bangladesh `OSMnx` Case Study & Final Thesis):**
  * *Weeks 1–4:* Implement the differentiable **Hydrological `HAND` & Uphill Drainage Penalty** and run full ablations across teacher architectures and loss weights (**RQ2**).
  * *Weeks 5–8:* Execute the **Bangladesh Monsoon Flood Case Study (Sylhet 2022 / Feni 2024)** using `Sentinel-1` + `OSMnx` road network accessibility analysis (**RQ3**).
  * *Weeks 9–11:* Run paired bootstrap/Wilcoxon statistical tests, model compression/latency checks, and qualitative failure analysis (e.g., dense urban vs. flooded paddy fields).
  * *Weeks 12–15:* Write final thesis chapters, release open-source PyTorch code, and complete Final Defence.

#### 14. Suitability for an Undergraduate CSE Student
* **Required Skills:** Python, intermediate `PyTorch` (2D CNNs / U-Net segmentation), basic geospatial array handling (`numpy`/`rasterio`).
* **Difficulty Level:** **Moderate (8/10 feasibility).** Standard $512\times 512$ 2D image segmentation in `segmentation_models_pytorch` takes <150 lines of clean PyTorch code; no custom CUDA kernels or giant 3D video models required.

#### 15. Relevance to Future Graduate Study (Master's/PhD & Scholarships)
* **Graduate Admissions & Scholarship Value:** **Climate AI, Earth Observation, and Physics-Informed Machine Learning** are top priority areas for **Fulbright, Erasmus Mundus, Commonwealth Scholarships, MIT/Stanford/ETH/TUM Climate & Sustainability labs, NASA Harvest, and ESA Φ-lab**. Presenting a thesis that solves all-weather monsoon flood mapping in Bangladesh with rigorous cross-modal distillation and hydrological constraints creates an unforgettable narrative on a Statement of Purpose (SoP).
* **Target Venues:** *IEEE Geoscience and Remote Sensing Letters (GRSL)*, *IEEE JSTARS*, *International Journal of Applied Earth Observation and Geoinformation (JAG)*, *ACM COMPASS*, *NeurIPS Tackling Climate Change with ML Workshop*, *IGARSS*.

---

### Shortlisted Topic 2 [Rank #2 — Category A: Cybersecurity — Software Supply-Chain Security]

#### 1. Proposed Thesis Title
*De-Obfuscated Install-to-Sink Program Slicing and Adversarial Prompt-Injection Auditing for Malicious Package Detection in Open-Source Registries (`PyPI` and `npm`)*

#### 2. Domain and Subdomain
* **Primary Domain:** Category A — Cybersecurity, Privacy, and Digital Trust (bridging Category G: Program Analysis & Software Engineering).
* **Subdomain:** Software Supply-Chain Security, Open-Source Package Registry Malware Triage, Static AST Program Slicing, and Adversarial Machine Learning in Security Scanners.

#### 3. Real-World Problem and Importance
Modern software applications depend on hundreds of transitive open-source packages from `PyPI` (Python) and `npm` (JavaScript). Attackers routinely upload thousands of malicious packages (via typosquatting, dependency confusion, or compromised maintainer tokens) designed to steal cloud credentials (`AWS_SECRET_ACCESS_KEY`, `.ssh`, browser cookies, crypto wallets) during `pip install` or `npm install`. Registry defenders face a severe dilemma: traditional static rule scanners (`Bandit4Mal`, DataDog `GuardDog`) flag any package calling network or OS process APIs, generating **$15\%\text{--}40\%$ false positives** on legitimate packages (Vu et al., *ICSE '23* [A4]). Conversely, newly proposed LLM-based package analyzers (`MalGuard`, *USENIX Security '25* [A1]; `SocketAI`, *ICSE '25* [A2]) are vulnerable to **trivial string/reflection obfuscation** and **in-code indirect prompt injection**, where malware authors embed benign-sounding developer comments or variable names to trick the LLM into declaring the malware safe.

#### 4. Academic Background
Vu et al. (*Bad Snakes*, *ICSE 2023* [A4]) demonstrated that rule-based scanners overwhelm PyPI administrators with false alarms on benign install scripts. Guo et al. (*ASE 2023* [A3]) curated `pypi_malregistry` (>10,000 malicious PyPI packages), proving that $>40\%$ of wild supply-chain malware hides malicious sinks (`subprocess`, `urllib`, `socket`, `eval`) behind multi-stage encoding (`base64`, `hex`, `zlib`, `chr()` concatenation) triggered from `setup.py` or `__init__.py`. Recently, Gao et al. (*MalGuard*, *USENIX Security 2025* [A1]) used static call-graph centrality to feed suspicious API subgraphs to an LLM, and Zahan et al. (*SocketAI*, *ICSE 2025* [A2]) applied iterative LLM self-refinement to `npm` alerts.

#### 5. Specific Research Gap
* **The Validated Gap:** Neither `MalGuard` (*USENIX '25* [A1]) nor `SocketAI` (*ICSE '25* [A2]) performs **static AST constant-folding and entropy-guided de-obfuscation prior to call-graph slicing** (causing static call-graph extractors like `PyCG` to miss edges hidden inside `exec(base64.b64decode(...))`), nor do they evaluate **adversarial in-code prompt injection** (injecting benign-explaining docstrings/comments or benign identifier renamings into malicious packages). Furthermore, no study has tested whether **AST comment-stripping + canonical identifier normalization + hybrid structural-graph (`LightGBM`) and open-weights SLM (`Qwen2.5-Coder`) classification** can defeat both obfuscation and prompt injection at $<1\%$ False Positive Rate.

#### 6. Research Questions & Falsifiable Hypotheses
* **RQ1 (Static AST De-Obfuscation + Entry-to-Sink Slicing vs. Benign False Positives):** How does coupling static AST constant-folding/encoding-unrolling with inter-procedural **Entry-Point-to-Sink Data-Flow Slicing** (`setup.py`/`__init__.py`/`preinstall` $\rightarrow$ sensitive OS/network sinks) affect malware recall and False Positive Rate (FPR) on "hard benign" install-heavy packages compared to `Bandit4Mal`, `GuardDog`, and raw call-graph centrality (`MalGuard`)?
  * *Hypothesis H1:* Static AST constant-folding recovers $>80\%$ of obfuscated sink edges missed by standard static call graphs and reduces FPR on benign install-script packages by $\ge 3\times$ over `Bandit4Mal` and `GuardDog`.
* **RQ2 (Vulnerability of LLM Package Scanners to In-Code Indirect Prompt Injection):** To what extent do semantics-preserving adversarial code transformations—specifically ($O_1$) injecting benign developer comments/docstrings, ($O_2$) injecting system-override prompt comments, and ($O_3$) renaming malicious variables to benign identifiers—degrade the recall of open-weights code LLMs (`Qwen2.5-Coder-7B`, `Llama-3.1-8B`) using `MalGuard`/`SocketAI` prompts?
  * *Hypothesis H2:* In-code comment and identifier perturbations inflate the False Negative Rate (missed malware) of un-normalized LLM package scanners by $\ge 25\text{--}45$ percentage points.
* **RQ3 (Neuro-Symbolic Defense via AST Canonicalization + Structural/Semantic Fusion):** Can a two-stage pipeline—which strips all comments/docstrings, canonicalizes user identifiers (`ID_1`, `FUNC_1`) on the de-obfuscated entry-to-sink slice, and fuses structural AST/sink-path features (`LightGBM`) with a LoRA-tuned/prompt-hardened SLM—maintain $\ge 95\%$ recall at $\le 1\%$ FPR across both clean and adversarially perturbed malware?
  * *Hypothesis H3:* AST canonicalization + structural-semantic ensemble restores $>94\%$ recall under all 4 evasion operators while executing in $<0.5\text{ seconds}$ per package.

#### 7. Proposed Methodology
1. **Safe Static Corpus Construction (Zero Malware Execution):** Download source archives (`.tar.gz`/`.whl`/`.tgz`) from the **DataDog Malicious Software Packages Dataset** and **`pypi_malregistry`** alongside 10,000 benign `PyPI`/`npm` packages (oversampling 2,000 "hard benign" packages that legitimately use `setup.py` extensions, `urllib`, `requests`, `subprocess`, or `ctypes`). **Strict Safety Protocol:** Parse files exclusively as raw text/ASTs using Python `ast` and `tree-sitter` inside a network-disabled container; **never execute or `pip install` any package**.
2. **Multi-Pass Static AST De-Obfuscator & Entry-to-Sink Slicer:** Implement a static AST rewriter that detects high-entropy string literals (Shannon entropy $H > 4.5$) and statically folds deterministic decoding functions (`base64.b64decode`, `bytes.fromhex`, `binascii.unhexlify`, `zlib.decompress`, `codecs.decode(..., 'rot13')`, and `chr()`/`join()` arithmetic) before extracting backward/forward program slices connecting install/import entry points to sensitive sinks.
3. **Adversarial Evasion Benchmark ($O_1\text{--}O_4$):** Apply 4 automated AST transformations to 500 verified malicious packages (`O1`: benign docstring/comment framing; `O2`: indirect prompt-injection instruction override; `O3`: benign variable/function renaming; `O4`: 2-layer Base64+Zlib wrapping).
4. **Defense & Ablation Evaluation:** Compare `Bandit4Mal`, `GuardDog`, un-normalized `MalGuard`/`SocketAI` LLM prompts, standalone `LightGBM` over 45 structural AST/entropy/sink-graph features, and the proposed **Canonicalized-Slice `LightGBM` + `Qwen2.5-Coder` Hybrid**.

#### 8. Datasets, Tools, Simulators, or Hardware
* **Public Datasets:**
  * **DataDog Malicious Software Packages Dataset (`PyPI` & `npm`):** [https://github.com/DataDog/malicious-software-packages-dataset](https://github.com/DataDog/malicious-software-packages-dataset) (Open-source, verified real-world malicious packages).
  * **PyPI MalRegistry (Guo et al., *ASE '23* [A3]):** [https://github.com/lxyeternal/pypi_malregistry](https://github.com/lxyeternal/pypi_malregistry) (>10,000 malicious PyPI package versions in static archive format).
  * **Backstabber's Knife Collection:** [https://dasfreak.github.io/Backstabbers-Knife-Collection/](https://dasfreak.github.io/Backstabbers-Knife-Collection/).
* **Tools & Models:** DataDog `GuardDog` (`https://github.com/DataDog/guarddog`), `Bandit4Mal`, Python `ast`, `tree-sitter-python`, `tree-sitter-javascript`, `PyCG` (`https://github.com/vitsalis/PyCG`), `LightGBM`, `Qwen/Qwen2.5-Coder-7B-Instruct` (4-bit AWQ/GGUF).
* **Compute Requirements:** **100% Laptop CPU** for AST de-obfuscation, slicing, `GuardDog`, and `LightGBM` (<15 minutes total), plus **1 free Google Colab / Kaggle T4 GPU** for `Qwen2.5-Coder-7B` inference. Cost: **$\$0$**.

#### 9. Baseline Methods and Evaluation Metrics
* **Baselines:** (1) `Bandit4Mal`, (2) DataDog `GuardDog` (Semgrep supply-chain rules), (3) `MalGuard`-style raw call-graph centrality + LLM [A1], (4) `SocketAI`-style iterative LLM self-refinement [A2], and (5) Structural `LightGBM` without AST de-obfuscation.
* **Metrics:** Precision, Recall, Macro-F1, PR-AUC, **False Positive Rate at 95% Recall ($\text{FPR}@95\%\text{TPR}$)** on "Hard Benign" install packages, **Adversarial Attack Success Rate ($\text{ASR}\%$)** across $O_1\text{--}O_4$, and Mean Analysis Latency (ms/package).
* **Statistical Tests:** McNemar's test on paired clean vs. adversarial package detections; Wilcoxon signed-rank test on $\text{ASR}\%$; 10,000-sample paired bootstrap for 95% confidence intervals on PR-AUC.

#### 10. Expected Contribution
* *Research Contribution vs. Software Project:* Rather than building a simple CLI wrapper around `GuardDog`, this thesis contributes: (1) a static AST constant-folding de-obfuscator and install-to-sink slicer that exposes hidden call edges, (2) the **first empirical security audit of indirect in-code prompt injection against LLM supply-chain detectors**, and (3) an AST-canonicalized neuro-symbolic defense.

#### 11. Main Risks and Limitations (Including Null-Result Publishability)
* *Risk 1 (Malware Handling Safety):* Completely mitigated by static archive inspection (`tarfile`/`ast`/`tree-sitter`) inside a non-networked container without ever executing code.
* *Risk 2 (Null Outcome — `LightGBM` vs. LLM):* If structural `LightGBM` trained on de-obfuscated entry-to-sink AST features achieves equal or higher F1 than the 7B LLM while being $100\%$ immune to prompt injection and $200\times$ faster on CPU, **proving that static de-obfuscation + gradient-boosted structural trees eliminates the need for expensive, prompt-vulnerable LLMs in registry malware scanning** is a major publishable finding!

#### 12. Fallback Plan
* **Scope Reduction if Multi-Language Parsing Takes Too Long:** Build the deep AST constant-folder and entry-to-sink slicer **100% for Python (`PyPI`)** using Python's native `ast` module + `pypi_malregistry` + `DataDog`'s PyPI split, and evaluate `npm` on a 500-package `tree-sitter` subset (or keep the entire thesis focused strictly on the `PyPI` ecosystem, matching `MalGuard` [A1], `Guo et al.` [A3], and `Vu et al.` [A4]).

#### 13. Two-Semester Timeline & Minimum Viable Thesis
* **Semester 1 (Weeks 1–15 — Safe Corpus, Static De-Obfuscating Slicer & RQ1 Baseline Audit):**
  * *Weeks 1–3:* Literature review ([A1–A5]); set up safe static extraction scripts; curate 3,000 malicious and 6,000 benign PyPI packages (including 1,500 hard-benign install packages).
  * *Weeks 4–7:* Implement the Static AST Constant-Folder/De-Obfuscator (`Base64`/`hex`/`zlib`/`chr`) and Entry-to-Sink Slicer.
  * *Weeks 8–11:* Evaluate `Bandit4Mal`, `GuardDog`, and structural `LightGBM` before and after de-obfuscated slicing (**RQ1**).
  * *Weeks 12–15:* Deliver Semester 1 Pre-Defence with complete RQ1 precision/recall/FPR tables (**Minimum Viable Thesis achieved**).
* **Semester 2 (Weeks 1–15 — Adversarial Prompt-Injection Audit, Canonicalized Defense & Final Thesis):**
  * *Weeks 1–4:* Generate the 4-operator Adversarial Evasion Benchmark ($O_1\text{--}O_4$) and audit `Qwen2.5-Coder-3B/7B` (`MalGuard`/`SocketAI` prompts) to measure $\text{ASR}\\%$ (**RQ2**).
  * *Weeks 5–8:* Implement AST Comment-Stripping + Identifier Canonicalization + Hybrid `LightGBM`/SLM defense and run ablations (**RQ3**).
  * *Weeks 9–11:* Run McNemar/bootstrap statistical tests, latency profiling, and false-positive/false-negative taxonomy.
  * *Weeks 12–15:* Write final thesis chapters, package reproducible static analysis artifact, and complete Final Defence.

#### 14. Suitability for an Undergraduate CSE Student
* **Required Skills:** Strong Python programming, familiarity with Abstract Syntax Trees (Python's built-in `ast` module is very easy to learn), `scikit-learn`/`LightGBM`, and basic LLM prompting via HuggingFace/`Ollama`.
* **Difficulty Level:** **Moderate (8.5/10 feasibility).**

#### 15. Relevance to Future Graduate Study (Master's/PhD & Scholarships)
* **Graduate Admissions Value:** Software Supply-Chain Security and Adversarial ML for Security are top priorities at US/European security & SE labs (Purdue, NCSU, CMU, CISPA, TU Delft, Waterloo, KTH). Extending *USENIX Security '25* and *ICSE '25* papers immediately signals PhD-level readiness.
* **Target Venues:** *USENIX Security*, *IEEE/ACM ICSE*, *ASE*, *MSR (Mining Software Repositories)*, *RAID*, *ACM CCS Workshop on Software Supply Chain Offensive Research and Ecosystem Defenses (SCORED)*.

---

### Shortlisted Topic 3 [Rank #3 — Category B: Big Data, Data Engineering & Columnar Databases — 100% Non-AI / Zero-GPU]

#### 1. Proposed Thesis Title
*Memory-Bounded Columnar Analytics on Commodity Hardware: Workload-Adaptive Parquet Physical Layout Optimization and Sub-Row-Group Predicate Pushdown in DuckDB and Apache Arrow*

#### 2. Domain and Subdomain
* **Primary Domain:** Category B — Big Data, Data Engineering, and Data-Centric Computing (bridging Category H: Database Performance & Query Optimization and Category I: Efficient Computing).
* **Subdomain:** Columnar Storage Formats (`Apache Parquet v2`), Embedded Analytical Execution Engines (`DuckDB`, `Apache Arrow`, `Polars`), Sub-Row-Group Predicate Pushdown (`PageIndex` & Split-Block Bloom Filters), and Memory-Constrained Query Processing.

#### 3. Real-World Problem and Importance
Data engineering teams, scientific researchers, and organizations in developing regions increasingly store tens of millions of analytical records in `Apache Parquet` files and query them locally or in lightweight containers using embedded engines (`DuckDB`, `Polars`, `PyArrow`) instead of paying thousands of dollars for cloud data warehouses (`Snowflake`, `BigQuery`). However, almost all data pipelines write Parquet files using **blind default physical layouts** (1M-row row groups, unsorted insertion order, coarse row-group min/max statistics, and unbudgeted dictionary/Bloom encodings). When `DuckDB` or `PyArrow` queries these default files under a **strict RAM limit ($1\text{--}4\text{ GB}$)**, two severe bottlenecks occur: (1) **massive I/O read amplification** (because unsorted columns render row-group min/max zone maps useless, forcing the engine to read and decompress $90\%+$ irrelevant disk pages), and (2) **Out-of-Memory (OOM) crashes or disk-spill thrashing** caused by materializing oversized row-group buffers and unpruned string dictionaries.

#### 4. Academic Background
Zeng, Hui, Shen, Pavlo, McKinney, & Zhang (*PVLDB 2023* [B1]) conducted a landmark empirical evaluation of `Parquet` and `ORC`, demonstrating that legacy 1M-row group sizes, dictionary fallback overhead, and lack of fine-grained skipping bottleneck modern analytical scans. Concurrently, Kuschewski et al. (*BtrBlocks*, *SIGMOD 2023* [B2]), Afroozeh & Boncz (*FastLanes*, *PVLDB 2023* [B3]), and Afroozeh et al. (*ALP*, *SIGMOD 2024 Best Artifact* [B4]) introduced SIMD-accelerated columnar encodings, while Kuiper, Groß, Boncz, & Mühleisen (*PVLDB 2025* [B6]) analyzed out-of-core hash-join memory management in `DuckDB`, and Hao et al. (*LiquidCache*, *PVLDB 2025* [B7]) demonstrated pushdown transcoding in `Apache DataFusion`.

#### 5. Specific Research Gap
* **The Validated Gap:** While Zeng et al. (*PVLDB '23* [B1]) benchmarked static format defaults and Kuiper et al. (*PVLDB '25* [B6]) optimized internal join spilling in `DuckDB`, **no study has formulated and evaluated a Workload-Adaptive, Memory-Bounded Parquet Physical Layout Optimizer (`ParquetTune`)** that takes a representative SQL query workload and a target container RAM budget ($M_{\max} \in \{512\text{ MB}, 1\text{ GB}, 2\text{ GB}, 4\text{ GB}\}$) and jointly optimizes:
  1. **Multi-Column Space-Filling Curve Ordering** (Lexicographical vs. **Z-Order Morton Coding / Hilbert Curve** clustering over frequently filtered columns) to maximize sub-row-group zone-map pruning;
  2. **Row-Group vs. Data-Page Granularity with `Parquet PageIndex` (`ColumnIndex` + `OffsetIndex`)** to bound peak scan buffer memory below $M_{\max}$ while avoiding metadata bloat; and
  3. **Knapsack-Budgeted Split-Block Bloom Filter (`SBBF`) Bit Allocation** across high-cardinality point-lookup columns (allocating a fixed e.g. $2\%$ file-size budget across columns proportional to query filter frequency $\times$ distinct count).

#### 6. Research Questions & Falsifiable Hypotheses
* **RQ1 (Scan Memory & I/O Amplification Anatomy under Strict RAM Caps):** How do `Parquet` row-group size ($16\text{K}$ to $1\text{M}$ rows), `PageIndex` offset granularity, and compression/encoding schemes (`ZSTD`, `LZ4`, `DELTA_BINARY_PACKED`, `BYTE_STREAM_SPLIT`) affect **I/O read amplification**, **peak RSS memory footprint**, and **OOM survival rate** in `DuckDB` and `PyArrow` under strict memory limits ($512\text{ MB}\text{--}4\text{ GB}$)?
  * *Hypothesis H1:* Default 1M-row unsorted Parquet layouts cause $4\times\text{--}12\times$ higher I/O read amplification and trigger OOM failures on multi-column string scans at $\le 1\text{ GB}$ RAM, whereas right-sized row groups ($64\text{K}\text{--}128\text{K}$) with `PageIndex` enabled reduce peak scan memory by $\ge 55\%$ with $<3\%$ storage overhead.
* **RQ2 (Multi-Column Z-Order / Hilbert Clustering vs. Lexicographical Sorting for Sub-Row-Group Pruning):** On workloads with multi-attribute range and equality predicates (`ClickBench` and `TPC-H`), how does Z-order (Morton) bit-interleaved sorting compare against single-column lexicographical sorting in page-skipping efficiency and end-to-end query latency?
  * *Hypothesis H2:* Lexicographical sorting degrades to $<10\%$ page pruning on secondary/tertiary filter columns, whereas Z-order clustering over the top-$k$ range-filtered columns achieves $45\%\text{--}75\%$ page skipping across all co-filtered dimensions and cuts median query latency by $\ge 2.2\times$.
* **RQ3 (Knapsack-Budgeted Bloom Filter + Layout Optimizer `ParquetTune`):** Can a lightweight cost-model advisor (`ParquetTune`)—which solves a 0-1 knapsack problem to allocate Split-Block Bloom Filter bits to high-cardinality equality columns and selects Z-order keys for range columns—outperform both `DuckDB`/`PyArrow` default layouts and uniform Bloom filter allocation under a fixed disk-overhead budget ($\le 3\%$ file size) and fixed rewrite time budget?
  * *Hypothesis H3:* `ParquetTune` reduces workload total execution time by $\ge 2.5\times$ and I/O bytes read by $\ge 60\%$ on `ClickBench` and `Public BI` compared to standard `Parquet` defaults while staying strictly within the $3\%$ storage budget.

#### 7. Proposed Methodology
```mermaid
flowchart LR
    A["Input: Raw Dataset + SQL Query Log\n+ Target RAM Cap (e.g., 1 GB)"] --> B["Workload & Data Profiler:\n1. Predicate Selectivity & Access Freq\n2. Column NDV, Skew & Run-Length"]
    B --> C["ParquetTune Cost-Model Optimizer:\n- Range Cols -> Z-Order Morton Sort Keys\n- High-NDV Point Cols -> Knapsack Bloom Bits\n- RAM Cap -> Row-Group & PageIndex Sizing"]
    C --> D["Single-Pass Streaming Rewriter\n(DuckDB / PyArrow C++ Engine)"]
    D --> E["Containerized Benchmark Execution\n(Docker --memory=512m / 1g / 2g / 4g)\non ClickBench, TPC-H & Public BI"]
```
1. **Experimental Testbed (100% CPU, Strict `cgroups` Memory Isolation):** Run `DuckDB (v1.1+)` and `Apache Arrow / PyArrow (v17+)` inside Linux Docker containers with hard `cgroups v2` memory limits (`--memory=512m`, `1g`, `2g`, `4g`, `--memory-swap=0` for strict RAM tests, plus controlled NVMe spill tests) and cold OS page-cache drops (`echo 3 > /proc/sys/vm/drop_caches`) to measure true disk I/O vs. warm cache performance.
2. **Workload Profiler & `ParquetTune` Optimizer:** Parse SQL workloads using `sqlglot` to extract column filter frequencies (equality `=`, `IN` vs. range `BETWEEN`, `<`, `>`) and join keys. Compute column synopsis statistics (Normalized Distinct Values `NDV`, Zipfian skew, sortedness run-length) via a single fast `DuckDB` `SUMMARIZE` pass.
3. **Z-Order Morton Key & Knapsack SBBF Allocation:** Map top-$k$ ($k \in \{2,3,4\}$) range-filtered columns to rank-normalized integers and compute a 64-bit interleaved Morton (Z-order) code in vectorized SQL/Arrow to cluster rows before writing. Formulate Split-Block Bloom Filter bit allocation across equality-filtered high-`NDV` columns as a 0-1 knapsack optimization maximizing expected skipped row groups under a byte budget $B_{\max}$.
4. **Comprehensive Benchmarking:** Evaluate across **43 analytical queries of `ClickBench`**, **22 queries of `TPC-H` ($SF=10$ and $SF=20$)**, and **3 skewed tables from the `Public BI Benchmark`**.

#### 8. Datasets, Tools, Simulators, or Hardware
* **Public Benchmarks:**
  * **`ClickBench` (ClickHouse Analytical Benchmark):** [https://github.com/ClickHouse/ClickBench](https://github.com/ClickHouse/ClickBench) (Real-world web analytics `hits.parquet` dataset, ~14 GB compressed / 100M rows—or a stratified 20M–50M row slice for rapid laptop iteration—with 43 standardized SQL queries).
  * **`TPC-H` Benchmark:** Built natively into `DuckDB` (`INSTALL tpch; LOAD tpch; CALL dbgen(sf=10);`), generating 10 GB of relational data locally in $<60\text{ seconds}$ with zero external download!
  * **`Public BI Benchmark` (Zeng et al., *PVLDB '23* [B1]):** [https://github.com/apavlo/columnar-eval](https://github.com/apavlo/columnar-eval) (Real-world Tableau business intelligence tables with realistic string/float skew).
* **Software & Tools:** `DuckDB` (`https://duckdb.org/`), `Apache Arrow / PyArrow` (`https://arrow.apache.org/`), `Polars`, `sqlglot` (SQL AST parser), Linux `perf` / `/proc/pid/io` / `bpftrace` (for exact physical disk bytes read and page-fault telemetry).
* **Compute Requirements:** **100% CPU-Only (Zero GPU required!).** Runs on any standard laptop or desktop with **8–16 GB RAM and 50 GB free SSD space**. Cost: **$\$0$**.

#### 9. Baseline Methods and Evaluation Metrics
* **Baselines:** (1) Default `PyArrow` / `Spark` Parquet layout (1M row group, `SNAPPY`, unsorted, no Bloom filters), (2) Default `DuckDB` Parquet writer (`122,880` row group, `ZSTD`), (3) Single-column Lexicographical Sort on most frequent filter column, and (4) Uncompressed/Native `DuckDB` `.db` file.
* **Evaluation Metrics:**
  * *Query Performance:* Cold-cache and Warm-cache **p50, p90, and p99 Query Latency (ms)**; Geometric Mean Workload Speedup.
  * *I/O & Pruning Efficiency:* **Physical Disk Bytes Read (MB)** (via `/proc/self/io` `read_bytes`), **I/O Amplification Ratio**, **Row-Group & Page Pruning Ratio (% skipped)**.
  * *Memory & Storage Cost:* **Peak Resident Set Size (`Peak RSS` in MB)**, **OOM Failure Rate (%)** across memory caps ($512\text{ MB}\text{--}4\text{ GB}$), **Total Parquet File Size (MB)**, and **Layout Rewrite Time (seconds)** (calculating the **Amortization Break-Even Query Count $Q^*$**).
* **Statistical Validation:** Non-parametric Wilcoxon signed-rank test and Friedman test across the 43 `ClickBench` and 22 `TPC-H` queries (each query executed 10 times after cache flush, reporting median and interquartile range `IQR`).

#### 10. Expected Contribution
* *Research Contribution vs. Software Project:* You are **not** building a business dashboard. You are conducting a **database storage-engine and physical-design investigation** that (1) exposes how `Parquet` layout parameters interact with vectorized execution memory buffers under tight RAM caps, (2) contributes the `ParquetTune` Z-order + Knapsack-Bloom layout advisor, and (3) quantifies the exact rewrite-cost amortization break-even point ($Q^*$).

#### 11. Main Risks and Limitations (Including Null-Result Publishability)
* *Risk (High-Dimensional Z-Order Degradation):* When interleaving bits across $>4\text{--}5$ columns, Z-order locality degrades ("curse of dimensionality").
* *Null-Result Value:* **Quantifying the exact column-count crossover ($k^* = 3$ vs. $k^* = 4$) where multi-column Z-order clustering loses its page-pruning advantage over `PageIndex` + Split-Block Bloom Filters in `Parquet`** is a textbook *VLDB/SIGMOD* empirical systems finding that is 100% publishable regardless of which technique wins on a given query class!

#### 12. Fallback Plan
* **If `ClickBench` (100M rows) takes too long to re-sort repeatedly on an 8 GB laptop:** Use **`TPC-H` at Scale Factor $SF=5$ ($5\text{ GB}$) and $SF=10$ ($10\text{ GB}$)** plus a **25M-row stratified slice of `ClickBench` `hits.parquet`** and 3 tables from `Public BI`. Re-sorting 25M rows in `DuckDB` takes $<12\text{ seconds}$ on a laptop SSD, allowing hundreds of experimental configurations to be tested in a single afternoon.

#### 13. Two-Semester Timeline & Minimum Viable Thesis
* **Semester 1 (Weeks 1–15 — Testbed Setup, `Parquet` Microbenchmarks & RQ1 Memory/I/O Anatomy):**
  * *Weeks 1–3:* Literature review ([B1–B7]); set up Docker `cgroups` memory-capped benchmark harness (`512 MB` to `4 GB`) with `DuckDB` and `PyArrow`; generate `TPC-H` ($SF=10$) and download `ClickBench` / `Public BI`.
  * *Weeks 4–7:* Build automated profiling scripts measuring physical disk bytes read, row-group/page pruning counters, and Peak RSS across row-group sizes ($16\text{K}\text{--}1\text{M}$), `PageIndex` configs, and encodings (`ZSTD`, `DELTA`, `BYTE_STREAM_SPLIT`).
  * *Weeks 8–11:* Complete all **RQ1** experiments and generate memory-cap survival and I/O amplification curves.
  * *Weeks 12–15:* Deliver Semester 1 Pre-Defence with complete RQ1 empirical results (**Minimum Viable Thesis achieved**).
* **Semester 2 (Weeks 1–15 — Z-Order Clustering, `ParquetTune` Knapsack Optimizer & Final Thesis):**
  * *Weeks 1–4:* Implement vectorized Z-Order (Morton) vs. Hilbert vs. Lexicographical multi-column sorting and evaluate sub-row-group page skipping on `ClickBench` and `TPC-H` (**RQ2**).
  * *Weeks 5–8:* Implement the `ParquetTune` SQL workload parser (`sqlglot`) + Knapsack Split-Block Bloom Filter allocator and measure end-to-end workload speedup and rewrite amortization break-even $Q^*$ (**RQ3**).
  * *Weeks 9–11:* Statistical significance testing (Wilcoxon/Friedman), CPU cache/branch profiling (`perf stat`), and ablation analysis.
  * *Weeks 12–15:* Write final thesis chapters, package reproducible benchmark repository, and complete Final Defence.

#### 14. Suitability for an Undergraduate CSE Student
* **Required Skills:** Strong SQL, Python (`pyarrow`, `duckdb`, `sqlglot`), basic Linux/Docker command-line skills, and solid understanding of data structures (B-trees/zone maps, Bloom filters, bit manipulation).
* **Difficulty Level:** **Very Manageable (9.5/10 feasibility).** Zero GPU wait times, zero stochastic deep-learning non-convergence, and 100% deterministic systems measurements.

#### 15. Relevance to Future Graduate Study (Master's/PhD & Scholarships)
* **Graduate Admissions Value:** Data Systems and Database groups (CMU Database Group, MIT CSAIL, CWI Amsterdam, TU Munich, ETH Zurich, UW Madison, UC Berkeley) struggle to find undergraduate applicants with real empirical experience in **columnar storage formats (`Parquet`/`Arrow`), vectorized execution (`DuckDB`), and OS/hardware telemetry**. This thesis directly mirrors papers from Andy Pavlo's (CMU) and Peter Boncz's (CWI) labs.
* **Target Venues:** *PVLDB ( Empirical / Experiments & Analyses Track)*, *ACM SIGMOD / Companion (DaMoN / AIDB Workshops)*, *IEEE ICDE*, *EDBT*.

---

### Shortlisted Topic 4 [Rank #4 — Category C: AI for Agriculture & Food Systems]

#### 1. Proposed Thesis Title
*Breaking the PlantVillage Shortcut: Lesion-Grounded Foreground Disentanglement and Counterfactual Background Mixup for Lab-to-Field Crop Disease Generalization*

#### 2. Domain and Subdomain
* **Primary Domain:** Category C — AI and Computational Methods for Agriculture and Food Systems (bridging Category B: Dataset Bias/Data-Centric AI and Computer Vision).
* **Subdomain:** Out-of-Distribution (OOD) Domain Generalization, Shortcut Learning Mitigation, Weakly/Privileged Supervised Saliency Alignment (`PlantSeg`), and Edge-Deployable Agricultural Vision.

#### 3. Real-World Problem and Importance
Agriculture is the economic lifeline of Bangladesh, where smallholder farmers lose $15\%\text{--}30\%$ of rice, potato, tomato, and maize yields annually to fungal, bacterial, and viral leaf diseases. While thousands of academic papers claim $99\%$ disease classification accuracy on studio datasets (`PlantVillage`), **these models fail catastrophically ($25\%\text{--}38\%$ accuracy) when farmers take photos in real fields** containing soil, weeds, hands, raindrops, and harsh midday shadows. Giving smallholder farmers or Department of Agricultural Extension (DAE) officers an AI app that classifies diseases based on background soil color rather than leaf lesions leads to wrong fungicide applications, wasted farmer income, and crop loss.

#### 4. Academic Background
Noyan (*arXiv 2022* [C4]) exposed the root cause of agricultural AI failure: by masking out the entire plant leaf in `PlantVillage` and training a ResNet-50 on **only 8 corner background pixels** (`OffLeaf`), Noyan achieved **$49.0\%$ accuracy across 38 classes** (nearly $19\times$ random chance!), proving that studio models memorize background paper texture and lighting per collection session. To enable realistic field evaluation, Moupojou et al. (*IEEE Access 2023* [C1]) released `FieldPlant` (5,170 field images from Cameroon), Wei et al. (*ACM MM 2024* [C2]) released `PlantWild` (18,542 wild images), and Wei et al. (**`PlantSeg`**, *Nature Scientific Data 2025* [C3]) released **11,458 in-the-wild plant disease images with pixel-accurate lesion segmentation masks** across 115 disease classes.

#### 5. Specific Research Gap
* **The Validated Gap:** Even when trained on in-the-wild field images (`PlantWild` [C2]), standard CNNs (`MobileNetV3`, `ConvNeXt`) and Vision Transformers (`DeiT`) still exploit **environmental co-occurrence shortcuts** (e.g., associating tomato early blight with greenhouse trellis bars or cassava mosaic with red laterite soil), degrading sharply under cross-dataset/cross-country evaluation (`PlantSeg`/`PlantWild` $\rightarrow$ `FieldPlant` / `PlantDoc`). Because **`PlantSeg` (*Nature Scientific Data 2025* [C3])** was just released with 11,458 pixel-accurate lesion masks, **no study has yet used `PlantSeg`'s lesion masks as Privileged Training Supervision to jointly enforce (a) Lesion-Grounded Spatial Attention/Grad-CAM Alignment and (b) Counterfactual Lesion-Preserving Background Mixup (`LesionMix`), evaluated under strict cross-continent lab-to-field (`PlantVillage` $\rightarrow$ `FieldPlant`) and wild-to-wild (`PlantSeg` $\rightarrow$ `FieldPlant`/`PlantDoc`) transfer without requiring segmentation at inference time**.

#### 6. Research Questions & Falsifiable Hypotheses
* **RQ1 (Auditing Background Shortcut Reliance Across Lab and Wild Datasets):** Using Noyan's **Background-Only Probe ($\text{Acc}_{\text{bg}}$)** [C4] and **Lesion Pointing Game / Saliency IoU** on `PlantSeg` [C3], how much spurious background signal do standard CNN (`MobileNetV3-Large`, `ResNet-50`, `ConvNeXt-Tiny`) and ViT (`DeiT-Tiny`, `MobileViT-S`) backbones rely on when trained via Empirical Risk Minimization (ERM) on `PlantVillage` vs. `PlantSeg`?
  * *Hypothesis H1:* ERM models place $>45\%$ of their Grad-CAM/attention mass outside the actual necrotic/chlorotic lesion pixels in field images, resulting in a $>35\%$ Macro-F1 drop when tested zero-shot on `FieldPlant` and `PlantDoc` or when backgrounds are swapped.
* **RQ2 (Lesion-Grounded Attention Alignment + Counterfactual Background Mixup `LesionMix`):** Does training a classifier with (a) a **Privileged Lesion-Attention Alignment Loss** (forcing final-layer spatial feature maps / attention heads to lie strictly inside `PlantSeg` ground-truth lesion masks) and (b) **Counterfactual Background Replacement (`LesionMix`)** (compositing segmented diseased leaves/lesions onto mismatched field backgrounds from other crop classes) significantly improve zero-shot cross-dataset accuracy on `FieldPlant` and `PlantDoc`?
  * *Hypothesis H2:* Combining Lesion-Attention Alignment with `LesionMix` cuts Background-Only Probe sensitivity by $>60\%$, boosts Lesion Saliency IoU by $\ge 20$ percentage points, and improves zero-shot `FieldPlant`/`PlantDoc` Macro-F1 by $\ge 8\text{--}14$ percentage points over ERM, `CutMix`, and `Mixup`.
* **RQ3 (Edge Compression Stability — Does Quantization Re-Introduce Shortcut Bias?):** When compressing the disentangled classifier to `<5 MB` `INT8` (`TFLite` / `ONNX Runtime`) for offline rural smartphone deployment, does post-training quantization (`PTQ`) vs. quantization-aware training (`QAT`) preserve lesion-grounded attention and OOD generalization?
  * *Hypothesis H3:* Preserving the Lesion-Attention Alignment loss during lightweight QAT retains $>98\%$ of FP32 OOD Macro-F1 at $<15\text{ ms}$ mobile CPU inference latency.

#### 7. Proposed Methodology
```mermaid
flowchart LR
    A["PlantSeg Dataset (Nature Sci Data '25)\nIn-the-Wild Image + Pixel Lesion Mask M"] --> B["Counterfactual Background Synthesizer (LesionMix):\nPaste Foreground Leaf/Lesion onto\nAdversarial/Cross-Class Field Backgrounds"]
    B --> C["Backbone Classifier\n(MobileNetV3-Large / ConvNeXt-Tiny / MobileViT)"]
    C --> D["Loss 1: Cross-Entropy on\nOriginal + Counterfactual Pairs (JS Div)"]
    C --> E["Loss 2: Privileged Lesion-Saliency\nCosine/KL Alignment Loss (GradCAM vs Mask M)"]
    D --> F["Zero-Shot Cross-Domain Evaluation\n(No Mask Needed at Test Time!):\n1. FieldPlant (Cameroon Field)\n2. PlantDoc (In-the-Wild)\n3. Noyan Background-Only Probe"]
    E --> F
```
1. **Harmonized Cross-Dataset Taxonomy Mapping:** Align shared crop-disease categories (across Tomato, Potato, Corn/Maize, Cassava, Apple, Bell Pepper, Grape) across **`PlantVillage`** (studio), **`PlantSeg`** (wild + pixel lesion masks [C3]), **`FieldPlant`** (Cameroon field [C1]), and **`PlantDoc`** (wild web/field).
2. **Shortcut Audit Suite:** Implement (a) **Noyan's Background-Only Probe** (masking out the lesion/leaf using `PlantSeg` masks and measuring how well a linear probe predicts the disease class from background context alone), (b) **Counterfactual Background Swap Test** (pasting a healthy or diseased leaf onto the field background of a different disease class), and (c) **Lesion Saliency IoU** (measuring overlap between `Grad-CAM` / Attention Rollout and the ground-truth `PlantSeg` lesion polygon).
3. **Privileged Lesion-Grounded Disentanglement (`LesionMix` + Saliency Loss):** During training, use `PlantSeg` binary lesion masks $M \in \{0,1\}^{H\times W}$ to (a) composite foreground plant regions onto randomly sampled out-of-class field backgrounds (`LesionMix`) and enforce prediction consistency via Jensen-Shannon divergence, and (b) penalize class-activation energy outside $M$:
   $$\mathcal{L}_{\text{lesion}} = 1 - \frac{\sum_{i,j} A_{i,j} \cdot M_{i,j}}{\sum_{i,j} A_{i,j} + \epsilon}$$
   Crucially, **$M$ is used only in the loss function during training**—at inference time, the classifier takes a raw RGB image with zero segmentation overhead!

#### 8. Datasets, Tools, Simulators, or Hardware
* **Public Datasets (100% Free & Open Access):**
  * **`PlantSeg` (Wei et al., *Nature Scientific Data 2025* [C3]):** [https://doi.org/10.5281/zenodo.13762907](https://doi.org/10.5281/zenodo.13762907) (11,458 wild plant disease images + pixel-level lesion segmentation masks across 115 classes).
  * **`FieldPlant` (Moupojou et al., *IEEE Access 2023* [C1]):** [https://universe.roboflow.com/fieldplant/fieldplant](https://universe.roboflow.com/fieldplant/fieldplant) (5,170 real field images / 8,629 annotated leaves).
  * **`PlantDoc`:** [https://github.com/pratikkayal/PlantDoc-Dataset](https://github.com/pratikkayal/PlantDoc-Dataset) (2,598 in-the-wild images across 27 classes).
  * **`PlantVillage` + `OffLeaf` Probe (Noyan [C4]):** [https://huggingface.co/A-Sharan/offleaf-resnet50-pv38](https://huggingface.co/A-Sharan/offleaf-resnet50-pv38).
* **Tools & Compute:** Python, `PyTorch`, `timm` (`MobileNetV3`, `ConvNeXt-Tiny`, `DeiT-Tiny`, `MobileViT-S`), `pytorch-grad-cam`, `albumentations`, `ONNX Runtime`. Runs in **<1 hour per training run on a single free Google Colab T4 or Kaggle T4$\times$2 GPU**. Cost: **$\$0$**.

#### 9. Baseline Methods and Evaluation Metrics
* **Baselines:** (1) Standard ERM (`Cross-Entropy`), (2) `Mixup` & `CutMix` (blind rectangular patching that often cuts out the lesion!), (3) ` Rembg`/U2-Net leaf-background removal preprocessing at test time (which doubles mobile latency and fails on cluttered overlapping leaves), and (4) Domain-Adversarial Neural Network (`DANN`).
* **Evaluation Metrics:**
  * *OOD Generalization:* **Zero-Shot Cross-Dataset Macro-F1 and Top-1 Accuracy** (`PlantVillage` $\rightarrow$ `FieldPlant`/`PlantDoc`; `PlantSeg` $\rightarrow$ `FieldPlant`/`PlantDoc`; and **Counterfactual Background-Swapped Test Accuracy**).
  * *Shortcut & Grounding Metrics:* **Lesion Saliency IoU (%)**, **Pointing Game Accuracy (%)** (% of test images where peak saliency pixel falls inside the true lesion mask $M$), and **Background-Sensitivity Gap ($\Delta \text{Acc}_{\text{swap}}$)**.
  * *Edge Efficiency:* Model Size (MB), FLOPs, and Mobile CPU Latency (ms).
* **Statistical Validation:** McNemar's test and Wilcoxon signed-rank test across 5 random seeds and disease classes; bootstrap 95% confidence intervals on OOD Macro-F1.

#### 10. Expected Contribution
* *Research Contribution vs. Software Project:* Instead of training another meaningless 99%-accurate CNN on `PlantVillage`, this thesis provides: (1) a rigorous **Shortcut & Saliency Audit** explaining *why* agricultural vision models fail across datasets, (2) a **Privileged Lesion-Grounded Training Framework (`LesionMix`)** using the brand-new 2025 `PlantSeg` benchmark that requires zero segmentation overhead at inference time, and (3) a verified `<5 MB` INT8 model tested on cross-continent field data (`FieldPlant`).

#### 11. Main Risks and Limitations (Including Null-Result Publishability)
* *Risk (Label Granularity Mismatch Across Datasets):* Different datasets name certain blight/spot diseases slightly differently. Mitigated by restricting the cross-dataset transfer benchmark to the **15–20 exact matching crop-disease pairs** shared across `PlantSeg`, `PlantVillage`, `PlantDoc`, and `FieldPlant`, while also evaluating 100% of `PlantSeg`'s 115 classes under an **In-Domain vs. Counterfactual-Background OOD split**.

#### 12. Fallback Plan
* **If downloading/harmonizing 4 datasets takes longer than expected:** Use **`PlantSeg` (11,458 wild images with pixel lesion masks [C3]) + `PlantDoc` (2,598 images)** as the primary two-dataset setup, creating a controlled **In-Distribution vs. Background-Swapped OOD vs. Cross-Dataset (`PlantSeg` $\rightarrow$ `PlantDoc`)** benchmark that fits in `<3 GB` of disk space.

#### 13. Two-Semester Timeline & Minimum Viable Thesis
* **Semester 1 (Weeks 1–15 — Taxonomy Alignment, Shortcut Audit & Baseline ERM Collapse):**
  * *Weeks 1–3:* Literature review ([C1–C4]); download `PlantSeg`, `FieldPlant`, `PlantDoc`, and `PlantVillage`; align the shared class taxonomy.
  * *Weeks 4–7:* Implement Noyan's Background-Only Probe, Counterfactual Background Swap generator, and `Grad-CAM` Lesion Pointing Game evaluator.
  * *Weeks 8–11:* Train ERM, `Mixup`, and `CutMix` across 3 lightweight backbones (`MobileNetV3`, `ConvNeXt-Tiny`, `MobileViT-S`) and quantify the lab-to-field collapse and background attention leakage (**RQ1**).
  * *Weeks 12–15:* Deliver Semester 1 Pre-Defence with complete RQ1 shortcut audit tables and Grad-CAM heatmaps (**Minimum Viable Thesis achieved**).
* **Semester 2 (Weeks 1–15 — `LesionMix` + Saliency Alignment, INT8 Compression & Final Thesis):**
  * *Weeks 1–4:* Implement the Privileged Lesion-Attention Alignment Loss and `LesionMix` counterfactual background augmentation on `PlantSeg` (**RQ2**).
  * *Weeks 5–8:* Evaluate zero-shot transfer to `FieldPlant` and `PlantDoc`, plus INT8 PTQ/QAT quantization stability (**RQ3**).
  * *Weeks 9–11:* Statistical significance testing (McNemar/Wilcoxon), per-disease failure analysis, and latency profiling.
  * *Weeks 12–15:* Write final thesis chapters, release open-source code, and complete Final Defence.

#### 14. Suitability for an Undergraduate CSE Student
* **Required Skills:** Python, `PyTorch`, `timm`, `albumentations`, and basic image mask manipulation (`OpenCV`/`PIL`).
* **Difficulty Level:** **Very Manageable (9/10 feasibility).** Standard 2D image classification + saliency loss on $224\times 224$ images; very fast training cycles (~25 minutes per model on a T4 GPU).

#### 15. Relevance to Future Graduate Study (Master's/PhD & Scholarships)
* **Graduate Admissions Value:** **Shortcut Learning, Causal Representation Disentanglement, and Out-of-Distribution Generalization** are central research themes at CVPR, ICCV, ECCV, and NeurIPS, while **Sustainable Agriculture AI** is heavily funded by USAID/CGIAR/IRRI, Gates Foundation, and European/North American Land-Grant universities (UC Davis, Cornell, Wageningen, Purdue, ETH).
* **Target Venues:** *CVPR / ICCV AgriVision Workshop*, *Computers and Electronics in Agriculture (Elsevier, Q1)*, *Plant Phenomics*, *Ecological Informatics*, *IEEE Access*.


---

### Shortlisted Topic 5 [Rank #5 — Category G: Software Engineering, Programming Languages & Developer Tools]

#### 1. Proposed Thesis Title
*Coverage Is Not Enough: Closing the Mutation-Adequacy and Oracle-Inversion Gap in Automated Unit Test Generation via Subsumption-Guided SLM Feedback and `EvoSuite` Hybridization*

#### 2. Domain and Subdomain
* **Primary Domain:** Category G — Software Engineering, Programming Languages, and Developer Tools.
* **Subdomain:** Automated Unit Test Generation, Mutation Testing (`Pitest`), Search-Based Software Testing (`EvoSuite`), Test Oracle Problem, and Open-Weights Code Language Models.

#### 3. Real-World Problem and Importance
Software teams increasingly use Large and Small Language Models (LLMs/SLMs) to automatically generate JUnit and pytest unit tests. While LLM-generated test suites routinely report $70\%\text{--}85\%$ line coverage, software engineering researchers have exposed two dangerous failure modes in production CI/CD pipelines:
1. **Assertion Poverty (The Coverage–Mutation Gap):** LLMs generate tests that invoke methods to boost line coverage but include weak or trivial assertions (`assertNotNull`), failing to kill $30\%\text{--}50\%$ of seeded code mutants (Dakhel et al., *IST '24* [G1]; Wang et al., *IEEE TSE '26* [G2]).
2. **Oracle Inversion (Cementing Latent Bugs):** When the focal method under test contains a latent bug (`Defects4J`), a white-box LLM inspecting the method body often writes `assertEquals()` statements that **assert the buggy output as expected**, creating a green test suite that actively prevents bug discovery!
3. **Mutant Feedback Token Explosion:** Recent mutation-guided LLM frameworks (`MutGen`, *TSE '26* [G2]) iteratively prompt an LLM for *every single surviving mutant*, consuming tens of thousands of tokens on redundant or equivalent mutants.

#### 4. Academic Background
Search-Based Software Testing (SBST) tools such as `EvoSuite` use evolutionary algorithms on CPU to maximize branch coverage and structural inputs (`null`, boundary integers, empty collections), but synthesize regression assertions directly from current code execution. Conversely, LLM test generators (`TestPilot`, *IEEE TSE 2024* [G3]; `MuTAP`, *IST 2024* [G1]; `MutGen`, *IEEE TSE 2026* [G2]) generate readable test cases and use `MutPy`/`Pitest` surviving mutants as repair feedback, yet suffer from white-box *Oracle Inversion* and prohibitive token overhead when dozens of mutants survive per class.

#### 5. Specific Research Gap
* **The Validated Gap:** No study has systematically quantified and solved the three-way tension between **structural coverage vs. `Pitest` mutation score vs. true bug detection (`Defects4J` fail-on-buggy $V_b$ / pass-on-fixed $V_f$)** when:
  1. Comparing **White-Box (full implementation context)** vs. **Specification-Only (Javadoc + method signature, hiding the buggy implementation body)** SLM prompting to eliminate *Oracle Inversion*;
  2. Filtering `Pitest` surviving mutants via **Control-Flow Basic-Block Dominator / Subsumption Selection** (feeding only top-$k$ frontier mutants per uncovered block rather than all 30+ surviving mutants); and
  3. **Hybridizing `EvoSuite` (CPU evolutionary input prefix generation) with a Specification-Grounded Open-Weights SLM (`Qwen2.5-Coder-7B` assertion synthesis + frontier mutant repair)**.

#### 6. Research Questions & Falsifiable Hypotheses
* **RQ1 (Quantifying Oracle Inversion & the Coverage–Mutation Disconnect):** Across benchmark classes in `Defects4J v2.0`, how do `EvoSuite`, White-Box SLM, and Specification-Only SLM unit test suites compare across Line/Branch Coverage (`JaCoCo`), Mutation Score (`Pitest`), **True Bug Detection Rate** (failing on buggy $V_b$ while passing on fixed $V_f$), and **Oracle Inversion Rate** (passing on $V_b$ while failing on $V_f$)?
  * *Hypothesis H1:* White-Box SLM prompting achieves higher line coverage than Specification-Only prompting ($+10\%\text{--}15\%$), but suffers a $\ge 35\%$ higher *Oracle Inversion Rate* because the model copies buggy implementation logic into its test assertions.
* **RQ2 (Subsumption-Filtered Surviving-Mutant Feedback Efficiency):** Does selecting at most $k \in \{1, 2, 3\}$ **Basic-Block Dominator Frontier Mutants** (prioritizing relational boundary `ROR`, conditional `COR`, and return-value `AOR` operators) achieve $\ge 95\%$ of the mutation score of exhaustive `MutGen` mutant feedback while reducing LLM token consumption and `Pitest` re-execution time by $\ge 60\%$?
  * *Hypothesis H2:* Subsumption-filtered mutant feedback cuts LLM token cost by $\ge 3\times$ with $<2\%$ difference in final `Pitest` Mutation Score.
* **RQ3 (Hybrid `EvoSuite` Test-Prefix + Spec-SLM Oracle Synthesis):** Does stripping auto-generated regression assertions from `EvoSuite`'s high-coverage test prefixes and synthesizing assertions via a Specification-Grounded SLM + frontier mutant feedback significantly outperform standalone `EvoSuite` and standalone `MutGen` in catching real `Defects4J` bugs?
  * *Hypothesis H3:* The `EvoSuite`-Prefix + Spec-SLM hybrid achieves significantly higher True Bug Detection on `Defects4J` ($p < 0.01$, McNemar's test) than either standalone approach.

#### 7. Proposed Methodology
1. **Benchmark Selection (`Defects4J v2.0` + `QuixBugs`):** Select a clean, fast-building benchmark of **100–120 real-world Java bugs across 5–6 `Defects4J v2.0` projects** (`Commons-Lang`, `Commons-Cli`, `Commons-Csv`, `Gson`, `JacksonCore`) where focal methods have Javadoc documentation, plus the **40 buggy programs in `QuixBugs`** (from `MuTAP` [G1]).
2. **AST Context Extractor & Oracle Sanitizer:** Use `javaparser` / `tree-sitter-java` to construct two prompt views of each focal class on buggy version $V_b$: (a) *White-Box View* (full source code) and (b) *Specification-Only View* (class fields, constructors, method signatures, and Javadoc comments, with method bodies replaced by `/* implementation hidden */`).
3. **Subsumption Mutant Filter & `EvoSuite` Hybridizer:** Run `EvoSuite` (60s budget) on CPU to generate high-branch-coverage test prefixes (object instantiation and method call sequences), strip `EvoSuite`'s regression `assertEquals` statements, ask `Qwen2.5-Coder-7B` (under the Specification-Only view) to synthesize semantic assertions, execute `Pitest`, filter surviving mutants to 1 dominating frontier mutant per CFG basic block, and run 1 targeted mutant-killing prompt pass.
4. **Dual-Version Execution ($V_b$ vs. $V_f$):** Run every generated JUnit suite on both the buggy version $V_b$ and fixed version $V_f$ in `Defects4J` to classify each test suite outcome as **Bug Caught** (fails $V_b$, passes $V_f$), **Oracle Inverted** (passes $V_b$, fails $V_f$), **Silent Miss** (passes both), or **Broken/Flaky** (fails $V_f$).

#### 8. Datasets, Tools, Simulators, or Hardware
* **Public Benchmarks & Tools:**
  * **`Defects4J v2.0`:** [https://github.com/rjust/defects4j](https://github.com/rjust/defects4j) (Gold-standard ICSE/FSE/ISSTA benchmark of 835 real Java bugs with Dockerized build/test/coverage harnesses).
  * **`QuixBugs`:** [https://github.com/jkoppel/QuixBugs](https://github.com/jkoppel/QuixBugs) (40 buggy Python/Java programs used in `MuTAP` [G1]).
  * **Tools:** `EvoSuite` (`https://www.evosuite.org/`), `Pitest (PIT)` (`https://pitest.org/`), `JaCoCo`, `javaparser` / `tree-sitter-java`, `Qwen/Qwen2.5-Coder-7B-Instruct`.
* **Compute Requirements:** `Defects4J`, `EvoSuite`, `JaCoCo`, and `Pitest` run **100% on a standard laptop CPU (16 GB RAM)**; `Qwen2.5-Coder-7B` runs on **1 free Google Colab / Kaggle T4 GPU** (or locally via 4-bit `Ollama`). Cost: **$\$0$**.

#### 9. Baseline Methods and Evaluation Metrics
* **Baselines:** (1) `EvoSuite` default, (2) White-Box SLM (`TestPilot`-style [G3]), (3) Specification-Only SLM (zero mutant feedback), and (4) Exhaustive `MutGen`/`MuTAP` iterative mutant prompting [G1, G2].
* **Evaluation Metrics:** `JaCoCo` Line & Branch Coverage (%), `Pitest` Mutation Score ($\text{MS}\%$), **True Bug Detection Rate (%)**, **Oracle Inversion Rate (%)**, Total LLM Tokens & Wall-Clock Seconds per class, and CPU/GPU Energy (`RAPL`/`CodeCarbon` Joules [G6]).
* **Statistical Validation:** McNemar's test on paired bug detection ($V_b$ vs. $V_f$); Wilcoxon signed-rank test and **Vargha-Delaney $\hat{A}_{12}$ non-parametric effect size** (mandatory standard for ICSE/TSE automated testing papers) on Mutation Score and Token Cost.

#### 10. Expected Contribution
* *Research Contribution vs. Software Project:* Contributes (1) a formal empirical measurement of **Oracle Inversion** in LLM test generation on `Defects4J`, (2) a **CFG Subsumption-Filtered Mutant Prompting** algorithm cutting token costs by $>60\%$, and (3) a neuro-symbolic **`EvoSuite` + Spec-SLM hybrid testing pipeline**.

#### 11. Main Risks and Limitations (Including Null-Result Publishability)
* *Risk (Incomplete Javadocs in Some Classes):* If certain `Defects4J` methods have sparse Javadocs, pure Specification-Only prompting may struggle to guess exact output formats. **Quantifying the exact Javadoc specification quality threshold required to prevent Oracle Inversion** (or showing that showing only *read-only helper signatures + docstrings* balances coverage and bug detection) is itself a major empirical SE contribution!

#### 12. Fallback Plan
* **If running `Defects4J` across 6 projects takes too long:** Restrict the Java evaluation to **80–100 fast-compiling bugs in `Commons-Lang`, `Commons-Cli`, `Commons-Csv`, and `Gson`** (which compile and run `Pitest` in $<15\text{ seconds}$ per class inside the official `Defects4J` Docker image) plus the **40 Python/Java bugs in `QuixBugs`**.

#### 13. Two-Semester Timeline & Minimum Viable Thesis
* **Semester 1 (Weeks 1–15 — `Defects4J` + `Pitest` Setup & RQ1 Oracle Inversion Audit):**
  * *Weeks 1–3:* Literature review ([G1–G6]); deploy `Defects4J v2.0` Docker container, `EvoSuite`, `JaCoCo`, and `Pitest` on 100 focal classes.
  * *Weeks 4–7:* Build the `javaparser` White-Box vs. Specification-Only prompt extractor and automated JUnit compilation/execution harness.
  * *Weeks 8–11:* Run `EvoSuite`, White-Box SLM, and Spec-Only SLM on $V_b$ and $V_f$; compute Coverage, `Pitest` Mutation Score, and **Oracle Inversion Rate** (**RQ1**).
  * *Weeks 12–15:* Deliver Semester 1 Pre-Defence with complete RQ1 tables and Vargha-Delaney $\hat{A}_{12}$ effect sizes (**Minimum Viable Thesis achieved**).
* **Semester 2 (Weeks 1–15 — Subsumption Mutant Filtering, `EvoSuite`+SLM Hybrid & Final Thesis):**
  * *Weeks 1–4:* Implement the CFG basic-block surviving-mutant subsumption filter and benchmark token/time savings vs. exhaustive `MutGen` (**RQ2**).
  * *Weeks 5–8:* Implement the `EvoSuite`-Prefix + Spec-SLM Oracle hybridizer and evaluate true bug detection on `Defects4J` (**RQ3**).
  * *Weeks 9–11:* Run McNemar/Wilcoxon/$\hat{A}_{12}$ statistical tests, energy/token Pareto analysis, and qualitative error taxonomy.
  * *Weeks 12–15:* Write final thesis chapters, release open-source artifact, and complete Final Defence.

#### 14. Suitability for an Undergraduate CSE Student
* **Required Skills:** Java (JUnit/Maven basics), Python orchestration scripting, and familiarity with software testing concepts.
* **Difficulty Level:** **Moderate (8.5/10 feasibility).**

#### 15. Relevance to Future Graduate Study (Master's/PhD & Scholarships)
* **Graduate Admissions Value:** Automated testing, mutation analysis (`Pitest`), and `Defects4J` benchmarking are the universal currency of top Software Engineering labs (UC Irvine, UIUC, CMU, UT Austin, Waterloo, TU Delft, Passau, Luxembourg/SnT).
* **Target Venues:** *IEEE/ACM ICSE*, *ACM ESEC/FSE*, *ACM ISSTA*, *IEEE/ACM ASE*, *IEEE Transactions on Software Engineering (TSE)*, *Information and Software Technology (IST)*.

---

### Shortlisted Topic 6 [Rank #6 — Category E & Domain M2: Public-Health Epidemiology & Spatiotemporal Computing]

#### 1. Proposed Thesis Title
*Entomologically Constrained Spatiotemporal Graph Neural Networks with Conformal Uncertainty Calibration for 64-District Dengue Outbreak Forecasting in Bangladesh*

#### 2. Domain and Subdomain
* **Primary Domain:** Category E — AI and Computing for Healthcare (Strictly Non-Clinical Public-Health Epidemiology) & Category M2 (Physics/Biology-Guided Spatiotemporal GNNs).
* **Subdomain:** Spatiotemporal Epidemic Forecasting, Graph Neural Networks (`ST-GCN` / `Graph WaveNet` / `CausalGNN`), Vector-Borne Disease Climate Lag Modeling, and Calibrated Probabilistic Forecasting (`WIS`).

#### 3. Real-World Problem and Importance
In 2023, Bangladesh suffered the deadliest dengue epidemic in its history, with **321,179 hospitalized cases and 1,705 deaths**—and unlike previous decades where dengue was confined mostly to Dhaka, **over 50% of cases occurred across all 64 districts** (Hossain et al., *PLOS Neglected Tropical Diseases 2024* [E2]). Public health authorities (`DGHS` and District Civil Surgeons) need **2-to-4-week-ahead probabilistic outbreak forecasts at the district level** to allocate intravenous saline, NS1 diagnostic kits, platelet separation units, and mosquito larviciding campaigns before district hospitals are overwhelmed. Crucially, unlike clinical diagnosis (which requires private patient records and hospital IRB approval), **population-level epidemiological forecasting uses 100% public aggregate district surveillance counts and satellite climate reanalysis**, making it completely safe, ethical, and immediately impactful for an undergraduate CSE thesis.

#### 4. Academic Background
Clarke et al. (*OpenDengue*, *Nature Scientific Data 2024* [E1]) released the first standardized global open database of historical dengue surveillance counts, while Hossain et al. (*PLOS NTD 2024* [E2]) analyzed the 2019–2023 spatiotemporal spread of dengue across all 64 districts of Bangladesh using descriptive spatial statistics (Moran's $I$ and Getis-Ord $Gi^*$). In the KDD/AAAI machine learning literature, Wang et al. (*CausalGNN*, *AAAI 2022* [E4]) and Liu et al. (*ACM KDD 2024* [E3]) showed that Spatiotemporal Graph Neural Networks (`ST-GNNs`) outperform isolated time-series models by propagating spatial spillover across human mobility networks.

#### 5. Specific Research Gap
* **The Validated Gap:** Existing dengue forecasting papers in Bangladesh and South Asia suffer from three major limitations:
  1. **Single-City Isolation:** Nearly all ML studies model Dhaka alone using ARIMA, Prophet, or vanilla LSTMs, ignoring the **64-district highway/transit adjacency graph** along which infected travelers seeded rural outbreaks during Eid and monsoon travel [E2].
  2. **Ignoring Biological Entomological Lag Constraints:** Unconstrained neural networks allow instantaneous (0–3 day lag) correlations between rainfall and hospitalized dengue cases, which is **biologically impossible** because *Aedes aegypti* egg hatching $\rightarrow$ larval/pupal development $\rightarrow$ biting $\rightarrow$ extrinsic incubation period (`EIP`) $\rightarrow$ human intrinsic incubation takes a mandatory **14 to 42 days (2–6 weeks)** modulated non-linearly by temperature ($26\text{--}32^\circ\text{C}$ optimal window) and relative humidity.
  3. **Uncalibrated Point Predictions on Zero-Inflated Counts:** Rural districts exhibit zero-inflated weekly case counts during dry winter months followed by explosive over-dispersed monsoon surges, where MSE-trained models fail and public-health decision-makers require calibrated prediction intervals (**Weighted Interval Score — `WIS`**).

#### 6. Research Questions & Falsifiable Hypotheses
* **RQ1 (Spatial Graph Topology — Isolated Districts vs. Geographic Contiguity vs. Highway Mobility Graphs):** Across all 64 districts of Bangladesh (2019–2025), does message passing over a **Travel-Time / Gravity-Weighted National Highway Graph (`OSMnx` + `WorldPop`)** significantly reduce 1-to-4-week-ahead dengue forecasting error in non-Dhaka districts compared to isolated per-district models (`ARIMA`, `Prophet`, `XGBoost`, `LSTM`) and simple geographic border adjacency?
  * *Hypothesis H1:* Gravity-weighted highway graph message passing improves 2-to-4-week-ahead Outbreak Surge Detection F1 in secondary/rural districts by $\ge 10\text{--}18$ percentage points during the 2023–2024 nationwide expansion waves.
* **RQ2 (Entomologically Constrained Climate-Lag Attention Prior):** Does constraining climatic input attention (`ERA5-Land` daily temperature, precipitation, relative humidity, and diurnal temperature range) via an **Entomological Lag Kernel** (restricting weather-to-transmission influence to biologically plausible $2\text{--}6\text{ week}$ lags and thermal suitability curves) prevent spurious overfitting and improve temporal out-of-distribution generalization (training on 2019–2022, testing on 2023–2024)?
  * *Hypothesis H2:* Enforcing the biological 2–6 week entomological lag prior reduces 3- and 4-week-ahead Peak-Timing Error and RMSE on unseen epidemic years by $\ge 15\%$ compared to unconstrained meteorological attention.
* **RQ3 (Zero-Inflated Negative Binomial & Conformal Quantile Calibration):** How do a **Zero-Inflated Negative Binomial (`ZINB`) likelihood head** and **Adaptive Conformal Quantile Calibration** compare against standard Gaussian/MSE loss on **Weighted Interval Score (`WIS`)** and 90% empirical coverage across high-incidence urban vs. low-incidence rural districts?
  * *Hypothesis H3:* `ZINB` + Adaptive Conformal Calibration achieves $\ge 30\%$ lower `WIS` and maintains $90\% \pm 3\%$ empirical interval coverage during monsoon epidemic spikes.

#### 7. Proposed Methodology
```mermaid
flowchart LR
    A["1. Epidemiological Data:\nOpenDengue + Bangladesh DGHS\n64-District Series (2019–2025)"] --> D["64-Node Spatiotemporal Graph\n(Geographic + OSMnx Highway\nGravity Adjacency Matrix A)"]
    B["2. Climate Reanalysis (ERA5-Land):\nTemp, Rainfall, RH, DTR\n(Lags t-14d to t-42d)"] --> C["Entomological Thermal & Lag\nPrior Gate (Briere/Quad Curve)"]
    C --> D
    D --> E["DengueLag-GNN Encoder\n(Temporal Dilated Conv +\nGraph Attention Message Passing)"]
    E --> F["ZINB / Quantile Head +\nConformal Interval Calibrator"]
    F --> G["Evaluate on Held-Out 2023–2024 Waves:\nMAE, RMSE, WIS, Surge F1 & Peak Error"]
```
1. **Multi-Source Open Dataset Assembly (`OpenDengue-BD64`):** Combine historical Bangladesh dengue records from **`OpenDengue` (`v1.2+` [E1])** and published **Bangladesh DGHS 64-district daily/weekly hospitalization tables (2019–2024/2025 [E2])** with district-centroid **`ERA5-Land`** meteorological time series (2m temperature, total precipitation, 2m dewpoint/relative humidity, soil moisture) and **`WorldPop`** district population denominators.
2. **Multi-Relational 64-District Graph Construction:** Construct three $64\times 64$ adjacency matrices: ($A_{\text{contig}}$) shared administrative boundary, ($A_{\text{road}}$) inverse travel time along national highways extracted via `OSMnx` [E12], and ($A_{\text{gravity}}$) radiation/gravity mobility weight $W_{ij} \propto (P_i^\alpha P_j^\beta) / d_{\text{road}}(i,j)^\gamma$.
3. **Entomologically Constrained `DengueLag-GNN`:** Filter meteorological histories through a differentiable biological lag mask ($\tau \in [14, 42]\text{ days}$) weighted by the classical **Brière thermal suitability prior** for *Aedes aegypti* vectorial capacity ($T_{\min} \approx 13.5^\circ\text{C}, T_{\max} \approx 38^\circ\text{C}$), followed by Spatiotemporal Graph Attention (`GATv2` + Temporal Gated Convolution) and a **Zero-Inflated Negative Binomial (`ZINB`) + Conformalized Quantile Regression (`CQR`)** output head predicting the 7 CDC/WHO target quantiles ($\alpha \in \{0.025, 0.1, 0.25, 0.5, 0.75, 0.9, 0.975\}$) for horizons $h \in \{1, 2, 3, 4\}\text{ weeks}$.

#### 8. Datasets, Tools, Simulators, or Hardware
* **Public Datasets (100% Open Access, Zero Patient PII):**
  * **`OpenDengue` Global Database (Clarke et al., *Nature Scientific Data 2024* [E1]):** [https://opendengue.org/](https://opendengue.org/) | Figshare: [https://doi.org/10.6084/m9.figshare.24259573](https://doi.org/10.6084/m9.figshare.24259573) (CC-BY 4.0).
  * **Bangladesh DGHS 64-District Dengue Surveillance Data (Hossain et al., *PLOS NTD 2024* [E2] & DGHS HEOC Dashboard):** [https://doi.org/10.1371/journal.pntd.0012503](https://doi.org/10.1371/journal.pntd.0012503) & [https://old.dghs.gov.bd/](https://old.dghs.gov.bd/).
  * **Copernicus `ERA5-Land` Daily Meteorological Reanalysis:** Free via Google Earth Engine (`ECMWF/ERA5_LAND/DAILY_AGGR`) or Copernicus CDS API for all 64 Bangladesh administrative polygons (`GADM` level-2).
* **Tools & Compute:** Python, `PyTorch`, `PyTorch Geometric (PyG)` / `PyTorch Geometric Temporal`, `statsmodels`, `lightgbm`, `osmnx`, `geopandas`. **Compute:** Because a 64-node weekly/daily graph over 6 years is a compact tabular/graph tensor ($<50\text{ MB}$ in RAM!), **every model trains in $<2\text{ minutes}$ on a standard laptop CPU or free Colab GPU!** Cost: **$\$0$**.

#### 9. Baseline Methods and Evaluation Metrics
* **Baselines:** (1) Seasonal Naive & Historical Moving Average, (2) District-wise `SARIMAX` & `Prophet` with climate covariates, (3) Lagged `LightGBM` / `XGBoost` (with spatial neighbor lag features), (4) Single-district `LSTM` / `Temporal Fusion Transformer`, and (5) Unconstrained `ST-GCN` / `Graph WaveNet` with MSE loss.
* **Evaluation Metrics:**
  * *Point Accuracy:* **MAE**, **RMSE**, **sMAPE**, and **Log-Count R2** across $h = 1, 2, 3, 4\text{ weeks}$ ahead (stratified into *Dhaka Metro*, *Major Divisional Hubs*, and *Rural Districts*).
  * *Probabilistic Calibration (WHO/CDC Standard):* **Weighted Interval Score (`WIS`)**, **Continuous Ranked Probability Score (`CRPS`)**, and **90% / 95% Empirical Coverage**.
  * *Actionable Early Warning:* **Outbreak Surge Detection F1 & Precision-Recall AUC** (binary alert when weekly district cases exceed $\mu_{\text{hist}} + 2\sigma_{\text{hist}}$) and **Peak-Week Timing Error (in weeks)**.
* **Statistical Validation:** Diebold-Mariano test for predictive accuracy across forecasting horizons $h \in \{1,2,3,4\}$; Wilcoxon signed-rank test across the 64 districts.

#### 10. Expected Contribution
* *Research Contribution vs. Software Project:* Contributes (1) the first open, reproducible **64-District Bangladesh Dengue + `ERA5` + Highway Graph Benchmark (`OpenDengue-BD64`)**, (2) an **Entomologically Constrained Spatiotemporal GNN (`DengueLag-GNN`)** embedding mosquito thermal/lag biology into neural message passing, and (3) rigorous probabilistic evaluation (`WIS`) on out-of-distribution epidemic surges.

#### 11. Main Risks and Limitations (Including Null-Result Publishability)
* *Risk (Surveillance Under-Reporting in Rural Districts):* Hospital surveillance captures only severe hospitalized cases reported to DGHS. Handled explicitly by using the **Zero-Inflated Negative Binomial (`ZINB`)** observation model and population/hospital-bed exposure offsets.
* *Null-Result Value:* Even if a well-engineered **Spatially-Lagged `LightGBM` with Entomological Features + Conformal Quantile Regression** matches or slightly beats the deep `ST-GNN` on a 64-node graph at 1–2 week horizons, **rigorously proving when gradient-boosted trees with spatial/biological lag features outperform deep GNNs on small administrative public-health graphs ($N=64$)** is a high-impact finding publishable at *PLOS Digital Health*, *PLOS Neglected Tropical Diseases*, *Scientific Reports*, or *ACM COMPASS*!

#### 12. Fallback Plan
* **If daily district scraping for 2025 has any missing date gaps:** Use the **100% verified 2019–2023/2024 64-district data from `OpenDengue` [E1] + Hossain et al. (*PLOS NTD 2024* supplementary tables [E2])** aggregated to **weekly epidemiological weeks (`EpiWeeks`)**, which eliminates weekend reporting noise and provides a rock-solid dataset on Day 1.

#### 13. Two-Semester Timeline & Minimum Viable Thesis
* **Semester 1 (Weeks 1–15 — Dataset Assembly, Spatial Graph Construction & Classical/Tabular Baselines):**
  * *Weeks 1–3:* Literature review ([E1–E4]); assemble the 64-district dengue case series (`OpenDengue` + `DGHS`) and extract `ERA5-Land` daily climate variables for all 64 districts via Google Earth Engine / Python.
  * *Weeks 4–7:* Build the 3 spatial adjacency matrices ($A_{\text{contig}}, A_{\text{road}}, A_{\text{gravity}}$) using `GADM` shapefiles, `OSMnx`, and `WorldPop`.
  * *Weeks 8–11:* Evaluate Seasonal Naive, `SARIMAX`, `LightGBM` (with and without spatial/climate lags), and vanilla `LSTM` across rolling temporal origins (**RQ1 baseline**).
  * *Weeks 12–15:* Deliver Semester 1 Pre-Defence with complete dataset exploration, spatial Moran's $I$ maps, and baseline forecasting tables (**Minimum Viable Thesis achieved**).
* **Semester 2 (Weeks 1–15 — `DengueLag-GNN`, Entomological Priors, `WIS` Calibration & Final Thesis):**
  * *Weeks 1–4:* Implement `DengueLag-GNN` with the Brière thermal suitability & 2–6 week entomological lag mask (**RQ1 & RQ2**).
  * *Weeks 5–8:* Implement the `ZINB` likelihood head and Adaptive Conformal Quantile Calibrator; evaluate `WIS`, Surge F1, and Peak-Timing Error on the 2023–2024 surges (**RQ3**).
  * *Weeks 9–11:* Run Diebold-Mariano statistical tests, ablation studies (removing highway graph vs. removing entomological lag prior), and district error mapping.
  * *Weeks 12–15:* Write final thesis chapters, publish open `OpenDengue-BD64` GitHub benchmark, and complete Final Defence.

#### 14. Suitability for an Undergraduate CSE Student
* **Required Skills:** Python, `pandas`, `scikit-learn`/`LightGBM`, `PyTorch` (basic GNNs/LSTMs), and basic geospatial plotting (`geopandas`).
* **Difficulty Level:** **Very Manageable (9.5/10 feasibility).** Ultra-fast 2-minute training runs mean you can iterate on 50+ experiments in a single week on a laptop!

#### 15. Relevance to Future Graduate Study (Master's/PhD & Scholarships)
* **Graduate Admissions Value:** **AI for Public Health, Climate-Sensitive Infectious Disease Modeling, and Spatiotemporal Graph Learning** are heavily funded by NIH, Wellcome Trust, Gates Foundation, Oxford Big Data Institute, Johns Hopkins, UVA Biocomplexity Institute (authors of `CausalGNN` [E4]), and London School of Hygiene & Tropical Medicine (authors of `OpenDengue` [E1]).
* **Target Venues:** *PLOS Digital Health*, *PLOS Neglected Tropical Diseases*, *Nature Scientific Reports*, *International Journal of Infectious Diseases*, *ACM COMPASS*, *AAAI AI for Social Impact Track*.

---

### Shortlisted Topic 7 [Rank #7 — Category J & Category A: Digital Public Infrastructure, Transparency Logs & Privacy — 100% Non-AI / Zero-GPU]

#### 1. Proposed Thesis Title
*Beyond Blockchain Hype: Benchmarking Privacy-Preserving Merkle Transparency Logs (`Sigstore Rekor`) and Selective-Disclosure Verifiable Credentials (`SD-JWT`) Against Permissioned Blockchains for Tamper-Evident Public Records*

#### 2. Domain and Subdomain
* **Primary Domain:** Category J — Blockchain, Digital Public Infrastructure, and Trusted Records (bridging Category A: Applied Cryptography & Privacy-Enhancing Technologies and Category F: Distributed Systems).
* **Subdomain:** Cryptographic Merkle Transparency Logs (`RFC 6962`, `Google Trillian`, `Sigstore Rekor`), Selective-Disclosure Verifiable Credentials (`IETF SD-JWT`), Witness Co-Signing (`C2SP tlog-witness`), and Permissioned Ledger Benchmarking.

#### 3. Real-World Problem and Importance
Across Bangladesh and South Asia, dozens of undergraduate theses and e-governance proposals recommend storing university degrees, national board transcripts (SSC/HSC), or land records on blockchains (`Ethereum`, `Polygon`, `Hyperledger Fabric`). In practice, these blockchain registries fail in production for three fundamental reasons: (1) **wasteful consensus overhead** (running multi-node Byzantine/Raft consensus or paying gas fees when only a single known authority—like a university registrar—is authorized to issue records), (2) **heavy verifier requirements** (requiring RPC trust or ledger syncing), and (3) **permanent privacy violations** (exposing linkable metadata or record counts on an immutable public ledger, and forcing holders to reveal their entire certificate when a verifier only needs to check one field). Replacing blockchain hype with **cryptographic Merkle Transparency Logs (`Sigstore Rekor`) + Selective-Disclosure Verifiable Credentials (`SD-JWT`)** solves tamper-evident public verification at a fraction of the cost and latency.

#### 4. Academic Background
Newman, Meyers, & Torres-Arias (*Sigstore*, *ACM CCS 2022* [J1]) transformed software supply-chain security by introducing **`Rekor`**, an append-only Merkle Tree Transparency Log built on Google `Trillian` that provides $O(\log N)$ cryptographic **Inclusion Proofs** (proving a record is in the log) and **Consistency Proofs** (proving the log is strictly append-only and has never been backdated or rewritten) without blockchain consensus. Merrill et al. (*Speranza*, *ACM CCS 2023* [J2]) addressed identity leakage in `Rekor` via cryptographic commitments, and Kalu et al. (*2025/2026* [J3]) audited `Sigstore` verification workflows. Concurrently, the IETF standardized **Selective-Disclosure JSON Web Tokens (`SD-JWT`)** and W3C standardized **Bitstring Status List** revocation.

#### 5. Specific Research Gap
* **The Validated Gap:** While software provenance has rapidly moved to Merkle Transparency Logs (`Sigstore Rekor` [J1, J2]), the Digital Public Infrastructure (DPI) and academic credential literature remains stuck in unscalable blockchain proposals. Conversely, vanilla `Sigstore Rekor` stores plaintext metadata and lacks native integration with **`SD-JWT` selective attribute disclosure** and **Merkle-anchored compressed revocation bitmaps**. **No study has designed and benchmarked a Privacy-Preserving Transparency Log + Selective-Disclosure Credential system (`Rekor-SDVC`) head-to-head against permissioned blockchains (`Hyperledger Fabric` and `Ethereum PoA`) across issuance throughput, p99 latency, storage growth, $O(\log N)$ offline proof size, and rogue-operator Split-View tampering detection via witness co-signing.**

#### 6. Research Questions & Falsifiable Hypotheses
* **RQ1 (Systems Performance — Merkle Transparency Logs vs. Permissioned Blockchains):** Under identical containerized hardware constraints, how does an append-only Merkle Transparency Log (`Sigstore Rekor` / `Trillian`) compare against `Ethereum Geth PoA` and `Hyperledger Fabric v2.5` across issuance throughput ($\text{tx/s}$), p50/p95/p99 latency ($\text{ms}$), disk storage footprint per $10^5$ records ($\text{MB}$), and offline client verification latency ($\text{ms}$)?
  * *Hypothesis H1:* `Rekor`/`Trillian` achieves $\ge 10\times$ lower median issuance latency, $\ge 5\times$ smaller disk footprint, and sub-$5\text{ ms}$ offline client verification using $<1.5\text{ KB}$ $O(\log N)$ Merkle proofs.
* **RQ2 (Privacy-Preserving Selective Disclosure & Unlinkable Revocation in `Rekor`):** What is the cryptographic computation and byte-size overhead of replacing plaintext `Rekor` entries with **salted SHA-256/Pedersen commitments + `IETF SD-JWT` Selective-Disclosure Credentials** and **Merkle-anchored compressed `Bitstring Status List` revocation snapshots**?
  * *Hypothesis H2:* `Rekor-SDVC` leaks $0\text{ bits}$ of plaintext PII or attribute metadata in the public transparency log while keeping selective-disclosure presentation + Merkle inclusion + revocation verification under $15\text{ ms}$ and $<2\text{ KB}$ total proof size.
* **RQ3 (Split-View & Backdating Tampering Detection via Lightweight Witness Co-Signing):** If a compromised institutional registrar/log administrator attempts a **Split-View Equivocation Attack** (serving different Merkle tree heads to different verifiers) or **Silent Record Deletion/Backdating**, how effectively does a lightweight **Witness Co-Signing protocol (`C2SP tlog-witness`)** detect the attack?
  * *Hypothesis H3:* Attaching $w \in \{3, 5\}$ independent `Ed25519` witness cosignatures to the Signed Tree Head (`STH`) detects $100\%$ of split-view and history-rewrite attacks during offline verification while adding $<400\text{ bytes}$ to the credential proof bundle.

#### 7. Proposed Methodology
1. **Containerized Head-to-Head Testbed (`Docker Compose --cpus=4 --memory=8g`):** Deploy (a) `Sigstore Rekor + Trillian` (and tile-based `Trillian-Tessera`), (b) `Ethereum Geth PoA (Clique)` with a Solidity credential/revocation smart contract, (c) `Hyperledger Fabric v2.5` Raft 2-org network, and (d) a centralized PostgreSQL + JWT baseline.
2. **`Rekor-SDVC` Privacy & Revocation Layer:** Implement a Python/Go library using `sd-jwt-python` where each credential attribute (Student Name, NID, Reg No, CGPA, Degree, Year) is individually salted and hashed; anchor only a blinded master commitment and periodic Zstd-compressed **Bitstring Status List** bitmaps (100,000 revocation statuses compressed into $<15\text{ KB}$) into `Rekor`.
3. **Adversarial Rogue-Admin Simulator:** Instrument the transparency log server to simulate (a) row deletion in the underlying SQL/tile store, (b) backdated timestamp insertion, and (c) split-view forked tree heads ($STH_A \neq STH_B$), measuring detection latency and proof sizes with `C2SP tlog-witness` verifiers.

#### 8. Datasets, Tools, Simulators, or Hardware
* **Open-Source Tools & Workloads:** `Sigstore Rekor` (`https://github.com/sigstore/rekor`), `Google Trillian` (`https://github.com/google/trillian`), OpenWallet `sd-jwt-python` (`https://github.com/openwallet-foundation/sd-jwt-python`), `go-ethereum (Geth)`, `Hyperledger Fabric fabric-samples`, plus a synthetic benchmark generator of **100,000–500,000 academic/civil records** and a **50,000-entry empirical sample from the live production `Sigstore Rekor` log**.
* **Compute Requirements:** **100% Laptop CPU (Zero GPU needed!).** Runs inside Docker on a standard 16 GB RAM laptop. Cost: **$\$0$**.

#### 9. Baseline Methods and Evaluation Metrics
* **Baselines:** (1) Plaintext `Sigstore Rekor` [J1], (2) `Ethereum Geth PoA`, (3) `Hyperledger Fabric v2.5`, and (4) Centralized SQL + JWT (no tamper-evident log).
* **Evaluation Metrics:** Write Throughput ($\text{tx/s}$ across $c \in \{1, 10, 50, 100\}$ clients), p50/p95/p99 Issuance & Verification Latency ($\text{ms}$), Proof Bundle Size ($\text{bytes}$ vs. $\log_2 N$ for $N \in [10^3, 10^6]$), Disk Storage ($\text{MB}$), CPU/RAM utilization, and Split-View/Backdating Detection Rate (%).
* **Statistical Validation:** Kruskal-Wallis and Mann-Whitney U tests across 30 trials per concurrency level; OLS log-linear regression ($R^2$) verifying empirical $O(\log N)$ proof scaling.

#### 10. Expected Contribution
* *Research Contribution vs. Software Project:* Refutes naive "blockchain certificate" designs with hard systems telemetry, extends `Sigstore Rekor` (CCS '22/'23) with `SD-JWT` selective disclosure and Merkle-anchored revocation bitmaps, and benchmarks witness-cosigned split-view security.

#### 11. Main Risks and Limitations (Including Null-Result Publishability)
* *Null-Result Value:* If `Rekor v1`'s synchronous database tree updates bottleneck at very high concurrency ($c > 100$) compared to batched tile logs (`Trillian-Tessera` / `Rekor v2`) or batched blocks, **quantifying the exact batching vs. inclusion-proof-latency crossover between tree-based `Rekor v1`, tile-based `Tessera`, and `Hyperledger`** is a premier systems measurement contribution!

#### 12. Fallback Plan
* **If multi-org `Hyperledger Fabric` Docker setup takes >1 week:** Benchmark **`Sigstore Rekor` (`v1` & tile-based `Tessera`) against `Ethereum Geth PoA / Anvil` (1-command setup) and Centralized PostgreSQL + JWT**.

#### 13. Two-Semester Timeline & Minimum Viable Thesis
* **Semester 1 (Weeks 1–15):** Literature review ([J1–J3]); formalize threat model; deploy Docker testbeds; run **RQ1** throughput, latency, disk growth, and $O(\log N)$ proof scaling benchmarks ($N = 10^3\text{ to }10^6$); complete Pre-Defence (**Minimum Viable Thesis achieved**).
* **Semester 2 (Weeks 1–15):** Implement `SD-JWT` selective disclosure + compressed revocation bitmaps (**RQ2**); build the rogue-operator Split-View simulator and witness co-signing verifier (**RQ3**); run statistical tests and write final thesis.

#### 14. Suitability for an Undergraduate CSE Student
* **Required Skills:** Python/Go scripting, Docker Compose, basic cryptographic primitives (SHA-256, Merkle trees, Ed25519 signatures, JWTs).
* **Difficulty Level:** **Manageable (9/10 feasibility).** 100% CPU-based, fast, and deterministic.

#### 15. Relevance to Future Graduate Study (Master's/PhD & Scholarships)
* **Graduate Admissions Value:** Applied cryptography, transparency logs (`Sigstore`), and privacy-preserving Digital Public Infrastructure are prized at ACM CCS, PETS, USENIX Security, and systems security groups (NYU, Purdue, ETH Zurich, EPFL, UCL, Waterloo).
* **Target Venues:** *ACM CCS Workshop on Supply Chain (SCORED)*, *Proceedings on Privacy Enhancing Technologies (PETS)*, *ACM COMPASS*, *IEEE Access*.

---

### Shortlisted Topic 8 [Rank #8 — Categories F, I & H: Two High-Utility Systems & Retrieval Tracks]

To ensure full flexibility depending on whether your local environment is **native Linux** (ideal for kernel/userspace `eBPF` systems research) or **Windows/macOS + Colab** (ideal for Multilingual Information Retrieval & Knowledge Systems), Slot #8 provides two complete, equally scored tracks:

#### Track 8A [Categories F & I: Distributed Systems, Cloud & OS — 100% Non-AI / Zero-GPU]
1. **Proposed Thesis Title:** *Ring-Buffer-Safe Adaptive Two-Tier `eBPF` Telemetry (`Kernel Histogram Maps` + `bpftime` Userspace Probes) for Microservice Tail-Latency Diagnosis*
2. **Domain and Subdomain:** Categories F & I — Distributed Systems, Cloud/Edge, and Operating Systems (`eBPF` Observability & Microservice Performance Diagnosis).
3. **Real-World Problem and Importance:** Cloud microservices suffer from severe $p99$ tail-latency spikes during traffic bursts. Always-on `eBPF` per-request tracing floods the kernel ring buffer under high load ($>5,000\text{ RPS}$), dropping $20\%\text{--}60\%$ of telemetry events and adding $10\%+$ CPU overhead right when an outage occurs, while static $1\%$ uniform sampling misses rare tail anomalies.
4. **Academic Background:** Extends `DeepFlow` (Shen et al., *ACM SIGCOMM 2023* [F1]), `bpftime` (Zheng et al., *USENIX OSDI 2025* [F2]), and `ZeroTracer` (Yang et al., *IEEE TPDS 2025* [F3]) on the `DeathStarBench` microservice suite.
5. **Specific Research Gap:** No work has combined ultra-lightweight in-kernel `BPF_MAP_TYPE_PERCPU_ARRAY` sliding-window $p99/p50$ latency ratio detectors ($<0.5\%$ overhead) as a **closed-loop feedback trigger** to dynamically activate fine-grained kernel (`libbpf`) and shared-memory userspace (`bpftime` [F2]) ring-buffer trace capture only during anomalous windows or slow requests, preventing ring-buffer drops while preserving tail-latency root-cause visibility.
6. **Research Questions:**
   * **RQ1:** At what request throughput ($\text{RPS}$) and payload concurrency do always-on `eBPF` syscall/socket tracers begin dropping ring-buffer events and inflating $p99$ latency on `DeathStarBench`?
   * **RQ2:** Can an in-kernel per-CPU histogram trigger (`p99/p50` ratio + socket queue depth) dynamically gate ring-buffer emission to eliminate event drops ($0\%$ loss) while bounding host CPU overhead below $1.5\%$?
   * **RQ3:** How accurately does combining kernel probes with `bpftime` userspace function probes localize injected microservice faults (CPU throttling, mutex contention, TCP delay, GC/allocator stalls) compared to static sampling (`1%`, `10%`) and `Jaeger`/`OpenTelemetry`?
7. **Proposed Methodology:** Deploy `DeathStarBench` (`SocialNetwork` & `HotelReservation`) in Docker on Linux; drive diurnal and bursty workloads with `wrk2`; build Tier-1 in-kernel eBPF per-CPU histogram maps (`libbpf`/C) and Tier-2 dynamically toggled kernel + `bpftime` ring-buffer trace emitters; inject 4 classes of latency faults (`tc netem`, `stress-ng`, mutex stalls) and measure localization recall vs. overhead.
8. **Datasets, Tools, Simulators, or Hardware:** Linux Kernel $\ge 5.15/6.x$ (`Ubuntu 22.04/24.04`), `libbpf`, `bpftrace`, `bpftime` (`https://github.com/eunomia-bpf/bpftime`), `DeathStarBench` (`https://github.com/delimitrou/DeathStarBench`), `wrk2`. **100% Laptop/Desktop CPU (Zero GPU needed, $\$0$ cost).**
9. **Baseline Methods and Evaluation Metrics:** *Baselines:* (1) No tracing, (2) Always-on `eBPF` ring-buffer tracing, (3) Static uniform `eBPF` sampling (`1%`, `10%`), (4) `OpenTelemetry`/`Jaeger` userspace tracing. *Metrics:* Application Throughput ($\text{RPS}$), $p50/p99$ Latency Overhead (%), **Ring-Buffer Event Drop Rate (%)**, **Fault Localization Recall@1/Recall@3**, Host CPU (%) & Memory (MB). *Stats:* Wilcoxon signed-rank test & Mann-Whitney U test across 30 load runs.
10. **Expected Contribution:** A closed-loop, two-tier kernel–userspace `eBPF` telemetry controller that achieves zero ring-buffer drops and $<1.5\%$ CPU overhead while capturing $>92\%$ of microservice tail-latency anomalies.
11. **Main Risks & Limitations:** Requires a native Linux install or Linux VM with kernel headers (`linux-headers-$(uname -r)`).
12. **Fallback Plan:** If integrating `bpftime` userspace uprobes with custom C++ microservices takes >2 weeks, implement both Tier-1 (in-kernel per-CPU histogram maps) and Tier-2 (on-demand per-request ring-buffer trace emission via an in-kernel `BPF_MAP_TYPE_ARRAY` control flag) **100% using standard Linux kernel `libbpf` / `BCC` tracepoints (`sched_switch`, `tcp_retransmit_skb`, `epoll_wait`, `sys_enter_futex`)** on `DeathStarBench`.
13. **Two-Semester Timeline:** *Semester 1:* Deploy `DeathStarBench` + `wrk2`; characterize always-on `eBPF` ring-buffer drop cliff and $p99$ overhead (**RQ1 — Minimum Viable Thesis**). *Semester 2:* Implement closed-loop Tier-1/Tier-2 adaptive gating and fault localization benchmark (**RQ2 & RQ3**); write thesis.
14. **Suitability for Undergrad CSE Student:** Ideal for students strong in Operating Systems, C/Rust/Go, and Linux networking.
15. **Graduate Study Relevance:** Directly aligns with top OS, Networking, and Cloud Systems labs publishing at *USENIX OSDI/NSDI*, *ACM SIGCOMM*, *EuroSys*, and *ASPLOS*.

---

#### Track 8B [Category H: Databases, Information Retrieval & Knowledge Systems — Cross-Platform Alternative]
1. **Proposed Thesis Title:** *Knowing When to Abstain and What to Cite: Quantized Hybrid Retrieval, Score-Margin Abstention, and Cross-Lingual NLI Citation Attribution for Non-Latin Scripts on `MIRACL` and `NoMIRACL`*
2. **Domain and Subdomain:** Category H — Databases, Information Retrieval, and Knowledge Systems (Multilingual IR, Vector Index Quantization, and Verifiable Citation Grounding).
3. **Real-World Problem and Importance:** Search engines and RAG systems in morphologically rich non-Latin scripts (**Bengali `bn`**, Hindi `hi`, Swahili `sw`) suffer from high memory footprints for dense FP16 vector indexes, poor recall on exact named entities, **$>80\%$ hallucination rates when retrieved passages do not contain the answer (`NoMIRACL` [H2])**, and **30%–50% unfaithful inline citations (`ALCE` [H3])**.
4. **Academic Background:** Grounded in `MIRACL` (Zhang, Thakur, et al., *TACL 2023* [H1]), `NoMIRACL` (Thakur et al., *Findings of EMNLP 2024* [H2]), `ALCE` (Gao et al., *EMNLP 2023* [H3]), `MIRAGE` (Qi et al., *EMNLP 2024* [H4]), and `Seismic` (Bruch et al., *SIGIR 2024* [H5]).
5. **Specific Research Gap:** `NoMIRACL` [H2] showed that prompting LLMs alone fails to stop hallucinations on unanswerable Bengali/Hindi queries; no study has combined **Scalar/Binary Quantized Hybrid Retrieval (`BM25` + `INT8/Binary BGE-M3` via Reciprocal Rank Fusion)** with a **Calibrated Retrieval-Score-Margin Abstention Gate** (abstaining *before* or *during* generation using the top-1 vs. top-$k$ score distribution) and **Sentence-Level Cross-Lingual NLI Citation Pruning (`mDeBERTa-v3-base-xnli`)**.
6. **Research Questions:**
   * **RQ1 (Quantized Hybrid Retrieval in Non-Latin Scripts):** How much index RAM (MB) is saved and how much `nDCG@10` / `Recall@100` is gained on `MIRACL` (Bengali, Hindi, Swahili, English) by fusing lexical `BM25` (`Pyserini`) with `INT8` and Binary-quantized `BGE-M3` embeddings compared to FP16 dense-only retrieval?
   * **RQ2 (Calibrated Retrieval-Margin Abstention on `NoMIRACL`):** Can a lightweight logistic/GBDT **Abstention Gate** trained on retrieval score dispersion (top-1 score, top-1 to top-5 margin, BM25-dense rank agreement, and query-passage cross-encoder entropy) slash the Hallucination Rate on `NoMIRACL`'s non-answerable split without sacrificing recall on answerable queries?
   * **RQ3 (Post-Hoc NLI Citation Verification & Pruning):** Does filtering inline citations `[1][2]` generated by a 7B open-weights model (`Qwen2.5-7B-Instruct`) through a sentence-level cross-lingual NLI entailment check (`mDeBERTa-v3-xnli` / `MIRAGE` saliency [H4]) significantly improve Citation Precision and Citation F1 (`ALCE` [H3]) in Bengali and Hindi?
7. **Proposed Methodology:** Index the Bengali (`bn`), Hindi (`hi`), and Swahili (`sw`) corpora of `MIRACL` using `Pyserini` (`BM25`) and `FAISS` (`FP16`, `SQ8`, and `Binary` `BGE-M3`); evaluate weighted Reciprocal Rank Fusion (`RRF`); train and calibrate the Retrieval-Margin Abstention classifier on `NoMIRACL` validation splits; and run sentence-level NLI citation verification (`ALCE` protocol) on answerable queries.
8. **Datasets, Tools, Simulators, or Hardware:** `MIRACL` (`https://huggingface.co/datasets/miracl/miracl`), `NoMIRACL` (`https://huggingface.co/datasets/miracl/nomiracl`), `ALCE` (`https://github.com/princeton-nlp/ALCE`), `Pyserini`, `FAISS`, `BAAI/bge-m3`, `MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7`, `Qwen2.5-7B-Instruct`. Runs on **Laptop CPU + 1 free Colab/Kaggle T4 GPU ($\$0$ cost)**.
9. **Baseline Methods and Evaluation Metrics:** *Baselines:* (1) `BM25` alone, (2) FP16 `mDPR`/`mE5`/`BGE-M3` alone, (3) Vanilla prompt-based `NoMIRACL` abstention [H2], (4) Unverified LLM inline citations [H3]. *Metrics:* `nDCG@10`, `Recall@100`, Index Memory (MB), Query Latency (ms), `NoMIRACL` **Hallucination Rate (%)** vs. **Error Rate (%)**, **AUROC of Abstention**, and `ALCE` **Citation Precision, Recall & F1**. *Stats:* Paired randomization / bootstrap test and McNemar's test ($p < 0.01$).
10. **Expected Contribution:** Demonstrates an $8\times\text{--}32\times$ smaller quantized hybrid vector index for Bangla/multilingual IR, a fast pre-LLM abstention gate that cuts `NoMIRACL` hallucinations by $>40\%$, and NLI-verified multilingual citation grounding.
11. **Main Risks & Limitations:** Cross-lingual NLI models may occasionally under-score loose paraphrases in Bengali; mitigated by calibrating the NLI entailment threshold on a 200-pair validation set.
12. **Fallback Plan:** Focus 100% on the **Bengali (`bn`) and English (`en`) splits of `MIRACL` and `NoMIRACL`** (which are relatively small—only ~300k passages for Bengali, indexing in $<15\text{ minutes}$ on a single T4 GPU!).
13. **Two-Semester Timeline:** *Semester 1:* Index `MIRACL`/`NoMIRACL` (`bn`, `hi`, `en`); run **RQ1** quantized hybrid retrieval (`BM25 + FP16/INT8/Binary BGE-M3`) and initial **RQ2** retrieval-margin abstention gate (**Minimum Viable Thesis**). *Semester 2:* Complete **RQ2 & RQ3** NLI citation verification (`ALCE`/`MIRAGE` protocol) and thesis writing.
14. **Suitability for Undergrad CSE Student:** High (9/10 feasibility); clean HuggingFace datasets (`miracl/miracl`, `miracl/nomiracl`) and standard `FAISS`/`Pyserini` APIs.
15. **Graduate Study Relevance:** Directly aligned with Information Retrieval, Database, and NLP labs (Waterloo `Jimmy Lin`'s group—creators of `MIRACL`/`NoMIRACL`!, UMass Amherst CIIR, CMU LTI, University of Amsterdam, Glasgow, SIGIR/ECIR/EMNLP).

---

## 4. Master Cross-Topic Comparison Summary

| Shortlisted Topic | Category | GPU Required? | Hardware / Data Cost | Semester 1 Pre-Defence Milestone (Minimum Viable Thesis) | Primary Target Venues |
|---|---|:---:|:---:|---|---|
| **Topic 1:** *Optical-to-SAR Distillation & `HAND` Regularization for Monsoon Flood Mapping* | Cat L (Disaster & Geospatial) | 1 Free T4 GPU | $\$0$ | `Sen1Floods11` cross-basin SAR vs. S2-Distilled + `HAND` IoU tables | *IEEE GRSL*, *JSTARS*, *JAG*, *ACM COMPASS*, *IGARSS* |
| **Topic 2:** *De-Obfuscated Install-to-Sink Slicing & Adversarial Prompt-Injection Audit (`PyPI`/`npm`)* | Cat A (Cybersecurity) | Laptop CPU + 1 Free T4 | $\$0$ | De-obfuscated entry-to-sink slicing vs. `GuardDog`/`Bandit4Mal` FPR tables | *USENIX Security*, *ICSE*, *ASE*, *MSR*, *RAID* |
| **Topic 3:** *Memory-Bounded Columnar Analytics: Workload-Adaptive Parquet Layout in `DuckDB` & `Arrow`* | Cat B (Big Data & Databases) | **NO (100% CPU)** | $\$0$ | `ClickBench`/`TPC-H` memory-cap survival & I/O amplification curves | *PVLDB*, *ACM SIGMOD*, *IEEE ICDE*, *EDBT* |
| **Topic 4:** *Breaking the PlantVillage Shortcut: Lesion-Grounded Disentanglement (`PlantSeg` $\rightarrow$ `FieldPlant`)* | Cat C (Agri Vision) | 1 Free T4 GPU | $\$0$ | Noyan Background Probe + `PlantVillage` $\rightarrow$ `FieldPlant` collapse & Grad-CAM IoU | *CVPR AgriVision*, *Comp. & Elec. in Agri.*, *Plant Phenomics* |
| **Topic 5:** *Closing the Mutation-Adequacy & Oracle-Inversion Gap in Unit Test Generation (`Defects4J`)* | Cat G (Software Eng.) | Laptop CPU + 1 Free T4 | $\$0$ | White-Box vs. Spec-Only SLM *Oracle Inversion* & `Pitest` score on `Defects4J` | *ICSE*, *FSE*, *ISSTA*, *ASE*, *IEEE TSE* |
| **Topic 6:** *Entomologically Constrained Spatiotemporal GNNs for 64-District Dengue Forecasting* | Cat E/M2 (Public Health) | **CPU or 1 Free T4 (<2m/run)** | $\$0$ | `OpenDengue-BD64` dataset + 64-district highway graph vs. baseline MAE/WIS | *PLOS Digital Health*, *PLOS NTD*, *Sci. Reports*, *COMPASS* |
| **Topic 7:** *Benchmarking Privacy-Preserving Merkle Transparency Logs (`Sigstore Rekor` + `SD-JWT`) vs. Blockchains* | Cat J/A (Trusted DPI & Crypto) | **NO (100% CPU)** | $\$0$ | Dockerized `Rekor` vs. `Geth PoA` / `Hyperledger` throughput, latency & $\log N$ proof curves | *ACM CCS (SCORED)*, *PETS*, *ACM COMPASS*, *IEEE Access* |
| **Topic 8:** *Track 8A: Adaptive `eBPF` Microservice Telemetry* OR *Track 8B: Quantized Hybrid IR & Abstention (`MIRACL`)* | Cat F/I (OS) or Cat H (IR) | **8A: NO (CPU)** / **8B: 1 Free T4** | $\$0$ | 8A: `DeathStarBench` ring-buffer drop cliff / 8B: `MIRACL` quantized hybrid + abstention AUROC | *OSDI/EuroSys/SIGCOMM* (8A) or *SIGIR/ECIR/EMNLP* (8B) |

Proceed to [expanded_cse_final_recommendation.md](file:///f:/Thesis/expanded_cse_final_recommendation.md) for the **Best 5 Domains**, **Top 3 Thesis Topics**, **Best Overall Recommendation** (with all 7 required justifications), **Topics to Avoid**, and the **First 4 Weeks Action Plan**.

