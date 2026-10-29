---
name: computer-vision-image-processing
description: Designs, reviews, and audits Computer Vision and Image Processing research protocols, data pipelines, low-level restoration, downstream perception, and forensic benchmarks.
---

# Computer Vision & Image Processing Skill

## 1. When to Activate
Activate this skill when:
- Designing or reviewing studies in Computer Vision (CV), Image Processing (IP), Low-Level Vision, Image Forensics, or Vision Foundation Models.
- Setting up image preprocessing, dataset splits, data augmentation, and evaluation pipelines.
- Auditing low-level image restoration algorithms (denoising, low-light enhancement, deblurring) against downstream perception (detection, segmentation).
- Designing deepfake or synthetic image detection benchmarks resilient to social media compression.
- Formulating controlled experiments for CV candidates in `FEASIBILITY_AND_METHODOLOGY.md`.

## 2. Required Inputs
Before designing a CV/IP experiment, gather:
- **Vision Task & Architecture:** Target task (e.g., object detection, low-light restoration, segmentation, synthetic media forensics) and model backbones (e.g., `YOLOv11`, `Retinexformer`, `Zero-DCE++`, `SAM-2`, `ResNet50`).
- **Target Dataset & Annotations:** Dataset name, format (COCO, Pascal VOC, YOLO, binary masks), resolution, and official splits.
- **Degradation / Perturbation Pipeline:** Physical or synthetic corruptions (e.g., low-light Poisson noise, JPEG compression $Q \in [30, 90]$, optical blur).
- **Hardware Profile:** Student GPU memory limits (e.g., Google Colab T4 15 GB VRAM).

## 3. Ordered Workflow

### Step 1: Dataset Leakage and Split Verification
- Verify image splitting protocols:
  - Ensure zero patient/scene/sequence leakage between train, validation, and test sets (e.g., video frames from the same clip must not appear in both train and test).
  - Verify that corrupted/augmented variations of an image remain strictly in the same split as the clean image.
  - Fix deterministic random seeds for all partitioning.

### Step 2: Preprocessing and Augmentation Risk Audit
- Audit image preprocessing pipelines:
  - Check aspect-ratio handling: avoid naive non-square image squashing; enforce letterbox padding or standardized center cropping.
  - Audit color spaces: confirm whether algorithms operate in RGB, HSV, Lab, or YCbCr.
  - Guard against data augmentation traps: do not apply augmentations that destroy task-specific signals (e.g., do not apply aggressive color jittering if color is the primary diagnostic feature; do not apply lossy JPEG compression as augmentation if testing compression robustness unless explicitly training a contrastive baseline).

### Step 3: Low-Level vs. High-Level Metric Decoupling
- When combining image restoration with downstream computer vision (e.g., Candidate 2):
  - Track **both** photometric restoration metrics (PSNR, SSIM, LPIPS, NIQE) and downstream semantic perception metrics ($mAP_{50}$, $mAP_{50:95}$, mIoU).
  - Evaluate trade-off correlations (Spearman $\rho$, Pearson $r$) between PSNR and downstream detection accuracy.
  - Formulate task-driven loss functions (e.g., feature-gradient preservation loss) that penalize edge smoothing in detector backbone layers.

### Step 4: Robustness and Out-of-Distribution (OOD) Testing
- Design controlled corruption sweeps:
  - For image restoration: test across clean, moderate, and extreme degradation levels (e.g., `ExDark` across 10 lux to $<0.1$ lux, and transfer to `Dark Zurich`).
  - For deepfake forensics: evaluate across simulated social media pipelines (WhatsApp/X compression: downscaling to 1080p + dynamic JPEG $Q \in [30, 85]$ + WebP re-encoding).
  - Evaluate cross-generator transfer: train on Generator A (e.g., Stable Diffusion), test on unseen Generator B (e.g., Flux.1 / Midjourney).

### Step 5: Resource-Constrained Training & Inference Profiling
- Benchmark operational feasibility:
  - Log peak GPU VRAM allocation during batch forward passes.
  - Measure inference latency: Frames Per Second (FPS) on Colab T4 and laptop CPU.
  - Total parameter count (trainable vs. frozen parameters).

## 4. Expected Output Structure
When presenting a CV/IP experimental design, produce:
```markdown
### CV/IP Experimental Protocol: [Experiment Title]
- **Task Formulation:** [e.g., Task-Driven Low-Light Image Restoration for Object Detection]
- **Models & Backbones:** [Restorer: Zero-DCE++ (10k params); Detector: YOLOv11s (9.4M params)]
- **Datasets & Split Integrity:** [ExDark 7,363 images; 80/10/10 scene-disjoint split; 5 fixed seeds]
- **Input Pipeline:** [Resolution $640 \times 640$, letterbox padding, normalized to $[0, 1]$]
- **Loss Function:** [$\mathcal{L}_{\text{total}} = \mathcal{L}_{\text{restoration}} + \lambda \mathcal{L}_{\text{feature-grad}}$]
- **Baselines:** [Raw dark, CLAHE, Retinexformer, Zero-DCE++, EnlightenGAN]
- **Metrics:** [Upstream: PSNR, SSIM, NIQE; Downstream: $mAP_{50}$, $mAP_{50:95}$, Inference FPS]
- **Compute Budget:** [Colab T4: batch size 16, VRAM 4.2 GB, 50 epochs = 1.8 hrs]
- **Pre-Defence Milestone (Month 3):** [Failure curve showing PSNR vs. mAP trade-off on ExDark]
```

## 5. Source Verification and Evidence Requirements
- Never invent detection mAP, PSNR numbers, or dataset split sizes.
- Ground baseline implementations in official open-source repositories (e.g., Ultralytics, PyTorch Vision, MMCV).
- Verify dataset licensing before downloading; confirm academic use permissions.
- Validate that image resolution downsampling accurately simulates real camera sensors or target platforms.

## 6. Common Failure Modes
- **Metric Misalignment:** Optimizing exclusively for PSNR and assuming downstream YOLO detection will automatically improve.
- **Data Leakage via Augmentation:** Generating synthetic corruptions before splitting, placing identical scenes into both train and test.
- **Unrealistic Compression Simulation:** Applying standard Python PIL JPEG saving while ignoring chroma subsampling (4:2:0 vs. 4:4:4) used by real social platforms.
- **Overfitting to Generator Fingerprints:** Training deepfake detectors on one synthetic model and claiming universal fake detection without testing cross-generator generalization.

## 7. Reporting Uncertainty and Missing Information
- If dataset ground-truth annotations contain known label noise or ambiguous bounding boxes, state: `Annotation Noise: X% bounding boxes flagged as ambiguous in dark regions`.
- If memory consumption on full-resolution images exceeds T4 limits, document the exact downsampling resolution and memory trade-off.

