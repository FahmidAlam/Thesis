# Timeline and feasibility

The thesis spans approximately **4–6 months**; exact dates to be confirmed with the supervisor. The pre-defence (around month 3) is mainly a literature and proposal checkpoint: problem, evidence-based gap, objectives, method, dataset/resource feasibility and a credible plan. Completed training or final results are not required then. The team has also committed to submitting a **review paper before the defence** (meeting 2026-12-10).

## Planning phases

| Period | Review paper | Thesis experiments |
|---|---|---|
| Month 1 | Protocol, searches, screening, section split | Dataset/licence/access checks (UCA, UCF-Crime); Gate-0 hardware probe |
| Month 2 | Section drafts, reference verification, internal review | Hypotheses + methodology; splits; uniform-sampling baseline pilot on a small subset |
| ~Month 3 (pre-defence) | Submit review paper; literature chapter derived from it | Present gap, objectives, method, feasibility; pilot numbers only if completed |
| Months 3–4 | Respond to reviewer comments | Core matched-budget comparisons (hierarchical search, rarity normalization, rejection gate) |
| Months 5–6 (if available) | — | Robustness/ablations, uncertainty analysis, thesis writing, final defence. In a 4-month window prioritize the core comparisons and write throughout |

## Compute tiers (proposed, not measured)

Read `HARDWARE_PROFILE.md`. The Ryzen 7 7700 / RTX 5060 Ti (16 GB VRAM, user-confirmed) / 16 GB RAM desktop can support a stronger local workflow, but **disk space, CUDA compatibility and access schedule remain unverified**.

| Tier | Setup |
|---|---|
| Realistic minimum | Sparse fixed-rate sampling (0.25–0.5 fps) with frozen CLIP ViT-B/16 or SigLIP-Base cosine ranking on a scoped UCA/UCF-Crime subset + Stage-1 → Stage-2 refinement + dev-calibrated absent-event gate |
| Stronger (desktop, after Gate-0) | Cached features at 1–4 fps; lightweight temporal adapter or Stage-2 regressor over cached embeddings; published comparators where code allows |
| Optional extension | Additional datasets (bounded HIVAU-70k, QVHighlights) or a compact VLM reranker, only after storage, decode timing and core baselines are done |
| GPU unavailable | Pre-extract sparse features once (CPU/Colab) to `.npy` caches; run search, normalization and threshold evaluation on CPU |

## Budget and access gates

Record checkpoint/precision, input resolution, batch size, inference memory, CPU/RAM load, dataset download and unpacked size, free storage, cache size, decode time and peak VRAM (`python tools/gate0_probe.py` + a 10-video pilot). Parameter count alone does not establish fit. Plan the experiment count explicitly (datasets × encoders × budgets × variants × controls), then estimate wall time from the pilot. Run long jobs in resumable checkpoints; the desktop is shared. Free cloud GPUs are opportunistic. If the GPU is unavailable, reduce breadth, not rigour. Paid APIs are not needed.

Unresolved: dataset licences and access, checkpoint viability, software/CUDA compatibility, free disk, real runtime/memory within 16 GB VRAM / 16 GB RAM, and GPU access windows.
