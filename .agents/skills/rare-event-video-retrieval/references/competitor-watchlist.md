# Competitor watchlist

Works the thesis must read and differentiate from. Venue and year come from the approved proposal and team notes. **Verify each on the official page** before citing, and move verified entries into `thesis/literature/LITERATURE_MATRIX.md`. The "Why it matters" column is our current understanding, to be confirmed by reading the paper.

| Work | Venue (verify) | Why it matters to us |
|---|---|---|
| Moment-DETR / QVHighlights (Lei et al.) | NeurIPS 2021 (arXiv:2107.09609 — verified 2026-12-22 by title match) | DETR-style moment retrieval; standard benchmark |
| CONE | ACL 2023 | Coarse-to-fine long-video grounding: directly overlaps "hierarchical search" |
| SnAG | CVPR 2024 | Scalable grounding for long videos |
| RGNet | ECCV 2024 | Unified clip retrieval + grounding for long videos |
| FlashVTG | WACV 2025 | Efficient video temporal grounding |
| UCA | CVPR 2024 | Our primary dataset; its baselines are our first comparators |
| VadCLIP | AAAI 2024 | CLIP-based weakly supervised anomaly detection |
| LAVAD | CVPR 2024 | Training-free, LLM-based anomaly detection |
| AKS (adaptive keyframe sampling) | CVPR 2025 | Query-aware frame selection for long video: overlaps our Stage 1 |
| T* / LV-Haystack | CVPR 2025 | Temporal search for needle-in-haystack long video |
| Holmes-VAU / HIVAU-70k | CVPR 2025 | Hierarchical anomaly understanding with LLMs |

## Papers already in `thesis/literature/papers/` (identified by title page)

V-Agent (arXiv 2512.16925), Text-to-video retrieval performance plateau (arXiv 2605.00826), streaming video QA with KV-cache retrieval (ICLR 2025), REGen (NeurIPS 2025), LLM-powered video search (SoICT 2024), Reptile Search Algorithm video retrieval (Baghdad Sci. J. 2026), VideoRAG (venue to find).

## How to use

- Before claiming anything is "novel", "first" or "efficient", check the rows above plus a fresh 2025–2026 search (arXiv, CVPR/ICCV/ECCV/ACM MM/WACV).
- Our defensible contribution is the **combination under fair evaluation**: matched decoded-frame budgets + rarity normalization + calibrated absent-event rejection on hour-scale surveillance/traffic video. Coarse-to-fine search alone is not new.
- Record counter-evidence: if a paper already does part of this, write exactly which part and how we differ.
