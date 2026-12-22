# Three approved thesis proposals: advisor submission

**Students:** Anika, Fahmid and Nusaiba  
**Prepared:** 31 October 2026 *(updated 18 November 2026 with advisor-approved replacement for Nusaiba)*  
**Planned duration:** approximately 4–6 months  
**Status:** Research-informed proposals for advisor discussion. No experiments or performance improvements are claimed as completed.

The three directions remain separate and retain their approved titles and central questions. This document summarizes the complete individual proposals:

| Student | Approved title | Detailed proposal |
|---|---|---|
| Anika | **Can AI Explain Which Pixels Make a Photograph Suspicious?** | [Complete proposal](ANIKA_IMAGE_MANIPULATION_LOCALIZATION_DETAILS.md) |
| Fahmid | **Spatial Grounding and Selective Abstention for Medical Visual Question Answering** | [Complete proposal](FAHMID_MEDICAL_VQA_GROUNDING_DETAILS.md) |
| Nusaiba | **An Efficient Query-Guided Hierarchical Framework for Rare Event Retrieval and Temporal Localization in Long, Untrimmed Videos** | [Complete proposal](NUSAIBA_RARE_EVENT_VIDEO_RETRIEVAL_DETAILS.md) |

## 1. Anika — Can AI Explain Which Pixels Make a Photograph Suspicious?

### Motivation

