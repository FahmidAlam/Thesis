## Topic 1: Pretraining-Aware Evaluation of Protein Language Models for Drug–Target Affinity Prediction under Similarity-Controlled Data Splits

- **Primary CSE Domain:** Machine Learning, Foundation-Model Evaluation & Representation Learning
- **Applied Domain:** Computational Biology & Bioinformatics (**100% computational — no wet-lab work**)

### Problem Flow

- **Step 1:** Wet-lab drug screening is slow and costly, so researchers use **Protein Language Models (Meta's `ESM-2`)** to predict continuous **drug–target binding affinity**.
- **Step 2:** Standard random splits often yield **overly optimistic performance estimates** because similar proteins or drug scaffolds appear in both train and test sets (**downstream similarity leakage**).
- **Step 3:** Even under cold-start splits, test proteins may still closely resemble sequences inside `ESM-2`'s **`UniRef50` pretraining corpus** (**pretraining overlap**).

> **Research Problem:** “To what extent do `ESM-2`'s drug–target affinity predictions rely on proximity to its `UniRef50` pretraining data once downstream drug and protein similarity are strictly controlled?”
>
> **Goal:** Quantify how downstream similarity controls and pretraining proximity affect drug–target affinity regression (`RMSE`, `Concordance Index`, `Spearman r`).

### Key Related Works (Verified)

1. **`ESM-2` Protein Language Model** (trained on `UniRef50`) — Lin et al., *Science* (2023).
2. **Pretraining Leakage Audit** (`UniRef50` inflates scores by approximately 11%) — Hermann et al., PMLR (2024).
3. **`DataSAIL`** (two-dimensional similarity-blocked data splitting) — Joeres et al., *Nature Communications* (2025). DOI: [10.1038/s41467-025-58606-8](https://doi.org/10.1038/s41467-025-58606-8)
4. **`CS-DTA`** (cold-start drug–target affinity with `ESM-2` and `ChemBERTa`) — Jiang et al., *Frontiers in Chemistry* (April 2026). DOI: [10.3389/fchem.2026.1834317](https://doi.org/10.3389/fchem.2026.1834317)
5. **Enzyme Leakage Audit** and **`QMAP` Peptide Benchmark** — Elmi et al., *Bioinformatics* (2026; DOI: [10.1093/bioinformatics/btag733](https://doi.org/10.1093/bioinformatics/btag733)); *Scientific Reports* (2026; DOI: [10.1038/s41598-026-56004-8](https://doi.org/10.1038/s41598-026-56004-8)).

### Question to Investigate (Provisional Research Gap)

- While `DataSAIL` (2025) and `CS-DTA` (Jiang et al., 2026) control train–test similarity, the extent to which **proximity to `ESM-2`'s `UniRef50` pretraining corpus** affects drug–target affinity after two-dimensional similarity controls remains to be investigated.

### Proposed Research Questions

- **RQ1:** How much do drug–target affinity metrics (`RMSE`, `Concordance Index`, `Spearman r`) change across Random, 1D-Clustered, 2D `DataSAIL`, and Pretraining-Stratified splits?
- **RQ2:** On low-pretraining-similarity targets, how does `ESM-2` compare against a fair paired baseline (`XGBoost` on Morgan drug fingerprints + protein descriptors)?
- **RQ3 (Optional Extension):** Does the same pattern hold on standardized antimicrobial-peptide regression (`QMAP`, 2026)?

### Core Experiment Plan

**“A Pretraining-Aware Evaluation Pipeline for Drug–Target Affinity”** using:

- **Core Datasets:** `PyTDC` continuous affinity benchmarks (**Davis** and **KIBA**) + `UniRef50` similarity lookup via `MMseqs2`.
- **Splitting & Baselines:** `DataSAIL` + `RDKit` Morgan fingerprints + `ESM-2` vs. paired `XGBoost` (runs on laptop CPU after embedding extraction).

---

## Topic 2: Terrain-Aware SAR Flood Mapping: Event-Generalization and the Effect of Mapping Errors on Road Accessibility Estimates

- **Primary CSE Domain:** Computer Vision, Deep Learning & Geospatial Graph Analysis
- **Applied Domain:** Climate Technology & Flood Resilience (**public satellite and road data; no hardware sensors required**)

### Problem Flow

- **Step 1:** During monsoon floods, clouds can obstruct **optical satellites (`Sentinel-2`)**, so responders also rely on cloud-penetrating **radar satellites (`Sentinel-1` SAR)**.
- **Step 2:** SAR imagery can produce false flood detections due to speckle, terrain effects, wet surfaces and other confusing scattering conditions. Terrain information (**DEM / `HAND`**) may improve physical plausibility, but recent work reports a trade-off between pixel accuracy and terrain consistency.
- **Step 3:** Flood maps are increasingly used in road-passability and emergency-routing studies. An important remaining question is how segmentation errors and performance on unseen flood events affect downstream estimates of road accessibility.

> **Research Problem:** “How well do terrain-aware and optical-distilled SAR flood models generalize to unseen flood events, and how do their pixel errors affect downstream road-accessibility estimates?”
>
> **Goal:** Evaluate the trade-off between pixel accuracy, terrain plausibility and estimated road-network accessibility across held-out flood events.

### Key Related Works

1. **`Sen1Floods11` Benchmark** — Bonafilia et al., CVPR Workshops (2020). It contains **4,831 chips overall: 446 manually labelled chips across the labelled splits and 4,385 weakly labelled chips**. The 446 manually labelled chips should not be described as all belonging to the test set. [DOI: 10.1109/CVPRW50498.2020.00113](https://doi.org/10.1109/CVPRW50498.2020.00113) · [Dataset documentation](https://github.com/cloudtostreet/Sen1Floods11/blob/master/docs/README.md)
2. **Optical-to-SAR Flood Distillation** — Garg et al., *Environmental Data Science* (2023). The published journal version reports a **6.53-percentage-point IoU improvement over its weakly labelled SAR baseline** on the reported test split. Cite this version consistently rather than presenting results from different versions as an unexplained range. [DOI: 10.1017/eds.2023.34](https://doi.org/10.1017/eds.2023.34)
3. **`TopoDec-KD`** (optical–SAR distillation with structural constraints) — *International Journal of Remote Sensing* (2026). [DOI: 10.1080/01431161.2026.2710370](https://doi.org/10.1080/01431161.2026.2710370)
4. **Adaptive Terrain-Constrained Flood Mapping** — Tan et al., *Journal of Hydrology* (October 2026). This work examines the trade-off between segmentation accuracy and terrain plausibility on `Sen1Floods11`. [DOI: 10.1016/j.jhydrol.2026.136209](https://doi.org/10.1016/j.jhydrol.2026.136209)
5. **`Ambulance STARS`** — *Remote Sensing* (2026). This work links satellite-derived flood information with road passability, accessibility and emergency routing, so road-network analysis itself should not be claimed as a new idea. [DOI: 10.3390/rs18173004](https://doi.org/10.3390/rs18173004)
6. **`FLoRA`** (optical reconstruction and flood-area segmentation through cross-modal distillation) — 2026 arXiv preprint. Treat it as a preprint unless a separate peer-reviewed publication is verified. [arXiv:2605.02137](https://arxiv.org/abs/2605.02137)

### Question to Investigate (Provisional Research Gap)

- Prior studies have examined optical-to-SAR distillation, terrain-informed flood segmentation, and satellite-derived flood information for road accessibility.
- **To investigate:** How do terrain-aware and optical-distilled SAR models generalize to held-out flood events, and how much do their false-positive and false-negative flood predictions change estimated road-network accessibility?
- This is a provisional research question. The closest papers and their supplementary material should be compared before making a stronger novelty claim.

### Proposed Research Questions

- **RQ1 (Event Generalization):** On the manually labelled `Sen1Floods11` data, how do SAR-only, optical-distilled and terrain-aware SAR models compare in flood IoU/F1 and terrain-plausibility measures under event-held-out evaluation? First inspect the number and distribution of labelled chips per event; only use event-held-out splits if the available labels support a meaningful comparison.
- **RQ2 (Road Accessibility Impact):** How strongly do false-positive and false-negative flood predictions change shortest-path accessibility estimates on `OSMnx` road graphs, compared with estimates derived from reference flood masks or controlled error scenarios?
- **RQ3 (Stage-2 Case Study):** Can the pipeline be evaluated on a Bangladesh monsoon-flood scene using independent reference water masks? Treat this as a second-stage extension and proceed only if suitable reference data are available.

### Core Experiment Plan

**“An Event-Generalization and Road-Accessibility Evaluation Pipeline for SAR Flood Mapping”** using:

- **Dataset:** `Sen1Floods11` — 446 manually labelled chips across its training/validation/test splits plus 4,385 weakly labelled chips. State exactly which data are used for training, validation and testing.
- **Terrain Data:** 30 m Copernicus DEM and `HAND`. Document the source and method used to obtain or derive `HAND`, including the drainage dataset and processing assumptions.
- **Models:** A compact `UNet` or `SegFormer` implementation with clearly defined comparisons: SAR-only baseline, optical-distilled SAR model and terrain-aware model. Use a Colab T4 GPU or similar if available; verify runtime in an initial pilot.
- **Evaluation:** Pixel IoU/F1; terrain-plausibility indicators; and the change in road-network connectivity or shortest-path accessibility caused by predicted flood maps.
- **Road-Closure Assumption:** A flood-mask/road intersection does not prove that a road is impassable. Define an explicit closure rule or scenario, conduct sensitivity analysis, and describe outputs as estimated accessibility unless road passability is independently validated.
- **Bangladesh Validation:** Use a selected Sylhet, Sunamganj or Feni flood event only if independent reference water masks (and, where possible, road-impact observations) can be obtained and their provenance documented.
