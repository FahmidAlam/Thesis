# Reassessment of Active Undergraduate Thesis Topics Following Advisor Feedback

**Prepared:** 18 November 2026  
**Scope:** Evidence-based reassessment of **Topic B (Fahmid)** and **Topic A (Nusaiba)** against faculty advisor feedback, actual hardware/timeline constraints, dataset provenance, and 2021–2026 competing literature. *(Note: Topic C — Anika remains preserved under [ACTIVE_THESIS_SCOPE.md](../ACTIVE_THESIS_SCOPE.md) and is outside this two-topic reassessment.)*

> **Epistemic Boundary & Non-Fabrication Notice**  
> No hospital, medical college, clinic, radiologist, ethical board, or original medical dataset access is currently secured. In addition, the available desktop workstation recorded in [HARDWARE_PROFILE.md](../shared/HARDWARE_PROFILE.md) (AMD Ryzen 7 7700, NVIDIA RTX 5060 Ti **16 GB VRAM**, 16 GB system RAM) still has **unverified** free disk space, CUDA/PyTorch compatibility, and access hours; Fahmid's regular PC specifications are unrecorded. No dataset download, local pilot, or model training run has been executed in this workspace. All external dataset URLs, sizes, licenses, and paper findings below were cross-checked against public scholarly/official records, while unverified details are flagged explicitly.

---

## A. Reassessment of My Topic (Fahmid — Spatial Grounding and Selective Abstention for Medical VQA)

**Approved Title:** *Spatial Grounding and Selective Abstention for Medical Visual Question Answering*  
**Central Research Question:** *At matched answer coverage, does a region-consistency refusal rule reduce answer errors more than confidence alone? Does this advantage persist under controlled noise or contrast changes?*

### 1. Technical and Research Overview

The thesis investigates **selective reliability**, not building a clinical diagnosis app. Instead of asking only "how accurate is a medical VQA model?", it fixes a single candidate-answer model and compares two refusal policies at the exact same answer workload (**matched coverage**, e.g., answering 75% of questions and deferring 25%):

1. **Confidence-only abstention:** Refusing based on prediction probability, negative entropy, top-2 margin, temperature scaling, or hallucination-aware confidence cues.
2. **Region-consistency-augmented abstention:** Measuring how much the candidate answer's probability drops when the question-relevant anatomical region is gently perturbed (e.g., Gaussian blur or feathered tissue-mean fill), minus the drop caused by equal-area irrelevant-organ or random-patch controls ($s = d_R - \bar{d}_U$), folded together with confidence **before** calibration on a held-out development/calibration split.

