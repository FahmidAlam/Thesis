# Minimal Advisor Notes: Topic 1 & Topic 2 (Literature-Corrected)

---

## Topic 1: Pretraining-Aware Evaluation of Protein Language Models for Drug–Target Affinity Prediction under Similarity-Controlled Data Splits

- **Primary CSE Domain:** Machine Learning, Foundation-Model Evaluation & Representation Learning
- **Applied Domain:** Computational Biology & Bioinformatics *(100% computational — no wet-lab work)*

### Problem Flow
- **Step 1:** Wet-lab drug screening is slow and costly, so researchers use **Protein Language Models (Meta's `ESM-2`)** to predict continuous **drug–target binding affinity**.
- **Step 2:** Standard random splits often yield **overly optimistic performance estimates** because similar proteins or drug scaffolds appear in both train and test sets (**downstream similarity leakage**).
- **Step 3:** Even under cold-start splits, test proteins may still closely resemble sequences inside `ESM-2`'s **`UniRef50` pretraining corpus** (**pretraining overlap**).

> **Research Problem:** *"To what extent do `ESM-2`'s drug–target affinity predictions rely on proximity to its `UniRef50` pretraining data once downstream drug and protein similarity are strictly controlled?"*
>
> **Goal:** Quantify how downstream similarity controls and pretraining proximity affect drug–target affinity regression (`RMSE`, `Concordance Index`, `Spearman r`).

### Key Related Works (Verified)
1. **`ESM-2` Protein Language Model** (trained on `UniRef50`) — *Lin et al., Science (2023)*
2. **Pretraining Leakage in Protein LLMs** (~11% inflation in thermostability) — *Hermann et al., MLCB / PMLR (2024)*
3. **`DataSAIL`** (similarity-aware 2D splitting for proteins & drugs) — *Joeres et al., Nature Comms (2025); DOI: 10.1038/s41467-025-58606-8*
4. **`CS-DTA`** (cold-start drug–target affinity with `ESM-2` + `ChemBERTa`) — *Jiang et al., Front. Chem. (Apr 2026); DOI: 10.3389/fchem.2026.1834317*
5. **Enzyme Leakage Audit** & **`QMAP` Peptide Benchmark** — *Elmi et al., Bioinformatics (2026; DOI: 10.1093/bioinformatics/btag733); Sci. Rep. (2026; DOI: 10.1038/s41598-026-56004-8)*

### Question to Investigate (Provisional Research Gap)
- While `DataSAIL` (2025) and `CS-DTA` (Jiang et al., 2026) control train–test similarity, the extent to which **proximity to `ESM-2`'s `UniRef50` pretraining corpus** affects drug–target affinity after 2D similarity controls remains to be investigated.

### Proposed Research Questions
- **RQ1:** How much do drug–target affinity metrics (**`RMSE`, `Concordance Index`, `Spearman r`**) change across Random, 1D-Clustered, 2D `DataSAIL`, and Pretraining-Stratified splits?
- **RQ2:** On low-pretraining-similarity targets, how does `ESM-2` compare against a fair paired baseline (**`XGBoost` on Morgan drug fingerprints + protein descriptors**)?
- **RQ3 (Optional Extension):** Does the same pattern hold on standardized antimicrobial peptide regression (`QMAP`, 2026)?

### Core Experiment Plan
**"A Pretraining-Aware Evaluation Pipeline for Drug–Target Affinity"** using:
- **Core Datasets:** `PyTDC` continuous affinity benchmarks (**Davis** & **KIBA**) + `UniRef50` similarity lookup via `MMseqs2`
- **Splitting & Baselines:** `DataSAIL` + `RDKit` Morgan fingerprints + `ESM-2` vs. paired `XGBoost` (runs on laptop CPU after 1 Colab run)

---

## Topic 2: Terrain-Aware SAR Flood Mapping: Event-Generalization and the Effect of Mapping Errors on Road Accessibility Estimates

- **Primary CSE Domain:** Computer Vision, Deep Learning & Geospatial Graph Analysis
- **Applied Domain:** Climate Tech & Flood Resilience *(100% public satellite & road data — no hardware sensors)*

### Problem Flow
- **Step 1:** During monsoon floods, **Optical satellites (`Sentinel-2`)** are blocked by clouds, so responders rely on cloud-penetrating **Radar satellites (`Sentinel-1` SAR)**.
- **Step 2:** SAR images suffer from hill-shadow and slope false alarms. Adding terrain constraints (**DEM / `HAND`**) improves physical plausibility, but recent work reports a **trade-off between pixel accuracy and terrain plausibility**.
- **Step 3:** Most studies only report pixel `IoU` and do not test how SAR flood-mapping errors distort downstream estimates of **flooded roads and hospital accessibility**.

> **Research Problem:** *"How well do terrain-aware and optical-distilled SAR flood models generalize to unseen flood events, and how do their pixel errors affect downstream road-accessibility estimates?"*
>
> **Goal:** Evaluate the trade-off between pixel accuracy, terrain plausibility, and road-network passability across unseen flood events.

### Key Related Works (Verified)
1. **`Sen1Floods11` Benchmark** (446 hand-labeled + 4,385 weakly labeled chips) — *Bonafilia et al., CVPRW (2020); DOI: 10.1109/cvprw50498.2020.00113*
2. **Optical $\to$ SAR Flood Distillation** (+4.15% to +6.53% `IoU` on `Sen1Floods11`) — *Garg et al., Env. Data Sci. (2023); DOI: 10.1017/eds.2023.34*
3. **`TopoDec-KD`** (Optical–SAR distillation with boundary constraints) — *Int. J. Remote Sensing (2026); DOI: 10.1080/01431161.2026.2710370*
4. **Adaptive Terrain-Constrained Flood Mapping** (accuracy vs. plausibility on `Sen1Floods11`) — *Tan et al., J. Hydrology (Oct 2026); DOI: 10.1016/j.jhydrol.2026.136209*
5. **SAR Flood Routing** (`Ambulance STARS`) — *Remote Sensing (2026); DOI: 10.3390/rs18173004*

### Question to Investigate (Provisional Research Gap)
- Tan et al. (*J. Hydrology*, Oct 2026) showed a trade-off between pixel `IoU` and terrain plausibility on `Sen1Floods11`, while Garg et al. (2023) and `TopoDec-KD` (2026) studied optical-to-SAR distillation.
- **To investigate:** How do terrain-aware vs. optical-distilled SAR models generalize across unseen flood events, and do terrain-plausible flood masks reduce false road closures on street graphs?

### Proposed Research Questions
- **RQ1 (Event Generalization):** On the 446 hand-labeled `Sen1Floods11` chips, how do SAR-only, Optical-Distilled, and Terrain-Aware SAR models compare in pixel `IoU` vs. uphill false positives?
- **RQ2 (Road Accessibility Impact):** How strongly do false-positive and false-negative flood pixels distort shortest-path road accessibility on `OSMnx` street graphs?
- **RQ3 (Stage-2 Case Study):** Can the pipeline be validated on a Bangladesh monsoon flood scene using independent reference water masks?

### Core Experiment Plan & Opening Script for Advisor
- **Datasets & Tools:** `Sen1Floods11` (446 hand-labeled + 4,385 weak chips), 30m `Copernicus DEM` / `HAND`, lightweight `UNet` / `SegFormer` (Colab T4 GPU), and `OSMnx` road graphs.
- **How to Introduce to Your Advisor:** *"Sir, I would like to discuss two candidate thesis directions. Topic 1 investigates whether Protein Language Models (`ESM-2`) maintain drug–target affinity performance when both downstream similarity and proximity to pretraining data are controlled. Topic 2 investigates terrain-aware SAR flood mapping and how flood-map errors affect estimates of road accessibility. Both begin with public datasets, and I would appreciate your guidance on which direction is more suitable for our timeline."*
