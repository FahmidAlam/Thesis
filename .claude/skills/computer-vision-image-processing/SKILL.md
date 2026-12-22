---
name: computer-vision-image-processing
description: Designs, audits, and executes Computer Vision and Image Processing pipelines specifically tailored for Fahmid's Medical VQA spatial grounding & abstention, Nusaiba's query-guided hierarchical rare-event video retrieval & temporal localization, and secondarily Anika's explainable image manipulation localization.
---

# Computer Vision & Image Processing Skill

## 1. Active Scope Routing & Priority Focus

Before designing or modifying any vision pipeline, read [`ACTIVE_THESIS_SCOPE.md`](../../../active_thesis/ACTIVE_THESIS_SCOPE.md) and [`RESEARCH_STANDARDS.md`](../../../active_thesis/shared/RESEARCH_STANDARDS.md). Exactly three topics are active; all legacy discovery examples (`ExDark`, `YOLOv11`, deepfake generator benchmarks, `Retinexformer`) are retired and must **not** be reintroduced.

| Priority | Owner | Approved Focus & Working Directory | Core Visual Inputs & Pretrained Models | Primary CV/IP Publication Lever |
|---|---|---|---|---|
| **Primary** | **Fahmid (Topic B)** | Medical VQA Spatial Grounding & Selective Abstention (`active_thesis/topics/fahmid_medical_vqa_grounding/`) | `SLAKE` (axial CT primary; MRI & CXR evaluated separately) + `VQA-RAD` external transfer; frozen `BiomedCLIP`, `PubMedCLIP`, `CLIP ViT-B/16`, plus Gate-0-sized compact open VLM (`Qwen2.5-VL` / `LLaVA-Med` / `SmolVLM-2B`) | Two-track grounding (`Track A` verified masks vs. `Track B` trained localizer) + soft equal-area perturbation controls + cross-modality & noise/contrast invariance |
| **Primary** | **Nusaiba (Topic A)** | Query-Guided Hierarchical Rare-Event Retrieval & Temporal Localization (`active_thesis/topics/nusaiba_rare_event_video_retrieval/`) | `UCA` (`1,854` videos, `110.7h`, `23,542` timestamped queries over `UCF-Crime`) + `Charades-STA` (`~30s` sanity check only); frozen `CLIP ViT-B/16` & `SigLIP-Base` + temporal pooling/adapter | Matched-frame-budget Stage-1 coarse / Stage-2 fine localization + rarity-aware background normalization + calibrated absent-event rejection & decode-I/O accounting |
| **Secondary** | **Anika (Topic C)** | Explainable Image Manipulation Localization (`active_thesis/topics/anika_image_manipulation_localization/`) | `Columbia Uncompressed` (`183` auth / `180` spliced), `CASIA v2` revised masks (with `TruFor` training-exposure disclosure), self-created controlled edits; `TruFor` + `CAT-Net v2` | Decoupling spatial mask correctness (`IoU`/`Dice`/`AUROC`) from transformation stability across 8 JPEG/resize conditions + smoothing/empty controls |

---

## 2. When to Activate
Activate this skill when:
- Building, auditing, or debugging image/video preprocessing, mask alignment, frame decoding, perturbation, or spatial feature caching pipelines for **Fahmid**, **Nusaiba**, or **Anika**.
- Preventing data leakage across patients/volumes, camera scenes/videos, or manipulated donor/target source photographs.
- Sizing image resolution, batch size, decoded frame rate, or `float16` feature caches to fit the **Ryzen 7 7700 / RTX 5060 Ti / 16 GB RAM** desktop or CPU/Colab fallbacks (`active_thesis/shared/HARDWARE_PROFILE.md`).
- Preparing methodology diagrams, qualitative visual error galleries, and publication-grade CV ablation tables for Month-3 pre-defence or Q1/Q2 venues.

---

## 3. Core CV Protocols by Active Topic