A detector can classify an edited image correctly while highlighting the wrong area. A spatial map therefore needs evaluation against the edited region, separately from the image-level verdict. Compression/resizing tests already exist in TruFor and IMDL-BenCo; FakeShield also establishes explanation-producing forgery detection. The proposed value is a bounded investigation of **map correctness versus transformation stability**, not a claim that localization, robustness or explainability is a new task. [TruFor](https://openaccess.thecvf.com/content/CVPR2023/papers/Guillaro_TruFor_Leveraging_All-Round_Clues_for_Trustworthy_Image_Forgery_Detection_and_CVPR_2023_paper.pdf), [IMDL-BenCo](https://proceedings.neurips.cc/paper_files/paper/2024/hash/f280a398c243b5fdaa09f57ece880fc9-Abstract-Datasets_and_Benchmarks_Track.html), [FakeShield](https://proceedings.iclr.cc/paper_files/paper/2025/hash/4d4e0ab9d8ff180bf5b95c258842d16e-Abstract-Conference.html).

### Three specific objectives

1. **Establish a checked spatial evaluation set:** audit rights, mask meaning, source overlap and model exposure; completion is a reproducible manifest with verified image-mask pairs.
2. **Measure localization separately from detection:** compare a primary pretrained spatial model and a viable complementary baseline using IoU/Dice and pixel metrics, with a separate image-level table.
3. **Test whether stable maps remain correct:** compare clean/transformed maps and a smoothing control; completion is paired correctness/stability analysis and documented failures.

### Sample and expected outcome

One sample is an image with its authentic/manipulated label and a checked spatial annotation where applicable. Columbia **Uncompressed** has 183 authentic and 180 spliced images, but its colored camera-origin/edge labels need an audited conversion; authentic-image “suspicious boundaries” are not true edits. Its terms allow non-commercial research with acknowledgment. CASIA v2 masks are a later revised resource with unresolved underlying rights and likely training exposure for selected checkpoints, so CASIA is not automatically an independent test set. [Columbia documentation](https://www.ee.columbia.edu/ln/dvmm/downloads/authsplcuncmp/), [Terms](https://www.ee.columbia.edu/ln/dvmm/downloads/authsplcuncmp/dlform.html), [CASIA mask resource](https://github.com/namtpham/casia2groundtruth).

A proposed supplement uses approximately 60 self-created source scenes, originals and one saved-mask spliced derivative each, with about 20 development and 40 test source groups. These are planned counts. Outputs are numerical spatial maps, binary masks and image scores; the outcome is evidence about failures and transformation sensitivity, not promised accuracy.

### Short procedure / workflow

Review the incremental gap → clear dataset rights and mask meaning → select executable TruFor inference and optional CAT-Net v2 → freeze source groups and thresholds → test eight clean/JPEG/resize conditions → compare ground-truth overlap, map stability and authentic false alarms → analyze paired source-group uncertainty and visual errors.

The detailed proposal specifies JPEG qualities 90/70/50, resize factors 0.75/0.5 and two resize-plus-JPEG-70 combinations, plus clean. All variants remain with their source. IoU measures region overlap; Dice balances missed and excess marked pixels; pixel AUROC measures ranking without a fixed threshold. Stable-but-wrong maps and a blurred-map control prevent equating smoothness with explanatory quality. No causal faithfulness claim follows from overlap alone.

### Expected output

An evaluation pipeline, permitted source/mask manifests, separate detection/localization/stability results, error visualizations, reproducible artifacts and a thesis. New model training and publication are optional outcomes, not requirements.

### Societal impact

The study may help verification researchers identify misleading region displays. It cannot prove that an image is authentic or fake in every setting, establish an editor's intent, or provide legal evidence by itself.

### Applications

Direct uses are spatial-model assessment and research/teaching demonstrations. Newsroom or forensic-review assistance requires broader validation and human oversight.

### Research question, contribution and advisor decision

**Approved question:** How accurately do AI explanation/localization maps identify the true manipulated region, and how robust are these explanations after realistic image transformations?

The hypothesis is that transformation agreement can remain high despite poor true-region overlap, and can diverge from image-level detection behavior. A useful contribution would be a reproducible failure pattern under fixed thresholds and checked source/mask handling. The gap remains **incremental and conditional**: the advisor should confirm that this analysis goes sufficiently beyond existing robustness benchmarks and recent explanation models such as ManipShield. [October 2026 preprint](https://arxiv.org/abs/2511.14259v4).

## 2. Fahmid — Spatial Grounding and Selective Abstention for Medical Visual Question Answering

### Motivation

A medical VQA answer may be plausible without adequate visual support. “Abstention” means refusing to answer; “coverage” is the fraction answered, and “selective risk” is error among accepted answers. The project asks whether relevant-region sensitivity improves refusal decisions beyond confidence on a fixed answer model. Recent confidence and grounded-VQA studies already address substantial parts of this problem. [Adapt or Calibrate?, v3](https://arxiv.org/html/2606.15910v3), [GEMeX](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_GEMeX_A_Large-Scale_Groundable_and_Explainable_Medical_VQA_Benchmark_for_ICCV_2025_paper.html).

### Three specific objectives

1. **Establish a checked one-modality sample:** select closed-answer, visually answerable questions and reviewed relevant regions; completion is an eligibility/annotation/split record with exclusions.
2. **Establish answer and confidence baselines:** compare question-only and frozen image/text features with a small answer head; completion includes accuracy and risk-coverage curves.
3. **Test region consistency beyond confidence:** compare equally tuned refusal rules at matched coverage, then under controlled noise/contrast; completion is paired error analysis with regional controls and uncertainty.

### Sample and expected outcome

One sample contains an image, question, closed answer and a checked evidence region. The proposed primary sample is SLAKE's **axial CT** subset; its paper reports 282 CT images within 642 images and 14,028 bilingual QAs overall. The eligible English/closed/groundable count is unknown until filtering. The author-linked release card declares CC BY 4.0, but upstream image reuse and patient/source metadata still need checking. Masks/boxes are not automatically question-specific evidence. [SLAKE paper](https://arxiv.org/pdf/2102.09542), [Release](https://www.med-vqa.com/slake/), [License card](https://huggingface.co/datasets/BoKelvin/SLAKE/raw/main/README.md).

Use approximately 60/20/20 percent patient/source groups for training, development/calibration and testing where metadata permits; always group all questions and variants of one image. The development portion must support separate selector fitting/threshold calibration, or a simpler prespecified rule is needed. VQA-RAD is a secondary answer benchmark, with original-host rights/counts unresolved in this session. GEMeX is a justified optional chest-X-ray track with question-linked regions, but underlying MIMIC-CXR images have credentialed access and data-use conditions; it is not combined with CT in the minimum study. [VQA-RAD official access](https://osf.io/89kps/), [MIMIC-CXR access](https://physionet.org/content/mimic-cxr/2.1.0/).

Outputs are answers, confidence and region scores, accept/refuse decisions and accepted-error curves. The minimum experiment is **checked-region-assisted**, not autonomous grounding. Qualified review is required for uncertain mappings; if this cannot be obtained, the full grounding comparison is blocked rather than replaced with guessed labels.

### Short procedure / workflow

Review closest work → obtain permitted data → review question-region links → form leakage-safe groups → fit question-only and frozen BiomedCLIP/small-head baselines → freeze the answer model → compare confidence and region selectors → evaluate noise/contrast → analyze uncertainty and failures.

The region score contrasts the original predicted-answer probability drop under relevant-region perturbation with equal-area irrelevant/random controls. Add geometry-only and image-replacement controls to detect shortcuts. The primary retrospective test accepts exactly the same number of highest-ranked cases per selector, without using test correctness to rank them. A separate calibration-threshold test freezes thresholds before testing and reports actual coverage. Neither procedure is claimed to certify clinical safety.

Proposed conditions are clean, Gaussian display-noise standard deviations 0.01/0.03, and contrast factors 0.8/0.6, with clipping and answerability review. These are synthetic display-image tests, not validated scanner-noise models. BiomedCLIP is an available feature encoder, not a ready-to-use medical VQA diagnosis system. [Official model card](https://huggingface.co/microsoft/BiomedCLIP-PubMedBERT_256-vit_base_patch16_224).

### Expected output

A permitted reviewed subset, small answer baselines, refusal rules, clean/degraded risk-coverage comparisons, error analysis, reproducible code and a thesis. Negative or inconclusive added-value results are legitimate. Large-VLM fine-tuning is optional.

### Societal impact

The study concerns reliable uncertainty reporting and when image-question systems should decline an answer. It does not validate clinical triage, diagnosis or patient-facing use. A lower benchmark error rate does not prove patient safety.

### Applications

Direct uses are offline model-reliability assessment and research into refusal decisions. Clinician-supervised interfaces or educational tools require additional validation; autonomous diagnosis is outside scope.

### Research question, contribution and advisor decision

**Approved question:** At matched answer coverage, does a region-consistency refusal rule reduce answer errors more than confidence alone? Does this advantage persist under controlled noise or contrast changes?

The primary hypothesis is lower accepted-answer error for confidence-plus-region information at proposed coverage 0.75, with full curves over 0.50–1.00 and mild-degradation comparisons. This operating point is experimental, not clinical. The potential contribution is a controlled fixed-answer comparison with checked regions, equal label budgets and region controls.

**Important overlap:** the September 2026 CARE-MVLM preprint explicitly combines counterfactual abstention and region-grounded mammography evidence. Its public abstract was found, but full text was inaccessible; it is a collision alert, not accepted performance evidence. The advisor must approve a defensible incremental distinction and the assisted-region design before novelty is claimed. [Preprint record](https://doi.org/10.64898/2026.09.23.26363835).

## 3. Nusaiba — An Efficient Query-Guided Hierarchical Framework for Rare Event Retrieval and Temporal Localization in Long, Untrimmed Videos

### Motivation

Long surveillance, road-monitoring, and workplace recordings contain hours of routine motion where brief anomalies or safety incidents last only seconds. Dense frame-by-frame processing over long recordings is costly on student hardware, whereas uniform sparse subsampling risks skipping fleeting events. Both long-video temporal grounding (`CONE`, `SnAG`, `RGNet`, `FlashVTG`) and vision-language anomaly detection (`VadCLIP`, `UCA`, `LAVAD`, `AKS`, `T*`, `Holmes-VAU`) already demonstrate coarse-to-fine and language-guided search. The proposed value here is a **budget-matched compute-accuracy analysis** pairing lightweight query-guided hierarchical search with **rarity-aware background normalization** and **calibrated absent-event (no-match) rejection** on real surveillance recordings (`UCA` over `UCF-Crime`). [LAVAD / VLM Anomaly, CVPR 2024](https://arxiv.org/abs/2404.01014), [SnAG, CVPR 2024](https://arxiv.org/abs/2404.02257), [AKS, CVPR 2025](https://arxiv.org/abs/2502.21271).

### Three specific objectives

1. **Establish leakage-free long-video & negative-query splits:** audit `UCA`/`UCF-Crime` and supplementary clips (`Charades-STA` sanity check) rights and video-disjoint splits; completion includes verified split manifests with positive and absent-event queries.
2. **Measure the efficiency–localization frontier fairly:** compare uniform sparse sampling (`CLIP ViT-B/16`, `SigLIP-Base`) against query-guided coarse-to-fine interval selection under identical frame caps; completion reports `R@K@tIoU`, `mIoU`, and decoded-frame latency.
3. **Evaluate rarity normalization and no-match abstention:** test background-normalized scoring and a dev-calibrated rejection gate on queries absent from the video; completion reports empty-query `AUROC`, false alarms at fixed recall, and failure modes under low light/occlusion.

### Sample and expected outcome

Primary long-video rare-event candidate: **UCA (`UCF-Crime Annotation`, CVPR 2024)** layered over **UCF-Crime** (`1,854` videos spanning `110.7` hours and `23,542` descriptive queries with exact temporal boundaries; Apache 2.0 annotations over academic non-commercial CRCV source videos, where full raw archive is ~`27–30 GB`). Because `UCF-Crime` video downloads are large, Month-1 feasibility checks verify streaming/subsampled subsets or pre-extracted frame caching. `Charades-STA` (~`30s` clips, ~`6–7 GB`, academic non-commercial) serves solely for rapid pipeline sanity verification rather than hour-scale validation. Multiple queries on the same recording remain strictly grouped in one split, paired with negative distractor queries where the event never occurs.

Outputs are ranked `[t_start, t_end]` timestamps or **"No Relevant Event Found"** abstentions, matched-budget `R@1`/`R@5` at `tIoU = 0.3/0.5/0.7`, `mIoU`, empty-query rejection scores, and decoding vs. encoding wall times. The outcome is empirical clarity on compute savings and rare-event failure boundaries rather than a guaranteed state-of-the-art benchmark score.

### Short procedure / workflow

Differentiate from 2023–2025 comparators → inspect `UCA`/`UCF-Crime` terms and storage → form video-disjoint splits with negative absent-event queries → run frozen `CLIP`/`SigLIP` uniform baselines → add Stage-1 coarse proposal + Stage-2 fine boundary search at matched frame caps → apply rarity-aware background normalization → freeze dev-calibrated no-match gate → profile latency/decode time and cluster errors.

### Expected output

Video-disjoint manifests, reproducible frozen `CLIP`/`SigLIP` hierarchical retrieval and abstention code, matched-budget efficiency-accuracy curves, error breakdowns (duration, low lighting, occlusion), and a thesis. New heavy VLM training or publication is not guaranteed.

### Societal impact

Helps human reviewers scan long monitoring footage with lower manual fatigue and compute footprint while explicitly suppressing bogus matches on routine normal video. Automated outputs are assisted investigative triage reviewed by qualified humans under privacy and governance policies, never autonomous enforcement.

### Applications

Direct uses are offline archive search, compute-budget benchmarking, and empty-query false-alarm auditing. Real-time road hazard or surveillance alerting requires independent latency, privacy, and false-alarm certification beyond public academic footage.

### Research question, contribution and advisor decision

**Approved question:** How can an efficient vision-language retrieval framework identify and accurately localize rare events in long, untrimmed videos using natural-language queries?

The primary hypothesis is that at identical frame budgets per video-minute, two-stage query-guided hierarchical localization with background rarity normalization and dev-calibrated abstention improves `R@1@tIoU=0.5` and suppresses absent-event false alarms over uniform sampling. Because `CONE`, `RGNet`, `SnAG`, `FlashVTG`, `AKS`, and `T*` already cover hierarchical search and `UCA`/`Holmes-VAU` already establish surveillance text benchmarks, the advisor should confirm that the combined **matched-budget rarity + absent-event abstention comparison** offers an appropriate incremental undergraduate scope.

## 4. Scope, resources and feasibility comparison

The [hardware profile](../shared/HARDWARE_PROFILE.md) records the additional **Ryzen 7 7700, RTX 5060 Ti (16 GB VRAM, user-confirmed), and 16 GB system RAM** desktop. Free storage, CUDA/framework compatibility, and regular/extended access remain unverified. Fahmid's personal development computer is separately unspecified. Free Colab is a fallback with variable allocation; no paid API or hosted model is essential.

| Project | Minimum viable experiment | Conditional stronger desktop setup | Principal unresolved resource | Planning storage, not measured |
|---|---|---|---|---|
| Anika | One executable pretrained spatial model; checked masks; correctness/stability controls | Second localizer, more sources and native-resolution inference | Mask meaning/rights, checkpoint exposure and compatibility | About 10–20 GB initially; increase if retaining all float maps, which can exceed 12 GiB in the example grid |
| Fahmid | Checked-region-assisted feature answer model and simple refusal comparison | More reviewed data, repeated heads and perturbation sensitivity | Qualified review, sufficient independent cases and exact overlap with recent work | About 5–15 GB for filtered data/checkpoint/outputs; full MIMIC/GEMeX not required |
| Nusaiba | Sparse frozen `CLIP`/`SigLIP` baselines + 2-stage coarse-to-fine search, rarity score & no-match gate on scoped `UCA` (`UCF-Crime`) subset | Dense cached embeddings (`1–4 fps`), Stage-2 temporal regressor/adapter on verified RTX 5060 Ti, plus `VadCLIP`/`FlashVTG` comparators | `UCF-Crime` storage/decoding budget, camera-disjoint splitting, and absent-event trial construction | About 5–15 GB for scoped subset/cached `float16` frame vectors (~`390 MiB` at `1 fps` across `110.7h`); full `UCF-Crime` archive is ~`27–30 GB` |

These are provisional disk reservations, not verified hardware requirements. Begin batch-size-1 inference, stream data, save compact outputs and measure peak RAM/VRAM and wall time. Frozen backbones avoid full training but do not remove repeated-inference or video-decoding costs. If GPU access fails, reduce breadth and use CPU/cached features or available cloud sessions. A missing expert, valid mask or permissible dataset cannot be replaced by extra compute.

## 5. Shared 4–6-month timeline

| Period | Shared milestone | Topic-specific emphasis |
|---|---|---|
| Month 1 | Closest-literature review, gap/counterevidence and access checks | Anika: masks/exposure; Fahmid: reviewer/overlap; Nusaiba: `UCA`/`UCF-Crime` access, storage & decode-timing pilot |
| Month 2 | Final objectives, splits, metrics, controls and resource plan; optional small pilot | Confirm model outputs, eligible region pairs, or video-disjoint splits + negative query design |
| Around Month 3: pre-defence | Literature synthesis, problem/gap, questions/objectives, methodology, data/resource feasibility and implementation schedule | Show pilot evidence only if actually obtained; final implementation/training/results are not mandatory |
| Month 4 | Complete core data preparation and implementation; write throughout | Minimum baselines and primary matched-budget comparisons |
| Month 5 | Controlled-condition tests, ablations, uncertainty and errors | Add optional methods/adapters only after the core question is answered |
| Month 6 | Interpretation, reproducibility, thesis revision and final presentation | Scope conclusions to the actual evidence |

A four-month version must have the minimal protocol and practical access ready around pre-defence, then complete a smaller core study and writing in Month 4. It excludes optional adaptation, large raw multi-benchmark archives and extra heavy backbones. Projects remain individual; shared standards or GPU scheduling do not turn them into a combined thesis.

## 6. Shared research standards and decisions requested

Use original papers and official releases; distinguish peer-reviewed work, audited preprints and inaccessible leads. Record dataset/model versions and licenses. Keep test labels out of model/threshold selection; preserve all derivatives within source/video groups. Use group-aware paired uncertainty rather than counting pixels, repeated QAs, or co-occurring video segments as independent cases. Report synthetic transformations and absent-event trials under explicit protocol bounds. Expected outputs are artifacts and evidence; successful findings and publication are not promises.

The advisor's main decisions are whether each proposed incremental contribution is sufficient, whether Fahmid can secure qualified region review and an acceptable assisted-region design, whether Nusaiba's scoped `UCA` (`UCF-Crime`) subset and matched-budget rarity + no-match gate are approved after the change from instance retrieval, and whether the planned data/compute scope fits the available access schedule. None requires reopening discovery beyond the three approved assignments. The individual proposals contain the full hypotheses, baselines, dataset terms, metrics, resource arithmetic and risk plans.

## 7. Selected references

Full references and source-access limitations appear in the individual proposals. Key sources supporting this overview are:

1. Fabrizio Guillaro, Davide Cozzolino, Avneesh Sud, Nicholas Dufour and Luisa Verdoliva. 2023. *TruFor: Leveraging All-Round Clues for Trustworthy Image Forgery Detection and Localization*. CVPR. [Paper](https://openaccess.thecvf.com/content/CVPR2023/papers/Guillaro_TruFor_Leveraging_All-Round_Clues_for_Trustworthy_Image_Forgery_Detection_and_CVPR_2023_paper.pdf). Localization/reliability and existing robustness tests.
2. Xiaochen Ma et al. 2024. *IMDL-BenCo: A Comprehensive Benchmark and Codebase for Image Manipulation Detection & Localization*. NeurIPS, Datasets and Benchmarks. [Publication](https://proceedings.neurips.cc/paper_files/paper/2024/hash/f280a398c243b5fdaa09f57ece880fc9-Abstract-Datasets_and_Benchmarks_Track.html). Fair forensic evaluation protocols.
3. Zhipei Xu, Xuanyu Zhang, Runyi Li, Zecheng Tang, Qing Huang and Jian Zhang. 2025. *FakeShield: Explainable Image Forgery Detection and Localization via Multi-modal Large Language Models*. ICLR. [Proceedings](https://proceedings.iclr.cc/paper_files/paper/2025/hash/4d4e0ab9d8ff180bf5b95c258842d16e-Abstract-Conference.html). Explanation-task overlap.
4. Bo Liu, Li-Ming Zhan, Li Xu, Lin Ma, Yan Yang and Xiao-Ming Wu. 2021. *SLAKE: A Semantically-Labeled Knowledge-Enhanced Dataset for Medical Visual Question Answering*. ISBI. [Paper](https://arxiv.org/abs/2102.09542). Primary medical data/annotations.
5. Bo Liu et al. 2025. *GEMeX: A Large-Scale, Groundable, and Explainable Medical VQA Benchmark for Chest X-ray Diagnosis*. ICCV. [Publication](https://openaccess.thecvf.com/content/ICCV2025/html/Liu_GEMeX_A_Large-Scale_Groundable_and_Explainable_Medical_VQA_Benchmark_for_ICCV_2025_paper.html). Question-linked regional evidence and access-dependent alternative.
6. Reza Khanmohammadi, Kundan Thind and Mohammad M. Ghassemi. 2026. *Adapt or Calibrate? How Local Labels Buy Certified Coverage in Medical VQA*. arXiv:2606.15910v3, preprint. [Full text](https://arxiv.org/html/2606.15910v3). Confidence/abstention and local-label-budget overlap.
7. Bowen Qu et al. 2026. *CARE-MVLM: Counterfactual Abstention and Region-Grounded Evidence in Mammography Vision-Language Models*. medRxiv, unreviewed. [DOI](https://doi.org/10.64898/2026.09.23.26363835). Collision alert only; full text unverified.
8. Tongtong Yuan, Xuange Zhang, Kun Liu, Bo Liu, Chen Chen, Jian Jin and Zhenzhen Jiao. 2024. *Towards Surveillance Video-and-Language Understanding: New Dataset, Baselines, and Challenges (`UCA`)*. CVPR 2024. Primary rare-event text-timestamp surveillance benchmark.
9. Fangzhou Mu, Sicheng Mo and Yin Li. 2024. *SnAG: Scalable and Accurate Video Grounding*. CVPR 2024. [arXiv:2404.02257](https://arxiv.org/abs/2404.02257). Scalable long-video temporal grounding baseline.
10. Xi Tang, Jihao Qiu, Lingxi Xie, Yunjie Tian, Jianbin Jiao and Qixiang Ye. 2025. *Adaptive Keyframe Sampling for Long Video Understanding (`AKS`)*. CVPR 2025. [arXiv:2502.21271](https://arxiv.org/abs/2502.21271). Prompt-relevance + temporal-coverage keyframe selection comparator.
11. Huaxin Zhang et al. 2025. *Holmes-VAU: Towards Long-term Video Anomaly Understanding at Any Granularity (`HIVAU-70k`)*. CVPR 2025. [GitHub (`MIT`)](https://github.com/pipixin321/HolmesVAU). Multi-granular anomaly benchmark and temporal sampler reference.

The source review used public scholarly, author and official documentation, with a 2023–2026 emphasis and foundational sources where needed. It is a focused proposal review, not an exhaustive systematic review or a guarantee that all competing work was found. Inaccessible full texts, release-license uncertainty, annotation review, video decode timing and unmeasured hardware remain explicitly unresolved.
