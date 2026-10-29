# Thesis Topic Proposal: Two Candidate Topics

This proposal introduces two candidate directions for a two-semester undergraduate CSE thesis. Both rely on free public datasets, run on standard student hardware (a regular laptop and free Google Colab GPUs), and investigate concrete methodological questions in recent peer-reviewed research.

---

## Topic 1: Pretraining-Aware Evaluation of Protein Language Models for Drug–Target Affinity Prediction

### 1. Proposed title and research domain
- **Proposed Title:** *Pretraining-Aware Evaluation of Protein Language Models for Drug–Target Affinity Prediction under Similarity-Controlled Data Splits*
- **Primary Field vs. Interdisciplinary Scope:** The primary field is **Computer Science and Machine Learning** (foundation-model evaluation, representation learning, and trustworthy benchmarking). Although applied to **Computational Biology and Bioinformatics**, this thesis requires **no wet-lab biology or chemistry work**. Proteins are processed as text-like strings of amino acid letters and drugs as chemical strings (`SMILES`), making the study a computational investigation of data leakage and generalization.

### 2. Research problem
Testing candidate medicines in a lab takes years. To speed this up, computer scientists use **Protein Language Models**—most notably Meta AI's **`ESM-2`** (Lin et al., *Science* 2023), pretrained on 65 million protein sequences—to predict continuous **drug–target binding affinity** (how strongly a drug molecule binds to a disease protein). However, standard evaluations often produce **overly optimistic performance estimates** due to two forms of similarity overlap:
- **Downstream similarity leakage:** Standard random train/test splits place closely related protein homologs or drugs sharing similar chemical ring structures (**scaffolds**) into both training and test sets, inflating regression scores.
- **Upstream pretraining overlap:** Even when a test protein is excluded from the downstream training set, that "unseen" protein may still closely resemble sequences inside the public database (**`UniRef50`**) used to pretrain `ESM-2`.

### 3. Novelty and question to investigate
Recent papers examined related aspects of this problem: Hermann et al. (*MLCB / PMLR*, 2024, *"Beware of Data Leakage from Protein LLM Pretraining"*) showed that overlap with `ESM-2`'s `UniRef50` pretraining corpus inflates single-protein thermostability predictions by ~11%. Separately, Joeres et al. (*Nature Communications*, 2025) introduced **`DataSAIL`** for similarity-controlled 2D splitting, and Elmi, Joeres, & Kalinina (*Bioinformatics*, 2026) showed that removing train–test similarity sharply reduces enzyme-substrate performance. Meanwhile, Jiang et al. (*Frontiers in Chemistry*, Apr 2026) proposed **`CS-DTA`** using `ESM-2` and `ChemBERTa` for cold-start drug–target affinity prediction. **What remains to be investigated:** To what extent does proximity to `ESM-2`'s `UniRef50` pretraining corpus affect drug–target affinity performance after downstream 2D similarity controls (`DataSAIL`) are applied, and how does `ESM-2` compare against a fair paired classical baseline once both overlaps are controlled?

### 4. Research questions
- **RQ1:** On the *Davis* and *KIBA* benchmarks, how much do continuous affinity regression metrics (**`RMSE`, `Concordance Index`, and `Spearman` correlation**) change across four splits: (1) Random split, (2) 1D protein-clustered split, (3) 2D `DataSAIL` split, and (4) a Pretraining-Stratified split (stratified by `MMseqs2` similarity to `UniRef50`)?
- **RQ2:** On low-pretraining-similarity test targets, do larger `ESM-2` models (8M to 650M) maintain an advantage over a fair paired classical baseline (**`XGBoost` trained on Morgan drug fingerprints + protein sequence descriptors**)?
- **RQ3 (Optional Phase-2 Extension):** Does the same pretraining-proximity effect appear in standardized antimicrobial peptide MIC regression (`QMAP`, *Scientific Reports* 2026)?

### 5. Data and methodology
Our core experiments use **`PyTDC`** (the public *Davis* and *KIBA* continuous drug–target affinity benchmarks) and public **`UniRef50`** records, with **`QMAP`** (2026) as an optional peptide extension. We will extract `ESM-2` embeddings once on a free Google Colab GPU (`<45 minutes`) and save them locally (`<1 GB`). Using **`MMseqs2`**, **`RDKit`** (Morgan fingerprints & scaffolds), and **`DataSAIL`**, we will construct the similarity-controlled splits and compare `ESM-2` regression probes against paired `XGBoost` baselines using `RMSE`, Concordance Index (`CI`), and Pearson/Spearman correlation.

