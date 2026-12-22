# An Efficient Query-Guided Hierarchical Framework for Rare Event Retrieval and Temporal Localization in Long, Untrimmed Videos

**Student:** Nusaiba  
**Domain:** Computer Vision, Video Understanding, Multimodal Information Retrieval and Temporal Grounding  
**Proposal update date and literature check:** 18 November 2026 *(replaces previous instance-level image retrieval topic per advisor direction)*  
**Status:** Proposed experimental study; no video download, model run, or retrieval benchmarks have been completed for this proposal.

**Approved research question:** How can an efficient vision-language retrieval framework identify and accurately localize rare events in long, untrimmed videos using natural-language queries?

A **long, untrimmed video** here is a continuous recording spanning minutes to hours where routine background activity dominates and target events occupy only a brief temporal window (`[t_start, t_end]`). A **hierarchical search** inspects coarse sparse segments first before spending dense computation only on candidate intervals. **No-match rejection** refers to refusing to output a false timestamp when a queried event never occurs in the video.

## 1. Motivation

Surveillance, traffic, workplace-safety, and monitoring cameras generate continuous video streams in which critical anomalies or rare actions occur fleetingly. Processing every frame densely across hours of footage with heavyweight multimodal transformers is slow and memory-intensive, whereas naive uniform sparse subsampling risks stepping cleanly over short events lasting only seconds.

Meanwhile, both long-video temporal grounding (`CONE`, `SnAG`, `RGNet`, `FlashVTG`) and vision-language video anomaly detection (`VadCLIP`, `UCA`, `LAVAD`, `Holmes-VAU`, `AKS`, `T*`) have advanced rapidly from 2023 to 2025. Therefore, merely building a CLIP-based video-search demo or claiming that coarse-to-fine temporal search is brand new would fail novelty scrutiny.

This thesis focuses cleanly on an operational, testable gap: under **matched frame-sampling and compute budgets**, how well does a frozen vision-language hierarchical coarse-to-fine search paired with **rarity-aware score normalization** and **calibrated absent-event rejection** localize brief anomalies in real surveillance/activity videos (`UCA` over `UCF-Crime`), compared against uniform sampling and single-stage sliding windows—including when queries do not match any interval in a recording?

## 2. Specific objectives

| Objective | Action and purpose | Completion evidence |
|---|---|---|
| O1: Establish leakage-free long-video & rare-event splits | Audit `UCA` (`UCF-Crime`), `HIVAU-70k` / `Charades-STA` access, licenses, and video durations; construct video-disjoint splits including **absent-event negative queries** | Rights/checksum manifest, video duration statistics, and locked train/dev/test query-video splits |
| O2: Measure the compute-accuracy frontier fairly | Compare uniform sparse sampling (`CLIP ViT-B/16`, `SigLIP-Base`) against query-guided coarse-to-fine hierarchical search across declared frame/window budgets | Recall@1/5 at `tIoU = 0.3, 0.5, 0.7`, `mIoU`, wall latency, and frames decoded per video-minute |
| O3: Test rarity-aware ranking against routine background bias | Normalize clip-text similarities against background/normal video distributions and temporal context to reduce false positives on visually similar routine motion | Paired improvement over raw cosine similarity under matched frame budgets |
| O4: Validate no-match (absent-event) abstention | Calibrate a development-set similarity/margin gate so queries whose event does not appear in the video are rejected rather than forcing a bogus top-1 clip | Empty-query `AUROC`, false-alarm rate at fixed recall, and failure-case breakdown (low light, occlusion, tiny actors) |

## 3. Sample and expected outcome

### A. Research sample / input data

One evaluation sample consists of an untrimmed video stream (with duration recorded in seconds/minutes), a free-form natural-language query describing either an occurring event (paired with ground-truth boundaries `[t_start, t_end]`) or a verified non-occurring distractor event from the negative pool, and metadata indicating scene/camera source.

