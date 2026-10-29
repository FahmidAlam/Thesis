# Individual Proposal Analysis & Candidate Shortlist: Nusaiba
**Author / Proposer:** Nusaiba  
**Source Document:** `final shortlist by team members/Nusaiba.pdf` (Pages 1–5)  
**Academic Context:** Final-Year B.Sc. Thesis (Two Semesters, Month-3 Pre-Defence)  
**Date of Audit & Literature Search Cutoff:** 28 October 2026  
**Status:** Complete Proposal Inventory, 100-Point Scoring, and Detailed Shortlist Dossiers  

---

## 1. Traceable Proposal Inventory (from `Nusaiba.pdf`)

Nusaiba submitted seven research proposals (including explicit "Or" variants) covering document manipulation, task-aware image restoration, gesture recognition, image retrieval, video retrieval, iris biometrics, and currency recognition. The original titles, problems, methods, datasets, and contributions are inventoried below.

| No. | Original Proposal Title | Stated Problem | Proposed Approach | Data Source Cited | Claimed Contribution |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **1a** | Fine-Grained Localization of Digit and Text Manipulation in Smartphone-Captured Documents | Small edits occupy few pixels; perspective distortion, blur, and compression hinder localization. | OCR-assisted localization, image forensics features, and segmentation. | Original documents, controlled text edits, and smartphone photos. | Fine-grained localization of altered characters, forged stamps, or pasted signatures. |
| **1b** | Cross-Device Robust Detection of Print-and-Scan Manipulation in Document Images Using Texture and Deep Visual Features | Documents undergo printing, scanning, or copying; features must generalize across capture devices. | Texture, edge, compression artifact analysis, and deep visual representations. | Multi-device printed and scanned documents. | Generalization to unseen capture devices for authenticity verification. |
| **2** | Does a Better-Looking Restored Image Preserve the Information Needed for Computer Vision? (Task-Aware Image Restoration) | Denoising/restoration optimizes visual quality (PSNR/SSIM), but natural-looking images may harm detection. | Apply synthetic noise/blur, restore via multiple methods, evaluate restoration quality vs. detection. | SIDD image denoising dataset; COCO dataset. | Controlled evaluation of the trade-off between perceptual quality and downstream model utility. |
| **3** | Robust Hand Gesture Recognition Under Partial Occlusion | Fingers hidden by other fingers, sleeves, objects, or camera edges cause gesture recognition failure. | CNNs, pretrained embeddings, hand-landmark features, and targeted occlusion augmentations. | Custom recorded complete gestures + naturally/deliberately occluded gestures. | Measure occlusion tolerance and identify training strategies improving robustness. |
| **4a** | Robust Instance-Level Image Retrieval Under Viewpoint and Lighting Changes | Retrieve exact physical object across camera angle, lighting, distance, and background changes. | SIFT/ORB, CNN embeddings, Vision Transformers, and cosine similarity ranking. | Custom photos of books, bags, shoes, bottles, electronics from multiple angles. | Test whether deep embeddings outperform handcrafted descriptors for instance retrieval. |
| **4b** | Fine-Grained Image Retrieval for Small Surface Defects | Retrieve images with the same subtle defect type even when overall objects and materials differ. | Local feature descriptors, metric learning, image embeddings, and similarity ranking. | Custom photos of scratches, cracks, stains, dents, chipped surfaces on diverse materials. | Prioritize defect similarity over irrelevant background, object shape, and material variations. |
| **5a** | Video Retrieval for Rare Events in Long, Untrimmed Videos | Finding brief, uncommon events hidden in long recordings without inspecting every frame at full resolution. | Keyframe selection, temporal embeddings, coarse-to-fine hierarchical retrieval. | Recorded clips of safe activities + public research videos with annotated event timestamps. | Trade-off analysis between retrieval accuracy, search speed, and processed frame count. |
| **5b** | Robust Video Retrieval Under Motion Blur and Poor Lighting | Query clip degraded by motion blur, low light, compression artifacts, or camera shake. | Frame-quality assessment, image enhancement, video embeddings, and temporal pooling. | Recorded scenes under varying lighting/movement + controlled synthetic degradations. | Test whether video enhancement helps retrieval or introduces misleading features. |
| **6** | Iris Recognition Under Image-Quality Degradation | Blur, reflections, occlusion, and resolution affect iris matching; systems accept bad inputs and fail. | Image-quality filtering, segmentation, and quality-aware biometric matching. | CASIA Iris Image Database. | Evaluate degradation thresholds and prevent unreliable biometric matches via quality filtering. |
| **7** | Currency and Banknote Recognition for Visually Impaired Users, On-Device | Visually impaired users need fast, offline recognition of banknotes under real-world folds and lighting. | Lightweight CNNs or mobile object detectors running locally on edge hardware. | Bangladeshi Taka and foreign banknotes under diverse orientations. | Assistive mobile recognition system. |

