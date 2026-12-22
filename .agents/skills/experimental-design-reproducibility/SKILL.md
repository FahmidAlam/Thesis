---
name: experimental-design-reproducibility
description: Converts Fahmid's, Nusaiba's, and Anika's approved research questions into leakage-free, Gate-0 hardware-verified, statistically valid experimental protocols with matched budgets/coverages, cluster bootstrap CIs, 4-vs-6 month execution tracks, and full artifact manifests.
---

# Experimental Design & Reproducibility Skill

## 1. Active Scope & Design Authority

Before writing any experimental plan or script, read [`ACTIVE_THESIS_SCOPE.md`](../../../active_thesis/ACTIVE_THESIS_SCOPE.md), [`RESEARCH_STANDARDS.md`](../../../active_thesis/shared/RESEARCH_STANDARDS.md), [`HARDWARE_PROFILE.md`](../../../active_thesis/shared/HARDWARE_PROFILE.md), and [`TIMELINE_AND_FEASIBILITY.md`](../../../active_thesis/shared/TIMELINE_AND_FEASIBILITY.md).
- Active owners: **Primary:** Fahmid (`fahmid_medical_vqa_grounding`) and Nusaiba (`nusaiba_rare_event_video_retrieval`); **Secondary:** Anika (`anika_image_manipulation_localization`).
- Legacy 5-seed/`Wilcoxon alpha=0.01`/Colab-T4-only rules are **retired**. Statistical choices, seed counts, and hardware budgets must match the actual independent sampling unit, determinism vs. stochasticity of the pipeline, and verified **Gate-0** machine capabilities.

---

## 2. When to Activate
Activate this skill when:
- Translating **Fahmid's**, **Nusaiba's**, or **Anika's** hypotheses into falsifiable $H_0/H_1$ matrices, ablation tables, and Python training/evaluation harnesses.
- Auditing dataset splits for patient, source-video/camera-scene, or original/donor-image leakage.
- Designing **Gate-0 hardware & decoding benchmarks** on regular personal hardware, the available desktop workstation (`Ryzen 7 7700 / RTX 5060 Ti 16 GB VRAM / 16 GB system RAM`; disk, CUDA, and access schedule unverified), or fallback cloud/CPU environments.
- Choosing clean **4-month fast-track** vs. **6-month full Q1/Q2 publication** experimental scopes and saving complete reproducible manifests inside `active_thesis/topics/<topic>/experiments/`.

---

## 3. Topic-Specific Falsifiable Hypotheses & Sampling Units

| Owner | Primary Hypothesis ($H_1$) & Null ($H_0$) | Independent Sampling Unit (Cluster) | Stochastic vs. Deterministic Rule |
|---|---|---|---|
| **Fahmid (Topic B)** | $H_1$: At matched coverage (primary $v=0.75$, curve $[0.50,1.00]$) on identical fixed answer predictions, combining region consistency with confidence reduces accepted-answer error over confidence alone ($R_{c+r}(v) < R_c(v)$), including under declared noise/contrast shifts. $H_0$: Paired difference $\Delta R \ge 0$ or CI spans zero. | **Patient / source volume** where IDs permit, else **source image** (never treat multiple QAs or corrupted variants of one image as independent). | Train answer head / `Track B` localizer / LoRA across **3 fixed seeds** (report all seeds). Never treat repeated frozen deterministic inference as variance. |
| **Nusaiba (Topic A)** | $H_1$: At matched total decoded/encoded frame budgets per video-minute, query-guided coarse-to-fine hierarchical search + rarity background normalization + dev-calibrated abstention improves `R@1@tIoU=0.5` and absent-event `AUROC`/`FPR@90% Recall` over uniform sparse sampling. $H_0$: No positive budget-matched gain or CIs overlap. | **Source video / camera scene** (keep all queries, overlapping temporal segments, and paraphrased queries from one video in a single split). | Frozen `CLIP`/`SigLIP` matching is deterministic once seeded/sampled; train temporal adapters (if used) across **3 seeds** and estimate test CIs via **video-cluster bootstrap**. |
| **Anika (Topic C)** | $H_1$: Clean-to-transformed map stability does not ensure pixel localization correctness (`IoU`/`Dice`), producing measurable stable-but-wrong cases and diverging from image-level detection across JPEG/resize shifts. $H_0$: Stability strongly tracks true pixel localization with negligible divergence. | **Source photograph / donor-target scene group** (all 8 transformed variants move together with their clean source). | Frozen `TruFor` / `CAT-Net v2` inference is deterministic (`1` canonical run per image-condition); estimate CIs via **source-scene cluster bootstrap**, never treat pixels or 8 transforms as independent samples. |