### A. Primary Track 1 — Medical VQA Spatial Grounding & Perturbations (Fahmid)
- **Best Use Case & Application:** Offline reliability auditing of Medical VQA models and human-in-the-loop flagging prototypes (routing ungrounded or low-evidence answers to human clinicians; never autonomous diagnosis).
- **Ordered Visual Workflow:**
  1. **Modality & Orientation Hygiene:** Start with one modality (**SLAKE axial CT** primary; evaluate MRI, CXR, and `VQA-RAD` separately without pooling raw splits carelessly). Preserve anatomical left/right orientation—**disable automatic horizontal flips** whenever laterality or organ position (`"left"` vs. `"right"`, `"liver"` vs. `"spleen"`) is queried.
  2. **Question-Region Eligibility Audit:** Verify that each retained visual question maps to visible anatomy under qualified review (`Track A`). Document exclusions (knowledge-only, missing views, absent-lesion questions with no lesion mask). Keep `Track A` (reviewed `SLAKE` masks — upper-bound diagnostic audit) strictly distinct from `Track B` (train-only learned patch/text localizer $\hat{R}(I,q)$ evaluated **mask-free** at test time and on `VQA-RAD`).
  3. **Feature Caching & Resolution Discipline:** Cache aligned `224×224` model-preprocessed inputs for `microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224` (`Zhang et al., NEJM AI 2025`), `PubMedCLIP` (`Eslami et al., EACL 2023`), and `CLIP ViT-B/16` before scaling to a compact open VLM (`Gate 0` verified first!). Cache identical original/perturbed image views so repeated selector passes do not re-run vision backbones unnecessarily.
  4. **Artifact-Controlled Region Perturbations:** Compute sensitivity drop $d_R = p(\hat{a} \mid I, q) - p(\hat{a} \mid P_R(I), q)$ on the **same fixed candidate answer $\hat{a}$** using:
     - **Primary Soft Interventions:** Smooth Gaussian blur inside $R$ and feathered local tissue-mean fill (to avoid harsh box-boundary edge shock), alongside zero-masking as a sensitivity reference.
     - **Mandatory Equal-Area Controls ($U_j$):** Equal-area irrelevant anatomical organ, equal-area random spatial patch, whole-image perturbation, and mask-geometry-only control (ensuring score differences reflect anatomy rather than mask size or image shock).
  5. **Controlled Display-Level Degradation Grid:** Apply corruptions **before** checkpoint mean/std normalization on $[0, 1]$ display intensities: `clean`, Gaussian noise ($\sigma \in \{0.01, 0.03\}$), and contrast scaling ($0.8, 0.6$ around image mean, clipped cleanly). Disclose these explicitly as controlled display tests, not physical CT scanner noise.
- **Publication & Feasibility Levers:** Combining `Track A` + `Track B` eliminates the circular oracle-mask objection in top medical-AI journals (*Computers in Biology and Medicine*, *Artificial Intelligence in Medicine*, *IEEE JBHI*, *Biomedical Signal Processing and Control*). If RTX 5060 Ti (`16 GB` VRAM) shared access or clinician review time is constrained, prioritize the 4-month fast track: frozen `BiomedCLIP`/`PubMedCLIP` + `Track B` + Conformal Risk Control before optional VLM LoRA.

### B. Primary Track 2 — Long Untrimmed Video Rare-Event Retrieval (Nusaiba)
- **Best Use Case & Application:** Post-incident offline search across archived surveillance, traffic, workplace-safety, and wildlife camera footage where brief anomalies (`< 5s` to `20s`) sit inside hours of routine background, with explicit **No Relevant Event Found** rejection to curb false alarms.
- **Ordered Visual Workflow:**
  1. **Dataset Provenance & Split Integrity:** Use **UCA** (`1,854` videos, `110.7h`, `23,542` timestamped queries; Apache 2.0 annotations over `UCF-Crime` non-commercial academic terms) as primary long-video benchmark. Partition strictly by **source video / camera scene**—never place overlapping segments, different timestamps, or paraphrased queries from the same video into separate splits. Keep **Charades-STA** (`~30s`, `~6–7 GB`) strictly quarantined as a short-clip unit sanity check, never proof of long-video retrieval.
  2. **Decode-vs.-Score Accounting (Anti-Illusion Rule):** Video decoding on CPU is often slower than dot-product similarity! Always measure and report **(a) decoded frames per video-minute**, **(b) raw video decode time**, and **(c) encoder/matching GPU or CPU latency** separately. Never read 100% of dense frames just to "select" sparse keyframes and claim a speedup.
  3. **Matched-Budget Hierarchical Search (`CLIP ViT-B/16` / `SigLIP-Base`):**
     - *Stage 1 (Coarse Scan):* Decode uniformly/adaptively under a declared coarse fraction of the total frame budget (`0.25–0.5 fps` baseline reference vs. Stage-1 scan) and score candidate windows by query similarity + temporal diversity/coverage.
     - *Stage 2 (Fine Refinement):* Allocate remaining frame budget (`2–4 fps` local sampling) strictly inside top-$K$ candidate intervals to refine `[t_start, t_end]` boundaries.
     - *Fairness Constraint:* Total frames decoded and forwarded in Stage 1 + Stage 2 must remain **less than or equal to** the matched-budget uniform baseline (`Recall@1/5` at `tIoU ∈ {0.3, 0.5, 0.7}`, `mIoU`), while comparing against a dense upper bound (`2–4 fps`) to quantify the Pareto trade-off.
  4. **Rarity-Aware Background Suppression & Motion Cues:** Single-frame `CLIP`/`SigLIP` embeddings capture static nouns (`"road"`, `"hallway"`) strongly and miss brief motion (`"fall"`, `"wrong-way"`). Normalize raw similarity against per-video / normal-background distributions (baseline subtraction / background z-score) and test lightweight temporal window pooling or frame-difference cues without blowing up `16 GB` RAM (`110.7h` @ `1 fps` in `512-d float16` is `~390 MiB`).
  5. **Condition Slicing & Failure Gallery:** Stratify metrics by event duration (`< 5s`, `5–20s`, `> 20s`), day vs. low-light/night scenes, small distant targets/occlusion, and zero-match (absent-event) trials.