Multiple queries belonging to the same source video or camera scene are **not** statistically independent; all queries and segments from the same video/scene remain grouped in a single partition. Primary real-world rare-event benchmark candidate: **UCA (`UCF-Crime Annotation`, Yuan et al., CVPR 2024)** layered over **UCF-Crime**, containing `1,854` surveillance videos (`110.7` hours) and `23,542` descriptive sentences with temporal boundaries. Secondary/sanity benchmarks include balanced subsets of **Charades-STA** (~`30s` everyday clips for rapid unit verification, explicitly flagged as short-clip rather than long-video validation) or **QVHighlights** where accessible under official terms.

### B. Experimental output / outcome

For each `(video, query)` trial, the framework outputs a decision (**Event Localized** with ranked `[t_start, t_end]` timestamps and confidence score, or **No Relevant Event Found**) alongside resource counters (frames sampled, decoding + encoding latency, memory peak). Expected scientific outputs quantify when hierarchical query guidance beats uniform sampling at equal frame budgets and document failure boundaries clearly under occlusion, small distant actors, darkness, or paraphrased wording—without guaranteeing a uniform state-of-the-art benchmark win.

## 4. Procedure and workflow

1. **Audit competing 2023–2025 literature:** Differentiate cleanly from `CONE`, `SnAG`, `RGNet`, `FlashVTG`, `AKS`, `T*`, `VadCLIP`, and `Holmes-VAU`; finalize exact compute budget metrics and baseline configurations.
2. **Verify dataset rights & storage footprint:** Inspect `UCA` (Apache 2.0 annotations) + `UCF-Crime` video terms/download size (~27–30 GB full archive vs. bounded stratified CCTV subsets) and optional `Charades-STA` (~6–7 GB); record video durations, frame counts, and missing-file logs.
3. **Construct video-disjoint splits & negative queries:** Partition videos/camera scenes into train (~20%–60% if fine-tuning, or strictly dev calibration vs. test if frozen-first), ensuring normal videos and mismatched anomaly queries form verified **absent-event** test trials without split leakage.
4. **Implement sparse & sliding-window baselines:** Build frozen `CLIP ViT-B/16` (`openai/clip-vit-base-patch16`) and `SigLIP-Base` (`google/siglip-base-patch16-224`) pipelines extracting frames at fixed coarse rates (`0.5–1.0 fps` or uniform `N`-frame caps) and computing per-window cosine similarities.
5. **Implement Stage-1 coarse proposal + Stage-2 fine boundary search:** Keep the total decoded/evaluated frame budget fixed and equal to baseline comparisons; allocate coarse scan first, select top-`K` promising intervals conditioned on query similarity + diversity/temporal coverage, and inspect those intervals at higher temporal resolution (`2–4 fps`) for start/end boundary localization.
6. **Add rarity-aware scoring & background suppression:** Compare raw cosine ranking against per-video / normal-background z-score or baseline-subtracted rarity scoring to suppress static background matches (`"empty street"`, `"store hallway"`).
7. **Calibrate absent-event rejection threshold (dev split only):** Tune rejection rules on development queries (positive + absent) and freeze all thresholds before evaluating held-out test queries.
8. **Run controlled failure & robustness audits:** Report performance stratified by event duration (ultra-short `< 5s` vs. `5–20s` vs. `> 20s`), day vs. night/low-light surveillance scenes, occlusion, and paraphrased queries.
9. **Analyze video-cluster uncertainty & efficiency:** Compute video-cluster bootstrap confidence intervals (never treating overlapping frames or co-occurring video queries as independent) alongside wall-clock speedups and memory footprints.
10. **Document reproducibility:** Archive exact video IDs, split manifests, frame-sampling seeds, threshold values, model checkpoint identifiers, and error visualizations.