**Critical Literature Reality Check (2025–2026):**  
Existing papers already cover large parts of adjacent territory:
- **Groundable Benchmarks:** `SLAKE` (Liu et al., ISBI 2021, [arXiv:2102.09542](https://arxiv.org/abs/2102.09542)) provides semantic organ/disease masks and boxes; `GEMeX` (Liu et al., ICCV 2025, [med-vqa.com/GEMeX](https://www.med-vqa.com/GEMeX/)) and `HEAL-MedVQA` / `LobA` (Nguyen et al., IJCAI 2025, DOI `10.24963/ijcai.2025/853`) already link medical VQA to grounding and localization.
- **Abstention & Overconfidence Competitors:** `Byun et al.` (*Overconfidence and Calibration in Medical VQA*, COLM 2026 / [arXiv:2604.02543](https://arxiv.org/abs/2604.02543)) introduce Hallucination-Aware Calibration (`HAC`); `Khanmohammadi, Thind & Ghassemi` (*Adapt or Calibrate?*, October 2026 unreviewed preprint, [arXiv:2606.15910v3](https://arxiv.org/html/2606.15910v3)) test confidence estimation, local-label adaptation budgets, and whole-image replacement on `SLAKE`; `Xu et al.` (*Look Again Before You Abstain / BCEA*, 2026 unreviewed preprint, [arXiv:2606.16667](https://arxiv.org/abs/2606.16667)) formalize conformal evidence acquisition; and **high-collision alert:** `Qu et al.` (*CARE-MVLM*, `medRxiv` September 2026 unreviewed preprint, DOI `10.64898/2026.09.23.26363835`) explicitly uses counterfactual lesion removal and region-grounded evidence for abstention on mammography (`Qwen2.5-VL-7B-Instruct`). *(Note: `CARE-MVLM`'s full manuscript remains unverified locally beyond public abstract/metadata.)*

Therefore, the thesis **cannot** claim to be the first work on medical VQA grounding or abstention. Its defensible research niche is an **auditable, equal-area-controlled comparison** of whether local anatomical sensitivity adds refusal signal *beyond calibrated confidence* under clean and degraded display conditions (`Track A` reviewed masks vs. `Track B` mask-free automatic localizer)—and, per the advisor's feedback, whether calibration and grounding insights hold outside public benchmark biases.

### 2. Exact Data Requirements

To evaluate this specific research question rigorously, raw hospital images or radiology reports alone are **insufficient**. Every evaluated sample requires a **structured 4-tuple** linked to a **patient/study identifier**:

1. **De-identified 2D Medical Image:** Single-slice scan (e.g., frontal chest X-ray or axial CT slice) in lossless or documented diagnostic format with modality/view metadata and a cryptographic pseudo-patient ID so multiple slices or questions from one person never leak across train/calibration/test splits.
2. **Visually Answerable Closed-Ended Question:** Questions answerable purely from pixels visible in that single image (e.g., organ presence, relative size, laterality, visible opacity/effusion presence), excluding non-visual trivia (*"What imaging protocol was used?"* or clinical history questions).
3. **Clinically Verified Closed Ground-Truth Answer:** Canonicalized label (`yes`/`no`, organ name, anatomical location) verified against the image and clinical report—not generated by an unverified LLM.
4. **Question-Specific Spatial Evidence Region:** A segmentation mask or tight bounding box marking *only* the anatomy/pathology needed to answer *that exact question*.
   - **Subtlety 1:** General organ segmentation masks are **not** automatically question-specific evidence (a liver mask alone does not ground *"Which is larger, liver or spleen?"*—both regions are required).
   - **Subtlety 2:** Negative (`"No"`) questions (e.g., *"Is there pleural effusion?"* when normal) have no lesion mask; the protocol must define the **expected anatomical search zone** (e.g., bilateral costophrenic angles / lung fields) where the pathology *would* appear if present.

**Key Gap Between Hospital Archives and Research Data:**  
Medical colleges and diagnostic clinics store **DICOM images + free-text clinical reports** in PACS servers—they do **not** store VQA questions or question-linked pixel masks. Converting clinic exports into usable VQA + spatial grounding data requires: study sampling -> DICOM + pixel PHI scrubbing -> slice extraction -> question drafting -> answer verification -> spatial mask/box annotation -> inter-annotator validation.

### 3. Potential Original Data Collection Sources and Methodology

Collecting original data falls along three distinct realism tiers:

| Approach | How It Works in Practice | Realism in 4–6 Months (Zero Prior Access) | Scientific Value |
|---|---|---|---|
| **Tier A: Prospective Patient Recruitment** | Consenting incoming patients, collecting new scans, writing QAs, drawing masks | **Unrealistic / Infeasible.** Ethics approval, patient consent, follow-up, and sample accumulation exceed an undergraduate timeline. | High clinically, impossible practically here. |
| **Tier B: Retrospective De-Identified Archive + Resident Annotation (Recommended Target *Only If* Access Clears Fast)** | Partner via faculty advisor with a **medical college radiology department** or **diagnostic imaging center** to export a bounded **retrospective batch** of *already-acquired* archived scans (e.g., **50–120 patients**, single modality such as frontal Chest X-ray or single-slice abdominal/chest CT) + anonymized report impressions. A radiology resident/trained medical graduate vets VQA pairs and draws bounding boxes/masks under senior radiologist sign-off. | **Moderately Achievable *Only* with Active Advisor/Department Sponsorship.** Without a warm faculty connection or fast IRB/ethics waiver by **Month 1–1.5**, administrative friction will stall the thesis. | **High:** Directly addresses the advisor's concern about public dataset bias by providing an **independent local external-validation cohort**. |
| **Tier C: Clinical Re-Annotation / Audit of De-Identified Open Clinical Archives (Fallback if Hospital Export Fails)** | Use public open-access clinical archives that *do* contain real hospital scans (`SLAKE`, `VQA-RAD`, `NIH ChestX-ray8/14` / `ChestX-Det`, or `MedPix`) and recruit 1–2 medical graduates/doctors solely to **author/audit new question-to-region groundings, inter-rater agreement, and clinical answerability checks** without exporting hospital patient files. | **Highly Achievable.** Eliminates hospital PACS IT bottlenecks and patient privacy risk while still securing genuine medical domain input. | **Medium:** Fixes public annotation uncertainty and embeds medical expertise, *but* does not introduce unseen local scanner/population images. |

**Concrete Step-by-Step Collection Methodology (for Tier B Retrospective Route):**
1. **Pick One High-Yield, Low-Friction Modality:** Choose **Frontal Chest X-Ray (CXR)** or **Single-Slice Axial Abdominal CT** rather than multi-series 3D volumes or ultrasound (ultrasound frames are noisy and heavily burned-in with patient text). CXR is 2D by nature—no subjective slice selection is needed from 3D stacks, and public comparators (`SLAKE` CXR, `VQA-RAD` CXR, `ChestX-Det`) align cleanly.
2. **Stratified Sampling Plan (Balanced Normal vs. Positive):** Target **60–120 unique patients** (e.g., 50% normal/unremarkable scans, 50% with 3–5 well-defined, visually obvious findings such as cardiomegaly, pleural effusion, consolidation, pneumothorax, or clear organ enlargement—avoiding subtle micro-nodules requiring multi-slice CT or biopsy).
3. **On-Site De-Identification Before Transfer:** Perform DICOM header stripping and visual pixel inspection *on the clinic workstation* before any USB/drive export (never transfer raw identifiable DICOMs onto student laptops).
4. **Structured Question Template + Blinded Annotation:** Use a small controlled set of clinically grounded closed question templates (presence, laterality, relative comparison, abnormality localization) so answer labels stay canonical, and annotate spatial bounding boxes/polygons in a free open-source tool (`Label Studio` or `CVAT`) running strictly offline locally.

### 4. Possible Involvement of Medical Professionals

Asking busy senior hospital consultants to manually label 500 scans from scratch usually fails. A realistic multi-tier clinical involvement model divides effort cleanly:

- **Relevant Institutions to Approach:**
  1. **Teaching / Medical College Hospitals (Department of Radiology & Imaging):** Best primary choice—faculty and postgraduate residents (MD/FCPS trainees) actively look for academic research collaborations/co-authorship and have structured departmental review norms.
  2. **Diagnostic Imaging Centers:** Often faster to query digital PACS archives, *but* generally lack an internal IRB/Ethics Committee—requiring external university/national ethics clearance and formal owner permission.
  3. **Targeted Chest / TB / Outpatient Clinics:** Useful if narrowing strictly to frontal CXR, though sample variety may be skewed toward specific diseases.
- **Realistic Roles by Expertise:**
  - **Supervising Radiologist (1 consultant, ~3–5 hours total across thesis):** Approves the clinical question taxonomy, adjudicates disagreements, confirms that selected findings are visually unambiguous on 2D slices, and audits a 20–30% sample plus the final failure-case gallery.
  - **Radiology Residents / Medical Graduates (1–2 junior clinicians, ~10–20 hours total):** Verify ground-truth answers against anonymized radiology impressions, draw/verify bounding boxes or segmentation polygons for relevant regions (and expected anatomical zones for `"No"` questions), and assess whether mild synthetic blur/contrast degradation keeps questions answerable.
  - **PACS Administrator / Radiology Technologist:** Executes database query filters, runs DICOM header anonymization, and checks for burned-in pixel labels before handing off files.
  - **Blinding Rule:** Medical reviewers must remain **blind** to model predictions, confidence scores, and perturbation drops during ground-truth labeling so clinical ground truth is never biased toward confirming model behavior.

### 5. Ethical, Legal, and Institutional Considerations

Working with original clinical imaging—even retrospectively—carries strict non-negotiable obligations:

1. **Institutional Ethics / IRB Clearance & Waiver of Informed Consent:**
   - Retrospective analysis of pre-existing medical scans requires formal protocol review by a recognized **Institutional Review Board (IRB) / Ethics Review Committee** (and, where national medical research governance applies—such as Bangladesh's **Bangladesh Medical Research Council [BMRC] National Research Ethics Committee [NREC]**, [`bmrcbd.org`](https://bmrcbd.org/), which requires Scientific Review Committee clearance, protocol Annexures, confidentiality guarantees, and formal consent waiver applications—follow the exact national and host-hospital ethics pathway).
   - Because tracking down past patients is impracticable, researchers apply for a **Waiver of Informed Consent**, which ethics boards grant *only* for minimal-risk retrospective studies where strict de-identification is guaranteed before research access.
2. **Technical De-Identification Standards (DICOM PS3.15 + Clean Pixel Data):**
   - **Metadata Scrubbing:** Strip all direct and indirect Protected Health Information (PHI) per **DICOM PS3.15 Annex E (Attribute Confidentiality Profile)** and HIPAA Safe Harbor principles (removing patient name, hospital ID, birth date, acquisition date/time, referring physician, institution name, and hashing Study/Series UIDs into deterministic non-reversible study IDs to preserve patient-level split grouping).
   - **Burned-In Pixel PHI Scrubbing:** Per **DICOM PS3.15 Clean Pixel Data Option**, stripping headers is insufficient when scanners rasterize patient names, dates, or clinic logos directly into image pixels (common in CR/DR X-rays, secondary captures, and ultrasound). Every exported PNG/DICOM must pass OCR + manual visual pixel inspection, permanently zeroing/masking border PHI overlays *before* leaving the clinical site.
   - **Technician Marker Exclusion:** Exclude scans containing burned-in measurement calipers, arrows, or radiology shorthand annotations (these leak answers to the VQA model as visual shortcuts!).
3. **Data Governance, Storage Security, and Non-Redistribution:**
   - Sign a written **Data Access / Material Transfer Permission** with the clinic/hospital stating who holds access, encrypted offline storage rules, and post-thesis retention/deletion.
   - **Zero Third-Party Cloud / API Uploads:** Never upload restricted local clinic scans to external commercial APIs (e.g., OpenAI/Gemini/cloud annotators). Run annotation and model inference strictly on local machines.
   - **Publication Restriction Disclosure:** Many clinics allow academic thesis evaluation of de-identified images but **forbid public dataset release**. Plan upfront to release code, split manifests, anonymized statistical outputs, and question templates publicly while keeping raw local images private if required.

### 6. Practical Feasibility Assessment

- **Building a Large Standalone Original Dataset:** **Not feasible** in 4–6 months for an undergraduate CSE team with zero pre-existing clinical contracts. As historical evidence: `VQA-RAD` (Lau et al., *Scientific Data* 2018, [osf.io/89kps](https://osf.io/89kps/)) has 315 images and 3,515 QAs built by NIH clinical fellows over an institutional research program; `SLAKE` (Liu et al., ISBI 2021) did *not* collect new hospital scans—it reused public `ChestX-ray8`, `CHAOS`, and `Medical Segmentation Decathlon` images and still required experienced physicians for semantic masks and 14,028 QAs.
- **Hybrid Scope Feasibility (Public Core + Small Local Validation Cohort):** **Feasible *only if* three external gates clear early:**
  1. Advisor facilitates an active hospital/clinic introduction within **Weeks 1–3**.
  2. Ethics/IRB waiver and hospital data permission clear within **Months 1–2**.
  3. At least 1–2 radiology residents/medical doctors commit to structured annotation (~150–300 QA-region pairs across ~60–100 local patients).
- **Compute Feasibility:** Very high once data exist. Frozen `BiomedCLIP` ([`microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224`](https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224), MIT license, 224×224 image / 256-token text) and `PubMedCLIP` (Eslami et al., Findings of EACL 2023) run cleanly on modest GPUs (`4–8 GB` VRAM) or even cached CPU pipelines if the RTX 5060 Ti (`16 GB` VRAM) desktop is unavailable during shared hours.

### 7. Recommended Research Scope (Hybrid Architecture & Bias Controls)

**Can we combine independently collected data with public datasets—and is it sound?**  
**Yes, if kept strictly separated by experimental role; NO, if blindly mixed together.** Pooling 80 local hospital scans and 282 `SLAKE` scans into one shuffled training/test pool introduces severe scanner, demographic, and annotation confounding.

**Scientifically Sound Hybrid Design:**
1. **Development, Training & Primary Controlled Ablation (`Public Datasets`):**
   - Primary open cohorts (verified accessible):
     - **`SLAKE` (`BoKelvin/SLAKE` / `med-vqa.com/slake/`):** 642 images (**282 CT, 181 MRI, 179 X-ray**), 14,028 bilingual QAs, physician-annotated masks/boxes; CC BY 4.0 dataset card (respecting upstream `ChestX-ray8`, `CHAOS`, `MSD` terms). Keep modalities separated (`CT`, `MRI`, `CXR`).
     - **`VQA-RAD` (`osf.io/89kps/`, DOI `10.1038/sdata.2018.251`):** 315 MedPix images, 3,515 clinically authored QAs (academic/non-commercial research; no native segmentation masks -> ideal for **mask-free `Track B`** external testing!).
     - **`ChestX-Det` (`github.com/Deepwise-AILab/ChestX-Det-Dataset`, Apache 2.0):** 3,578 NIH `ChestX-ray14` radiographs with 13 disease classes annotated with bounding boxes and polygons by 3 board-certified radiologists (useful for training/validating `Track B` lesion/anatomy localization without needing `MIMIC-CXR` credentials, though QAs must be derived/audited carefully).
     - *(Optional credentialed track only if CITI training + PhysioNet DUA clear in Month 1:)* **`GEMeX`** / **`HEAL-MedVQA`** / **`MS-CXR`** over **`MIMIC-CXR`** ([`physionet.org/content/mimic-cxr/2.1.0/`](https://physionet.org/content/mimic-cxr/2.1.0/)), which require PhysioNet identity verification, CITI *"Data or Specimens Only Research"* certification, supervisor reference, and signed Data Use Agreement.
2. **Independent Local External Validation Cohort (`Original Clinic Data`, if secured):**
   - Keep **100% held out from training**. Evaluate the frozen answer model, `Track B` auto-localizer, and public-calibrated abstention thresholds **out-of-distribution** on the local clinic scans (e.g., 60–100 patients, 150–300 QA-region pairs).
   - **What makes this small local set scientifically valuable (not just "a tiny sample collection"):**
     - **Out-of-Distribution Calibration Transfer Test:** Directly tests the advisor's hypothesis—do confidence and region-consistency thresholds calibrated on public Western/Chinese datasets (`SLAKE`/`VQA-RAD`) transfer safely to local clinical equipment and patient populations, or does domain shift break calibration (echoing *Adapt or Calibrate?*, `arXiv:2606.15910v3`)?
     - **Anti-Shortcut & Inter-Rater Rigor:** Enforce balanced normal vs. abnormal prevalence, log question-only baseline accuracy, double-annotate 25–30% of local cases to report inter-annotator agreement ($\kappa$ / box IoU), and ensure **patient-disjoint** cluster bootstrap CIs.
3. **Bias Mitigation Across Both Sources:**
   - *Public bias controls:* Question-only shortcut baseline (`E1`); separate reporting per modality (never pooling CT + CXR); equal-area irrelevant-organ, random-patch, whole-image, and mask-geometry controls so perturbations don't just detect box edges or image shock.
   - *Local clinic bias controls:* Direct DICOM export (never camera photos of monitors), scrubbing technician arrows/text markers, balanced normal-vs-finding sampling, and explicit reporting of local device/resolution differences rather than hiding domain gaps.

**Minimum Viable Scope (Preserving Core Contribution):**
- **Minimum Floor (If Hospital Access/IRB Delays Past Week 6):** One modality (`SLAKE` CT or CXR) + `VQA-RAD` external check, frozen `BiomedCLIP` + `PubMedCLIP` + `CLIP ViT-B/16` answer heads, `Track A` (expert-audited public mappings) vs. `Track B` (mask-free localizer), soft equal-area controls, pre-conformal calibration, noise/contrast sweeps—**with at least 1–2 doctors/medical reviewers validating the question-to-region eligibility rubric on the public subset** (much lower IRB/privacy burden than exporting clinic scans, while retaining medical domain input).
- **Target Hybrid Upgrade (If Month-1 Hospital Access Succeeds):** Add the 60–100 patient local clinical external-validation cohort evaluated under the frozen `Track B` pipeline!

### 8. Major Risks and Mitigation Strategies (Fahmid)

| Major Risk | Severity | Concrete Mitigation |
|---|---|---|
| **Institutional / Ethics / Doctor Bottleneck** (advisor expects original data, but zero clinic access or IRB approval arrives within 6–8 weeks) | **Critical** | Set a **Month-1.5 Go/No-Go Gate** with the advisor: pursue Tier B local CXR/CT export *only* if written clinic sponsorship + ethics filing start by Week 3; pre-approve Tier C (medical review of public `SLAKE`/`ChestX-Det` mappings) as the guaranteed fallback. |
| **Burned-In PHI or Technician Measurement Marks** on clinic exports | **High** | Require DICOM-level export (not monitor screenshots), run automated OCR + 100% manual border masking on-site prior to transfer, and exclude annotated/calipered images. |
| **Literature Overlap with 2026 Preprints** (`CARE-MVLM` `medRxiv` Sept 2026; `Adapt or Calibrate?` `arXiv:2606.15910v3`; `Byun et al.` COLM 2026) | **High** | Inspect `CARE-MVLM` full text early; benchmark directly against calibrated confidence / `HAC` cues; differentiate via **equal-area irrelevant-organ controls**, **mask-free `Track B` vs. `Track A` gap**, **noise/contrast invariance**, and **local OOD calibration transfer**. |
| **Small Sample Power / Wide Confidence Intervals** (too few independent patients in local set or `SLAKE` single modality) | **Medium–High** | Group strictly by patient/image ID (`G` clusters), run 1,000x paired cluster bootstrap CIs, avoid inflating $N$ with multiple QAs/corruptions, and state sample limits honestly (null/inconclusive differences remain valid empirical findings). |
| **Perturbation Edge Artifacts** (sharp zero-masks trigger OOD drop unrelated to anatomy) | **Medium** | Use smooth Gaussian blur + feathered local tissue fill alongside zero-mask reference, and subtract equal-area irrelevant-organ & random-patch sensitivity drops. |

---

## B. Reassessment of Nusaiba's Topic (Query-Guided Hierarchical Rare-Event Video Retrieval & Temporal Localization)

**Approved Title:** *An Efficient Query-Guided Hierarchical Framework for Rare Event Retrieval and Temporal Localization in Long, Untrimmed Videos*  
**Central Research Question:** *How can an efficient vision-language retrieval framework identify and accurately localize rare events in long, untrimmed videos using natural-language queries?*

### 1. Technical and Research Overview

The thesis addresses **post-incident search in long, untrimmed monitoring videos** (e.g., surveillance or traffic footage), where routine background lasts minutes to hours and target anomalies last only a few seconds. Crucially, the advisor asked *how this can realistically be conducted with proper reasoning rather than hand-waving about pretrained models*.

Looking honestly at the 2023–2025 landscape:
- Coarse-to-fine temporal search is **already established** (`CONE` Hou et al., ACL 2023; `SnAG` Mu et al., CVPR 2024; `RGNet` Hannan et al., ECCV 2024; `FlashVTG` Cao et al., WACV 2025).
- Adaptive query-guided keyframe sampling for long video is **already active at CVPR 2025** (`AKS` Tang et al., CVPR 2025, [arXiv:2502.21271](https://arxiv.org/abs/2502.21271); `T* & LV-Haystack` Ye et al., CVPR 2025, [arXiv:2504.02259](https://arxiv.org/abs/2504.02259)).
- Vision-language surveillance anomaly understanding is **already established** (`VadCLIP` Wu et al., AAAI 2024; `LAVAD` Zanella et al., CVPR 2024, [arXiv:2404.01014](https://arxiv.org/abs/2404.01014); `UCA` Yuan et al., CVPR 2024, [arXiv:2309.13925](https://arxiv.org/abs/2309.13925); `Holmes-VAU / HIVAU-70k` Zhang et al., CVPR 2025, [github.com/pipixin321/HolmesVAU](https://github.com/pipixin321/HolmesVAU)).

**Therefore, simply building a "CLIP + sliding window + Streamlit demo" is an implementation exercise, NOT a publishable research contribution.**  
A defensible undergraduate thesis contribution must tackle three specific gaps left open when deploying lightweight frozen vision-language encoders under tight student compute budgets:
1. **True End-to-End Budget Fairness (Decoding + Scoring):** Measuring whether hierarchical search beats uniform sampling at **identical total decoded and evaluated frame budgets**—explicitly profiling CPU video decoding/seeking latency vs. neural scoring time (many papers ignore that decoding H.264 video dominates wall time!).
2. **Rarity-Aware Background Normalization:** Image-text encoders (`CLIP`/`SigLIP`) suffer from **static scene noun dominance**—scoring `"cars on a street at night"` persistently high across an entire recording and drowning a 4-second `"person falls while crossing"` event. Testing within-video background normalization (baseline subtraction / background z-scoring) isolates rare-event contrast without needing expensive frame-by-frame LLM captioning (`LAVAD`).
3. **Calibrated Absent-Event (No-Match) Rejection:** Most temporal grounding benchmarks assume the queried moment *exists* in the video (`Recall@K` over positive pairs only). Real surveillance queries frequently match **nothing** in a recording (`No Relevant Event Found`). Quantifying empty-query `AUROC` and false-alarm rates at fixed true-event recall under matched budgets is a clean, operational contribution.

### 2. Proposed Framework's Technical Components & Core Challenges

To conduct this research rigorously, four concrete components must be built and experimentally audited:

1. **Leakage-Free Data & Negative-Trial Engine:**
   - Partition videos strictly by **source video and camera scene** (never putting overlapping clips, different queries, or paraphrased prompts from one recording across dev and test).
   - Construct **absent-event negative trials** by pairing (a) normal-only surveillance recordings and (b) anomaly videos with plausible anomaly queries from *different* held-out classes/videos.
2. **Budget-Controlled Video Decoder & Pre-Encoder (`Stage 0/1`):**
   - Uses `PyAV` / `decord` / `ffmpeg` with explicit timestamp/keyframe seek profiling.
   - **Challenge — The Decoding Bottleneck Illusion:** If Stage 1 decodes 100% of a 30 fps video on CPU just to discard 95% of frames before running `CLIP`, total wall-clock latency barely shrinks! Both **decoded frames per video-minute** and **CPU decode ms vs. GPU/CPU forward ms** must be logged separately.
3. **Two-Stage Query-Guided Hierarchical Search (`Stage 1` -> `Stage 2`):**
   - *Stage 1 (Coarse Scan):* Decode a fixed fraction $p$ of the frame budget uniformly across the video (e.g., `0.25–0.5 fps`), encode frames and query with frozen `CLIP ViT-B/16` (`77`-token limit) or `SigLIP-Base` (`64`-token limit—**audit `UCA` query lengths for truncation!**), and select top-$K$ candidate intervals combining query relevance and temporal spread/coverage (preventing all samples from collapsing onto one false peak).
   - *Stage 2 (Fine Boundary Refinement):* Spend the remaining budget $(1-p)$ decoding at higher density (`2–4 fps`) **only inside** the top-$K$ intervals to refine `[t_start, t_end]` via temporal smoothing, boundary thresholding, or lightweight frame-difference / temporal pooling cues.
   - **Challenge — Static Image-Encoder Motion Blindness:** Single-frame `CLIP`/`SigLIP` captures objects/scenes well but can miss rapid motion anomalies (`"sudden fall"`, `"throwing object"`, `"wrong-way turn"`). Testing adjacent-frame cosine differences or short temporal pooling clips tests this limitation transparently.
4. **Rarity-Aware Score Normalization & Calibrated Abstention Gate:**
   - Compute normalized rarity score per segment relative to the recording's routine background similarity distribution (subtracting median or computing robust MAD/z-score across sampled background segments) so common background terms drop out.
   - Calibrate an abstention rule (combining peak normalized score and peak-to-median margin) strictly on the **development split**, freeze thresholds, and test whether the system cleanly outputs **`"No Relevant Event Found"`** on absent-event queries.

### 3. Realistic Data Sources and Dataset Suitability (Live-Verified Audit)

Why not just grab any temporal grounding dataset? **Most famous video-grounding benchmarks only superficially match "long untrimmed rare-event retrieval"**:

| Dataset & Verified Link | Scale, Duration & Content | Access Conditions & Size | Genuine Fit for *Long Untrimmed Rare-Event Retrieval*? |
|---|---|---|---|
| **1. UCA (`UCF-Crime Annotation`, Yuan et al., CVPR 2024) + `UCF-Crime` (Sultani et al., CVPR 2018)**<br>[UCA Project](https://xuange923.github.io/Surveillance-Video-Understanding/) · [GitHub](https://github.com/xuange923/Surveillance-Video-Understanding) · [arXiv:2309.13925](https://arxiv.org/abs/2309.13925) · [CRCV UCF-Crime](https://www.crcv.ucf.edu/projects/real-world/) | **1,854** real CCTV/surveillance videos (**110.7h** total in UCA; 1,900 videos / 128h raw UCF-Crime), **23,542** natural-language sentences (~20 words avg) with 0.1s-resolution `[t_start, t_end]` boundaries across 13 anomaly types + normal footage. | **Publicly downloadable for academic/non-commercial research.** `UCA` annotations open via GitHub; raw `UCF-Crime` videos (~**30–40 GB** compressed official ZIP/Dropbox, up to **~103 GB** in community HF WebDataset shards; avoid ~11.8 GB `64×64` low-res Kaggle/HF thumbnails for VLM encoders). CRCV terms prohibit commercial use. | **PRIMARY BEST-FIT MATCH.** Real surveillance rare anomalies + normal background + natural-language temporal queries. *Key caveat to audit:* average clip length across all 1,854 videos is ~3.6 minutes (not uniformly 2-hour streams!), with a long-duration tail plus some multi-cut YouTube compilations—so experiments should evaluate specifically on the **longer untrimmed tail** and controlled background-stitched streams! |
| **2. HIVAU-70k (`Holmes-VAU`, Zhang et al., CVPR 2025)**<br>[GitHub (MIT Code)](https://github.com/pipixin321/HolmesVAU) | **>70,000** multi-granular (clip, event, video) anomaly text annotations layered over `UCF-Crime` + `XD-Violence`. | MIT code repo; underlying videos require downloading `UCF-Crime` and/or `XD-Violence` (4,754 videos, 217h via Baidu/OneDrive/Aliyun). | **Secondary Enrichment Only (scoped to `UCF-Crime` overlap).** `XD-Violence` relies heavily on movies, games, and loud action compilations rather than subtle surveillance rare events. |
| **3. QVHighlights (Lei et al., NeurIPS 2021)**<br>[GitHub (MIT)](https://github.com/jayleicn/moment_detr) | >10,000 YouTube vlog & news clips (~150s fixed duration) with free-form NL queries, moments, and 5-point saliency scores. | **Publicly open (MIT License).** Pre-extracted CLIP+SlowFast features (`~8 GB`) vs. raw videos (`~135.3 GB`). | **External General-Domain Sanity Check Only.** Fixed 150s vlogs/news clips are *not* hour-long surveillance rare events. |
| **4. Charades-STA (Gao et al., ICCV 2017)**<br>AllenAI Charades base | ~6,672 indoor household clips (**~30s average**), 16,128 query-moment pairs (12,408 train / 3,720 test). | **Academic non-commercial terms** via AllenAI (`~6–7 GB` subset). | **Fast Unit-Test Sanity Check ONLY.** Critically flawed if used as primary evidence for "long, untrimmed rare events" (`30s` != long surveillance). |
| **5. LV-Haystack (`T*`, Ye et al., CVPR 2025)**<br>[GitHub](https://github.com/mll-lab-nu/TStar) · [arXiv:2504.02259](https://arxiv.org/abs/2504.02259) | 480h long-form keyframe search built over Ego4D & LongVideoBench (Ego4D portion avg ~25–26 min). | Code open; `Ego4D` requires **signed license agreement** (~48h review) and selective AWS CLI download (full corpus >5 TB). | **Reference Comparator / Optional Extension.** Tests first-person daily tasks (Ego4D) rather than surveillance rare events. |
| **6. MAD (Soldan et al., CVPR 2022)** | ~1,200h across ~650 full feature films (~2h each), 384k sentences. | **Requires NDA + request form.** Distributes **pre-extracted CLIP features ONLY (no raw video files)** due to movie copyright. | **Unsuitable for Primary Pipeline.** Impossible to test frame-decoding latency or Stage-2 adaptive resolution decoding without raw frames. |
| **7. ActivityNet Captions (ICCV 2017) & TACoS** | ActivityNet: ~20k YouTube clips (~3 min avg, sports/daily actions). TACoS: controlled kitchen cooking clips. | YouTube URLs suffer **20–30%+ link rot** over time; TACoS requires MPI request/mirrors. | **Superficial Resemblance Only.** Dense ordinary actions (`"chopping onions"`, `"long jump"`), not rare anomalies in long backgrounds. |
| **8. MEVA (`mevadata.org`) & VIRAT (`viratdata.org`)** | MEVA: ~328h ground + 4.6h UAV surveillance (`~516 GB` on AWS S3 `CC BY-4.0`). VIRAT: ~8.6h HD (`~34.7 GB`, Usage Agreement). | Open AWS (`--no-sign-request`) for MEVA; Usage Agreement for VIRAT. | **Missing Native NL Queries.** Genuine multi-hour surveillance, *but* annotated with action tags/boxes rather than free-form natural-language retrieval queries (plus MEVA is >500 GB). |
| **9. ShanghaiTech / NWPU Campus (~16h) / UBnormal (CVPR 2022)** | Frame/pixel-level video anomaly benchmarks (UBnormal is synthetic virtual scenes). | Open academic access. | **Missing Native NL Queries.** Built for class-agnostic frame anomaly scoring, not text-query retrieval. |

**Should Nusaiba collect original rare-event video data?**  
**No—it is neither necessary nor practically/ethically viable.** Real rare events (traffic crashes, assaults, falls, theft) cannot be safely staged, and recording real public CCTV without institutional clearance raises severe privacy/legal issues. Even recording small *normal* campus clips (or benign staged actions like leaving a backpack on a bench with consenting teammates) would only serve as a minor qualitative demo/false-alarm illustration—not scientific benchmark validation. Using **`UCA` over a scoped `UCF-Crime` archive** is scientifically standard and credible, *provided* its limitations (average clip duration, YouTube compression/cuts, and non-commercial license) are audited and disclosed.

### 4. Implementation and Computational Requirements

- **Pretrained Models (Zero Paid APIs):**
  - `openai/clip-vit-base-patch16` (MIT License, ~86M vision / ~150M total params, **77-token max** text length).
  - `google/siglip-base-patch16-224` (Apache 2.0 License, ~0.2B total params, **64-token max** text length).
  - Optional comparator checkpoints (only after Gate-0 verification): `VadCLIP` ([`nwpu-zxr/VadCLIP`](https://github.com/nwpu-zxr/VadCLIP)), `AKS` ([`ncTimTang/AKS`](https://github.com/ncTimTang/AKS)), `FlashVTG`, or `HolmesVAU-2B` (`ppxin321/HolmesVAU-2B`, ~4–4.5 GB weights, inference-only).
- **Arithmetic on Storage, RAM, and VRAM:**
  - **Raw Video Storage:** Full `UCF-Crime` raw archive is **~30–40 GB compressed** (and up to **~103 GB** in streaming WebDataset formats). **Recommended strategy:** Download or stream a **stratified video-disjoint subset** (e.g., **400–600 videos, ~10–15 GB** prioritizing longer untrimmed clips + normal videos), rather than blindly filling a laptop SSD with 100+ GB!
  - **Feature Cache Size:** Remarkably tiny! Even the *entire* `110.7` hours of `UCA` sampled at `1 fps` (~398,520 frames) in `512-dim float16` embeddings requires $398{,}520 \times 512 \times 2 \text{ bytes} \approx \mathbf{390\text{ MiB}}$—fitting effortlessly inside `16 GB` system RAM and SSD!
  - **Model VRAM:** `CLIP-B/16` / `SigLIP-B` in `FP16` occupy `~300–410 MB` weights (`< 2–3 GB` VRAM even at batch size 16–32 frames). Therefore, frozen feature extraction runs even on a **4–8 GB GPU or opportunistic Colab session**, and once embeddings/timing logs are cached for a subset, all hierarchical search, rarity normalization, and threshold experiments run rapidly on **CPU (`Ryzen 7 7700`) + 16 GB RAM**.
  - **Unverified Gate-0 Dependencies ([HARDWARE_PROFILE.md](../shared/HARDWARE_PROFILE.md)):** Before running full video sweeps on the RTX 5060 Ti (16 GB VRAM) desktop (`16 GB` system RAM), run a **10-video Gate-0 pilot** measuring peak VRAM, free disk, PyTorch/CUDA build compatibility, and *actual `ffmpeg`/`PyAV` decode ms/frame* (since CPU decoding of high-bitrate H.264 streams can become the real bottleneck).

### 5. Practical Feasibility Assessment (With Supporting Reasoning)

**Is it genuinely feasible for an undergraduate CSE thesis?**  
**Conditional YES — High technical feasibility *if* scoped to frozen/cached dual-encoders + stratified `UCA` subsetting; Low feasibility *if* expanded to heavy end-to-end Video-LLM training or full-archive 100 GB processing.**

Why this is *not* merely "it's possible because CLIP exists":
1. **Why naive approaches fail:** Running a 7B Video-LLM densely over 110 hours of video is impossible within `16 GB` VRAM and `16 GB` host system RAM, and downloading >100 GB of raw video onto an unverified student laptop disk often collapses before Month 2.
2. **Why the scoped architecture succeeds mathematically:** Decoupling one-time/budgeted decoding (`PyAV` selective keyframe seek) from frozen `CLIP`/`SigLIP` scoring keeps peak VRAM under `2–3 GB` and cached embeddings under `400 MiB`. The RTX 5060 Ti (`16 GB` VRAM) easily accommodates larger batches and optional lightweight adapters once Gate-0 CUDA/disk checks pass—and even if desktop access is interrupted (falling back to Colab/CPU batches), the core matched-budget retrieval, rarity normalization, and abstention gate experiments still complete cleanly on a **400–600 video stratified `UCA` subset**.
3. **Critical Engineering Dependency:** Must run a Month-1 **decode-vs-encode timing benchmark** on 10 real `UCF-Crime` `.mp4` files to confirm random seek speed (`PyAV`/`decord` vs. `OpenCV`), GOP structure, and actual disk footprint before scaling!

### 6. Recommended Experimental Methodology

1. **Leakage-Free Splits & Absent-Event Trial Construction:**
   - Split strictly by **source video / camera scene ID** (~20% dev/calibration, ~80% held-out test when frozen; or ~50% train / ~20% dev / ~30% test if fitting a lightweight cached-feature temporal adapter across `3` seeds). Audit `UCF-Crime` clips for duplicate camera scenes!
   - Build balanced **absent-event negative trials**: (a) normal videos paired with anomaly queries, and (b) anomaly videos paired with valid queries describing anomalies absent from that specific video.
2. **Strict Matched-Budget Comparison Ladder:**
   Fix total decoded + evaluated frames per video-minute ($B$, e.g., $B \in \{0.25, 0.5, 1.0\}\text{ fps}$ equivalent) across all competing methods:
   - **Baseline A:** Uniform Sparse `CLIP ViT-B/16` & `SigLIP-Base` sliding windows (budget $B$).
   - **Upper Compute Reference:** Dense Uniform Scan (`2–4 fps`) on test subset (quantifying the compute-vs-accuracy Pareto gap).
   - **Proposed Stage 1 -> Stage 2 Hierarchical Search:** Allocate e.g. $0.5 B$ to Stage-1 coarse scan (similarity + temporal coverage diversity) and $0.5 B$ to Stage-2 dense local scan (`2–4 fps`) around top-$K$ candidate windows (strictly total frames $\le B$).
   - **Ablation + Rarity Normalization:** Raw cosine vs. within-video baseline/median subtraction or z-score normalization.
   - **Ablation + Motion Cue (Diagnostic):** Single-frame embedding vs. adjacent-frame embedding difference / short temporal pooling.
   - **Ablation + Calibrated No-Match Gate:** Peak normalized score + peak-to-median margin tuned **only on `dev`**, frozen for `test`.
3. **Metrics, Stratification & Uncertainty:**
   - **Localization:** `Recall@1`, `Recall@5` at `tIoU ∈ {0.3, 0.5, 0.7}`, plus `mIoU` (positive trials).
   - **Absent-Event Abstention:** Empty-query `AUROC`, `FPR@90% True-Event Recall`, and calibrated refusal accuracy.
   - **Efficiency:** Decoded frames/min, raw CPU decode time vs. scoring time (reported separately!), and peak RAM/VRAM.
   - **Condition Slicing & Stats:** Stratify by event duration (`<5s` ultra-brief, `5–20s`, `>20s`), day vs. night/low-light, and paraphrased queries; compute **1,000x video-cluster bootstrap 95% CIs** (never treating multiple queries from one video as independent). Report neutral or negative outcomes honestly (e.g., if `0.5 fps` uniform caching beats Stage-1 when sudden events fall between coarse frames).

### 7. Recommended Research Scope & Minimum Viable Thesis

- **Minimum Viable Scope (4-Month Safe Core):** Stratified video-disjoint `UCA` (`UCF-Crime`) subset (400–600 videos prioritizing long untrimmed clips + normal controls, ~10–15 GB disk) + `Charades-STA` 100-clip unit sanity test -> frozen `CLIP ViT-B/16` + `SigLIP-Base` -> full matched-budget uniform vs. hierarchical vs. rarity-normalized vs. no-match gate ablations + CPU-decode-vs-score Pareto curves + video-cluster bootstrap CIs + qualitative failure gallery.
- **6-Month / RTX 5060 Ti Extension (Conditional on Gate 0):** Full `1,854`-video `UCA` coverage (if storage/decode pilot permits), lightweight cached-feature temporal boundary adapter (`3` seeds), and direct inference benchmarking against open `VadCLIP` / `FlashVTG` / `AKS` baselines.

### 8. Major Risks and Mitigation Strategies (Nusaiba)

| Major Risk | Severity | Concrete Mitigation |
|---|---|---|
| **Novelty Squeeze ("Just CLIP + Coarse-to-Fine")** vs. `CONE`, `AKS`, `T*`, `Holmes-VAU` | **High** | Explicitly position novelty on **three joint diagnostics**: true decode-inclusive matched-budget Pareto frontier, static-scene rarity normalization, and dev-calibrated absent-event (`no-match`) abstention—never claim coarse-to-fine search is new. |
| **Decoding Latency Nullifies Hierarchical Speedup** (H.264 GOP seek decodes full stream anyway) | **High** | Benchmark `PyAV`/`decord` seek latency in Month 1 (`Gate 0`), report decode time vs. inference time separately, and compare true end-to-end wall time at matched total decoded frames. |
| **Short-Clip / Duration Trap in `UCF-Crime`** (mean video length ~3.6 min, some edited YouTube compilations) | **Medium–High** | Audit actual `UCA` duration histograms in Month 1; evaluate separately on the **long-duration tail (`>5–10 min` clips)** and explicitly disclose any long-stream background concatenation stress tests as synthetic extensions. |
| **Frozen Image Encoder Motion Blindness** (`"fall"` / `"fighting"` vs. `"road"` static cues) | **Medium** | Test adjacent-frame difference / temporal-window pooling and `SigLIP` vs. `CLIP` query-truncation audits (`64` vs. `77` tokens); document remaining motion failures honestly. |
| **Storage / Download Failure on `UCF-Crime` Mirrors** (30–103 GB; Dropbox bandwidth limits) | **Medium** | Verify mirror integrity and disk space in Month 1; lock a stratified `10–15 GB` video subset early if full archive download/disk fails. |

---

## C. Comparative Evaluation

### 1. Side-by-Side Comparison Across All 10 Evaluation Criteria

| Criterion | Fahmid's Topic (Medical VQA Grounding & Abstention) | Nusaiba's Topic (Hierarchical Rare-Event Video Retrieval) |
|---|---|---|
| **1. Research Significance** | **High** (medical AI safety, catching high-confidence hallucinations via visual evidence checks)—*provided* mask-free `Track B` and clinical realism hold. | **High** (practical compute reduction and false-alarm control in long surveillance/monitoring archives)—relevant across safety, traffic, and security monitoring. |
| **2. Data Availability** | **Mixed / Gated.** Public `SLAKE` (`642` images / `282` CT), `VQA-RAD` (`315` images), and `ChestX-Det` (`3,578` CXRs) are accessible, while `MIMIC-CXR` / `GEMeX` / `HEAL-MedVQA` require PhysioNet credentialing + CITI + DUA. Public sets have known teaching-file/scale biases. | **Immediately Public (Academic Non-Commercial).** `UCA` (`1,854` videos / `110.7h` / `23,542` queries) + `UCF-Crime` fit the exact task directly without IRB/CITI barriers, though raw archive size (`~30–103 GB`) and variable clip lengths require scoping. |
| **3. Original Data Collection** | **Advisor-requested, High Friction.** Possible via retrospective clinic/medical college archive + radiology resident review, *but* zero access is confirmed today; carries IRB/ethics waiver, DICOM/pixel PHI scrubbing, and doctor-time costs. | **Unnecessary & Impractical.** Real rare safety anomalies cannot be safely staged or recorded on public citizens without privacy/legal violations; public `UCA`/`UCF-Crime` already satisfies real surveillance grounding. |
| **4. Technical Feasibility** | **High Computationally, Bottlenecked Institutionally.** Pipeline is straightforward 2D vision-language feature extraction + perturbation + conformal threshold calibration *once* clean data/masks exist. | **Moderate–High (Engineering-Heavy).** Requires disciplined video I/O decoding (`PyAV`/`decord`), strict frame-budget accounting, background normalization, and storage management—completely inside the student team's technical control. |
| **5. Hardware Requirements** | **Light.** 224px 2D images + frozen `BiomedCLIP`/`PubMedCLIP` fit easily on modest GPUs (`4–8 GB`) or cached CPU; `5–15 GB` disk. RTX 5060 Ti (`Gate 0`) only needed if adding optional compact VLM LoRA (`2B–7B`). | **Moderate (Storage/I/O-Bound).** Frozen `CLIP`/`SigLIP` + `float16` feature caches (`~390 MiB` at `1 fps` for `110.7h`) fit `4–8 GB` VRAM and `16 GB` RAM, *but* raw video decoding/storage requires `15–40+ GB` SSD and fast sequential/keyframe seek benchmarking. |
| **6. Research Novelty** | **Tight / Conditionally Defensible.** Heavily squeezed in 2025–2026 (`LobA`, `GEMeX`, `Byun et al. COLM 2026`, `Adapt or Calibrate?`, `CARE-MVLM`). Requires equal-area controls + `Track B` + noise/contrast + (ideally) local OOD transfer to avoid preemption. | **Incremental / Operational Niche.** Coarse-to-fine (`CONE`, `AKS`, `T*`) and surveillance VLM (`UCA`, `VadCLIP`, `Holmes-VAU`) already exist; novelty depends on **jointly** proving decode-fair budgets + rarity normalization + calibrated no-match rejection. |
| **7. Evaluation Methodology** | **Extremely Clean & Falsifiable.** Identical answer predictions across selectors, exact matched empirical coverage, equal-area controls, pre-conformal calibration, patient-cluster bootstrap. | **Clean If Budget Discipline Holds.** Matched decoded-frame caps, video-disjoint splits, empty-query negative trials (`AUROC`, `FPR@90% Recall`), separate decode/scoring timers, video-cluster bootstrap. |
| **8. Time Requirements** | **4–6 Months ONLY IF Ethics/Access Clear by Week 6.** Otherwise hospital delays + manual mask drawing could consume 3–4 months before training even starts. | **Predictable 4–6 Months.** Month 1 data/decode pilot -> Month 2 splits & frozen baselines -> Month 4–5 hierarchical/rarity/abstention ablations -> Month 6 write-up. |
| **9. Publication Potential** | **Higher Ceiling (Q1/Q2 Med-AI / Reliability) *IF* Local External Cohort + `Track B` + 2026 Baselines Succeed.** Without clinical collaboration or `CARE-MVLM` differentiation, ceiling drops to solid B.Sc. thesis / workshop / replication note. | **Consistent Mid-to-Strong Ceiling (CV/Multimedia Workshops, `PRL` / `MTAP` / `CVIU` / conference tracks)** *provided* baselines include modern budget comparators (`AKS`-style coverage + rarity + absent-event abstention) and avoid short-clip traps. |
| **10. Major Risks** | **1. Unsecured Hospital/IRB/Doctor Access Deadlock.**<br>**2. Full-text collision with `CARE-MVLM` / `Adapt or Calibrate?`.**<br>**3. Burned-in PHI / small independent patient count.** | **1. "Just an implementation of CLIP + coarse-to-fine" novelty critique.**<br>**2. CPU decoding overhead wiping out speedup claims.**<br>**3. `UCF-Crime` storage/clip-length variability.** |

### 2. Objective Synthesis: Feasibility vs. Research Contribution

- **Which Topic Is More Feasible Right Now — and Why?**  
  - **As currently framed with unfulfilled medical access, Nusaiba's topic is clearly more feasible.** Every dataset (`UCA`, `UCF-Crime`, `Charades-STA`, `QVHighlights`), model (`CLIP`, `SigLIP`), and evaluation script sits inside the students' direct engineering control from Day 1, with zero IRB/ethics-board wait times, zero patient-privacy liability, and zero dependence on unpaid external clinical labor.  
  - **Conditional nuance:** Computationally, Fahmid's 2D pipeline is *lighter* than decoding tens of gigabytes of H.264 surveillance video—so **if** the advisor accepts a public-core + clinician-reviewed-mapping (or fast-tracked Month-1 retrospective clinic pilot) design, Fahmid becomes equally feasible; **if** the advisor strictly demands building an original multi-hundred-patient hospital dataset from scratch before approving Fahmid's thesis, that data constraint makes Fahmid high-risk and potentially unviable within 4–6 months.
- **Which Topic Has the Stronger Potential Research Contribution — and Under What Conditions?**  
  - **Fahmid's topic holds the higher potential ceiling**, *strictly conditional* on: (1) pairing public benchmark depth (`SLAKE` + `VQA-RAD` / `ChestX-Det`, including mask-free `Track B`) with either a genuinely independent local clinical external-validation set *or* clinician-verified mappings, (2) explicitly beating or cleanly diagnosing differences against `Adapt or Calibrate?` / `HAC`-style calibrated confidence baselines, and (3) verifying clean separation from `CARE-MVLM`. Without clinical collaboration, Fahmid faces harsher reviewer skepticism on clinical significance and 2026 overlap.
  - **Nusaiba's topic offers the higher probability of delivering a complete, well-controlled empirical contribution on time**, *conditional* on avoiding generic pipeline engineering and rigorously delivering the **three-part empirical audit**: decode-inclusive matched-budget curves + rarity background normalization + empty-query abstention.
- **Biggest Unresolved Risk for Each Topic:**
  - **Fahmid:** **Zero confirmed medical institution/clinician/IRB access** paired with the risk of **2026 abstention-literature preemption (`CARE-MVLM`, `Adapt or Calibrate?`)**.
  - **Nusaiba:** **Novelty differentiation risk** against 2023–2025 coarse-to-fine / keyframe-sampling papers (`CONE`, `AKS`, `T*`, `Holmes-VAU`) combined with **video decoding/storage I/O bottlenecks** on unverified student hardware.

---

## D. Recommendations for Our Next Advisor Meeting

### 1. For My Topic (Fahmid — Medical VQA Grounding & Selective Abstention)

- **Concise Explanation of How We Will Conduct the Research:**  
  *"Sir, we strongly agree that relying solely on public benchmarks introduces institutional and scanner bias. However, creating a large original VQA-and-mask dataset from zero without pre-secured hospital contracts cannot fit safely inside a 4–6 month undergraduate timeline. Therefore, we propose a **Two-Tier Hybrid Strategy**: we use clean public datasets (`SLAKE`, `VQA-RAD`, `ChestX-Det`) to train/calibrate our lightweight encoders and mask-free region localizer (`Track B`), and we aim to collect a **focused retrospective local clinical validation cohort (60–100 de-identified single-modality scans, e.g., Chest X-rays, with 150–300 QA-region pairs verified by a collaborating radiologist/resident)** strictly to test whether public-calibrated abstention transfers reliably to real local hospital data."*
- **Realistic Data Collection Strategy:**  
  - **Primary Development/Ablation Core:** `SLAKE` (separated by CT/MRI/CXR) + `VQA-RAD` (mask-free transfer) + `ChestX-Det` (radiologist-boxed CXR reference).
  - **Original Local External Cohort (Target):** Retrospective export from 1 partnering medical college radiology department or clinic (single 2D modality: Chest X-ray preferred for zero 3D slice ambiguity), DICOM + pixel PHI scrubbed on-site per DICOM PS3.15, annotated by 1–2 residents/medical graduates under 1 supervising radiologist using standardized closed templates + bounding boxes, with 25–30% double-annotated for agreement.
  - **Pre-Approved Fallback (Month-1.5 Gate):** If clinic permission/ethics waiver does not clear by Week 6, pivot clinical involvement to **expert radiologist/doctor audit & re-annotation of uncertain question-to-region links on public benchmarks** (requires minimal clinician hours and avoids patient-data IRB bottlenecks).
- **Defensible Technical & Experimental Methodology:**  
  - Fix base candidate-answer model (`BiomedCLIP` / `PubMedCLIP` + question-only shortcut ceiling).
  - Compare `Track A` (verified masks) vs. `Track B` (train-only automatic localizer used mask-free at test time).
  - Compute smooth Gaussian blur / feathered fill sensitivity minus equal-area irrelevant-organ & random-patch controls ($s = d_R - \bar{d}_U$); fold confidence + $s$ **before** split-conformal / dev calibration.
  - Evaluate matched-coverage risk curves (`v ∈ [0.50, 1.00]`), clean vs. noise/contrast sweeps, and (if obtained) **zero-shot transfer vs. local calibration on the local clinic validation cohort**, with patient-cluster bootstrap 95% CIs.
- **Resources & Institutional Support Needed:**  
  1. Official department/advisor introductory letter to a local medical college radiology department or partner clinic.
  2. Guidance on institutional IRB / Ethics Review waiver filing for retrospective de-identified imaging.
  3. Access to 1 supervising radiologist + 1–2 residents/medical graduates (~15–25 combined hours).
  4. Gate-0 check of the RTX 5060 Ti (16 GB VRAM) desktop workstation (for optional VLM comparison; core experiments run even on lightweight GPU/CPU).
- **Questions That Require Clarification From the Advisor:**  
  1. *"Can the department/you connect us with a specific medical college radiology department or partner clinician within the next 2–3 weeks, and does our university have an expedited IRB/ethics pathway for retrospective de-identified scans?"*
  2. *"If hospital export/ethics clearance cannot be finalized by Week 6, would you approve an expert-audited public benchmark study (`SLAKE` + `VQA-RAD` + `ChestX-Det` reviewed by collaborating medical professionals) as an acceptable fallback scope?"*
  3. *"Are you satisfied with a 60–100 patient single-modality (e.g., Chest X-ray) local external-validation test cohort paired with public training data, rather than building a standalone large local training dataset?"*
  4. *"After we verify the full text of `CARE-MVLM` (`medRxiv` Sept 2026) and `Adapt or Calibrate?`, do you agree that our equal-area irrelevant-organ controls + mask-free `Track B` + local domain-shift test constitute sufficient thesis novelty?"*

---

### 2. For Nusaiba's Topic (Hierarchical Rare-Event Video Retrieval & Temporal Localization)

- **Concise Explanation of How We Will Conduct the Research:**  
  *"Sir, we will test feasibility empirically before scaling—not assume pretrained CLIP models work out of the box. Our pipeline targets **real surveillance rare-event localization (`UCA` over `UCF-Crime`)** using **budget-matched frozen vision-language search (`CLIP ViT-B/16` & `SigLIP-Base`)**, where every method receives the **exact same total decoded frame budget**. Beyond standard coarse-to-fine windowing, our thesis specifically evaluates (1) true CPU video-decoding cost vs. scoring speed, (2) within-video rarity normalization to stop static background scenes from hiding brief anomalies, and (3) a development-calibrated `No Relevant Event Found` gate for absent-event queries."*
- **Realistic Data Collection Strategy:**  
  - **Primary Dataset:** **UCA (`CVPR 2024`)** natural-language timestamped queries (`Apache 2.0` / open annotations) paired with a **stratified, video-disjoint subset of `UCF-Crime`** (400–600 real surveillance videos prioritizing longer recordings + normal footage, keeping storage bounded around `~10–15 GB` instead of `~30–103 GB` blindly, strictly academic non-commercial use).
  - **Sanity & Supplementary Checks:** `Charades-STA` (~100 short clips strictly for pipeline unit testing—never long-video validation); optional `QVHighlights` pre-extracted feature check (`~8 GB`, MIT) if timeline allows.
  - **Why No Original Rare-Event Video Filming:** Staging real crashes/assaults/falls or recording public citizens is unsafe and legally restricted; public surveillance benchmarks are the standard scientific basis here.
- **Defensible Technical & Experimental Methodology:**  
  - **Month-1 Gate-0 Decode Pilot:** Measure actual `PyAV`/`decord` keyframe seek speed, peak RAM (`16 GB` limit), disk footprint, and RTX 5060 Ti VRAM on 10 real `UCF-Crime` clips. Cache `1 fps` `512-d float16` features (`<400 MiB` even across `110.7h`!) for fast CPU/RAM search ablations while tracking raw decode time cleanly.
  - **Matched-Budget Ablation Matrix:** Compare Uniform Sparse vs. Stage-1 Coarse + Stage-2 Fine Hierarchical Search (total decoded frames $\le$ baseline), `+ Rarity Background Normalization`, `+ Simple Motion-Difference Cue`, and `+ Dev-Calibrated Absent-Event Gate` against a Dense Upper Reference (`2–4 fps`).
  - **Metrics:** `R@1`, `R@5` at `tIoU ∈ {0.3, 0.5, 0.7}`, `mIoU`, absent-event `AUROC` & `FPR@90% Recall`, decoded frames/min + separate CPU decode vs. scoring latency, stratified by event duration (`<5s`, `5–20s`, `>20s`) and lighting, with video-cluster bootstrap 95% CIs.
- **Resources & Institutional Support Needed:**  
  1. Confirmation of `40–60 GB` local SSD storage headroom (or university/lab workstation storage if available) for `UCF-Crime` subset + caches.
  2. Gate-0 access confirmation for the RTX 5060 Ti (16 GB VRAM) desktop workstation (helpful for faster initial feature extraction and optional lightweight adapter / `VadCLIP` comparison; fallback to Colab + CPU once features are cached).
  3. Zero human ethics/clinic bottlenecks required.
- **Questions That Require Clarification From the Advisor:**  
  1. *"Given `UCF-Crime`'s full archive size (~30–103 GB depending on mirror) and varying clip lengths, do you approve starting with a stratified 400–600 video subset (emphasizing the longest untrimmed clips + normal controls) and expanding only after Month-1 decode-timing checks pass?"*
  2. *"Since coarse-to-fine search (`CONE`, `AKS`, `T*`) already exists in the literature, do you agree that focusing our core contribution on **decode-inclusive matched-budget efficiency + background rarity normalization + calibrated absent-event (`No Relevant Event Found`) rejection** gives us a strong, honest undergraduate thesis scope?"*
  3. *"Would you like a lightweight Month-2/Pre-Defence pilot timing report on 20–30 real `UCF-Crime` clips (showing actual CPU decode time, VRAM usage, and baseline `R@1@tIoU=0.5`) to verify feasibility empirically before Month-3 pre-defence?"*
  4. *"Are any departmental GPU lab workstations or storage servers available as a backup if our desktop workstation access is interrupted during Month 4–5?"*

---

## Verified Source Registry (Live Checked 18 November 2026)

- **Medical VQA & Grounding:**
  - `SLAKE`: Liu et al. (ISBI 2021) — [arXiv:2102.09542](https://arxiv.org/abs/2102.09542), [med-vqa.com/slake](https://www.med-vqa.com/slake/), [HuggingFace `BoKelvin/SLAKE`](https://huggingface.co/datasets/BoKelvin/SLAKE) (642 images: 282 CT, 181 MRI, 179 X-ray; sourced from ChestX-ray8, CHAOS, MSD; CC BY 4.0 card).
  - `VQA-RAD`: Lau et al. (*Scientific Data*, 2018) — DOI `10.1038/sdata.2018.251`, [OSF `89kps`](https://osf.io/89kps/) (315 MedPix images, 3,515 QA pairs, clinical fellows; academic/non-commercial context).
  - `ChestX-Det`: Deepwise AI Lab — [GitHub](https://github.com/Deepwise-AILab/ChestX-Det-Dataset) (3,578 NIH ChestX-ray14 images, 13 classes, boxes + polygons by 3 radiologists, Apache 2.0).
  - `GEMeX` (ICCV 2025): [med-vqa.com/GEMeX](https://www.med-vqa.com/GEMeX/), [`BoKelvin/GEMeX-VQA`](https://huggingface.co/datasets/BoKelvin/GEMeX-VQA); `HEAL-MedVQA` (IJCAI 2025, DOI `10.24963/ijcai.2025/853`, [`MM-Hallu/HEAL-MedVQA`](https://huggingface.co/datasets/MM-Hallu/HEAL-MedVQA)); `MS-CXR` (ECCV 2022, [PhysioNet](https://physionet.org/content/ms-cxr/)) — all rely on credentialed PhysioNet datasets (`MIMIC-CXR` [physionet.org/content/mimic-cxr/2.1.0](https://physionet.org/content/mimic-cxr/2.1.0/) / `VinDr-CXR`), requiring ID check, CITI training, PI reference, and DUA.
  - `MedPix` ([medpix.nlm.nih.gov](https://medpix.nlm.nih.gov/)) & `TCIA` ([cancerimagingarchive.net](https://www.cancerimagingarchive.net/)) — open/de-identified imaging archives (varying collection terms; not out-of-the-box VQA).
  - Competitors/Encoders: `BiomedCLIP` (Zhang et al., *NEJM AI* 2025, DOI `10.1056/AIoa2400640`, [HF MIT](https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224)); `PubMedCLIP` (Eslami et al., Findings EACL 2023, [ACL Anthology](https://aclanthology.org/2023.findings-eacl.88/)); `Byun et al.` (*Overconfidence and Calibration in Medical VQA*, COLM 2026 / [arXiv:2604.02543](https://arxiv.org/abs/2604.02543)); `Adapt or Calibrate?` ([arXiv:2606.15910v3](https://arxiv.org/html/2606.15910v3), preprint); `BCEA` ([arXiv:2606.16667](https://arxiv.org/abs/2606.16667), preprint); `CARE-MVLM` (Qu et al., `medRxiv` Sept 2026, DOI `10.64898/2026.09.23.26363835`, unreviewed preprint).
  - Ethics / De-Identification Standards: DICOM PS3.15 Annex E & Clean Pixel Data Option; [Bangladesh Medical Research Council (BMRC)](https://bmrcbd.org/) NREC retrospective imaging clearance framework (illustrative national ethics body example).
- **Video Retrieval & Temporal Localization:**
  - `UCA` (Yuan et al., CVPR 2024): [Project Page](https://xuange923.github.io/Surveillance-Video-Understanding/), [GitHub](https://github.com/xuange923/Surveillance-Video-Understanding), [arXiv:2309.13925](https://arxiv.org/abs/2309.13925).
  - `UCF-Crime` (Sultani et al., CVPR 2018): [CRCV Project Page](https://www.crcv.ucf.edu/projects/real-world/), [Official ZIP](http://www.crcv.ucf.edu/data1/chenchen/UCF_Crimes.zip) (non-commercial academic terms; ~30–40 GB compressed archive up to ~103 GB WebDataset mirrors).
  - `Holmes-VAU / HIVAU-70k` (Zhang et al., CVPR 2025): [GitHub (MIT)](https://github.com/pipixin321/HolmesVAU), [`ppxin321/HolmesVAU-2B`](https://huggingface.co/ppxin321/HolmesVAU-2B); `XD-Violence` (Wu et al., ECCV 2020): [Project Page](https://roc-ng.github.io/XD-Violence/), [GitHub](https://github.com/Roc-Ng/XDVioDet).
  - `Moment-DETR / QVHighlights` (Lei et al., NeurIPS 2021): [GitHub (MIT)](https://github.com/jayleicn/moment_detr); `Charades-STA` (Gao et al., ICCV 2017, AllenAI terms); `LV-Haystack / T*` (Ye et al., CVPR 2025, [GitHub](https://github.com/mll-lab-nu/TStar), [arXiv:2504.02259](https://arxiv.org/abs/2504.02259)); `AKS` (Tang et al., CVPR 2025, [GitHub](https://github.com/ncTimTang/AKS), [arXiv:2502.21271](https://arxiv.org/abs/2502.21271)); `CONE` (ACL 2023); `SnAG` (CVPR 2024); `RGNet` (ECCV 2024); `FlashVTG` (WACV 2025); `VadCLIP` ([GitHub](https://github.com/nwpu-zxr/VadCLIP)); `LAVAD` ([GitHub](https://github.com/lucazanella/lavad), [arXiv:2404.01014](https://arxiv.org/abs/2404.01014)); `MEVA` ([mevadata.org](https://mevadata.org/), CC BY-4.0); `VIRAT` ([viratdata.org](https://viratdata.org/)).
  - Encoders: `openai/clip-vit-base-patch16` (MIT, 77 tokens); `google/siglip-base-patch16-224` (Apache 2.0, 64 tokens).
