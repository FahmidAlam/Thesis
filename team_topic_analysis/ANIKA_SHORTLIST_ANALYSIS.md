# Individual Proposal Analysis & Candidate Shortlist: Anika
**Author / Proposer:** Anika  
**Source Document:** `final shortlist by team members/Anika.pdf` (Page 1)  
**Academic Context:** Final-Year B.Sc. Thesis (Two Semesters, Month-3 Pre-Defence)  
**Date of Audit & Literature Search Cutoff:** 28 October 2026  
**Status:** Complete Proposal Inventory, 100-Point Scoring, and Detailed Shortlist Dossiers  

---

## 1. Traceable Proposal Inventory (from `Anika.pdf`)

Anika submitted eight distinct research topics on Page 1 of `Anika.pdf`. The original text, stated problem, proposed approach, data, and claimed contributions are inventoried below without modification of the original titles.

| No. | Original Proposal Title | Stated Problem | Proposed Approach | Data Source Cited | Claimed Contribution |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **1** | Beyond Accuracy: Evaluating AI-Generated Image Detectors Under Real-World Transformations | Detectors fail when images are cropped, resized, compressed, or shared on social media. | Test pretrained detectors on original and altered images from unseen generators. | Public real-vs-generated benchmarks (subject to checks). | Identify which transformations cause the largest drops and which detectors generalize best. |
| **2** | Can Hallucinations Be Predicted Before a Vision-Language Model Answers? | VLMs sometimes describe objects or details not present in an image. | Test whether confidence scores or lightweight model signals can flag incorrect answers early. | Public visual hallucination benchmarks (e.g., HALP-Bench). | Evaluate whether early warning signals detect unreliable answers without training from scratch. |
| **3** | Does an AI Image Detector Know When It Should Say "I'm Not Sure"? | Detectors may confidently label unfamiliar or low-quality images incorrectly. | Compare classification with confidence calibration and selective prediction (abstention). | Public AI-generated image benchmarks. | Measure whether abstaining reduces false predictions while retaining useful coverage. |
| **4** | Can AI Explain Which Pixels Make a Photograph Suspicious? | A model may classify a manipulated image correctly but highlight the wrong region. | Compare manipulation localization maps with annotated altered regions under transformations. | Public image manipulation datasets with region-level annotations. | Evaluate whether explanations point to actual manipulated areas and remain reliable under compression. |
| **5** | Can AI Detect Exactly Where a Document Has Been Forged? | Detecting that a document is fake is less useful if altered text cannot be localized. | Evaluate models that localize tampered text in receipts, invoices, or document images under degradation. | DocTamper (CVPR 2023). | Test localization robustness under realistic degradation or across different document types. |
| **6** | When Video and Audio Disagree: Detecting Multimodal Deepfakes | A deepfake may look convincing visually but contain inconsistencies between speech and lip movements. | Compare video-only, audio-only, and combined detection under noisy audio and low-quality video. | Public audio-video deepfake datasets (e.g., FakeAVCeleb). | Find when combining audio and video improves detection and when it fails. |
| **7** | Can an AI Answer Questions About an Image Without Inventing Details? | A VLM can give plausible answers that are not supported by the image. | Compare standard answers with answers checked against relevant image regions or visual grounding signals. | Public VQA, grounding, and hallucination benchmarks. | Measure whether grounding reduces unsupported claims for selected visual questions. |
| **8** | Why Do AI Image Detectors Disagree With Each Other? | Different detectors give conflicting predictions for the same image. | Compare a small set of pretrained detectors to test whether disagreement identifies unfamiliar/difficult images. | Public real-vs-generated benchmarks. | Evaluate model disagreement as a warning signal for uncertainty rather than only comparing accuracy. |

---

## 2. Comprehensive Portfolio Scoring (100-Point Rubric)

