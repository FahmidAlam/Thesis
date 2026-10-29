# Nusaiba — topic shortlist and faculty pitches

**Independent review: 28 October 2026.** Source: `final shortlist by team members/Nusaiba.pdf`, pages 1–5, including the alternatives under Topics 1, 4 and 5. These are possible directions for the three-person team, not projects you must complete individually.

## Part A — Quick overview

Examine **small document-edit localization** first. Its contribution needs narrowing, but it offers a clear problem, a controlled data-collection opportunity and existing reference models. Keep **task-aware denoising** as your backup if you prefer image processing and want less participant or device recruitment.

| Rank | Candidate | Original proposal | Feasibility | Score |
|---|---|---|---|---|
| 1 | Fine-Grained Localization of Digit and Text Manipulation in Smartphone-Captured Documents | Topic 1, text/digit manipulation branch | Moderate | 79/100 |
| 2 | Does a Better-Looking Restored Image Preserve the Information Needed for Computer Vision? | Topic 2, task-aware restoration | Moderate | 75/100 |

Both candidates are substantially reframed. The first drops signatures, stamps and generic print/scan classification to investigate small text edits. The second goes beyond demonstrating that a better-looking image can hurt recognition: it tests when a low-cost rule should bypass denoising.

**Evidence status:** checked sources establish the prior tasks and tools; the proposed contributions remain conditional hypotheses. No data/model archives were downloaded and no experiments were run. Hardware and collection sizes are planning assumptions. Pre-defence around Month 3 requires understanding, literature, preliminary gap, research questions, justified method and completion plan. Full data collection, training and final results need not be finished then.

## Part B — Ranked shortlist

### Candidate 1 — Fine-Grained Localization of Digit and Text Manipulation in Smartphone-Captured Documents

**Proposed narrower research framing:** Text-Size-Aware Localization of Small Document Edits Across Unseen Phones.

#### 1. Topic title and domain

**Domain:** Computer Vision, Image Processing and document forensics. **Origin:** Topic 1's first branch. Anika's Topic 5 independently overlaps; the common title and **79/100** score describe the same possible team thesis, not separate novelty claims.

#### 2. Understand the idea

Suppose the amount on a receipt changes from one number to another. We want the model to highlight that changed text, not simply label the whole page suspicious. A small edit may disappear when a full-resolution phone photo is reduced to a model's input size.

We would compare ordinary full-page processing with selected high-resolution text patches. The central question is whether choosing patches using text size works better than processing an equal number of ordinary tiles, especially on an unfamiliar phone and document layout. The final result would be a controlled experiment with exact edit masks, visual predictions and quality-versus-computation comparisons.

#### 3. What has already been done?