### 6. Why it is a strong candidate
- **Fast, low-risk two-semester execution:** Focusing the core thesis on drug–target affinity (*Davis*/*KIBA*) keeps the scope tight; once `ESM-2` embeddings are saved, all split and regression experiments run in minutes on a normal laptop CPU.
- **Valuable outcome either way:** Whether `ESM-2` retains its advantage on low-`UniRef50`-similarity targets or converges toward the paired fingerprint+descriptor baseline, the empirical audit provides a useful benchmark contribution.

---

## Topic 2: Terrain-Aware SAR Flood Mapping: Event-Generalization and Road Accessibility Impact

### 1. Proposed title and research domain
- **Proposed Title:** *Terrain-Aware SAR Flood Mapping: Event-Generalization and the Effect of Mapping Errors on Road Accessibility Estimates*
- **Primary Field vs. Interdisciplinary Scope:** The primary field is **Computer Vision, Deep Learning, and Geospatial Graph Analysis** (semantic segmentation, cross-modal learning, and network connectivity). While applied to **Climate Technology and Flood Resilience**, this is not a civil engineering hydrology simulation or a hardware sensor project; it is a Computer Science study using public satellite image chips and digital street graphs.

### 2. Research problem
During severe monsoon floods, emergency planners need reliable maps showing submerged areas and impassable roads. Two types of free European Space Agency (Copernicus) satellites observe flood zones:
- **Optical satellites (`Sentinel-2`):** Capture clear multi-spectral images where water is easier to segment, but monsoon clouds block 80–95% of optical images during peak flooding.
- **Radar satellites (`Sentinel-1` SAR — Synthetic Aperture Radar):** Penetrate clouds day and night, but suffer from speckle noise and false flood alarms on hill shadows, wet soil, and slopes.

To improve SAR flood mapping, researchers either distill supervision from clear-sky `Sentinel-2` optical teachers into `Sentinel-1` SAR students, or incorporate terrain elevation priors such as **DEM** and **`HAND` (Height Above Nearest Drainage)**. However, it remains unclear how these choices affect generalization to unseen flood events and downstream estimates of road accessibility.

### 3. Novelty and question to investigate
Several recent studies provide important precedents: Garg et al. (*Environmental Data Science*, 2023) and `TopoDec-KD` (*IJRS*, 2026) showed that optical-to-SAR knowledge distillation improves flood segmentation, while Tan et al. (*Journal of Hydrology*, Oct 2026, *"Balancing segmentation accuracy and hydrological plausibility..."*) investigated terrain-constrained flood segmentation on **`Sen1Floods11`** and reported a trade-off between pixel segmentation accuracy (`IoU`/`F1`) and physical terrain plausibility. **What remains to be investigated:**
- **Event-generalization under the accuracy–plausibility trade-off:** How do SAR-only, optical-distilled SAR, and terrain-constrained SAR models compare when generalizing to held-out flood events on the manually labeled splits of **`Sen1Floods11`**?
- **Downstream propagation of mapping errors into road accessibility:** Remote sensing studies evaluate pixel `IoU`, but do not quantify how false-positive (e.g., slope/shadow) vs. false-negative flood pixels distort downstream road-closure and hospital-isolation estimates on OpenStreetMap (**`OSMnx`**) road graphs.

### 4. Research questions
- **RQ1:** On the official 446 manually labeled chips of `Sen1Floods11` (evaluating generalization across unseen flood events), how do SAR-only, Optical-Distilled SAR (Garg et al., 2023), and Terrain-Aware SAR models compare in pixel `IoU`, `F1`, and uphill false-positive rates?
- **RQ2:** When predicted flood masks are intersected with OpenStreetMap (`OSMnx`) street networks, how strongly do pixel-level segmentation errors distort estimated road passability and shortest-path travel connectivity compared to ground-truth flood masks?
- **RQ3 (Stage-2 Case Study):** How well does the trained pipeline transfer to a Bangladeshi monsoon flood scene when evaluated against independent reference water masks?

### 5. Data and methodology
We will use **`Sen1Floods11`** (Bonafilia et al., 2020), which provides **446 manually labeled** `Sentinel-1`/`Sentinel-2` flood chips (for rigorous validation and testing) and **4,385 weakly labeled** chips across 11 global flood events (`~14 GB` total). We will pair these chips with 30-meter **Copernicus DEM / `HAND`** terrain layers, train lightweight segmentation models (`UNet` / `SegFormer-B0`) on a free Google Colab T4 GPU, and compare predicted vs. ground-truth road closures on **`OSMnx`** street graphs.

### 6. Why it is a strong candidate
- **Manageable compute & clear evaluation:** Training on the `512x512` chips of `Sen1Floods11` takes `<45 minutes` per run on a free Colab GPU, and comparing predicted road closures against ground-truth masks on the 446 hand-labeled chips provides a rigorous, quantitative ground truth.
- **Practical relevance:** Directly connects satellite computer vision metrics (`IoU` vs. terrain plausibility) to practical emergency road accessibility.

---

## Side-by-Side Comparison

| Dimension | Topic 1: Pretraining-Aware Protein LM (`ESM-2`) Evaluation for Drug–Target Affinity | Topic 2: Terrain-Aware SAR Flood Mapping & Road Accessibility Impact |
| :--- | :--- | :--- |
| **Primary CSE field** | Machine Learning + Foundation Model Evaluation + Bioinformatics | Computer Vision + Deep Learning + Geospatial Graph Analysis |
| **Core problem** | Quantifying how `UniRef50` pretraining proximity affects `ESM-2` drug–target affinity after 2D similarity controls | Evaluating terrain-aware / distilled SAR flood generalization and how pixel errors distort road accessibility |
| **Key related works** | Hermann et al. ('24), `DataSAIL` (Joeres et al. '25), `CS-DTA` (Jiang et al. '26), Elmi et al. ('26) | `Sen1Floods11` ('20), Garg et al. ('23), `TopoDec-KD` ('26), Tan et al. (*J. Hydrology* Oct '26) |
| **Data & splits** | `PyTDC` *Davis* & *KIBA* continuous affinity benchmarks + `UniRef50` (`<1 GB`); optional `QMAP` ('26) | `Sen1Floods11` (446 hand-labeled chips + 4,385 weakly labeled chips) + Copernicus DEM/`HAND` + `OSMnx` |
| **Evaluation metrics** | `RMSE`, Concordance Index (`CI`), Pearson / Spearman correlation across split tiers | Flood `IoU`, `F1`, uphill false-positive rate, and road-graph connectivity error vs. ground-truth masks |
| **Compute required** | 1 free Colab GPU run (`<45 mins`) to cache embeddings, then 100% normal laptop CPU | 1 free Google Colab / Kaggle T4 GPU (`<45 mins` per training run on `512x512` chips) |
| **Semester 1 Pre-Defence deliverable** | `DataSAIL` + `UniRef50` similarity splits on *Davis*/*KIBA* + paired `XGBoost` vs. `ESM-2` baseline | `Sen1Floods11` (446 hand-labeled split) + DEM/`HAND` alignment + baseline SAR & road-impact pipeline |
| **Main risk & fallback** | *Risk:* Querying full `UniRef50` locally.<br>*Fallback:* Run `MMseqs2` on Colab; keep peptide task (`QMAP`) optional. | *Risk:* Validating Bangladesh case study.<br>*Fallback:* Validate road errors on `Sen1Floods11`'s 446 hand-labeled chips first. |
| **Difficulty** | Low–Medium (fastest CPU iteration loop) | Medium (involves satellite raster & graph handling) |

---

## My Recommendation

- **Option A — Topic 1 (Pretraining-Aware Protein Language Model Evaluation):** Best if we want the **tightest experimental scope and fastest CPU workflow** (focusing on continuous drug–target affinity on *Davis* and *KIBA*, with antimicrobial peptides kept as an optional extension) where any empirical outcome answers a clear methodological question.
- **Option B — Topic 2 (Terrain-Aware SAR Flood Mapping & Road Accessibility):** Best if we want a **Computer Vision and Geospatial Analysis** thesis that builds on the latest 2026 flood segmentation literature (Tan et al., 2026; `TopoDec-KD`, 2026) and evaluates how pixel-level flood errors affect real-world road accessibility estimates.

## Next Steps (Week 1 Feasibility Check)

- **If Topic 1 is selected:** Load the *Davis* dataset via `PyTDC`, compute 2D `DataSAIL` splits and `MMseqs2` sequence identity against `UniRef50`, and compare paired `XGBoost` (Morgan fingerprints + protein descriptors) against `ESM2-35M` on `RMSE` and Concordance Index.
- **If Topic 2 is selected:** Download the official 446 hand-labeled chips of `Sen1Floods11`, attach 30m Copernicus DEM/`HAND` layers, and measure how false positives in a baseline SAR `UNet` affect road-network connectivity on an `OSMnx` graph.