```mermaid
flowchart TD
    A[Untrimmed Video + Natural-Language Query] --> B[Stage 1: Coarse Uniform/Adaptive Scan under Fixed Frame Cap]
    B --> C[Query-Guided Candidate Window Selection]
    C --> D[Stage 2: Fine Temporal Refinement on Selected Intervals]
    D --> E[Rarity-Aware Score Normalization vs Background Context]
    E --> F{Calibrated Confidence >= Threshold?}
    F -- Yes --> G[Return Top Ranked Clips + Start/End Timestamps]
    F -- No --> H[Abstain: Report No Relevant Event Found]
    G --> I[Evaluate R@K@tIoU, mIoU, Latency & Frame Budget]
    H --> I
```

## 5. Expected output

- Audited video-disjoint split manifests covering positive rare-event intervals and verified absent-event negative queries.
- Reproducible frozen `CLIP` / `SigLIP` hierarchical retrieval & boundary-localization pipeline with saved embeddings and timing telemetry.
- Quantitative accuracy-vs.-compute Pareto curves comparing uniform sampling, dense single-stage sliding windows, hierarchical search, rarity-aware reranking, and absent-event abstention.
- Documented failure gallery illustrating ultra-brief events, low lighting, small distant subjects, and semantic wording sensitivity.

## 6. Impact on society

Efficient rare-event video retrieval helps human investigators, traffic analysts, workplace safety auditors, and ecological researchers locate infrequent incidents across hours of footage without exhaustive manual playback or excessive GPU energy use. Critically, explicitly rejecting non-matching intervals prevents false-positive alerts on routine footage. Automated outputs serve strictly as assisted investigative triage reviewed by qualified humans, subject to institutional privacy, consent, and governance rules rather than autonomous enforcement.

## 7. Applications

**Directly supported:** Offline post-incident search across archived surveillance or monitoring datasets, benchmarking compute-accuracy trade-offs in long-video grounding, and evaluating false-alarm abstention on absent events.

**Future applications requiring broader validation:** Real-time road hazard or fall alerting, multi-camera cross-view forensic triage, wildlife camera-trap screening, and industrial safety compliance auditing—all requiring domain-specific latency, privacy, and false-alarm validation beyond public academic clips.

## A. Proposed research question and hypothesis

The approved question targets both **accuracy** (`tIoU` localization) and **efficiency** (frame/compute reduction). The primary hypothesis is that at equal total frame budgets per video-minute, a **2-stage query-guided hierarchical search with rarity-aware background normalization** achieves higher `R@1@tIoU=0.5` and lower false alarms on negative queries than uniform sampling over `UCA` / `UCF-Crime`.

Supporting evidence would be a consistent positive difference across matched frame budgets (especially for brief anomalies `< 15s`), paired with reduced decoding/inference wall time. A neutral or negative outcome (e.g., if `0.5 fps` uniform CLIP caching already captures coarse intervals on short CCTV clips or Stage-1 misses tiny sudden motions) is equally publishable provided experiments are measured fairly at matched budgets.

## B. Existing research and identified gap

