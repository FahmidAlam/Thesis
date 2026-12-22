# Metrics

Reference implementation: `thesis/src/rare_event_retrieval/metrics.py` (tested in `thesis/tests/test_metrics.py`). Use it rather than re-implementing.

## Localization (queries whose event is present)

| Metric | Plain English | Definition |
|---|---|---|
| tIoU | How much the predicted time span overlaps the true one | \|pred ∩ gt\| / \|pred ∪ gt\| |
| R@K, tIoU=m | Share of queries where one of the top-K predictions overlaps the truth by at least m | standard m ∈ {0.3, 0.5, 0.7}, K ∈ {1, 5} |
| mIoU | Average overlap of the top-1 prediction | mean tIoU of top-1 |
| mAP@tIoU (QVHighlights-style) | Ranking quality when multiple moments are allowed | follow the benchmark's official script |

## Absent-event rejection (present vs. absent queries)

| Metric | Plain English |
|---|---|
| AUROC | Probability that a random present-event query scores higher than a random absent-event query (0.5 = chance) |
| FPR@95%TPR | Share of absent queries wrongly answered when the threshold still accepts 95% of present ones (false alarms) |
| Accept/reject accuracy at the dev-frozen threshold | What a user would see in practice |

Report both kinds of metric together. A system can look good on R@K but raise many false alarms.

## Efficiency (report alongside accuracy)

- Frames **decoded** per video-minute (not just frames encoded).
- Decode time, encoder time, search/ranking time, measured separately (wall clock, same machine).
- Peak GPU VRAM and host RAM; feature-cache size on disk.
- Plot accuracy vs. budget curves (Pareto), not a single operating point.

## Text-to-video retrieval (if the review compares TVR work)

R@1/5/10, median rank (MdR), mean rank (MnR): standard on MSR-VTT-style benchmarks.

## Video anomaly detection (if the review compares VAD work)

Frame-level ROC-AUC (UCF-Crime convention) and average precision (XD-Violence convention). Check each paper's exact protocol before comparing numbers across papers.

## Statistics

- Sampling unit = source video (not query, not frame). Use a **video-cluster bootstrap** (resample videos, keep all their queries) for 95% CIs, and paired bootstrap for method differences.
- Report the number of videos and queries behind every number.
- Never compare numbers across papers that used different splits/protocols without saying so.
