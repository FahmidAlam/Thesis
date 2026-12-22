# Timeline and feasibility

The full thesis spans approximately **4-6 months**, with dates to be confirmed by the team/advisor. Month-3 pre-defence is primarily a literature and proposal checkpoint: problem, evidence-grounded gap, objectives/questions, proposed method, dataset/resource feasibility and credible implementation plan. Completed implementation, training or final results are not compulsory. Access checks, early collection, small pilots or baselines are useful when practical.

## Planning phases

| Period | Planned focus |
|---|---|
| Month 1 | Topic-specific literature and competing work; dataset/license/annotation and checkpoint access checks; hardware/access inventory |
| Month 2 | Refine hypotheses and controlled methodology; define splits, metrics, uncertainty, minimal experiments and budget; optional small pilot |
| Around Month 3 | Pre-defence literature synthesis, gap rationale, objectives, methodology, resource risks and implementation schedule; show pilot only if completed |
| Months 3-4 | Minimal baselines and core controlled comparisons; preserve artifacts and review failure cases |
| Months 5-6 if available | Additional robustness/ablations, uncertainty analysis, thesis writing and final defence; in a 4-month window prioritize core comparisons and write throughout |

## Compute tiers (proposed, not measured)

Read `HARDWARE_PROFILE.md`. The additional Ryzen 7 7700 / RTX 5060 Ti (16 GB VRAM, user-confirmed) / 16 GB system RAM desktop can support a stronger local workflow, but **disk space, CUDA compatibility, and access schedule remain unverified**. No setup below is a promise of model fit or runtime.

| Topic | Realistic minimum setup | Stronger setup using additional PC, conditional on checks | Optional high-compute extension | GPU unavailable fallback |
|---|---|---|---|---|
| Nusaiba: rare event video retrieval | Sparse fixed-rate frame sampling (`0.25–0.5 fps`) with frozen `CLIP ViT-B/16` or `SigLIP-Base` cosine ranking on scoped `UCA` (`UCF-Crime`) subset + Stage-1->Stage-2 hierarchical refinement + dev-calibrated absent-event gate | Batch cached visual feature extraction at higher frame rates (`1–4 fps`), Stage-2 temporal regressor/lightweight adapter over cached embeddings on verified RTX 5060 Ti, and `VadCLIP`/`FlashVTG` comparators | Multi-dataset evaluation (`UCA`, bounded `HIVAU-70k`, external `QVHighlights`) or compact VLM temporal reranker only after storage, decode timing, and core baselines finish | Pre-extract sparse frame features once in CPU/Colab sessions to `.pt`/`.npy` caches and run hierarchical search, rarity normalization, and threshold evaluation in RAM/CPU |
| Fahmid: medical VQA | One modality, checked closed-answer/region subset; question-only and frozen image/text features with small answer head; confidence vs region-consistency refusal with controls | Cached GPU features and repeated region perturbation/degradation passes; small answer-head training after compatibility/memory pilot | Compact open VLM or parameter-efficient adaptation only after VRAM, labels and schedule are verified | CPU question-only/small head and cached features; smaller checked subset with explicit statistical limitations; opportunistic Colab. Do not substitute guessed region labels when expert review is unavailable |
| Anika: manipulation localization | One compatible pretrained spatial model on modest licensed images with checked masks; original vs compression/resizing comparison | Batch inference at model-appropriate resolution and broader transformation grid, additional compatible localization baseline | Higher resolution, cross-dataset validation or justified adaptation after pilot | CPU inference at documented supported resolution on smaller subset; cached outputs or Colab if available. If no usable checkpoint/masks exist, record the access blocker |

## Budget and access gates

For each topic, record checkpoint/precision, image resolution, batch size, inference versus training memory (including activations/optimizer), CPU/RAM load, dataset download/unpacked size, free storage, cache size, preprocessing duration and peak VRAM. Model parameter count alone does not establish fit. Check Windows, driver, framework, CUDA and operator compatibility before prescribing package versions. Stream data and cache features where useful; page file is not a substitute for RAM/VRAM.

Plan the experiment count explicitly: datasets x models x perturbation/transform levels x repetitions x controls, then estimate wall time from an actual pilot. Deterministic cached inference need not be repeated as though each identical run were an independent observation. Use meaningful stochastic repetitions and paired/group-aware uncertainty where applicable. Include annotation/review and writing time.

Treat desktop workstation access as shared/unconfirmed until scheduled; run longer jobs in checkpoints, save resumable artifacts, and maintain CPU/cloud fallback. Free cloud GPUs are opportunistic, not a guaranteed allocation. If the GPU is unavailable, reduce experimental breadth within each fixed question; do not merge or replace topics. Paid APIs or hosted models are not essential.

Unresolved for all three: dataset licensing/access and labels, official checkpoint viability, software/CUDA compatibility, free disk, actual runtime/memory fit within 16 GB VRAM / 16 GB RAM, and regular access windows. Novelty and scientific adequacy require later literature review; a faster desktop does not establish either.