- **Publication & Feasibility Levers:** Differentiate cleanly from `CONE` (ACL 2023), `SnAG`/`UCA`/`VadCLIP`/`RGNet` (2024), and `FlashVTG`/`AKS`/`T*`/`Holmes-VAU` (2025) via **equal-frame-budget Pareto curves + background rarity normalization + calibrated absent-event rejection**. Cache `0.5–1 fps` features on scoped `5–15 GB` video subsets if full `~27–30 GB` `UCF-Crime` storage/decoding strains local hardware.

### C. Secondary Track — Explainable Image Manipulation Localization (Anika)
- **Best Use Case & Application:** Controlled forensic tool auditing for researchers and editorial/verification workflows—evaluating when pixel localization maps remain *both* accurate and stable rather than merely visually smooth.
- **Ordered Visual Workflow:**
  1. **Mask Provenance & Leakage Control:** Start with `Columbia Uncompressed` (`~800 MB`, `183` auth / `180` spliced TIFF/BMP; carefully convert camera-origin color edges without treating authentic boundary strips as tampering), `CASIA v2` revised masks (explicitly disclosing `TruFor`'s training exposure to `CASIA v2` and mirror licensing uncertainty), and rights-cleared self-created controlled edits (`~20` dev / `~40` test source-disjoint donor-target scenes; avoid private IDs/personal images). Keep all transformed derivatives with their source scene.
  2. **Coordinate-Locked Pretrained Localizers:** Run official `TruFor` inference first, adding `CAT-Net v2` after checking PyTorch/CUDA compatibility on Windows/RTX 5060 Ti. When resizing images, apply identical geometric transforms to masks using **nearest-neighbor (`INTER_NEAREST`) interpolation** and freeze foreground polarity and binary thresholding strictly on development data.
  3. **Transform Grid & Map-Storage Budget:** Test `8` declared conditions (`clean`, JPEG `Q ∈ {90, 70, 50}` with documented `4:2:0` chroma subsampling, downscale `0.75` and `0.5`, and downscale + JPEG `70`). Store compact quantized/compressed maps rather than unbudgeted raw `float32` tensors (`3,200 × 1024×1024` float32 maps = `~12.5 GiB`).
  4. **Metric Decoupling & Controls:** Report `IoU`, `Dice/F1`, pixel `Precision`/`Recall`, and macro `Pixel AUROC` (on nonempty manipulated images only) **separately** from image-level detection score, authentic-image FP pixel area/FAR, and clean-vs.-transformed map overlap. Always include a **blurred-map smoothing control** and **empty-mask reference** to prove map stability does not equal correct localization or causal explanation faithfulness.

---

## 4. Universal Failure Modes to Prevent
- **Leakage Across Derived Copies:** Splitting by QA pair, clip window, or compressed variant instead of source patient/video/scene.
- **Destructive Preprocessing:** Applying random horizontal flips to lateral radiology queries, cropping away spliced edges/objects, or using bilinear interpolation on binary masks.
- **Simulated-as-Real Overclaim:** Presenting Gaussian display noise as scanner physics, or PIL JPEG/resizing as WhatsApp/X social-media proof.
- **Compute & Parameter Naivety:** Assuming a model fits `16 GB` VRAM / `16 GB` system RAM from parameter count alone without a `Gate 0` actual batch memory & decode timing pilot (`HARDWARE_PROFILE.md`).

---

## 5. Standard Output Structure (`active_thesis/topics/<topic>/methodology/`)
```markdown
### CV/IP Protocol: [Owner — Topic Title]
- **Question & Contribution Tier:** [Falsifiable claim; Pre-defence pilot vs. Q1/Q2 full suite]
- **Data, Licenses & Group Splits:** [Exact dataset version, license, exclusions, patient/video/scene grouping]
- **Preprocessing & Coordinate Alignment:** [Resolution, orientation preservation, nearest-neighbor mask / decode fps]
- **Baselines, Controls & Intervention:** [Frozen backbones, Track A/B / Stage-1->2 / TruFor+smoothing controls]
- **Metrics & Failure Stratification:** [Primary + secondary metrics, empty/abstain behavior, visual error gallery]
- **Gate-0 Compute & Storage:** [Device, actual measured/unverified VRAM, decode ms/frame, cache GiB, CPU/4-mo fallback]
```
