"""Evaluation metrics for natural-language temporal localization in long videos.

Pure Python (standard library only) so every teammate can run it without a GPU.

Conventions
-----------
* A segment is a ``(start, end)`` pair in seconds with ``end > start``.
* For each query, predictions are a ranked list of segments (best first).
* Absent-event queries (the event does not occur in the video) are scored only by
  the rejection metrics, never by Recall@K/mIoU.

Metrics
-------
* ``temporal_iou``: overlap of two segments divided by their union.
* ``recall_at_k``: share of queries whose top-K predictions contain at least one
  segment with tIoU >= threshold ("R@K, tIoU=m", as in Charades-STA / UCA papers).
* ``mean_iou``: mean tIoU of the top-1 prediction over queries.
* ``auroc``: area under the ROC curve for separating present-event queries
  (label 1) from absent-event queries (label 0) using a confidence score.
* ``fpr_at_tpr``: false-alarm rate on absent queries at the threshold that keeps
  the requested true-event recall.
"""

from __future__ import annotations

import math
from typing import Iterable, Sequence

Segment = tuple[float, float]


def _check_segment(seg: Segment) -> None:
    start, end = seg
    if not (math.isfinite(start) and math.isfinite(end)):
        raise ValueError(f"segment bounds must be finite: {seg}")
    if end <= start:
        raise ValueError(f"segment end must be greater than start: {seg}")


def temporal_iou(pred: Segment, gt: Segment) -> float:
    """Temporal intersection-over-union of two segments, in [0, 1]."""
    _check_segment(pred)
    _check_segment(gt)
    inter = max(0.0, min(pred[1], gt[1]) - max(pred[0], gt[0]))
    union = max(pred[1], gt[1]) - min(pred[0], gt[0])
    return inter / union


def recall_at_k(
    predictions: Sequence[Sequence[Segment]],
    ground_truths: Sequence[Segment],
    k: int,
    iou_threshold: float,
) -> float:
    """Fraction of queries with a correct segment among the top-``k`` predictions.

    ``predictions[i]`` is the ranked list for query ``i``; ``ground_truths[i]`` its
    annotated segment. A query with no predictions counts as a miss.
    """
    if len(predictions) != len(ground_truths):
        raise ValueError("predictions and ground_truths must have equal length")
    if not predictions:
        raise ValueError("no queries to evaluate")
    if k < 1:
        raise ValueError("k must be >= 1")
    if not 0.0 < iou_threshold <= 1.0:
        raise ValueError("iou_threshold must be in (0, 1]")
    hits = 0
    for preds, gt in zip(predictions, ground_truths):
        if any(temporal_iou(p, gt) >= iou_threshold for p in list(preds)[:k]):
            hits += 1
    return hits / len(predictions)


def mean_iou(
    predictions: Sequence[Sequence[Segment]], ground_truths: Sequence[Segment]
) -> float:
    """Mean tIoU of each query's top-1 prediction (0 for queries with none)."""
    if len(predictions) != len(ground_truths):
        raise ValueError("predictions and ground_truths must have equal length")
    if not predictions:
        raise ValueError("no queries to evaluate")
    total = 0.0
    for preds, gt in zip(predictions, ground_truths):
        total += temporal_iou(preds[0], gt) if len(preds) else 0.0
    return total / len(predictions)


def auroc(scores: Sequence[float], labels: Sequence[int]) -> float:
    """ROC AUC via the Mann-Whitney U statistic; ties count as half.

    ``labels``: 1 = event present (should be accepted), 0 = absent (should be rejected).
    Higher score means "more confident the event is present".
    """
    if len(scores) != len(labels):
        raise ValueError("scores and labels must have equal length")
    pos = [s for s, y in zip(scores, labels) if y == 1]
    neg = [s for s, y in zip(scores, labels) if y == 0]
    if len(pos) + len(neg) != len(labels):
        raise ValueError("labels must be 0 or 1")
    if not pos or not neg:
        raise ValueError("need at least one positive and one negative")
    # Rank-based computation, O(n log n), average ranks for ties.
    ordered = sorted(range(len(scores)), key=lambda i: scores[i])
    ranks = [0.0] * len(scores)
    i = 0
    while i < len(ordered):
        j = i
        while j + 1 < len(ordered) and scores[ordered[j + 1]] == scores[ordered[i]]:
            j += 1
        avg_rank = (i + j) / 2.0 + 1.0
        for t in range(i, j + 1):
            ranks[ordered[t]] = avg_rank
        i = j + 1
    rank_sum_pos = sum(r for r, y in zip(ranks, labels) if y == 1)
    n_pos, n_neg = len(pos), len(neg)
    u = rank_sum_pos - n_pos * (n_pos + 1) / 2.0
    return u / (n_pos * n_neg)


def fpr_at_tpr(
    scores: Sequence[float], labels: Sequence[int], target_tpr: float = 0.95
) -> float:
    """False-positive rate on absent queries at the highest threshold reaching ``target_tpr``.

    Accept a query when ``score >= threshold``. Reports the share of absent-event
    queries wrongly accepted when at least ``target_tpr`` of present-event queries
    are accepted (e.g. FPR@95%TPR).
    """
    if not 0.0 < target_tpr <= 1.0:
        raise ValueError("target_tpr must be in (0, 1]")
    pos = sorted((s for s, y in zip(scores, labels) if y == 1), reverse=True)
    neg = [s for s, y in zip(scores, labels) if y == 0]
    if not pos or not neg:
        raise ValueError("need at least one positive and one negative")
    needed = math.ceil(target_tpr * len(pos) - 1e-12)
    threshold = pos[needed - 1]
    return sum(1 for s in neg if s >= threshold) / len(neg)


def summarize(
    predictions: Sequence[Sequence[Segment]],
    ground_truths: Sequence[Segment],
    ks: Iterable[int] = (1, 5),
    thresholds: Iterable[float] = (0.3, 0.5, 0.7),
) -> dict[str, float]:
    """Standard table row: R@K for each (K, tIoU) plus mIoU, as percentages."""
    row: dict[str, float] = {}
    for k in ks:
        for m in thresholds:
            row[f"R@{k},tIoU={m}"] = 100.0 * recall_at_k(predictions, ground_truths, k, m)
    row["mIoU"] = 100.0 * mean_iou(predictions, ground_truths)
    return row