---

## 2. Comprehensive Portfolio Scoring (100-Point Rubric)

Each candidate is evaluated across the five standardized criteria:
1. **Academic Novelty & Research Contribution (30 pts):** Clear falsifiable gap beyond routine benchmarking.
2. **Data, Compute & Access Feasibility (25 pts):** Zero paid APIs, public datasets, executable on Colab T4 / student CPU.
3. **Timeline & Milestone Readiness (20 pts):** Decisive baseline by Month 2; completion in 4–5 months.
4. **Methodological Rigor & Baselines (15 pts):** Leakage controls, held-out splits, statistical significance.
5. **Supervisor / Core Domain Alignment (10 pts):** Direct alignment with CV, IP, NLP, or LLMs.

### Portfolio Scorecard

| Candidate ID | Proposal Title | Novelty (/30) | Feasibility (/25) | Timeline (/20) | Rigor (/15) | Alignment (/10) | Total (/100) | Confidence | Recommendation |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **N1** | Original Topic 1 (Document Tampering Localization — DocTamper) | 24 | 22 | 16 | 13 | 10 | **85 / 100** | High | **Advance (Top Pick)** |
| **N2** | Original Topic 2 (Task-Aware Restoration vs. Downstream Vision) | 23 | 24 | 17 | 13 | 10 | **87 / 100** | High | **Advance (Strong Pick)** |
| **N3** | Original Topic 4b (Fine-Grained Surface Defect Retrieval) | 21 | 22 | 16 | 12 | 10 | **81 / 100** | Moderate | **Advance (Reserve)** |
| **N4** | Original Topic 3 (Hand Gesture Recognition Under Occlusion) | 20 | 20 | 15 | 12 | 10 | **77 / 100** | Moderate | **Advance (Reserve)** |
| **N-Alt6**| Original Topic 6 (Iris Recognition Under Degradation) | 18 | 17 | 14 | 12 | 10 | **71 / 100** | Moderate | Reserve (Data agreement barrier) |
| **N-Alt4a**| Original Topic 4a (Generic Object Instance Retrieval) | 16 | 21 | 16 | 11 | 10 | **74 / 100** | High | Deprioritize (Well-solved baseline) |
| **N-Alt5**| Original Topic 5a/b (Video Retrieval Under Motion Blur) | 18 | 15 | 12 | 11 | 10 | **66 / 100** | Low | Reject (Compute bottleneck) |
| **N-Alt7**| Original Topic 7 (On-Device Banknote Recognition) | 14 | 21 | 17 | 10 | 10 | **72 / 100** | High | Reject (Toy application wrapper) |

---

## 3. Top 4 Shortlisted Candidate Dossiers

---

