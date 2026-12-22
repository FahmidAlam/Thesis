# Thesis Datasets, Original Data Specs, and Feasibility Brief

**Topics Covered:**
1. **Fahmid (Topic B):** Spatial Grounding and Selective Abstention for Medical Visual Question Answering
2. **Nusaiba (Topic A):** An Efficient Query-Guided Hierarchical Framework for Rare Event Retrieval and Temporal Localization in Long, Untrimmed Videos

---

## 1. Fahmid: Medical VQA Spatial Grounding & Selective Abstention

### Part A: Publicly Available Datasets (Links & Minimal Summary)

#### 1. Immediately Publicly Downloadable Datasets
- **SLAKE (Liu et al., ISBI 2021)** `[Open Download — CC BY 4.0 Card]`  
  - **Links:** https://www.med-vqa.com/slake/ | https://huggingface.co/datasets/BoKelvin/SLAKE | Paper: https://arxiv.org/abs/2102.09542  
  - **Contains:** **642** radiology images (**282 CT, 181 MRI, 179 X-ray**) sourced from ChestX-ray8, CHAOS, and MSD; **14,028** bilingual QA pairs; physician-annotated organ/disease segmentation masks and bounding boxes. *(Primary dataset; masks require question-specific review.)*
- **VQA-RAD (Lau et al., Sci. Data 2018)** `[Open Download — Academic/Research]`  
  - **Links:** https://osf.io/89kps/ | Paper: https://doi.org/10.1038/sdata.2018.251  
  - **Contains:** **315** MedPix radiology images (CT, MRI, X-ray) with **3,515** QA pairs written by clinical fellows. **No masks or boxes** included (used for mask-free external transfer checks).
- **ChestX-Det (Deepwise AI Lab)** `[Open Download — Apache 2.0]`  
  - **Link:** https://github.com/Deepwise-AILab/ChestX-Det-Dataset  
  - **Contains:** **3,578** chest X-rays from NIH ChestX-ray14 across **13 thoracic disease classes**, with bounding boxes and polygon masks by 3 radiologists. *(No built-in VQA text; used to train/test automatic region localization.)*
- **NIH ChestX-ray8 / 14 (`BBox_List_2017.csv`)** `[Open Download — Public Research]`  
  - **Link:** https://nihcc.app.box.com/v/ChestXray-NIHCC  
  - **Contains:** Large hospital chest X-ray collection with NLP-mined labels plus a human-drawn disease bounding-box evaluation file (`BBox_List_2017.csv`). *(No VQA pairs; attribution required.)*

#### 2. Credential-Gated Datasets (PhysioNet Verification + CITI Training + DUA Required)
- **GEMeX (Liu et al., ICCV 2025)** `[PhysioNet DUA for Images]`  
  - **Links:** https://www.med-vqa.com/GEMeX/ | Annotations: https://huggingface.co/datasets/BoKelvin/GEMeX-VQA | Images (`MIMIC-CXR`): https://physionet.org/content/mimic-cxr/2.1.0/  
  - **Contains:** **151,025** chest X-rays and **1,605,575** questions with region-linked visual/textual explanations.
- **HEAL-MedVQA (Nguyen et al., IJCAI 2025)** `[PhysioNet DUA for Images]`  
  - **Links:** https://huggingface.co/datasets/MM-Hallu/HEAL-MedVQA | Paper: https://doi.org/10.24963/ijcai.2025/853 | Images: `MIMIC-CXR` & https://physionet.org/content/vindr-cxr  
  - **Contains:** Grounded Med-VQA hallucination benchmark (~67K pairs) pairing chest X-rays with disease boxes and anatomical masks.
- **MS-CXR (Boecking et al., ECCV 2022)** `[PhysioNet License 1.5.0]`  
  - **Link:** https://physionet.org/content/ms-cxr  
  - **Contains:** Expert-annotated phrase-grounding bounding boxes mapped to `MIMIC-CXR` radiographs. *(Phrase grounding only, not full VQA.)*

#### 3. Open Raw Image Archives (Images Only — No Built-In VQA or Grounding Masks)
- **MedPix (NLM/NIH) & The Cancer Imaging Archive (TCIA)** `[Raw Archives]`  
  - **Links:** https://medpix.nlm.nih.gov/home | https://www.cancerimagingarchive.net/  
  - **Contains:** De-identified radiology teaching cases (`MedPix`) and DICOM cancer scans (`TCIA`; some collections require DUA). Useful only if clinicians manually create VQA + masks on top.

### Part B: Collecting Original Data — Exact Data & Information Needed