---

## 4. Ordered Workflow

### Step 1: Gate-0 Environment, Storage & Timing Audit (Mandatory Before Full Scale-Up)
Record actual outputs into `active_thesis/topics/<topic>/experiments/gate0_hardware.json` before committing large sweeps:
1. Inspect actual device: `nvidia-smi` (confirm `16 GB` VRAM runtime availability and driver), PyTorch CUDA version check, free SSD space, and available RAM (`16 GB` host total).
2. Run a **tiny 10-sample pilot** matching target resolution (`224px` Med-VQA; `100` frames/video or `10` CCTV clips; `20` 1024px forensics images) recording peak GPU VRAM, host RAM, **raw CPU decode time vs. model forward time**, and storage per sample:
   - *Fahmid planning check:* `5–15 GB` storage budget; cache identical image/region views so `~5,000` perturbation evaluations reuse features cleanly.
   - *Nusaiba planning check:* `110.7h` `UCA` @ `1 fps` in `512-d float16` is `~390 MiB`, vs. `~27–30 GB` raw `UCF-Crime` video archive—decide upfront between full archive vs. stratified `5–15 GB` subset and benchmark `ffmpeg`/OpenCV seek overhead!
   - *Anika planning check:* `Columbia` is `~800 MB`; avoid saving `3,200 × 1024×1024 float32` raw maps (`~12.5 GiB`) by thresholding/quantizing/compressing cleanly within a `10–20 GB` disk cap.
3. Explicitly map the **Minimum / Pre-Defence Setup**, **Desktop Conditional Setup (RTX 5060 Ti)**, **4-Month Fast-Track Cut** (drops optional VLM LoRA / secondary models while preserving the core hypothesis), and **CPU/Colab Fallback**.

### Step 2: Deterministic Group Splitting & Leakage Verification
1. Partition strictly by the independent cluster unit (`patient/image_id`, `video_id/camera_id`, `source_scene_id`) and write locked JSON/CSV split manifests (`split_manifest.json`) **with an automated unit assertion checking zero group intersection** across `train`, `dev/calibration`, and `test`.
2. Ensure all data augmentations, corruptions (noise, contrast, JPEG, downscale), region perturbations, and paraphrased/negative queries stay inside the parent split of their source sample.
3. Record excluded/ambiguous records (ungrounded questions, truncated clips, corrupted files, authentic boundary annotations) in an explicit `exclusions.csv`.

### Step 3: Paired Baseline Ladder & Factorial Ablations
Keep the underlying predictions / budgets strictly fair across compared variants:
- **Fahmid (`E1–E5` Ladder):** Question-Only ceiling $\rightarrow$ Frozen `BiomedCLIP` / `PubMedCLIP` / `CLIP` answer head $\rightarrow$ Confidence baselines (`MaxProb`, `-Entropy`, `Top2Margin`, `TempScale`, `HAC`-cues) $\rightarrow$ `Track A` (reviewed masks) vs. `Track B` (train-only auto-localizer) $\rightarrow$ Perturbation ablation (Gaussian blur vs. feathered fill vs. zero-mask vs. equal-area irrelevant/random/whole-image/geometry controls) $\rightarrow$ Pre-conformal combined selector $f(c, s)$ $\rightarrow$ Noise/contrast sweeps + optional RTX 5060 Ti VLM LoRA ablation.
- **Nusaiba (Compute-Budget Ladder):** Uniform Sparse `CLIP`/`SigLIP` (`0.25–0.5 fps`) $\rightarrow$ Dense Uniform (`2–4 fps` upper bound) $\rightarrow$ Stage-1 Coarse + Stage-2 Fine Hierarchical Search *(strictly $\le$ Sparse frame/decode budget)* $\rightarrow$ `+ Rarity-Aware Background Normalization` $\rightarrow$ `+ Dev-Calibrated Absent-Event Rejection` $\rightarrow$ Condition slices (duration, day/night, occlusion, paraphrase) & optional `VadCLIP`/`FlashVTG` or lightweight temporal adapter on RTX 5060 Ti.
- **Anika (Correctness vs. Stability Matrix):** `TruFor` primary (+ `CAT-Net v2` if compatible) $\rightarrow$ Clean vs. 8 JPEG/resize conditions $\rightarrow$ Blurred-map & empty-mask deterministic controls $\rightarrow$ Threshold sensitivity (dev-frozen threshold vs. secondary `0.5`) $\rightarrow$authentic FP/FAR separation + visual error breakdown (`CASIA v2` disclosed as TruFor-exposed!).

