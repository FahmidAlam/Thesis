---
name: rare-event-video-retrieval
description: Domain expert for the team's thesis on natural-language retrieval and temporal localization of rare events in long, untrimmed videos (surveillance/traffic). Use when designing or critiquing the pipeline (frame sampling, CLIP/SigLIP/video encoders, coarse-to-fine hierarchical search, rarity-aware scoring, absent-event rejection), choosing datasets/baselines/metrics, sizing compute on the 16 GB GPU desktop, explaining concepts, or checking technical accuracy of review-paper text about video retrieval, temporal grounding or video anomaly detection.
---

# Rare-Event Video Retrieval — domain skill

Read `thesis/PROJECT_BRIEF.md` first. Detailed material lives in `references/` (load only what the task needs):

| File | Load when |
|---|---|
| [references/task-taxonomy.md](references/task-taxonomy.md) | Explaining the field, structuring the review paper's background/SOTA sections, positioning our contribution |
| [references/datasets.md](references/datasets.md) | Choosing or describing datasets, licences, splits |
| [references/metrics.md](references/metrics.md) | Defining or computing evaluation metrics |
| [references/pipeline-and-compute.md](references/pipeline-and-compute.md) | Designing the pipeline, decoding, caching, GPU/RAM/disk budgets |
| [references/competitor-watchlist.md](references/competitor-watchlist.md) | Novelty checks, baselines, related-work comparisons |

## 1. The problem in one paragraph

Input: a long untrimmed video (minutes to hours, mostly routine activity) plus a natural-language query. Output: ranked `[t_start, t_end]` intervals with scores, **or** "No Relevant Event Found" when the event never happens. Two costs pull against each other: dense processing of every frame is expensive, and sparse uniform sampling can miss events lasting a few seconds. Our proposed answer is query-guided coarse-to-fine search, normalization of scores against the video's own routine background, and a calibrated rejection gate. Each of these is a **hypothesis** until experiments support it.

## 2. Rules that keep the work scientifically sound

1. **Matched budget or no claim.** Any efficiency claim compares methods at the same number of *decoded* frames (Stage 1 + Stage 2 ≤ baseline). Report decode time, encoder time and search time separately. Decoding a whole video to "select" keyframes is not a saving.
2. **Long video means long video.** Short-clip benchmarks (Charades-STA ~30 s) are sanity checks only; long-video claims need hour-scale data (e.g. UCA/UCF-Crime).
3. **Video-disjoint splits.** All queries, windows, paraphrases and negatives from one source video/camera stay in one split.
4. **Absent events are part of the evaluation.** Build negative (query, video) pairs where the event does not occur. Report rejection AUROC and false-alarm rate next to R@K. Tune the threshold on dev data only.
5. **Static-frame encoders miss motion.** CLIP/SigLIP image embeddings capture objects and scenes ("road", "car") better than brief actions ("falls", "wrong-way"). Test this explicitly (verb-swap and paraphrase probes) and do not assume it away.
6. **Stratify failures** by event duration (<5 s, 5–20 s, >20 s), lighting (day/night), target size/occlusion and query wording.
7. **No invented numbers.** Dataset sizes, model scores and licences in `references/` are leads marked *verify*. Confirm them against the original paper or official page before they enter any document.

## 3. Default workflow for a design question

1. Restate the question in terms of the RQ and objectives O1–O4.
2. Check `references/competitor-watchlist.md`: has this been done, and under what budget?
3. Propose the **simplest baseline** first, then the change, then the control that isolates it.
4. Estimate compute with `references/pipeline-and-compute.md` arithmetic, then require a Gate-0 measurement (`python tools/gate0_probe.py`).
5. Name the metric (`thesis/src/rare_event_retrieval/metrics.py` implements tIoU, R@K, mIoU, AUROC, FPR@TPR) and the split.
6. Write the design into `thesis/methodology/` marked as hypothesis, and log open questions.

## 4. Writing about the field (review paper)

- Use precise task names (see `references/task-taxonomy.md`): text-to-video retrieval ≠ video moment retrieval ≠ video anomaly detection.
- Every method or dataset claim needs a verified citation (`literature-review` skill). If unsure of a detail, write `[UNVERIFIED]`.
- Explain each metric in plain English the first time it appears.

## 5. Output format for design proposals

```markdown
### Design note: <component>
- RQ/objective link:
- Hypothesis (falsifiable):
- Baseline → change → control:
- Data + split unit:
- Metrics (+ budget accounting):
- Compute estimate (to be confirmed by Gate-0):
- Risks / what would falsify it:
```