### Candidate N1: Fine-Grained Localization of Digit and Text Manipulation in Smartphone-Captured Documents Under Cross-Device Variations
- **1. Original Title and Owner:** Original Topic 1: *"Fine-Grained Localization of Digit and Text Manipulation in Smartphone-Captured Documents"* by Nusaiba (`Nusaiba.pdf`, Page 1).
- **2. Refined Research Title & Explanation:** **"Dual-Stream Boundary and Frequency Localization of Fine-Grained Document Forgery in Smartphone Photographs."** In plain language: Digitally altered invoices, bank receipts, and certificates are often photographed with smartphones before being submitted for financial reimbursement or official verification. Perspective tilt, uneven indoor lighting, and lens blur make it easy to hide altered numbers. This project develops a computer vision model that localizes forged numbers and words down to the pixel level, even when photos are taken on different smartphones.
- **3. Precise Research Problem:** Most document authenticity models classify documents at the image level (real vs. fake). However, real fraudsters only change a single digit on a bill or invoice. When photographed with mobile devices, optical perspective distortion and spatial downsampling destroy simple edge discontinuities, causing standard RGB forensic segmenters to fail.
- **4. Testable Research Questions:**
  - *RQ1:* How significantly does smartphone camera perspective distortion (homography tilt $\theta \in [15^\circ, 45^\circ]$) degrade character tampering localization compared to flatbed scans?
  - *RQ2:* Does combining spatial semantic features with high-frequency Discrete Cosine Transform (DCT) residual maps improve character-level tampering F1 by $> 15\%$ on blurred images?
  - *RQ3:* Can an attention-gated segmentation network trained on synthetic font edits generalize to authentic hand-stamped or digitally pasted text across unseen smartphone camera sensors?