[Qu et al., *Towards Robust Tampered Text Detection in Document Image*, CVPR 2023](https://github.com/qcf-568/DocTamper) provides the DocTamper dataset and DTD implementation. Its current official repository describes non-commercial access by application/password and says training code is available by contacting the authors. Access and usable checkpoints must be checked; they are not confirmed local resources.

[TruFor, CVPR 2023](https://github.com/grip-unina/TruFor) is another pretrained localization reference with separate license terms. [Yi et al., *Frequency Mining Empowered by Text Aggregation*, AAAI 2026](https://ojs.aaai.org/index.php/AAAI/article/download/37122/41084) addresses fine and dispersed traces. [DocForge-Bench, March 2026 preprint](https://arxiv.org/abs/2603.01433) already evaluates pretrained methods across document datasets. Thus neither fine-grained localization nor cross-dataset comparison is new by itself.

**Potential gap:** fixed-budget selection of patches that preserve character scale under actual phone capture, tested on held-out phones and templates. The strongest competing studies are current text-aggregation and high-resolution localizers. We must check whether their selection procedures and evaluation already answer this question. The gap is preliminary, not a confirmed first.

#### 4. What could our contribution be?

Two questions keep the thesis focused:

1. Does shrinking a page hurt localization of small edits more than larger edits, after separating digital resizing from physical capture effects?
2. Can text-size-aware patch selection improve edit recall over uniform tiling at equal processing cost on an unseen phone and template?

Our hypothesis is that character-scale preservation helps before blur destroys the forensic evidence. A contribution could establish that boundary and validate a practical selection rule. If uniform tiles perform equally well, a rigorous result may show when the simpler strategy is sufficient. Just collecting more documents or showing predictable compression damage would not be enough.

#### 5. How would we do it?

**Data:** use a permitted DocTamper subset for reference evaluation and team-authored fictional receipts for controlled capture. Plan an initial 150–250 independent base documents across several templates, revising the target after a small capture trial. Keep edits limited to one digit or word with known source masks. Exclude genuine identity documents and personal financial records.

**Capture:** photograph printed authentic and edited pages with three borrowed phones if available. This minimum represents edits made before printing and photography, not every document attack. Use both labels with every phone/session and similar lighting. Align each photograph to its source page and manually inspect the transferred mask; an inaccurate mask would invalidate a localization score.

**Reference methods:** use official pretrained DTD and TruFor where permitted. Compare whole-page resizing, uniform overlapping patches and a text-size-aware rule using OCR, which locates text. OCR supplies location and character-scale estimates, never the answer mask. Count OCR overhead and use the same patch/pixel budget for competing selection rules.

**Evaluation:** group authentic pages, edits and every captured variant by base document. Hold out document-template families and one phone. Develop only on the other phones/templates, and freeze the rule and thresholds before final testing. Report phone change, template change and their combination separately. This is one-device transfer evidence, not proof of universal robustness.

Measure pixel F1 and intersection-over-union, both expressing overlap with the edit mask, plus edited-region recall at a validation-selected false-alarm budget on authentic pages. Separate tiny and larger edits; count errors by document, not as millions of independent pixels. Bootstrap original document groups for confidence intervals. Compare digital-only transformations with photographed versions so we can distinguish resizing from capture degradation.

**Minimum:** two frozen localizers, one edit family and one patch-selection comparison with checked held-out capture. **Stronger version:** train a small patch-selection module only if a simple rule has a reason to fail. **Optional extensions:** Bangla text or a second edit type. Drop stamps, signatures and a separate print/scan classifier from this thesis.

#### 6. Is it feasible for us?

**Moderate.** There is no need to train a foundation model. A proposed 512-pixel patch size and batch of one should keep inference manageable on a T4-class GPU, subject to an actual memory trial. CPU inference can support fewer images, with slower iteration; it must be timed before making a CPU-only commitment. Laptop work covers image organization, registration and cached-map analysis.

The largest effort is mask checking and capture control. A pair of photographs is not automatically a valid aligned benchmark. Public-data access and checkpoint licensing must be resolved early.

**By pre-defence:** literature comparison, specific failure mechanism, preliminary gap, questions, capture/mask protocol, access status, planned metrics and 4–6-month completion schedule. A few aligned examples or an inference demonstration would help.

**After pre-defence:** complete capture, reference runs, the selection comparison, final transfer tests, uncertainty analysis and writing. Four months needs early access and a narrow capture set; five or six permits more replication. Finished training is not a pre-defence condition.

#### 7. Main risks

- **Existing methods already solve the selection problem.** Compare current text-aggregation and high-resolution procedures, not only the older baseline. If the distinction vanishes, redesign before collection.
- **Data permissions or checkpoints are unavailable.** Check access first. Controlled fictional documents support a minimum, but external validation remains necessary for broader claims.
- **Capture destroys evidence or alignment fails.** Audit masks, mark uncertain boundary regions and separate digital from physical tests. Two phones can support a smaller case study if three are unavailable, with reduced generalization claims.

#### 8. Preliminary score

| Gap /30 | Feasibility /25 | Timeline /20 | Experimental quality /15 | Alignment /10 | Total |
|---|---|---|---|---|---|
| 20 | 20 | 17 | 12 | 10 | **79/100** |

Concrete and aligned, with moderate compute. Novelty, access and capture annotation remain material conditions. Timeline points reflect proposal readiness at Month 3 and full research in 4–6 months. **Conditional novelty.**

#### 9. Our pitch to the faculty

**A. Explain it to ourselves — about 30–45 seconds**

We would try to locate a changed digit or word in a photographed document. Models already exist for this, but a small edit can almost disappear when a large page is resized. Our experiment compares whole-page processing with ordinary tiles and text patches selected to preserve character size. We would use the same processing budget and test on another phone and layout. We want to learn whether better patch selection genuinely helps, rather than simply spending more computation.

**B. Faculty pitch — about 45–60 seconds**

Our proposed thesis investigates the localization of small text edits in phone-captured documents. We would examine whether whole-page resizing removes useful evidence and whether text-size-aware patch selection improves localization at a fixed computational budget. We would begin with established document-forensics models and controlled fictional receipts with known edited regions. Our comparisons would include uniform tiles, and we would hold out a phone and document-template families. The intended contribution is a tested explanation and mitigation of a specific resolution-related failure, subject to checking current competing methods. At pre-defence we would present the literature, preliminary gap, research questions, capture and annotation design, and evaluation plan. Main experiments and final results would follow.

**C. Likely faculty questions**

1. **Why is this different from DocTamper?** The task is established. We propose a fixed-budget text-scale comparison under phone/template transfer; recent methods may already address it, so that check comes first.
2. **How will you obtain valid data?** Apply for reference data and create fictional controlled pages. Photograph both labels under the same conditions and check the aligned edit masks manually. We have not collected these data yet.
3. **What do you need to show at pre-defence?** The organized literature, defensible preliminary gap, focused questions, justified method, data/access plan, limitations and completion schedule. A small pilot helps, but the full detector need not be complete.

### Candidate 2 — Does a Better-Looking Restored Image Preserve the Information Needed for Computer Vision?

**Proposed narrower research framing:** When Should Denoising Be Skipped to Preserve Object Detection?.

#### 1. Topic title and domain

**Domain:** Image Processing with downstream Computer Vision. **Origin:** Topic 2. Reframing: focus on denoising and bypass decisions; general blur restoration and end-to-end retraining are optional, not parallel thesis objectives.

#### 2. Understand the idea

A denoiser may make a noisy street image smoother while also removing details of a small object. We would test whether a cheap rule can choose between the noisy image and its denoised version before object detection. The final experiment would compare detection quality and processing cost across different noise strengths and object sizes.

The point is not to prove that visual quality and detection differ—that is already known. It is to investigate whether a small decision rule transfers to unfamiliar noise conditions and another detector without needing a clean image during use.

#### 3. What has already been done?

[Zhang et al.'s DPIR/DRUNet author repository](https://github.com/cszn/DPIR) provides a pretrained Gaussian denoising route under an MIT repository license. This is a tool, not evidence that denoising will help detection.

[*Exploiting Diffusion Prior for Task-driven Image Restoration*, ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/papers/Kim_Exploiting_Diffusion_Prior_for_Task-driven_Image_Restoration_ICCV_2025_paper.pdf) is directly relevant competition to generic task-driven restoration. Its official indexed paper text was located, but direct full-text retrieval returned an access error; detailed method coverage remains to be checked.

[*Restore What Matters*, September 2026 preprint](https://arxiv.org/abs/2609.13791) describes joint restoration/recognition and a gate that bypasses clean inputs in a different recognition setting. This makes even “skip unnecessary restoration” an established idea. We checked its abstract; full experimental details remain unverified.

**Potential gap:** whether an inexpensive, image-statistics-based bypass decision preserves small-object detection across noise levels and detectors at matched cost. This is narrower than the original proposal, but novelty confidence remains modest. The 2026 gating work and the 2025 task-driven method are the strongest threats; if they already establish an equivalent transferable selector, this version needs redesign.

#### 4. What could our contribution be?

Ask when denoising helps or harms detection by object size, and whether a selector learned on one detector/noise range improves the detection-versus-cost trade-off on another.

The hypothesis is that restoration benefit depends on noise and remaining detail, not noise strength alone. We would test a small selector using estimated noise and edge detail against a simple noise-only threshold. A useful result would show either transferable benefit or a reproducible reason that the stronger selector adds no value.

This is not a claim to invent a denoiser. The contribution must be a differentiated decision procedure or empirical mechanism beyond an expected quality/performance mismatch.

#### 5. How would we do it?

Use a fixed **COCO validation subset**, initially around 500–1,000 independent images as a planning size, with existing object boxes. [The official COCO site](https://cocodataset.org/) provides the source route. Confirm download, annotation terms and underlying image rights before ingestion or redistribution; do not equate code licenses with image ownership.

Add controlled Gaussian noise to each clean source after splitting. This provides a known clean reference and unchanged object boxes. It is a controlled noise study, not an exact simulation of every phone sensor. Do not use SIDD clean/noisy images with unrelated COCO object labels; their labels do not align.

Compare unprocessed noisy images, a simple classical denoiser, pretrained DRUNet, a noise-threshold bypass rule and the proposed small selector. A [pretrained Torchvision MobileNet Faster R-CNN](https://docs.pytorch.org/vision/main/_modules/torchvision/models/detection/faster_rcnn.html) is a possible first detector. Freeze detector and denoiser weights. Learn the selector only from development images, where boxes can establish which branch helped. At test time it sees only noisy-image statistics, not clean images, boxes or an oracle answer.

Keep all noise realizations of each source in the same split. Reserve a noise range and source-image set for testing; use a second pretrained detector to test transfer. If official validation images are divided for selector development, clearly disclose that custom division and never call the resulting score the official COCO benchmark score.

Measure detection average precision, which summarizes correct object localization/ranking, including small-object performance; add runtime and denoiser usage. Report PSNR and SSIM, which compare pixels/structure with the known clean reference, as secondary diagnostics. They do not establish detector quality. Repeat noise draws, and bootstrap original image groups for uncertainty. Measure actual CPU/GPU latency, including the selector; do not treat skipping as an energy saving without energy measurements.

**Minimum:** Gaussian noise, one frozen denoiser, two frozen detectors and one small selector comparison. **Stronger:** spatially varying noise or a rights-checked real-noise set with suitable object annotations. **Optional:** blur as a separately labelled extension. No diffusion training or microcontroller work is needed.

#### 6. Is it feasible for us?

**Moderate.** Data annotation is light, since controlled noise retains existing boxes. The workload is inference, fair splits and selector analysis. Use batch-one processing, a capped image side length that preserves aspect ratio, and cached predictions on a T4. A laptop CPU supports classical baselines and a smaller neural subset; full study speed must be measured. Rescale boxes correctly if image dimensions change, and keep the detector's preprocessing identical across branches.

**Pre-defence:** review task-driven/gated restoration, establish a distinct question, explain paired data, selector inputs, reference methods and metrics. Dataset access or a small denoising example helps but is not required as completed research.

**After pre-defence:** implement the selector, evaluate held-out noise and detector transfer, analyze object sizes and write. Four months is plausible if access works and scope stays narrow; six months allows a stronger real-data extension.

#### 7. Main risks

- **The proposed selector is already known or adds nothing beyond noise estimation.** Compare the closest gating work and a simple threshold; redesign if no meaningful question remains.
- **Synthetic noise does not support real-world claims.** State the controlled scope; add real noise only with compatible detection labels.
- **The selector overfits one detector or spends more than it saves.** Hold out a detector, count all inference costs and compare at matched budgets. A clean-image oracle is an upper bound, never a deployable method.

#### 8. Preliminary score

| Gap /30 | Feasibility /25 | Timeline /20 | Experimental quality /15 | Alignment /10 | Total |
|---|---|---|---|---|---|
| 16 | 21 | 17 | 11 | 10 | **75/100** |

Good execution prospects and direct IP alignment, but broad novelty is weak and the narrower gap is unconfirmed. The timeline allows a literature-based proposal by Month 3 and completed controlled experiments within 4–6 months.

#### 9. Our pitch to the faculty

**A. Explain it to ourselves — about 30–45 seconds**

We would investigate whether cleaning a noisy image helps an object detector, and when it is better to leave the image alone. Existing research already studies that general issue. Our narrower experiment tests a cheap rule using noise and edge information to decide whether to denoise. We would compare it with always denoising, never denoising and a simple noise threshold. The key test is whether the rule still helps on another noise range and another detector.

**B. Faculty pitch — about 45–60 seconds**

Our proposed image-processing study asks when denoising should be bypassed to preserve object detection. We would use images with existing object boxes, add controlled noise, and compare unprocessed inputs, classical filtering and a pretrained denoiser. We would then test a small selector using noise and image-detail estimates, against a simple noise threshold. Detector and denoiser weights would remain fixed, with separate images for selector development and final testing. We would examine small objects, unseen noise strengths, detector transfer and actual computational cost. Because task-driven restoration and bypass gates already exist, our first step is to verify the narrower contribution. At pre-defence we would present this literature comparison and justified protocol; full evaluation would follow.

**C. Likely faculty questions**

1. **Isn't the restoration-versus-recognition trade-off known?** Yes. Only a differentiated, transferable decision rule or mechanism would justify this thesis; showing the familiar trade-off alone would not.
2. **Where will paired images and labels come from?** We add controlled noise to images already carrying object boxes. Each noisy and restored image keeps the same underlying boxes, unlike mixing unrelated datasets.
3. **Can you finish without training a large model?** Yes, the proposed minimum uses frozen models and a small selector. We still need an access/runtime trial. Pre-defence presents the evidence and plan, not a finished restoration system.

## Part C — Personal recommendation

Prioritize **Candidate 1**, subject to a concrete distinction from existing text-aggregation/localization methods and a workable capture/annotation pilot. It ranks above restoration because its small-edit and fixed-budget question has a clearer physical mechanism, while generic restoration gating already has strong overlap.

**Candidate 2 is the best backup** if the team prefers public-data experiments with less capture work. Before commitment, inspect the full 2025/2026 restoration methods and test whether the cheap rule has a research question left to answer.

Your other ideas are not automatically infeasible. Topic 1's print/scan branch needs labels separating benign recapture from actual edits; printing alone is not forgery. Topic 3's occluded gestures needs a contribution beyond the expected benefit of occlusion augmentation. Topic 4's instance retrieval asks an established descriptor-comparison question; its defect-retrieval alternative is more interesting but needs compatible defect labels and material-transfer controls. Topic 5's rare-event video retrieval could become worthwhile with a nontrivial frame-budget policy, but annotation and temporal evaluation add work. Topic 6's iris study requires careful biometric splits and segmentation, with a crowded quality-filtering question. Topic 7's accessible currency recognizer needs a scientific hypothesis beyond building the application. Two focused options are stronger than padding this shortlist.


## Supervisor-background review: how to read the assessment

The following table separates **our interpretation** of fit, gap, contribution and feasibility. The publication facts and verification limits are documented in [the overall file, Section H](OVERALL_TEAM_COMPARISON_AND_RECOMMENDATION.md#h-supervisor-background-verified-evidence-and-limits). "Adjacent" means transferable experience, not a verified publication on this exact problem. No entry predicts approval or publication. The original numerical scores measure broad domain alignment and planning judgements; their alignment points are **not** a measurement of the supervisor's specialist expertise. Small score differences should not decide the thesis.

The table covers every original submission, including alternatives that were not retained as detailed candidates. Titles below follow the originals; the narrower titles in the detailed profiles are proposed research framings. All feasible versions assume free Colab or CPU, small models or frozen features, no paid API, and one main experiment. At Month 3, present the closest literature, remaining gap, controls, data permissions and a credible completion plan; a small access/runtime pilot is useful. No runtime or successful baseline is claimed here.

| Original topic | Supervisor alignment and closest work | Evidence-supported gap | Meaningful contribution / publication potential | Practical 4-6-month assessment |
|---|---|---|---|---|
| Fine-Grained Localization of Digit and Text Manipulation in Smartphone-Captured Documents | Adjacent CV/IP and local-image collection: RiceLeafBD/TeaLeafBD; no verified document-forensics paper. | Conditional: small-text/localization competitors already exist. | Matched-cost patch selection, small-edit recall and unseen-phone/template tests could contribute. | Moderate with permission, checkpoints and reliable masks. Retained first option. |
| Cross-device detection of print-and-scan manipulation in documents | Adjacent image classification; no verified print/scan-forensics paper. | Unresolved: recapture changes are not themselves evidence of editing. | Separate benign recapture from manipulation, then test transfer across capture devices. | Moderate to challenging: paired printing/scanning and valid labels add collection work. Keep separate from the retained edit-localization experiment. |
| Does a Better-Looking Restored Image Preserve the Information Needed for Computer Vision? | Adjacent IP/CV; RiceLeafBD and brain MRI classification supply downstream-task experience, not verified restoration expertise. | Conditional, modest: task-driven restoration and selective bypass already exist. | Test a cheap decision rule across corruption conditions and detectors, including small-object failures. | Moderate and comparatively predictable with labelled public images and frozen denoiser/detector. Retained second option. Original proposed framing: Task-Aware Image Restoration: Measuring the Trade-Off Between Perceptual Quality and Downstream Visual Recognition. |
| Robust Hand Gesture Recognition Under Partial Occlusion | Adjacent recognition work, especially facial comparisons; no verified gesture/occlusion study. | Conditional: HaGRID and MuViH limit claims that occlusion or multiview gestures are new. | A controlled real-versus-synthetic occlusion transfer question could help; routine augmentation is insufficient. | Moderate with a small subject-disjoint subset; full datasets and additional collection may be costly. |
| Robust Instance-Level Image Retrieval Under Viewpoint and Lighting Changes | Adjacent visual representation experience; no verified retrieval publication. | Weak broad formulation: viewpoint/lighting robustness is a standard retrieval problem. | Needs a specific failure mechanism beyond comparing pretrained descriptors. | Manageable compute with frozen features; finding a defensible difference is the larger obstacle. |
| Fine-Grained Image Retrieval for Small Surface Defects | Adjacent local-image classification through RiceLeafBD/TeaLeafBD; leaf disease labels are not industrial defect similarity labels. | Conditional: defect retrieval is established; cross-material transfer is a proposed narrower framing, not the original title or a verified new gap. | Test whether rankings follow defect shape rather than material, using expert-checked relevance labels and material-held-out evaluation. | Moderate only if compatible labels can be built cheaply; otherwise label design consumes the project. |
| Video Retrieval for Rare Events in Long, Untrimmed Videos | SarcasmSense offers adjacent audiovisual work; it does not establish rare-event temporal retrieval expertise. | Conditional: adaptive keyframes and temporal retrieval have close competitors. | Compare a distinct fixed-frame-budget policy on genuinely rare events and temporal recall. | Challenging: event definitions, long videos, rights and repeated temporal evaluation; cached features can reduce compute. |
| Robust Video Retrieval Under Motion Blur and Poor Lighting | Adjacent audiovisual learning through SarcasmSense. | Weak as a generic robustness benchmark; requires a particular transferable failure and intervention. | A corruption-specific retrieval study could help if it improves over simple frame/quality selection. | Moderate to challenging with cached features; synthetic degradation alone limits real-world conclusions. |
| Iris Recognition under Image-Quality Degradation | Facial-recognition comparison is adjacent biometric experience; iris segmentation/recognition is a different specialization. | Conditional and crowded: quality selection is established. | A tightly defined transfer failure with identity-disjoint, session-aware tests might contribute. | Moderate if suitable public data and licences are available; biometric identity leakage and segmentation need care. |
| Currency and banknote recognition for visually impaired users, on-device | Adjacent classifier comparison and local-data collection; no verified banknote paper by the supervisor. | Weak as an app/classifier; potentially stronger as physical-note/device transfer and safe refusal under occlusion or unfamiliar designs. | A tested accuracy/refusal/latency trade-off could contribute. Accessibility benefit needs user evidence before claiming usability. | Moderate on one available phone, conditional on note/device IDs and field images; no paid API needed. See banknote check below. |

### Banknote check: useful resource, incomplete field test

[BanglaTaka, Data in Brief 2025](https://doi.org/10.1016/j.dib.2025.111853) and its [CC BY 4.0 dataset](https://data.mendeley.com/datasets/3cv2sypkkh/1) verify 5,073 images across nine denominations, collected with multiple phones. They are not publications by our supervisor. The article describes background removal and rejection of substantially blurred, incomplete or strongly obscured views. Thus multi-phone collection does not establish successful recognition under those failures, and random image splits cannot establish transfer between physical notes or devices. Dataset archives and physical-note/device identifiers were not inspected.

A plausible hypothesis is that a small quality/refusal rule lowers confident denomination errors on unseen physical notes and another phone at an acceptable coverage and latency cost. Compare it with calibrated classifier confidence, not just an always-answering CNN. Split repeated views of each physical note together; fix thresholds on development data. Measure errors among accepted predictions, refusal coverage and latency on an available phone. New designs require explicit current-series coverage checks. Do not confuse denomination recognition with counterfeit detection: the labels here do not support authentication. These steps define a possible study, not a verified untouched gap. Existing accessible currency readers such as [iNote, author-hosted paper](https://ashikur.buet.ac.bd/myPublication/iNote.pdf), also mean voice output and portability alone are not contributions. User testing would be required to substantiate usability claims.

### Defect retrieval: the label problem comes before the model

Cross-material transfer is a proposed narrowing of **Fine-Grained Image Retrieval for Small Surface Defects**. Existing [surface-defect retrieval with PicSOM](https://www.researchgate.net/publication/228728682_Content-based_retrieval_of_surface_defect_images_with_PicSOM) already defeats a broad first-retrieval claim. [MVTec AD](https://www.mvtec.com/research-teaching/datasets/mvtec-ad) supplies anomaly masks under CC BY-NC-SA 4.0, but its category-specific defects are not automatically equivalent similarity labels across materials. [DefectAtlas20, Data in Brief 2026](https://doi.org/10.1016/j.dib.2026.113215) offers another material/damage resource, not a ready-made fine-grained cross-material relevance benchmark.

Start with a small expert-checked relevance set: for example, specify when a scratch on one material should match a scratch on another, and when shape, scale or function makes that comparison invalid. Hold out materials, keep originating objects/images together and compare whole-image with defect-crop frozen features at a fixed retrieval budget. Test whether crop/context control reduces material-based false matches. Annotation agreement and failure cases matter as much as recall at a chosen rank. If consistent relevance cannot be defined quickly, restoration is the safer of these two choices. The supervisor's local-image datasets show adjacent collection experience, not demonstrated expertise in industrial defect retrieval.
