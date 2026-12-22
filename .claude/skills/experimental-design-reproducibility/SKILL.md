---
name: experimental-design-reproducibility
description: Turns the rare-event video retrieval research question into falsifiable, leakage-free, reproducible experiments. Use when writing hypotheses, choosing baselines/ablations/controls, building video-disjoint splits and absent-event negatives, planning matched frame budgets, running Gate-0 hardware checks, choosing statistics (video-cluster bootstrap CIs), deciding 4-month vs 6-month scope, or setting up configs, run folders and result logs.
---

# Experimental design & reproducibility skill

Read first: `thesis/PROJECT_BRIEF.md`, `thesis/standards/RESEARCH_STANDARDS.md`, `thesis/standards/HARDWARE_PROFILE.md`, `thesis/standards/TIMELINE_AND_FEASIBILITY.md`.

## 1. Hypotheses (current working set — refine with the team)

| ID | H1 (what we expect) | H0 (what would falsify it) | Linked objective |
|---|---|---|---|
| H-budget | At equal decoded-frame budget, coarse-to-fine search gives higher R@1 (tIoU 0.5) than uniform sampling | No gain, or the 95% CI of the paired difference includes 0 | O2 |
| H-rarity | Rarity-aware normalization improves R@1 over raw cosine at equal budget | Same as above | O3 |
| H-reject | A dev-calibrated gate separates present from absent queries (AUROC well above 0.5) at an acceptable recall cost | AUROC CI includes 0.5, or the recall cost is unacceptable | O4 |

Pre-register these (date them in `thesis/DECISIONS.md`) before looking at test results.

## 2. Splits and leakage

- **Unit = source video / camera scene.** Every query, window, paraphrase and negative from one video lives in one split.
- If the dataset has official splits, check that they are video-disjoint; document what you find.
- Save `thesis/datasets/splits/<dataset>_split_v1.json` and an automated assertion that the video-ID sets do not intersect. Keep `exclusions.csv` with reasons.
- Dev/calibration split is for thresholds, prompt choice, normalization choice and hyperparameters. Test is run once per frozen configuration.

## 3. Baseline → ablation ladder (each row at matched decoded-frame budget)

1. Uniform sparse sampling + frozen CLIP/SigLIP cosine (several budgets, e.g. 0.25 / 0.5 / 1 fps).
2. Dense sampling upper bound (e.g. 2–4 fps), for the accuracy ceiling.
3. Sliding window single-stage.
4. + Stage-1/Stage-2 hierarchical search.
5. + rarity-aware normalization.
6. + absent-event gate.
7. Optional: video–text encoder, temporal adapter, VLM reranker (only after Gate-0 and core results).
Controls: random-window baseline; shuffled-query control (should collapse to chance).

## 4. Gate-0 (before scaling anything)

1. `python tools/gate0_probe.py --out thesis/experiments/gate0/ --label <machine>` on each machine used.
2. 10-video pilot: measure decode time per frame, encode time per frame, peak VRAM/RAM, cache size per hour of video.
3. Extrapolate wall time and disk for the full plan, then choose 4-month (core ladder rows 1–6 on a scoped subset) vs 6-month (full data + optional rows).
Record measured values only; label extrapolations as estimates.

## 5. Statistics

- Video-cluster bootstrap (≥1,000 resamples of videos) for 95% CIs; paired bootstrap for method differences.
- Frozen encoders are deterministic: repeating them is not "seeds". Use seeds only for trained components (≥3, report all).
- Report counts (videos, queries, negatives) with every table. Report null and negative results.

## 6. Reproducibility artifacts (per run)

`thesis/experiments/runs/<YYYY-MM-DD>_<member>_<name>/` (git-ignored) containing: `config.yaml`, `command.txt`, `git_commit.txt`, `env.txt` (pip freeze + GPU/driver), `predictions.jsonl` (video_id, query_id, ranked segments, scores, frames_decoded, timings), `metrics.json`, `log.txt`. Copy a one-line summary into `thesis/experiments/results.md`. Configs (small) are committed in `thesis/experiments/configs/`.

## 7. Failure modes to block

- Efficiency claims that ignore decoding cost.
- Thresholds or normalization tuned on test.
- Short-clip-only evaluation presented as long-video evidence.
- Query-level splits (leakage across the same video).
- Cherry-picked qualitative examples without a failure gallery.