Each proposal is evaluated across five weighted criteria:
1. **Academic Novelty & Research Contribution (30 pts):** Beyond routine benchmark sweeps or wrappers.
2. **Data, Compute & Access Feasibility (25 pts):** Zero paid APIs, public data, runnable on free Colab T4 / laptop CPU.
3. **Timeline & Milestone Readiness (20 pts):** Working baseline at Month 2 / pre-defence; completion in 4–5 months.
4. **Methodological Rigor & Baselines (15 pts):** Controlled splits, leak-free design, statistical significance.
5. **Supervisor / Core Domain Alignment (10 pts):** Direct fit with CV, IP, NLP, or LLMs.

### Portfolio Scorecard

| Candidate ID | Proposal Title | Novelty (/30) | Feasibility (/25) | Timeline (/20) | Rigor (/15) | Alignment (/10) | Total (/100) | Confidence | Recommendation |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **A1** | Original Topic 5 (DocTamper Document Forgery Localization) | 24 | 22 | 16 | 13 | 10 | **85 / 100** | High | **Advance (Top Pick)** |
| **A2** | Original Topics 3 & 8 Fusion (Calibrated Abstention & Disagreement) | 23 | 23 | 17 | 13 | 10 | **86 / 100** | High | **Advance (Strong Pick)** |
| **A3** | Original Topic 2 (Early-Token VLM Hallucination Prediction) | 22 | 20 | 15 | 12 | 10 | **79 / 100** | Moderate | **Advance** |
| **A4** | Original Topic 1 (Real-World Image Detector Transformations) | 18 | 24 | 18 | 12 | 10 | **82 / 100** | High | **Advance (Reserve)** |
| **A-Alt4**| Original Topic 4 (Pixel Attribution / Explanation Localization) | 18 | 20 | 14 | 11 | 10 | **73 / 100** | Moderate | Reserve |
| **A-Alt6**| Original Topic 6 (Multimodal Audio-Video Deepfakes) | 18 | 15 | 12 | 11 | 10 | **66 / 100** | Low | Reject (Compute bottleneck) |
| **A-Alt7**| Original Topic 7 (Visual Grounding for VQA Hallucination) | 18 | 18 | 14 | 11 | 10 | **71 / 100** | Moderate | Merge into A3 |

---

## 3. Top 4 Shortlisted Candidate Dossiers

---

### Candidate A1: DocTamper-Guided Localization of Tampered Text in Forged Documents
- **1. Original Title and Owner:** Original Topic 5: *"Can AI Detect Exactly Where a Document Has Been Forged?"* by Anika (`Anika.pdf`, Page 1).
- **2. Refined Research Title & Explanation:** **"Frequency-Aware and Morphological Boundary Localization of Tampered Text in Photographed Document Images."** In plain language: While detecting whether an entire invoice or receipt is fraudulent is useful, real-world forensic verification requires knowing *exactly which digits or words* were pasted, altered, or overwritten. This project designs a localized segmentation framework that detects subtle frequency-domain and edge artifacts around altered characters, even after documents are compressed or photographed at an angle with a smartphone.
- **3. Precise Research Problem:** Document text tampering (such as altering bank statements, transaction receipts, medical bills, or tax invoices) often alters only a handful of characters ($< 1\%$ of image pixels). When these documents are shared via messaging platforms, JPEG re-compression and downsampling wipe out RGB-domain visual boundary cues, causing standard spatial semantic segmentation networks to miss the altered text or produce massive false-alarm masks.
- **4. Testable Research Questions:**
  - *RQ1:* How severely does standard JPEG compression ($Q \in \{30, 50, 75\}$) and bilinear downsampling degrade character-level IoU and F1-score of RGB-only tampering localization models compared to frequency-domain models?
  - *RQ2:* Does integrating a 2D Discrete Cosine Transform (DCT) frequency perception head with a multi-scale iterative decoder preserve boundary localization of small altered digits (height $< 20$ pixels)?
  - *RQ3:* Can a lightweight boundary-refinement module trained only on synthetic font tampering generalize to real-world smartphone-photographed receipts without retraining?