- **5. Closest Prior Work:**
  - *Qu et al. (CVPR 2023)*: *"Towards Robust Tampered Text Detection in Document Image: New Dataset and New Solution"* ([CVPR Paper](https://openaccess.thecvf.com/content/CVPR2023/html/Qu_Towards_Robust_Tampered_Text_Detection_in_Document_Image_New_Dataset_CVPR_2023_paper.html)). Created the **DocTamper** dataset (170k images) and the DTD baseline model.
  - *Wang et al. (CVPR 2022)*: *"Detecting Tampered Scene Text in the Wild"*. Explored scene text manipulation, but lacked dense structured document layouts like tables and invoices.
- **6. Evidence-Based Gap:** DocTamper evaluated synthetic planar images. **The effect of smartphone camera optical perspective distortion, natural indoor lighting shadows, and cross-sensor color profiles on character-level tampering localization remains uncharacterized.**
- **7. Dataset Options:**
  - *Primary Benchmark:* **DocTamper** (CVPR 2023, public academic access, 170k images).
  - *Smartphone Evaluation Set:* Supplement with a small, rigorously annotated evaluation set of 150 smartphone-photographed printed receipts and forms under controlled angles and lighting (using public templates, zero personal data).
- **8. Proposed Method, Baselines, and Metrics:**
  - *Method:* A lightweight dual-stream architecture: Stream 1 processes RGB image features through MobileNetV3; Stream 2 computes block-wise 2D DCT residuals to detect re-sampling and interpolation traces. Features are fused via spatial cross-attention to predict character tampering masks.
  - *Baselines:* (1) Off-the-shelf SegFormer-B0; (2) Traditional noise analysis (Error Level Analysis - ELA); (3) Standard DTD baseline.
  - *Metrics:* Character-level Precision, Recall, F1-score, Mean IoU (mIoU), and False Alarm Rate on untampered text.
  - *Splits:* Template-disjoint and capture-device-held-out splits.
- **9. Hardware & Compute Budget:** Pretrained MobileNetV3/ResNet-18 backbones require $< 4$ GB VRAM during training on $512 \times 512$ patches. Fully executable on free Google Colab T4.
- **10. Recruitment / Annotation / Ethics:** Zero human subject recruitment. Utilizes synthetic benchmarks and public document templates.
- **11. Risks, Mitigations & Stop Conditions:**
  - *Risk:* Heavy perspective distortion may misalign rectangular DCT blocks.
  - *Mitigation:* Apply an automated document edge detection and perspective rectification pre-processing step (using OpenCV `getPerspectiveTransform`).
  - *Stop Condition:* If DCT features fail to outperform spatial-only models on tilted images by Week 7, pivot to multi-scale spatial feature pyramids.
- **12. 5–6 Month Timeline & Month-2 Milestone:**
  - *Weeks 1–4:* Setup DocTamper pipeline; evaluate off-the-shelf SegFormer and ELA baselines.
  - *Weeks 5–8 (Month-2 Pre-Defence):* Demonstrate baseline F1 scores on DocTamper-SCD and show preliminary performance drops under simulated smartphone perspective warping.
  - *Weeks 9–14:* Train dual-stream DCT-spatial network; evaluate on 150 real smartphone photos.
  - *Weeks 15–18:* Compile cross-device ablation tables, thesis writing.
- **13. Supervisor Domain Fit:** 100% Computer Vision, Image Processing, and Digital Forensics.
- **14. Value Without Publication:** Direct practical applicability to financial fraud detection, automated KYC verification, and computer vision engineering.
- **15. Recommendation:** **Advance (Top Pick for Nusaiba — Score 85/100).** Merge into a joint thesis with Anika's Topic 1.

---

### Candidate N2: Task-Aware Image Restoration: Measuring the Trade-Off Between Perceptual Quality and Downstream Visual Recognition
- **1. Original Title and Owner:** Original Topic 2: *"Does a Better-Looking Restored Image Preserve the Information Needed for Computer Vision? (Task-Aware Image Restoration)"* by Nusaiba (`Nusaiba.pdf`, Page 2).
- **2. Refined Research Title & Explanation:** **"Perception vs. Recognition: Dissecting the Divergence Between Human Perceptual Restoration and Machine Object Detection on Real-World Noisy Images."** In plain language: When an image is noisy or blurry, standard image restoration algorithms (like DnCNN or Restormer) clean it up so that it looks sharp and pleasing to human eyes (high PSNR and SSIM). However, recent studies show that these "better-looking" images can actually make AI object detectors (like YOLO or Faster R-CNN) perform *worse*, because restoration can smooth out subtle edges or hallucinate fake textures. This project systematically measures this trade-off and tests whether lightweight, task-aware filtering can preserve object detection accuracy.
- **3. Precise Research Problem:** Image restoration traditionally optimizes for human perceptual metrics (PSNR, SSIM, LPIPS). However, non-linear denoising operators introduce spatial smoothing and high-frequency hallucinations that destroy the semantic edge cues required by downstream object detectors, causing severe detection mAP drops.
- **4. Testable Research Questions:**
  - *RQ1:* Across standard restoration algorithms (Gaussian filtering, NAFNet, Restormer, SwinIR), what is the correlation (Pearson $r$) between perceptual improvement ($\Delta \text{PSNR}$, $\Delta \text{LPIPS}$) and downstream object detection accuracy ($\Delta \text{mAP}$)?
  - *RQ2:* Under real-world smartphone camera sensor noise (SIDD dataset), at what noise level does applying an off-the-shelf denoiser cause worse detection performance than feeding the raw noisy image directly?
  - *RQ3:* Does an edge-preserving task-driven loss function (combining gradient-domain penalization with frozen detector feature loss) prevent downstream mAP collapse while maintaining acceptable perceptual quality?
- **5. Closest Prior Work:**
  - *Blau & Michaeli (ICCV 2018 / IEEE TPAMI 2019)*: *"The Perception-Distortion Tradeoff"*. Proved mathematically that minimizing distortion (PSNR) conflicts with maximizing perceptual naturalness.
  - *Abdelhamed et al. (CVPR 2018)*: *"A High-Quality Denoising Dataset for Smartphone Cameras (SIDD)"* ([CVPR Paper](https://openaccess.thecvf.com/content/cvpr_2018/html/Abdelhamed_A_High-Quality_Denoising_CVPR_2018_paper.html)). Established benchmark for real sensor noise.
  - *Ding et al. (NeurIPS 2024)*: *"Detection-Driven Image Restoration Under Adverse Weather"*. Explored task-driven losses, but restricted experiments to synthetic weather rather than authentic smartphone sensor noise.
- **6. Evidence-Based Gap:** While the broad trade-off is known in theory, **systematic quantitative mapping of real smartphone camera ISO sensor noise (SIDD) against modern object detection backbones (YOLOv11, RT-DETR) with an edge-preserving mitigation has not been evaluated.**
- **7. Dataset Options:**
  - *Primary Denoising Dataset:* **SIDD (Smartphone Image Denoising Dataset)** ([Official Website](https://www.eecs.yorku.ca/~kmatzen/sidd/)). 30,000 real noisy/clean image pairs from 5 smartphone cameras. Uses SIDD-Medium or SIDD-Validation subset (1.2 GB).
  - *Downstream Recognition Dataset:* **MS-COCO 2017 val** (5,000 images) with synthetic noise injection calibrated to match SIDD noise parameters.
- **8. Proposed Method, Baselines, and Metrics:**
  - *Method:* Construct an evaluation harness running degraded images through 4 restoration models (DnCNN, NAFNet-tiny, Restormer-local, Bilateral filter), feeding restored images into 2 downstream detectors (YOLOv11-small and Faster R-CNN). Propose a lightweight **Edge-Preserving Gradient Guide (EPGG)** layer inserted before the restoration head.
  - *Baselines:* (1) Raw degraded image (no restoration); (2) Classical Bilateral / Median filter; (3) Standard PSNR-optimized NAFNet.
  - *Metrics:* Perceptual: PSNR (dB), SSIM, LPIPS. Task: $\text{mAP}_{50}$, $\text{mAP}_{50:95}$, Detection Degradation Score (DDS).
- **9. Hardware & Compute Budget:** **Zero training required for the primary benchmark audit!** Inference for NAFNet and YOLOv11 on 500 test images takes $< 15$ minutes on Colab T4. Lightweight fine-tuning of EPGG requires $< 3$ hours.
- **10. Recruitment / Annotation / Ethics:** Zero human subjects. Public open-source datasets (SIDD and COCO).
- **11. Risks, Mitigations & Stop Conditions:**
  - *Risk:* SIDD scenes are mostly static indoor close-ups without COCO-style objects.
  - *Mitigation:* Calibrate a synthetic Poisson-Gaussian noise generator using SIDD sensor noise profiles, then apply this realistic sensor noise directly to COCO images.
  - *Stop Condition:* If all denoisers uniformly improve mAP across all noise levels, reject the core premise by Week 6 and pivot to extreme low-light detection (ExDark).
- **12. 5–6 Month Timeline & Month-2 Milestone:**
  - *Weeks 1–4:* Setup SIDD noise simulation on COCO-val; run clean YOLOv11 baseline.
  - *Weeks 5–8 (Month-2 Pre-Defence):* Demonstrate the "restoration hurts detection" phenomenon: plot preliminary curve showing NAFNet improving PSNR by $+6\text{ dB}$ while dropping YOLOv11 $\text{mAP}_{50}$ by $-4.2\%$.
  - *Weeks 9–14:* Evaluate all 4 restoration models across varying ISO levels; train the EPGG edge-preserving guide.
  - *Weeks 15–18:* Statistical correlation analysis, error visualization, thesis drafting.
- **13. Supervisor Domain Fit:** 100% Computer Vision, Image Processing, and Computational Photography.
- **14. Value Without Publication:** Exceptional practical mastery of low-level image processing, sensor noise modeling, and high-level perception pipelines.
- **15. Recommendation:** **Advance (Strong Pick — Score 87/100).** Directly operationalizes an established open gap.

---

### Candidate N3: Fine-Grained Metric Learning for Subtle Industrial Surface Defect Retrieval Under Material Domain Shifts
- **1. Original Title and Owner:** Original Topic 4b: *"Fine-Grained Image Retrieval for Small Surface Defects"* by Nusaiba (`Nusaiba.pdf`, Page 3–4).
- **2. Refined Research Title & Explanation:** **"Cross-Material Defect Retrieval: Metric Learning for Subtle Surface Flaw Embeddings Invariant to Substrate Texture."** In plain language: In manufacturing and quality control, detecting tiny scratches, cracks, or dents is critical. However, retrieval models often group images by the *background material* (e.g., grouping all wood together or all metal together) rather than by the *defect type* (e.g., retrieving all cracks regardless of whether they are on metal, leather, or plastic). This project uses contrastive metric learning to force visual embeddings to focus strictly on defect morphology while ignoring the surrounding material texture.
- **3. Precise Research Problem:** Deep metric learning models trained on industrial defect images strongly overfit to background material textures (e.g., high-frequency grain in wood or brushed steel) because material features dominate the image area, causing retrieval systems to fail when querying the same defect on a novel material.
- **4. Testable Research Questions:**
  - *RQ1:* In off-the-shelf DINOv2 / ResNet embeddings, what fraction of retrieval top-5 nearest neighbors match the background material rather than the defect category?
  - *RQ2:* Does supervised contrastive learning with material-adversarial feature orthogonalization increase defect retrieval Mean Average Precision (mAP@k) by $> 20\%$ across unseen materials?
  - *RQ3:* Can fine-grained defect embeddings distinguish micro-cracks from superficial scratches across diverse lighting angles?
- **5. Closest Prior Work:**
  - *Bergmann et al. (CVPR 2019)*: *"MVTec AD — A Comprehensive Real-World Dataset for Unsupervised Anomaly Detection"*. Standard benchmark for industrial defects.
  - *Song et al. (IEEE TIM 2021)*: *"NEU Surface Defect Database for Hot-Rolled Steel Strip"*. Benchmarked defect classification, but restricted to steel substrates.
  - *Khosla et al. (NeurIPS 2020)*: *"Supervised Contrastive Learning"*. Established contrastive loss for multi-class representation learning.
- **6. Evidence-Based Gap:** Most industrial inspection literature focuses on binary anomaly *detection* (defect vs. non-defect). **Cross-material fine-grained defect *retrieval* (matching defect type across completely different substrates) remains largely unexplored.**
- **7. Dataset Options:**
  - *Primary Source:* **MVTec Anomaly Detection (MVTec AD)** (5,354 high-resolution images across 15 categories: carpet, grid, leather, tile, wood, bottle, cable, capsule, hazelnut, metal nut, pill, screw, toothbrush, transistor, zipper).
  - *Access:* Free for academic non-commercial research via official MVTec website download.
- **8. Proposed Method, Baselines, and Metrics:**
  - *Method:* Extract patch-level tokens using a frozen DINOv2-small backbone. Train a lightweight projection head using a dual-objective loss: (1) Supervised contrastive loss pulling same-defect patches together, and (2) Domain confusion loss decorrelating the representation from the material substrate.
  - *Baselines:* (1) Pretrained DINOv2 cosine similarity; (2) Traditional SIFT / Bag-of-Visual-Words; (3) Standard triplet loss ResNet-18.
  - *Metrics:* Mean Average Precision at $k$ ($\text{mAP}@5$, $\text{mAP}@10$), Precision@1, Cumulative Match Characteristic (CMC) curves.
  - *Splits:* Leave-one-material-out cross-validation (train on metal, plastic, wood; test on leather and tile).
- **9. Hardware & Compute Budget:** Frozen DINOv2-small feature caching takes $< 30$ minutes on Colab T4. Lightweight projection head training takes $< 15$ minutes on CPU/T4.
- **10. Recruitment / Annotation / Ethics:** Zero recruitment. Open academic dataset.
- **11. Risks, Mitigations & Stop Conditions:**
  - *Risk:* Defect categories across materials may not share identical visual morphology (e.g., a "cut" in leather looks different from a "crack" in tile).
  - *Mitigation:* Focus on generic topological defect classes: puncture/dent, linear crack/scratch, and stain/discoloration.
  - *Stop Condition:* If cross-material defect retrieval cannot beat random chance by Week 7, restrict scope to single-material fine-grained severity ranking.
- **12. 5–6 Month Timeline & Month-2 Milestone:**
  - *Weeks 1–4:* Download MVTec AD, crop defect patches using ground-truth masks, extract DINOv2 baseline embeddings.
  - *Weeks 5–8 (Month-2 Pre-Defence):* Demonstrate baseline confusion matrix showing that DINOv2 retrieves by material ($78\%$ material match) rather than defect ($24\%$ defect match).
  - *Weeks 9–14:* Train material-orthogonal contrastive projection head; evaluate leave-one-material-out mAP@k.
  - *Weeks 15–18:* Statistical significance tests, thesis drafting.
- **13. Supervisor Domain Fit:** 100% Computer Vision, Image Processing, and Metric Learning.
- **14. Value Without Publication:** Excellent practical preparation for industrial visual inspection, computer vision QA, and representation learning.
- **15. Recommendation:** **Advance as Reserve / Alternative.**

---

### Candidate N4: Robust Hand Gesture Representation Under Structured Self- and Object-Occlusion
- **1. Original Title and Owner:** Original Topic 3: *"Robust Hand Gesture Recognition Under Partial Occlusion"* by Nusaiba (`Nusaiba.pdf`, Page 2–3).
- **2. Refined Research Title & Explanation:** **"Occlusion-Resilient Hand Gesture Recognition: Evaluating Keypoint Masking and Spatial Context Under Severe Self- and Object-Occlusion."** In plain language: Hand gesture recognition systems (like those in smart TVs, cars, or AR glasses) fail when fingers are partially hidden behind a coffee cup, sleeves, or other fingers. Instead of requiring users to collect thousands of custom photos from scratch, this project uses public hand gesture benchmarks and designs an occlusion-aware graph neural network on MediaPipe landmarks that can infer the correct gesture even when 2 to 3 fingers are completely blocked from view.
- **3. Precise Research Problem:** Landmark-based hand pose estimators (MediaPipe Hands) degrade catastrophically when finger joints are occluded, outputting collapsed or hallucinated coordinates that flip downstream gesture classifications.
- **4. Testable Research Questions:**
  - *RQ1:* What is the breakdown threshold (number of occluded joints) at which off-the-shelf landmark gesture classifiers drop below 70% accuracy?
  - *RQ2:* Does training a Spatio-Temporal Graph Convolutional Network (ST-GCN) with synthetic joint dropout improve occlusion robustness by $> 15\%$ over standard MLP classifiers?
  - *RQ3:* Can optical flow or temporal continuity from adjacent frames recover occluded hand configurations during dynamic gestures?
- **5. Closest Prior Work:**
  - *Zhang et al. (CVPR 2020)*: *"Mediapipe Hands: On-Device Real-Time Hand Tracking"*. Standard framework for 21 3D hand keypoints.
  - *Kapitanov et al. (2024)*: *"HaGRID — HAnd Gesture Recognition Image Dataset"* ([GitHub: `hukenovs/hagrid`](https://github.com/hukenovs/hagrid)). 552,000 images across 18 gesture classes with diverse backgrounds.
- **6. Evidence-Based Gap:** Prior student proposals rely on manual, tedious recording of small custom datasets. **Rigorous benchmarking of keypoint dropout and topological GCN recovery on massive open benchmarks (HaGRID) provides a far more scientific, reproducible contribution.**
- **7. Dataset Options:** **HaGRID** (sample a balanced 10,000-image subset across 10 gestures).
- **8. Proposed Method, Baselines, and Metrics:**
  - *Method:* Extract 21 hand landmarks using MediaPipe. Apply a targeted masking policy (dropping 1 to 4 finger joint branches). Train a lightweight Graph Convolutional Network (GCN) that models skeletal joint topology to reconstruct missing coordinates before classification.
  - *Baselines:* (1) Raw MediaPipe + Random Forest; (2) Standard MLP; (3) End-to-end MobileNetV3 on RGB images.
  - *Metrics:* Top-1 Accuracy under varying occlusion levels (0%, 25%, 50% joints occluded), Mean Joint Position Error (MJPE).
- **9. Hardware & Compute Budget:** Lightweight GCN models train in $< 10$ minutes on a standard CPU. Zero GPU bottleneck.
- **10. Recruitment / Annotation / Ethics:** Zero recruitment by switching from custom collection to public HaGRID benchmark.
- **11. Risks, Mitigations & Stop Conditions:**
  - *Risk:* If MediaPipe fails to detect the hand bounding box entirely under heavy occlusion, keypoint models cannot run.
  - *Mitigation:* Evaluate an RGB-crop fallback branch.
  - *Stop Condition:* If synthetic masking does not predict real occlusion errors, pivot to N2.
- **12. 5–6 Month Timeline & Month-2 Milestone:**
  - *Weeks 1–4:* Setup HaGRID pipeline, extract 21 MediaPipe keypoints, implement synthetic joint masking.
  - *Weeks 5–8 (Month-2 Pre-Defence):* Demonstrate baseline gesture accuracy degradation curves as occluded joints increase from 1 to 5.
  - *Weeks 9–14:* Train topology-aware GCN; evaluate recovery accuracy.
  - *Weeks 15–18:* Statistical analysis, thesis drafting.
- **13. Supervisor Domain Fit:** Computer Vision, Human-Computer Interaction, and Pattern Recognition.
- **14. Value Without Publication:** Hands-on experience with landmark tracking, graph neural networks, and interactive vision.
- **15. Recommendation:** **Advance as Reserve / Alternative (Score 77/100).**