### Step 4: Dual Calibration/Evaluation & Cluster Bootstrap Uncertainty
1. **Strict Dev/Test Separation:** Tune ALL binary thresholds, weighting parameters in $f(c, s)$, split-conformal $\hat{\lambda}$, and absent-event cutoffs on `dev`/`calibration` splits ONLY. Freeze checkpoints and thresholds before touching held-out `test`.
2. **Retrospective vs. Fixed-Threshold Modes:** When testing selective refusal (Fahmid), report **both** (a) exact empirical matched-coverage batch ranking ($k = \lfloor v \cdot N \rfloor$ across $v \in [0.50, 1.00]$) and (b) frozen calibration threshold achieved risk/coverage (tracking coverage/risk drift under noise/contrast shifts).
3. **Resampling Over Clusters:** Run **1,000-iteration paired cluster bootstrap resampling** at the patient/image/video/scene level to report mean differences and 95% confidence intervals—accompanied by exact cluster counts $G$ and event/error counts rather than inflated pixel/QA $N$. Always report neutral, inconclusive (CI crossing zero), or negative results candidly.

### Step 5: Environment Locking & Complete Artifact Preservation
Save under `active_thesis/topics/<topic>/experiments/`:
- `requirements_lock.txt` (or Conda/uv lockfile + OS/CUDA driver version recorded).
- `configs/*.yaml` (exact hyperparameters, seed list `e.g., [42, 1337, 2026]`, corruption params, decode fps budget).
- `raw_predictions/*.parquet` or `.json` containing image/video IDs, ground-truth labels/boundaries, raw confidence/similarity scores, perturbation drops, abstention flags, and runtime ms.
- `error_gallery/` (representative visual failure cases under fixed color scales / timelines).

---

## 5. Pre-Defence vs. Final Defence Checkpoints
- **Month-3 Pre-Defence Gate (Feasibility First):** Complete verified `TOPIC_BRIEF`, `literature/LITERATURE_EVIDENCE_MATRIX.md`, `datasets/split_manifest.json` + leakage tests, `Gate 0` hardware & timing log, frozen baseline pilot numbers (when practical; final heavy VLM/adapter training is **not mandatory** for pre-defence!), and written 4-vs-6 month contingency plan.
- **Month 4–6 Final Completion:** Full paired ablations, cluster bootstrap CIs, stress sweeps (`E4` noise/contrast, lighting/duration, JPEG/resize), qualitative failure gallery, and clean release code/configs.

---

## 6. Common Failure Modes
- **Decoding / Caching Illusion:** Reporting only tensor dot-product speed in `Nusaiba` while silently decoding full `30 fps` video streams off-clock.
- **Post-Conformal Data Peeking:** Inspecting test-set risk-coverage curves to pick $v$, threshold polarity, or combining score weights after split conformal calibration.
- **Oracle Circularity / Overclaimed Robustness:** Evaluating `Fahmid` solely with ground-truth human masks without `Track B`, or calling simulated Gaussian/JPEG transforms real clinical scanner/social-platform proof.
- **Missing Null/Negative Reporting:** Hiding weak, neutral, or modality-specific reversal cases (which actually strengthen Q1/Q2 methodological credibility when analyzed rigorously!).