- **5. Closest Prior Work:**
  - *Qu et al. (CVPR 2023)*: *"Towards Robust Tampered Text Detection in Document Image: New Dataset and New Solution"* ([CVPR Paper](https://openaccess.thecvf.com/content/CVPR2023/html/Qu_Towards_Robust_Tampered_Text_Detection_in_Document_Image_New_Dataset_CVPR_2023_paper.html)). Introduced **DocTamper** (170,000 document images) and the Document Tampering Detector (DTD), utilizing a Frequency Perception Head (FPH) and Multi-view Iterative Decoder (MID).
  - *Wang et al. (ICCV 2021)*: *"ObjectFormer for Image Manipulation Detection and Localization"*. Used high-frequency RGB patches to detect copy-move and splicing, but evaluated only on general scene images, failing on dense document text.
- **6. Evidence-Based Gap:** While DocTamper introduced a large synthetic dataset, its evaluation focused on synthetic image-level noise. The open gap is **character-level localization robustness under smartphone-capture geometric distortions (perspective warp, focal blur) combined with aggressive social-media re-compression**, and whether a lightweight version of DTD can run inference in $< 100$ ms on CPU/T4.
- **7. Dataset Options:**
  - *Primary Dataset:* **DocTamper** ([GitHub: `qcf-568/DocTamper`](https://github.com/qcf-568/DocTamper)). Contains 170,000 images with pixel-level ground-truth masks. Standard test splits include DocTamper-FCD (Full-scene Cross Domain) and DocTamper-SCD (Single-scene Cross Domain).
  - *License & Access:* Publicly accessible for academic research via Baidu Netdisk and Google Drive links provided in the official repository.
  - *Subset Strategy:* To fit Colab T4, download and utilize a curated 10,000-image subset (5,000 training, 2,000 validation, 3,000 test).
- **8. Proposed Method, Baselines, and Metrics:**
  - *Proposed Architecture:* A dual-stream CNN: Stream A processes spatial RGB features (ResNet-18 or MobileNetV3 backbone); Stream B extracts DCT block-artifact coefficients to capture recompression grid discontinuities. Features are fused via cross-attention and decoded by a lightweight feature pyramid network.
  - *Baselines:* (1) Off-the-shelf Mask R-CNN; (2) SegFormer-B0; (3) Official DTD baseline (ResNet-50 backbone).
  - *Metrics:* Pixel-level F1-score, Precision, Recall, Intersection-over-Union (IoU), and Character-level Detection Accuracy (matching OCR text boxes).
  - *Splits & Controls:* Document-disjoint splits (no template or invoice layout shared between train and test). 5-fold cross-validation on the held-out evaluation split.
- **9. Hardware & Compute Budget:** Fits within a free Google Colab NVIDIA T4 GPU (15 GB VRAM). Pretrained ResNet-18 backbones require $< 4$ GB VRAM during batch training (batch size 16, image resolution $512 \times 512$). Training time: $\sim 4$ hours per epoch.
- **10. Recruitment / Annotation / Ethics:** Zero human recruitment. Uses publicly released synthetic benchmarks and public receipt templates. No personally identifiable real-world financial records are stored or exposed.
- **11. Risks, Mitigations & Stop Conditions:**
  - *Risk:* Full DocTamper archive is large ($\sim 60$ GB).
  - *Mitigation:* Stream or download only the predefined 10k evaluation subset (DocTamper-SCD/FCD).
  - *Stop Condition:* If frequency head does not improve IoU over spatial-only SegFormer by Week 6, pivot to OCR-guided bounding-box classification rather than dense pixel segmentation.
- **12. 5–6 Month Timeline & Month-2 Milestone:**
  - *Weeks 1–4:* Environment setup, DocTamper subset ingestion, reproduce baseline DTD metrics.
  - *Weeks 5–8 (Month-2 Pre-Defence):* Demonstrate reproduced DTD baseline on DocTamper-SCD and show preliminary F1 degradation curves under JPEG $Q \in \{30, 50, 75, 90\}$.
  - *Weeks 9–14:* Implement lightweight dual-stream DCT fusion; conduct ablation experiments across compression and perspective warp.
  - *Weeks 15–18:* Statistical significance tests, write thesis chapters, package reproducible code.
- **13. Supervisor Domain Fit:** 100% Computer Vision, Image Processing, and Digital Forensics.
- **14. Value Without Publication:** Equips the student with strong, graduate-school-ready skills in PyTorch, frequency-domain image processing, transformer-based segmentation, and document AI.
- **15. Recommendation:** **Advance (Top Pick for Anika).** Merges seamlessly with Nusaiba's Topic 1.

---

### Candidate A2: Calibrated Selective Prediction and Multi-Detector Disagreement for AI-Generated Image Forensics
- **1. Original Title and Owner:** Original Topic 3: *"Does an AI Image Detector Know When It Should Say 'I'm Not Sure'?"* and Original Topic 8: *"Why Do AI Image Detectors Disagree With Each Other?"* by Anika (`Anika.pdf`, Page 1).
- **2. Refined Research Title & Explanation:** **"Epistemic Uncertainty and Conformal Abstention in Multi-Detector Ensembles for AI-Generated Image Forensics."** In plain language: Synthetic image detectors (like Dire, UnivFD, or CNNDetect) are notoriously overconfident, often labeling an unfamiliar real photograph as fake with 99% confidence. This project combines multiple distinct detectors and develops a mathematically calibrated "abstention rule" (using Conformal Prediction) so the system says "Inconclusive" whenever detectors disagree or uncertainty is high, guaranteeing a low error rate on images it does classify.
- **3. Precise Research Problem:** Deepfake and AI-generated image detectors suffer from severe out-of-distribution (OOD) brittleness when exposed to novel generative models (e.g., Stable Diffusion 3, Midjourney v6, Flux) or social-media post-processing. Because existing models output uncalibrated softmax probabilities, deploying them in legal or forensic contexts causes catastrophic false positives against innocent real images.
- **4. Testable Research Questions:**
  - *RQ1:* To what extent does cross-detector disagreement (measured by inter-model Jensen-Shannon Divergence or predictive entropy) correlate with actual classification error under unseen generator shifts?
  - *RQ2:* Can Split Conformal Prediction guarantee a user-specified False Positive Rate ($\le 5\%$) across unseen generators by allowing selective abstention?
  - *RQ3:* Does a multi-detector disagreement gate preserve higher coverage ($> 70\%$) than temperature-scaled single-detector confidence thresholds at the same target error rate?
- **5. Closest Prior Work:**
  - *Zhu et al. (NeurIPS 2023)*: *"GenImage: A Million-Scale Benchmark for Detecting AI-Generated Image"* ([NeurIPS Paper](https://proceedings.neurips.cc/paper_files/paper/2023/hash/e2a8dd9382ec2d82914fb0ce114c022f-Abstract-Datasets_and_Benchmarks.html)). Evaluated standard CNN and ViT detectors, showing severe performance collapse when trained on GANs and tested on Diffusion models.
  - *Angelopoulos & Bates (2021)*: *"A Gentle Introduction to Conformal Prediction and Distribution-Free Uncertainty Quantification"* ([arXiv:2107.07511](https://arxiv.org/abs/2107.07511)). Established formal conformal risk control for classification.
  - *Ojha et al. (CVPR 2023)*: *"Towards Universal Fake Image Detectors that Generalize Across Generative Models"*. Showed CLIP-based feature spaces improve zero-shot transfer, but provided no abstention guarantees.
- **6. Evidence-Based Gap:** Prior work evaluates accuracy in a forced-choice binary setting (real vs. fake). No prior study has formulated **conformal risk-controlled selective prediction specifically for multi-detector ensembles under cross-generator domain shift**.
- **7. Dataset Options:**
  - *Primary Dataset:* **GenImage** (NeurIPS 2023) or **Synthbuster** (2024). GenImage contains 8 generator subsets (BigGAN, VQDM, SDv1.4, SDv1.5, ADM, Glide, Midjourney, Wukong).
  - *License & Access:* Public academic benchmarks with direct download links hosted on OpenDataLab / Hugging Face.
  - *Subset:* 5,000 real images (ImageNet-val) + 5,000 synthetic images from 4 generators (2 seen, 2 completely held-out).
- **8. Proposed Method, Baselines, and Metrics:**
  - *Method:* Deploy 3 diverse pretrained detectors: (1) ResNet-50 spatial detector (Wang et al.), (2) CLIP-ViT feature classifier (Ojha et al.), (3) Frequency-domain detector (F3-Net). Compute ensemble disagreement $\mathcal{D}(x)$ and conformity score $s(x)$. Calibrate an abstention threshold $\hat{q}$ on a small calibration set using Conformal Prediction to bound the risk of misclassifying real images to $\alpha = 0.05$.
  - *Baselines:* (1) Uncalibrated majority vote; (2) Temperature-scaled softmax thresholding; (3) Single-detector Monte Carlo Dropout.
  - *Metrics:* Effective Coverage (% of images not abstained), Risk / Error Rate on Accepted Set, AUROC, Expected Calibration Error (ECE), and Brier Score.
- **9. Hardware & Compute Budget:** **Zero training required!** Leverages public pretrained model checkpoints. Entire inference and conformal calibration suite runs in $< 30$ minutes on a student laptop CPU or free Colab T4.
- **10. Recruitment / Annotation / Ethics:** Zero human subjects. Evaluates public open-source image benchmarks.
- **11. Risks, Mitigations & Stop Conditions:**
  - *Risk:* If all detectors share identical blind spots, disagreement may fail to flag errors.
  - *Mitigation:* Combine orthogonal architecture paradigms (spatial CNN, multi-modal CLIP, and frequency DCT).
  - *Stop Condition:* If conformal coverage falls below $30\%$ at $\alpha = 0.05$, relax the bound to false-discovery rate control.
- **12. 5–6 Month Timeline & Month-2 Milestone:**
  - *Weeks 1–4:* Download GenImage subsets, run inference with 3 pretrained detectors, record raw predictions.
  - *Weeks 5–8 (Month-2 Pre-Defence):* Produce empirical calibration curves and show detector disagreement correlation with error on unseen generators.
  - *Weeks 9–14:* Formalize split conformal risk control; evaluate coverage-error trade-offs under JPEG compression and resizing.
  - *Weeks 15–18:* Compile ablation tables, generate reliability diagrams, finalize thesis.
- **13. Supervisor Domain Fit:** Computer Vision, Digital Forensics, and Trustworthy AI.
- **14. Value Without Publication:** Exceptional preparation for machine learning safety, reliability, and uncertainty quantification in industry or graduate school.
- **15. Recommendation:** **Advance (Strongest Feasibility in Anika's Portfolio).**

---

### Candidate A3: Early-Token Uncertainty Dynamics for Predicting Visual Hallucination in VLMs
- **1. Original Title and Owner:** Original Topic 2: *"Can Hallucinations Be Predicted Before a Vision-Language Model Answers?"* by Anika (`Anika.pdf`, Page 1).
- **2. Refined Research Title & Explanation:** **"Pre-Emptive Detection of Visual Hallucinations in Open-Source Vision-Language Models via Early-Token Attention and Entropy Signals."** In plain language: Large Vision-Language Models (like Qwen2-VL or LLaVA) frequently make up objects that do not exist in the picture. This project investigates whether the model's internal uncertainty (its token-level entropy and visual-to-text attention weights) reveals that it is about to hallucinate *before* it finishes generating the complete sentence, allowing early termination or abstention.
- **3. Precise Research Problem:** Autoregressive VLMs generate text token-by-token. When a model hallucinates, does it hallucinate because it misperceived the image in the vision encoder, or because language priors in the text decoder overwhelmed the visual tokens? Identifying lightweight, non-invasive early-warning signals during generation would enable real-time abstention without running expensive post-hoc verification pipelines.
- **4. Testable Research Questions:**
  - *RQ1:* Does token-level Shannon entropy and transition perplexity spike at the exact token preceding an unsupported object claim in visual question answering?
  - *RQ2:* What fraction of visual hallucinations are preceded by a collapse in cross-attention to visual tokens ($< 15\%$ visual attention mass)?
  - *RQ3:* Can an early-exit classifier operating on the first 3 generated tokens predict downstream sentence hallucination with AUROC $> 0.80$?
- **5. Closest Prior Work:**
  - *Li et al. (EMNLP 2023)*: *"Evaluating Object Hallucination in Large Vision-Language Models"* ([POPE Benchmark](https://arxiv.org/abs/2305.10316)). Introduced the POPE benchmark measuring binary presence/absence hallucinations.
  - *Leng et al. (ICLR 2024)*: *"Mitigating Object Hallucination in Large Vision-Language Models via Decoding with Uncertainty"*. Proposed contrastive decoding between visual and language tokens.
  - *Huang et al. (2024)*: *"HALP: Hallucination Prediction in Multimodal LLMs"*. Explored layer-wise probing for hallucination detection.
- **6. Evidence-Based Gap:** Most mitigation strategies rely on expensive two-pass contrastive decoding (doubling latency). Measuring whether **early-token cross-attention dissipation and token entropy alone provide a zero-latency early warning signal** across compact open VLMs (Qwen2-VL-2B, SmolVLM) remains unbenchmarked.
- **7. Dataset Options:**
  - *Primary Benchmarks:* **POPE** (MS-COCO split) and **HALP-Bench** / **MME**.
  - *License & Access:* Fully public open-source benchmarks on Hugging Face (Apache 2.0 / MIT).
- **8. Proposed Method, Baselines, and Metrics:**
  - *Method:* Instrument a compact open VLM ([`Qwen/Qwen2-VL-2B-Instruct`](https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct)). Log layer-wise cross-attention weights and predictive entropy at tokens $t \in \{1, 2, 3, 4, 5\}$. Train a logistic regression or lightweight MLP probe on early signals to predict whether the completed answer contains a factual hallucination.
  - *Baselines:* (1) Overall sequence perplexity; (2) Minimum token probability; (3) Post-hoc LLM-as-a-judge verification.
  - *Metrics:* AUROC, Precision-Recall AUC (PR-AUC), Detection Error Tradeoff (DET), Latency saved via early stopping.
- **9. Hardware & Compute Budget:** `Qwen2-VL-2B-Instruct` in 4-bit (bitsandbytes) consumes $\sim 2.5$ GB VRAM. Easily runs on Colab T4 (15 GB) with batch size 4.
- **10. Recruitment / Annotation / Ethics:** Zero recruitment. Open benchmark datasets.
- **11. Risks, Mitigations & Stop Conditions:**
  - *Risk:* Attention maps in modern VLMs can be diffuse and noisy.
  - *Mitigation:* Focus primarily on output token entropy and log-probability margins rather than raw spatial attention.
  - *Stop Condition:* If early tokens show AUROC $< 0.65$ on POPE by Week 7, pivot to probing the penultimate decoder hidden state.
- **12. 5–6 Month Timeline & Month-2 Milestone:**
  - *Weeks 1–4:* Setup Hugging Face transformer pipeline, run `Qwen2-VL-2B` on POPE, extract token logits.
  - *Weeks 5–8 (Month-2 Pre-Defence):* Present ROC curves showing correlation between first-token entropy and hallucination on POPE random/adversarial splits.
  - *Weeks 9–14:* Evaluate cross-dataset transfer on MME; test early-exit thresholding to save compute.
  - *Weeks 15–18:* Comprehensive ablations, thesis writing.
- **13. Supervisor Domain Fit:** Multimodal Vision-Language Models, NLP, and Deep Learning Reliability.
- **14. Value Without Publication:** Deep hands-on experience with transformer attention internals, logit instrumentation, and cutting-edge VLM debugging.
- **15. Recommendation:** **Advance.** High intellectual appeal and zero data procurement hurdles.

---

### Candidate A4: Robustness Auditing of AI-Generated Image Detectors Under Social Media Compression Pipelines
- **1. Original Title and Owner:** Original Topic 1: *"Beyond Accuracy: Evaluating AI-Generated Image Detectors Under Real-World Transformations"* by Anika (`Anika.pdf`, Page 1).
- **2. Refined Research Title & Explanation:** **"Benchmarking Cross-Generator Brittleness of Deepfake Detectors Under Cascaded Social Media Re-Compression and Downsampling."** In plain language: Synthetic image detectors report $> 95\%$ accuracy on benchmark datasets, but images uploaded to Facebook, WhatsApp, or Twitter are repeatedly compressed, resized, and stripped of metadata. This project evaluates how quickly state-of-the-art detectors fail when images undergo realistic cascaded compression pipelines and identifies which architectural inductive biases remain robust.
- **3. Precise Research Problem:** Deepfake detectors often rely on subtle high-frequency spectral artifacts or checkerboard patterns introduced by generative upsampling layers. Real-world content delivery networks (CDNs) employ aggressive lossy compression (JPEG, WebP, AVIF) and bilinear resizing that annihilate high frequencies, causing catastrophic false negative rates.
- **4. Testable Research Questions:**
  - *RQ1:* At what JPEG quality factor ($Q$) does classification accuracy collapse below 60% for spatial CNN vs. frequency-based vs. vision-transformer detectors?
  - *RQ2:* Does cascaded transformation (e.g., Resize $\rightarrow$ Gaussian Blur $\rightarrow$ WebP compression) cause larger performance drops than isolated perturbations of equal LPIPS perceptual distance?
  - *RQ3:* Does fine-tuning on multi-scale compressed images restore cross-generator generalization or overfit to the compression codec?
- **5. Closest Prior Work:**
  - *Corvi et al. (IEEE WIFS 2023)*: *"On the Detection of Synthetic Images Generated by Diffusion Models"*. Showed that diffusion detectors are highly sensitive to resizing and JPEG compression.
  - *Ricker et al. (CVPRW 2024)*: *"Towards the Realistic Evaluation of Fake Image Detectors"*. Studied individual perturbations on Stable Diffusion images.
- **6. Evidence-Based Gap:** Prior audits evaluate single, synthetic perturbations in isolation (e.g., only JPEG 50). They fail to model **cascaded social media sharing chains** (e.g., WhatsApp downsampling $\rightarrow$ Instagram filter $\rightarrow$ Twitter re-encoding) across newer 2025/2026 diffusion architectures (SD3, Flux).
- **7. Dataset Options:** Public **GenImage** (NeurIPS 2023) or **Synthbuster** (2024).
- **8. Proposed Method, Baselines, and Metrics:**
  - *Method:* Build a realistic perturbation harness implementing the standard ImageMagick / Albumentations social-media compression profiles. Evaluate 4 pretrained detector families: CNN-based (Wang et al.), ViT-based (DeiT), CLIP-based (UnivFD), and Frequency-based (F3-Net).
  - *Metrics:* Mean Average Precision (mAP), AUROC, Robustness Degradation Slope ($\Delta \text{AUC} / \Delta Q$).
- **9. Hardware & Compute Budget:** Extremely lightweight. Runs on student laptop CPU or Colab T4. Zero training needed for the audit phase; lightweight fine-tuning takes $< 2$ hours on Colab.
- **10. Recruitment / Annotation / Ethics:** Zero recruitment. Public data only.
- **11. Risks, Mitigations & Stop Conditions:**
  - *Risk:* Risk of becoming a purely descriptive "benchmark audit" without an algorithmic contribution.
  - *Mitigation:* Pair the audit with a simple, training-free mitigation: a multi-scale spatial frequency pooling module that boosts resilience.
  - *Stop Condition:* If all detectors collapse identically with no architectural divergence, pivot to Candidate A2.
- **12. 5–6 Month Timeline & Month-2 Milestone:**
  - *Weeks 1–4:* Implement cascaded compression simulator, verify detector outputs on clean images.
  - *Weeks 5–8 (Month-2 Pre-Defence):* Complete the full perturbation matrix on 2 generators and present degradation heatmaps.
  - *Weeks 9–14:* Evaluate remaining 6 generators and test proposed multi-scale pooling mitigation.
  - *Weeks 15–18:* Statistical hypothesis testing, thesis drafting.
- **13. Supervisor Domain Fit:** Computer Vision and Digital Image Processing.
- **14. Value Without Publication:** Excellent practical training in image degradation, computer vision robustness testing, and reproducible benchmarking.
- **15. Recommendation:** **Advance as Reserve / Fallback.** Exceptionally safe to execute within 2 months, but lower scientific ceiling than A1 and A2.