| Closest work | Established evidence | Implication for our gap |
|---|---|---|
| Lei et al., **Moment-DETR & QVHighlights**, NeurIPS 2021 ([arXiv:2107.09609](https://arxiv.org/abs/2107.09609)) | Joint moment retrieval + saliency transformer on 10k YouTube vlogs/news clips | Standard baseline paradigm, mostly tested on shorter ~150s trimmed clips rather than hour-scale rare-event surveillance |
| Hou et al., **CONE**, ACL 2023 | Coarse-to-fine sliding-window alignment cutting long-video grounding cost | Confirms query-guided coarse window selection works—so coarse-to-fine alone is not novel without rarity/abstention & fair compute budgeting |
| Wu et al., **VadCLIP**, AAAI 2024 ([GitHub](https://github.com/nwpu-zxr/VadCLIP)) | Adapts frozen CLIP to weakly supervised anomaly detection on `UCF-Crime` / `XD-Violence` | Uses fixed anomaly class text labels rather than free-form temporal boundary retrieval or negative-query abstention |
| Yuan et al., **UCA (`UCF-Crime` Annotation)**, CVPR 2024 | `1,854` surveillance videos (`110.7h`), `23,542` timestamped natural-language queries; Apache 2.0 annotations | Directly establishes free-form text localization in surveillance as a benchmark while exposing SOTA failure on lighting/scale |
| Hannan et al., **RGNet**, ECCV 2024 & Mu et al., **SnAG**, CVPR 2024 ([arXiv:2404.02257](https://arxiv.org/abs/2404.02257)) | End-to-end unified retrieval/grounding (`RGNet`) and scalable late fusion (`SnAG`) for long videos | Raise the efficiency bar on MAD/Ego4D/TACoS; require lightweight frozen vs. trained efficiency comparisons |
| Cao et al., **FlashVTG**, WACV 2025 ([arXiv:2412.13441](https://arxiv.org/abs/2412.13441)) | Temporal feature layering & score refinement improving short moments inside long contexts | Addresses brief-moment dilution on Moment Retrieval; no absent-event abstention focus |
| Tang et al., **AKS**, CVPR 2025 ([arXiv:2502.21271](https://arxiv.org/abs/2502.21271)) & Ye et al., **T\***, CVPR 2025 | Prompt-relevance + temporal-coverage sampling (`AKS`) and temporal-to-spatial zoom (`T*`, `LV-Haystack`) | Proves adaptive query-guided frame selection is an active CVPR 2025 frontier; our niche focuses on **surveillance rare-event localization + background rarity normalization + empty-query rejection** under tight student compute |
| Zhang et al., **Holmes-VAU (`HIVAU-70k`)**, CVPR 2025 ([GitHub](https://github.com/pipixin321/HolmesVAU)) | `70k+` multi-granular annotations over `UCF-Crime`/`XD-Violence` + anomaly sampler (`ATS`) for VLM reasoning | Heavy VLM/instruction focus; provides useful annotation/comparison context while keeping our lightweight retrieval + abstention question distinct |

**Bounded research gap:** Rather than claiming hierarchical query search itself is undiscovered, the thesis tests a focused, falsifiable empirical niche: **rarity-aware calibration and absent-event rejection within a lightweight coarse-to-fine vision-language pipeline on surveillance rare events (`UCA` / `UCF-Crime`), evaluated explicitly along an equal-frame-budget efficiency-accuracy frontier.**

## C. Dataset justification

| Dataset | Verified access, scale and annotation | Fitness and usage condition |
|---|---|---|
| **UCA (`UCF-Crime` Annotation)** + **UCF-Crime** | **UCA (CVPR 2024):** `1,854` videos (`110.7` hours), `23,542` descriptive queries with exact start/end timestamps; annotations licensed **Apache 2.0** (academic research). Built over **UCF-Crime** (`1,900` raw untrimmed CCTV videos / ~`128h`, ~`27–30 GB` depending on mirror/format; academic non-commercial CRCV terms) | **Primary rare-event benchmark:** matches surveillance/traffic/fall scenarios directly and provides both anomalous intervals and long normal stretches for negative controls. Subsetting/pre-extracted or low-fps streaming manages ~27–30 GB size |
| **Charades-STA** (`Gao et al., ICCV 2017`) | ~`6,670` subset videos (~`30s` average, ~`6–7 GB`), `12,404` train / `3,720` test sentence-timestamp pairs; academic non-commercial terms | **Fast pipeline sanity-check only:** too short (~30s) to validate "long, untrimmed" rare-event claims, so never substitute it as proof of hour-long retrieval |
| **HIVAU-70k** (`Holmes-VAU`, CVPR 2025) | `> 70,000` clip/event/video anomaly annotations over `UCF-Crime` and `XD-Violence`; MIT-licensed repo code, tens of GB for full source videos | Secondary multi-granular anomaly reference; full download excluded from minimum storage plan unless scoped cleanly to shared `UCF-Crime` subsets |
| **QVHighlights** (`Lei et al., NeurIPS 2021`) | `> 10,000` YouTube videos with free-form queries, timestamps, and saliency annotations | Useful multi-moment external reference if video archive / pre-extracted features are obtainable under official access rules |

## D. Baselines and comparison methods

| Method | Planned scoring and purpose | Availability / caveat |
|---|---|---|
| **Uniform Sparse CLIP / SigLIP** | Decode fixed sparse frames (e.g., `0.25–0.5 fps` or budget `N` frames), rank fixed sliding windows via raw cosine similarity | Frozen baseline (`openai/clip-vit-base-patch16` ~149–150M params; `google/siglip-base-patch16-224` ~86M vision / ~203M total, Apache 2.0). Image-level encoders lack explicit motion modeling |
| **Dense Uniform Window Scan (Upper Compute Reference)** | Same frozen encoder run at higher uniform rate (e.g., `2–4 fps`) on dev/subset | Measures upper accuracy when paying full compute, quantifying exact latency/accuracy savings of hierarchical Stage 1 -> Stage 2 |
| **Hierarchical Coarse-to-Fine Search (Proposed)** | Coarse query-similarity + temporal-coverage window proposal (matching total frame budget) -> fine dense local refinement + boundary smoothing | Must keep total frames decoded + forwarded `<=` comparison budget so speedups are genuine, not hidden costs |
| **+ Rarity-Aware Background Normalization** | Subtract or z-score raw window similarity against video-level routine baseline / normal-interval statistics | Prevents persistent high-similarity scenes (roads/hallways mentioned in prompt) from drowning brief rare events |
| **+ Calibrated Abstention Gate** | Combine top peak similarity and peak-to-median background margin on held-out dev split to reject absent-event queries | Directly validates Section 7.3 no-match refusal; thresholds must remain frozen prior to held-out testing |

## E. Evaluation plan

- **Temporal Moment Localization:** Report **Recall@1** and **Recall@5** at temporal Intersection-over-Union thresholds **`tIoU ∈ {0.3, 0.5, 0.7}`**, plus **mean IoU (`mIoU`)** over positive queries.
- **Rare-Event Ranking & Background Separation:** Report segment-level **AUC** / **Average Precision (AP)** across video timelines where applicable to test separation of brief anomalies from long normal segments.
- **Absent-Event Abstention (`No-Match Queries`):** Construct balanced negative trials (matching valid anomaly videos with non-occurring anomaly descriptions, plus normal-only recordings) and report empty-query **AUROC**, **False Alarm Rate at 90% True-Event Recall**, and calibrated abstention accuracy.
- **Efficiency & Budget Fairness:** Report **decoded frames per video-minute**, **wall-clock query latency** (splitting one-time offline visual indexing vs. per-query online search), and peak RAM/VRAM—ensuring hierarchical search never quietly decodes 100% of frames before filtering.
- **Leakage & Uncertainty Controls:** Group splits strictly at **source video / camera scene level**. Estimate uncertainty via **video-cluster bootstrap** rather than treating correlated segments or paraphrased queries on the same recording as independent.

## F. Hardware and feasibility

The [shared hardware profile](../shared/HARDWARE_PROFILE.md) records the available desktop workstation (**Ryzen 7 7700, RTX 5060 Ti 16 GB VRAM, 16 GB System RAM**; disk free space, CUDA compatibility, and scheduled access remain unverified), alongside personal development compute and variable free cloud GPUs.

| Stage | Verified basis or planning estimate |
|---|---|
| Video storage (`UCF-Crime` + `UCA`) | Full `UCF-Crime` video archive is ~`27–30 GB`; working with a scoped stratified subset or cached `1–2 fps` compressed frames keeps raw storage closer to **5–15 GB** (`UCA` JSON annotations are MB-scale) |
| Feature caching | Caching `110.7` hours at `1 fps` (~`398,520` frames) in `512-dim float16` consumes `398,520 × 512 × 2 bytes` ≈ **~390 MiB**—easily fitting in 16 GB RAM and fast SSD once extracted, while video decoding (`CPU` I/O bottleneck) must be timed explicitly on pilot clips |
| Encoder memory (`CLIP-B/16` / `SigLIP-B`) | ~`150M–203M` parameters occupy ~`300–410 MB` in float16 (~`600–820 MB` float32), fitting comfortably even in modest `4–8 GB` VRAM under small frame batches (`16–32` frames/batch) |
| Optional stronger setup (RTX 5060 Ti verified) | Lightweight temporal adapter / Stage-1->Stage-2 boundary regressor training over cached frame embeddings (`CLIP`/`SigLIP` + temporal transformer/MLP), plus comparison against `VadCLIP` / `FlashVTG` checkpoints |
| Minimum / fallback without dedicated GPU | Pre-extract sparse `0.5–1 fps` frame features once on CPU or free Colab sessions, save `.pt`/`.npy` caches, and execute all hierarchical search, rarity normalization, and threshold experiments rapidly on CPU/RAM |

## G. Limitations and risk management

1. **Decoding Bottleneck Illusion:** If Stage 1 decodes the entire `.mp4` at full frame rate just to pick sparse keyframes, decoding dominates wall time even if neural FLOPs drop. Explicitly measure and report **video decode time + frame count** separately from embedding dot-product time.
2. **Storage & Access Gate:** Verify exact disk capacity and actual download integrity of `UCF-Crime` / `UCA` in Month 1 before designing experiments that assume all `1,854` videos sit locally.
3. **Static Appearance Bias of Image Encoders:** `CLIP` / `SigLIP` encode single frames strongly (`"person on road"`) but can miss motion anomalies (`"sudden fall"`, `"wrong-way driving"`). Testing motion-difference cues / short temporal pooling alongside frozen frame embeddings handles this transparently.
4. **Honest Novelty Positioning:** Never claim `Coarse-to-Fine` or `Surveillance VLM` is first discovered here; focus rigorously on the matched-budget **compute-accuracy frontier**, **rarity-aware background suppression**, and **calibrated absent-event rejection**.

## H. Timeline

| Month | Planned work |
|---|---|
| 1 | Literature differentiation vs. `CONE`, `SnAG`, `RGNet`, `FlashVTG`, `AKS`, `T*`, `Holmes-VAU`, `UCA`; dataset rights/storage check (`UCA`/`UCF-Crime`); video-decoding & hardware timing pilot |
| 2 | Construct video-disjoint splits + negative absent-event queries; extract cached frame embeddings on scoped benchmark; lock `tIoU`/compute evaluation harness |
| 3 *(around Pre-Defence)* | Present literature synthesis, honest gap positioning, objectives, hierarchical + rarity + abstention design, dataset/storage feasibility, and frozen baseline pilot metrics |
| 4 | Implement Stage-1 coarse proposal + Stage-2 fine boundary refinement, rarity normalization, and calibrated no-match rejection |
| 5 | Run matched-budget ablations, lighting/duration/occlusion error breakdowns, runtime profiling, and video-cluster confidence intervals |
| 6 | Release split manifests/code/cached metrics, complete thesis revision, and prepare final defence |

## I. Intended contribution

The intended contribution is an honest, budget-controlled empirical study establishing how much query-guided coarse-to-fine temporal search, background rarity normalization, and calibrated no-match abstention improve rare-event timestamp localization in long surveillance/monitoring videos without requiring expensive dense video-LLM inference.

## References and source status

1. Jie Lei, Tamara L. Berg, and Mohit Bansal. 2021. *Detecting Moments and Highlights in Videos via Natural Language Queries (QVHighlights & Moment-DETR)*. NeurIPS 2021. [arXiv:2107.09609](https://arxiv.org/abs/2107.09609), [Code](https://github.com/jayleicn/moment_detr). Peer-reviewed proceedings.
2. Zhijian Hou, Wanjun Zhong, Lei Ji, Difei Gao, Kun Yan, Wing-Kwong Chan, Chong-Wah Ngo, Mike Zheng Shou, and Nan Duan. 2023. *CONE: An Efficient Coarse-to-Fine Alignment Framework for Long Video Temporal Grounding*. ACL 2023. Peer-reviewed proceedings.
3. Peng Wu, Xuerong Zhou, Guansong Pang, et al. 2024. *VadCLIP: Adapting Vision-Language Models for Weakly Supervised Video Anomaly Detection*. AAAI 2024. [GitHub](https://github.com/nwpu-zxr/VadCLIP). Peer-reviewed proceedings.
4. Tongtong Yuan, Xuange Zhang, Kun Liu, Bo Liu, Chen Chen, Jian Jin, and Zhenzhen Jiao. 2024. *Towards Surveillance Video-and-Language Understanding: New Dataset, Baselines, and Challenges (`UCA`)*. CVPR 2024. Peer-reviewed proceedings; Apache 2.0 annotation terms documented.
5. Tanveer Hannan, Md Mohaiminul Islam, Thomas Seidl, and Gedas Bertasius. 2024. *RGNet: A Unified Clip Retrieval and Grounding Network for Long Videos*. ECCV 2024. Peer-reviewed proceedings.
6. Fangzhou Mu, Sicheng Mo, and Yin Li. 2024. *SnAG: Scalable and Accurate Video Grounding*. CVPR 2024. [arXiv:2404.02257](https://arxiv.org/abs/2404.02257). Peer-reviewed proceedings.
7. *LAVAD: Harnessing Large Language Models for Training-Free Video Anomaly Detection*. CVPR 2024. [arXiv:2404.01014](https://arxiv.org/abs/2404.01014). Peer-reviewed proceedings.
8. Zhuo Cao, Bingqing Zhang, Heming Du, Xin Yu, Xue Li, and Sen Wang. 2025. *FlashVTG: Feature Layering and Adaptive Score Handling Network for Video Temporal Grounding*. WACV 2025. [arXiv:2412.13441](https://arxiv.org/abs/2412.13441). Peer-reviewed proceedings.
9. Xi Tang, Jihao Qiu, Lingxi Xie, Yunjie Tian, Jianbin Jiao, and Qixiang Ye. 2025. *Adaptive Keyframe Sampling for Long Video Understanding (`AKS`)*. CVPR 2025. [arXiv:2502.21271](https://arxiv.org/abs/2502.21271), [GitHub](https://github.com/ncTimTang/AKS). Peer-reviewed proceedings.
10. Jinhui Ye, Jiajun Wu, Manling Li, et al. 2025. *Re-thinking Temporal Search for Long-Form Video Understanding (`T*` & `LV-Haystack`)*. CVPR 2025. Peer-reviewed proceedings.
11. Huaxin Zhang, Xiaohao Xu, Xiang Wang, Jialong Zuo, Xiaonan Huang, Changxin Gao, Shanjun Zhang, Li Yu, and Nong Sang. 2025. *Holmes-VAU: Towards Long-term Video Anomaly Understanding at Any Granularity (`HIVAU-70k`)*. CVPR 2025. [GitHub (`MIT`)](https://github.com/pipixin321/HolmesVAU). Peer-reviewed proceedings.
12. Waqas Sultani, Chen Chen, and Mubarak Shah. 2018. *Real-world Anomaly Detection in Surveillance Videos (`UCF-Crime`)*. CVPR 2018. Peer-reviewed proceedings; CRCV academic non-commercial distribution terms.
13. Jiyang Gao, Chen Sun, Zhenheng Yang, and Ramakant Nevatia. 2017. *TALL: Temporal Activity Localization via Language Query (`Charades-STA`)*. ICCV 2017. Peer-reviewed proceedings; academic non-commercial terms.

Public-source checks were conducted on 18 November 2026. Video download size, decoding wall time, query-rarity operationalization, and checkpoint compatibility remain experimental Month-1 gates.
