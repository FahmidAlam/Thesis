# An Efficient Query-Guided Hierarchical Framework for Rare Event Retrieval and Temporal Localization in Long, Untrimmed Videos

**Owner:** Nusaiba | **Topic:** A

**Domain:** Computer Vision, Video Understanding, Multimodal Information Retrieval and Temporal Grounding.

**Research question:** How can an efficient vision-language retrieval framework identify and accurately localize rare events in long, untrimmed videos using natural-language queries?

## Problem

Long, untrimmed surveillance, traffic, and activity recordings contain hours of routine background footage where clinically, safety-, or security-relevant events last only a few seconds. Uniform dense frame processing is computationally expensive on student hardware, while naive uniform sparse sampling misses brief events. Furthermore, rare abnormal events can resemble routine motion visually, vary in lighting/occlusion, and occur as zero-match (absent-event) queries where a forced top-1 timestamp prediction becomes a confident false alarm.

## Initial method and evaluation

Compare uniform frame-sampling baselines (and fixed-window frozen vision-language matching over `CLIP ViT-B/16` or `SigLIP-Base`) against a two-stage query-guided hierarchical pipeline: (1) coarse segment/window scoring and query-guided candidate selection under a declared frame budget, followed by (2) finer temporal refinement, rarity-aware score normalization over routine background intervals, and a development-calibrated rejection threshold for absent-event queries.

Evaluate retrieval and localization together using Recall@K at temporal IoU (`R@1`, `R@5` at `tIoU = 0.3, 0.5, 0.7`), mean IoU (`mIoU`), absent-event / negative-query rejection (`AUROC` / `FPR@95` or abstention accuracy), and compute efficiency (frames inspected per minute of video, wall latency, and estimated GFLOPs/VRAM). Keep splits strictly disjoint by source video/camera scene (never leaking overlapping clips or frames between train/calibration/test splits).

## Data possibilities and unresolved questions

Primary long-video rare-event candidate: **UCA (`UCF-Crime Annotation`, CVPR 2024)** over **UCF-Crime** (1,854 surveillance videos, 110.7 hours, 23,542 natural-language sentences with start/end boundaries; Apache 2.0 annotations paired with academic non-commercial CRCV source video terms). Secondary / multi-granular or short-clip sanity benchmarks: **Charades-STA** (~30s indoor clips, ~6–7 GB, academic non-commercial), **QVHighlights** (free-form queries + saliency scores), or bounded subsets of **HIVAU-70k (`Holmes-VAU`, MIT repo)**. Full raw video archives (`UCF-Crime` ~27–30 GB depending on format/mirror) may strain disk and decoding time; verify streamable/subsampled subsets, pre-extracted visual features, download rights, and actual query-rarity definitions before committing to full download.

## Evidence status and next checks

This direction replaces Nusaiba's prior instance-level image retrieval topic per advisor instruction (recorded `2026-11-18`). It is a preliminary approved brief, not a completed literature review or verified novelty certificate. Closely related 2023–2025 works (`CONE` ACL 2023, `SnAG` CVPR 2024, `RGNet` ECCV 2024, `FlashVTG` WACV 2025, `VadCLIP` AAAI 2024, `AKS` CVPR 2025, `T*` CVPR 2025, and `Holmes-VAU` CVPR 2025) must be compared and differentiated directly during Month-1 review. Read `../../shared/RESEARCH_STANDARDS.md` and `../../shared/TIMELINE_AND_FEASIBILITY.md` before running pilots.

Use `literature/`, `datasets/`, `methodology/`, `experiments/`, and `advisor_material/` for substantive work. Keep split manifests, video frame-sampling logs, thresholds, configurations, and raw predictions when generated.