1. **Single-Modality De-Identified Medical Images:** Select **one 2D modality** first—ideally **Frontal Chest X-Ray (CXR)** (no 3D slice-selection ambiguity) or fixed-window **single-slice Axial CT**. Export lossless PNG or de-identified DICOM directly from PACS—**never** camera photos of monitors or screenshots with burned-in radiologist arrows/measurements.
2. **Balanced Patient Sample Composition:** Target **60–120 distinct patients** (1–2 scans each), balanced roughly **50% normal scans** and **50% visually clear abnormal scans** across 3–5 well-defined conditions (e.g., cardiomegaly, pleural effusion, consolidation, pneumothorax).
3. **Mandatory Grouping & Acquisition Metadata:**
   - *Random Pseudo-Patient ID & Study ID* (keeps all images/QAs of one patient strictly in one split without exposing identity).
   - *Modality, View, & Orientation Tag* (e.g., PA/AP view; strictly preserve left/right laterality).
   - *Device/Export Bit-Depth Tag* (original resolution and format stripped of clinic/doctor names).
4. **Visually Answerable Question–Answer (QA) Fields:**
   - *Closed-Ended Visual Question* (answerable strictly from pixels in that image: presence/absence, laterality, organ comparison).
   - *Question Category Label* (`presence`, `laterality`, `comparison`, `abnormality`).
   - *Clinically Verified Answer* (canonical short label confirmed by a radiologist/resident from the scan and report impression—never AI-generated).
5. **Question-Specific Spatial Evidence Region (Mask or Bounding Box):**
   - Tight bounding box or polygon mask isolating **only the anatomy/lesion needed for that exact question**.
   - *Negative (`"No"`) Answer Rule:* Mark the **expected anatomical search zone** where the abnormality would appear if present (e.g., lung fields / costophrenic angles).
6. **Privacy, Quality-Control, and Ethics Records:**
   - *DICOM & Pixel Scrubbing Log (PS3.15):* Remove header PHI and black out any **burned-in pixel text** inside the clinic prior to export.
   - *Inter-Annotator Agreement Subset:* Double-annotate **25–30% of scans** independently by two medical reviewers to report label agreement ($\kappa$) and box/mask IoU.
   - *Institutional Ethics & Consent Waiver:* Written hospital/clinic permission, IRB/ethics review clearance (e.g., institutional IRB or BMRC NREC where applicable) with retrospective waiver of consent, and explicit rules on public sharing vs. thesis-only retention.

---

## 2. Nusaiba: Rare-Event Retrieval & Localization in Long Videos

### Part A: Publicly Available Datasets (Links & Minimal Summary)

#### 1. Primary Best-Fit Rare-Event Surveillance Dataset
- **UCA (Yuan et al., CVPR 2024) + UCF-Crime (Sultani et al., CVPR 2018)** `[Academic Non-Commercial]`  
  - **UCA Links:** https://xuange923.github.io/Surveillance-Video-Understanding/ | https://github.com/xuange923/Surveillance-Video-Understanding | Paper: https://arxiv.org/abs/2309.13925  
  - **UCF-Crime Links:** https://www.crcv.ucf.edu/projects/real-world/ | Direct ZIP: http://www.crcv.ucf.edu/data1/chenchen/UCF_Crimes.zip | Dropbox: https://www.dropbox.com/sh/75v5ehq4cdg5g5g/AABvnJSwZI7zXb8_myBA0CLHa?dl=0  
  - **Contains:** **1,854** real untrimmed CCTV videos (**110.7 hours** in `UCA`; 1,900 videos / 128h in raw `UCF-Crime`), **23,542** natural-language queries (~20 words avg) with 0.1s-precision `[t_start, t_end]` timestamps across 13 anomaly classes + normal videos. *(Raw archive ~30–40 GB compressed, up to ~103 GB in HF WebDataset mirrors; avoid low-res 64×64 frame mirrors.)*

#### 2. Secondary Multi-Granular & External Check Datasets
- **HIVAU-70k (Holmes-VAU, Zhang et al., CVPR 2025) + XD-Violence** `[MIT Code / Academic Video]`  
  - **Links:** https://github.com/pipixin321/HolmesVAU | `XD-Violence`: https://roc-ng.github.io/XD-Violence/ | https://github.com/Roc-Ng/XDVioDet  
  - **Contains:** **>70,000** clip-, event-, and video-level anomaly text annotations over `UCF-Crime` + `XD-Violence` (4,754 videos, 217h). *(Use `UCF-Crime` overlap mainly; `XD-Violence` mixes movies/games.)*
- **QVHighlights (Lei et al., NeurIPS 2021)** `[Open Download — MIT]`  
  - **Link:** https://github.com/jayleicn/moment_detr  
  - **Contains:** **>10,000** YouTube vlog/news clips (**~150s** length) with free-form queries, timestamps, and saliency scores (~8 GB pre-extracted features vs. ~135.3 GB raw). *(General-domain check only; not surveillance anomalies.)*
- **Charades-STA (Gao et al., ICCV 2017)** `[Academic Non-Commercial]`  
  - **Links:** https://prior.allenai.org/projects/charades | https://github.com/jiyanggao/TALL  
  - **Contains:** ~**6,672** indoor activity clips (**~30s average**), **16,128** sentence-moment pairs (~6–7 GB). *(Code unit-testing only; far too short to validate long-video claims.)*
