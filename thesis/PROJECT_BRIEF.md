# Project brief — Rare-Event Retrieval and Temporal Localization in Long, Untrimmed Videos

**Approved title:** *An Efficient Query-Guided Hierarchical Framework for Rare Event Retrieval and Temporal Localization in Long, Untrimmed Videos*
**Team:** Fahmid, Nusaiba, Anika (topic originally proposed by Nusaiba, advisor-approved 2026-11-18; adopted as the team's single thesis topic 2026-12-22)
**Domain:** Computer vision · video understanding · multimodal information retrieval · temporal grounding
**Status (2026-12-22):** literature and review-paper phase. No dataset has been downloaded and no model has been run for this topic yet.

---

## 1. Research question

How can an efficient vision-language retrieval framework identify and accurately localize rare events in long, untrimmed videos using natural-language queries?

Plain English: given hours of video (e.g. a road CCTV recording) and a sentence such as *"a person falls while crossing the road"*, return the start and end time of that moment — quickly, without processing every frame — and say *"no relevant event found"* when it never happens.

## 2. Two deliverables

| # | Deliverable | When | Folder |
|---|---|---|---|
| 1 | **Q1-level review paper on video retrieval** (traffic + general video retrieval), written section-by-section by individual members | Submit before pre-defence (meeting 2026-12-10) | `review_paper/` |
| 2 | **Thesis experiments + report** on the approved research question | Months 2–6 | `methodology/`, `experiments/`, `src/`, `writing/` |

The review paper doubles as the thesis literature chapter, so the evidence collected for it (`literature/LITERATURE_MATRIX.md`) feeds both.

## 3. Objectives (from the approved proposal)

| ID | Objective | Evidence of completion |
|---|---|---|
| O1 | Build leakage-free long-video, rare-event splits (incl. absent-event queries) | Licence/checksum manifest, duration statistics, locked video-disjoint splits |
| O2 | Measure the compute–accuracy trade-off fairly: uniform sampling vs. query-guided coarse-to-fine search at matched frame budgets | R@1/R@5 at tIoU 0.3/0.5/0.7, mIoU, frames decoded per video-minute, latency |
| O3 | Test rarity-aware ranking against routine-background bias | Paired gain over raw cosine similarity at equal budget |
| O4 | Validate absent-event ("no match") rejection | Absent-query AUROC, false-alarm rate at fixed recall, failure breakdown |

## 4. Initial method (hypothesis, not yet tested)

1. **Baselines:** uniform sparse frame sampling + frozen image–text encoder (`CLIP ViT-B/16` or `SigLIP-Base`) cosine ranking; dense sampling as an upper bound.
2. **Stage 1 — coarse scan:** score windows under a declared frame budget; keep top-K candidate intervals.
3. **Stage 2 — fine refinement:** spend the remaining budget densely inside candidates to refine `[t_start, t_end]`.
4. **Rarity-aware normalization:** compare each window's score with the video's own routine-background score distribution.
5. **Absent-event gate:** a threshold calibrated on development data only, returning "No Relevant Event Found".

Fairness rule: Stage 1 + Stage 2 must decode no more frames than the matched uniform baseline; report decode time separately from model time.

## 5. Data (candidates — none verified or downloaded yet)

- **Primary:** UCA (UCF-Crime Annotation, CVPR 2024) over UCF-Crime surveillance videos — reported as 1,854 videos, 110.7 h, 23,542 sentences with timestamps. Annotation licence and UCF-Crime video terms must be checked.
- **Sanity / secondary:** Charades-STA (short ~30 s clips — sanity check only, never proof of long-video performance), QVHighlights, bounded HIVAU-70k subset.
- **Traffic angle (review paper):** traffic-video retrieval and anomaly datasets to be surveyed — see `datasets/README.md`.
- **Original data:** a collection protocol exists (`datasets/ORIGINAL_DATA_COLLECTION_PROTOCOL.md`); not started.

## 6. Competing work to differentiate against (verify each before citing)

CONE (ACL 2023), SnAG (CVPR 2024), RGNet (ECCV 2024), FlashVTG (WACV 2025), VadCLIP (AAAI 2024), UCA (CVPR 2024), LAVAD (CVPR 2024), AKS (CVPR 2025), T* (CVPR 2025), Holmes-VAU (CVPR 2025). Coarse-to-fine search and CLIP-based video search are **not** new by themselves; the contribution must rest on matched-budget evaluation + rarity normalization + calibrated absent-event rejection.

## 7. Key risks

- Novelty overlap with 2024–2026 work → keep the watchlist current (`literature/`).
- Storage/decoding cost of UCF-Crime (~tens of GB) on a 16 GB RAM machine → Gate-0 measurement first (`tools/gate0_probe.py`).
- Dataset licence restrictions (academic, non-commercial).
- Short-clip substitution (using only ~30 s clips) would not answer the long-video question.

## 8. Source documents

- Approved proposal: `proposal/NUSAIBA_RARE_EVENT_VIDEO_PROPOSAL.md`
- Earlier joint submission (all three former topics): `proposal/previous_submissions/THESIS_DATASETS_AND_FEASIBILITY_BRIEF.pdf`
- Previous topic brief: `../archive/legacy/TOPIC_BRIEF_rare_event_2026-11-18.md`
- Standards: `standards/RESEARCH_STANDARDS.md`, `standards/HARDWARE_PROFILE.md`, `standards/TIMELINE_AND_FEASIBILITY.md`