- **LV-Haystack (T\*, Ye et al., CVPR 2025) / Ego4D** `[Ego4D License Agreement]`  
  - **Links:** https://github.com/mll-lab-nu/TStar | Paper: https://arxiv.org/abs/2504.02259 | https://ego4d-data.org/  
  - **Contains:** **480 hours** of long-form keyframe search (`Ego4D` avg ~25–26 min + `LongVideoBench`). *(`Ego4D` requires signed license + selective AWS CLI download; first-person daily tasks, not CCTV.)*

#### 3. Surveillance Archives Without Native Natural-Language Queries (Reference Only)
- **MEVA & VIRAT (Kitware)** `[Reference Surveillance]`  
  - **Links:** https://mevadata.org/ (CC BY-4.0, ~328h ground, ~516 GB AWS) | https://viratdata.org/ (Usage Agreement, ~8.6h HD / ~34.7 GB)  
  - **Contains:** Real untrimmed multi-camera surveillance with action tags/bounding boxes, **but zero natural-language sentence queries**. *(Note: `MAD` CVPR 2022 is excluded as primary because it requires an NDA and provides CLIP features only without raw videos.)*

### Part B: How to Complete the Work Feasibly & Issues We May Face

#### 1. How We Can Feasibly Complete the Work
1. **Scope Storage Early (Stratified Subset First):** Build a **video-disjoint stratified subset of 400–600 `UCA`/`UCF-Crime` videos** (~10–15 GB proportional estimate, prioritizing longer untrimmed videos plus normal footage) alongside 100 `Charades-STA` clips for rapid debugging.
2. **Use Frozen Lightweight Dual-Encoders (No Full VLM Training):** Run frozen `CLIP ViT-B/16` (`openai/clip-vit-base-patch16`, MIT) and `SigLIP-Base` (`google/siglip-base-patch16-224`, Apache 2.0). Weights fit in ~300–410 MB (`FP16`), needing `< 2–3 GB` VRAM for batched inference.
3. **Extract & Cache Compact Embeddings Once:** Sampling `1 fps` across *all* 110.7 hours of `UCA` (398,520 frames) as 512-dim `float16` vectors consumes only **~389 MiB**, allowing hierarchical search, rarity normalization, and threshold tuning to run rapidly inside 16 GB system RAM on CPU.
4. **Maintain Strictly Fair Matched-Budget Comparisons:** Evaluate `Uniform Sparse` vs. `Stage-1 Coarse + Stage-2 Fine` at **identical total decoded frames per video-minute** against a `Dense (2–4 fps)` upper reference, adding within-video **rarity background normalization** and a **dev-calibrated absent-event gate** (`No Relevant Event Found`).

#### 2. Specific Issues We May Face & Practical Mitigations
1. **CPU Decoding Bottleneck ("Speedup Illusion"):** Seeking random frames in H.264 `.mp4` streams often forces `OpenCV`/`ffmpeg` to decode full keyframe groups (GOPs). *Fix:* Benchmark `PyAV`/`decord` seek speed on 10 real `UCF-Crime` clips in Month 1 (`Gate 0`); report **raw CPU decode time separately from neural scoring time**.
2. **Moderate Average Clip Lengths & Edited Cuts in `UCF-Crime`:** Across 1,854 videos (110.7h), the arithmetic mean clip duration is **~3.6 minutes** and some videos contain multi-cut compilations. *Fix:* Profile video duration distributions first, report metrics on the **long-duration tail**, and separate any synthetic long-stream background tests.
3. **Static Noun Bias & Brief-Motion Misses:** Frozen `CLIP`/`SigLIP` matches background nouns across entire clips while missing sudden brief actions between `0.25–0.5 fps` coarse frames. *Fix:* Apply within-video background normalization, test adjacent-frame embedding differences / short temporal pooling, and stratify accuracy by event duration (`<5s`, `5–20s`, `>20s`).
4. **Query Token Truncation:** `SigLIP-Base` caps text at **64 tokens** and `CLIP ViT-B/16` at **77 tokens**. *Fix:* Audit `UCA` sentence token lengths before scoring and log any truncated queries.
5. **Novelty Overlap (`CONE`, `AKS`, `T*`, `Holmes-VAU`):** Basic `CLIP` + coarse-to-fine search is already published. *Fix:* Focus novelty on three combined checks: **true accuracy-vs.-compute speedups including video decoding time, background rarity suppression, and calibrated "no-match" refusal (`AUROC`, `FPR@90% Recall`)**.
6. **Hardware, Storage & Split-Leakage Hazards:** Available desktop workstation (**RTX 5060 Ti 16 GB VRAM**, **16 GB system RAM**, Ryzen 7 7700; CUDA compatibility, free disk, and access schedule remain unverified), Dropbox throttling, and splitting queries from the same video across splits. *Fix:* Stream frames, run automated **video/scene-disjoint split checks**, and report **1,000x video-cluster bootstrap 95% CIs**.
