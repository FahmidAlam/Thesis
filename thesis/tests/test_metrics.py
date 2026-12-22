"""Unit tests for rare_event_retrieval.metrics.

Run from the repository root:  python -m unittest discover -s thesis/tests
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from rare_event_retrieval.metrics import (  # noqa: E402
    auroc,
    fpr_at_tpr,
    mean_iou,
    recall_at_k,
    summarize,
    temporal_iou,
)


class TemporalIoU(unittest.TestCase):
    def test_identical(self):
        self.assertAlmostEqual(temporal_iou((10, 20), (10, 20)), 1.0)

    def test_partial_overlap(self):
        # intersection 5, union 15
        self.assertAlmostEqual(temporal_iou((0, 10), (5, 15)), 5 / 15)

    def test_disjoint(self):
        self.assertEqual(temporal_iou((0, 5), (6, 10)), 0.0)

    def test_contained(self):
        self.assertAlmostEqual(temporal_iou((2, 4), (0, 10)), 0.2)

    def test_invalid_segment(self):
        with self.assertRaises(ValueError):
            temporal_iou((5, 5), (0, 10))


class RecallAndMIoU(unittest.TestCase):
    def setUp(self):
        self.gts = [(10.0, 20.0), (100.0, 110.0)]
        self.preds = [
            [(10.0, 20.0), (50.0, 60.0)],       # top-1 exact
            [(0.0, 5.0), (102.0, 110.0)],       # correct only at rank 2 (tIoU 0.8)
        ]

    def test_recall_at_1(self):
        self.assertAlmostEqual(recall_at_k(self.preds, self.gts, 1, 0.5), 0.5)

    def test_recall_at_5(self):
        self.assertAlmostEqual(recall_at_k(self.preds, self.gts, 5, 0.7), 1.0)

    def test_empty_predictions_count_as_miss(self):
        self.assertEqual(recall_at_k([[]], [(0.0, 1.0)], 1, 0.5), 0.0)
        self.assertEqual(mean_iou([[]], [(0.0, 1.0)]), 0.0)

    def test_mean_iou(self):
        self.assertAlmostEqual(mean_iou(self.preds, self.gts), 0.5)

    def test_summarize_keys(self):
        row = summarize(self.preds, self.gts)
        self.assertIn("R@1,tIoU=0.5", row)
        self.assertAlmostEqual(row["mIoU"], 50.0)


class Rejection(unittest.TestCase):
    def test_auroc_perfect(self):
        self.assertAlmostEqual(auroc([0.9, 0.8, 0.2, 0.1], [1, 1, 0, 0]), 1.0)

    def test_auroc_ties_half(self):
        self.assertAlmostEqual(auroc([0.5, 0.5], [1, 0]), 0.5)

    def test_auroc_known_value(self):
        # pairs (pos,neg): (0.8,0.6)+ (0.8,0.9)- (0.4,0.6)- (0.4,0.9)- -> 1/4
        self.assertAlmostEqual(auroc([0.8, 0.4, 0.6, 0.9], [1, 1, 0, 0]), 0.25)

    def test_fpr_at_tpr(self):
        scores = [0.9, 0.8, 0.7, 0.6, 0.85, 0.5, 0.1]
        labels = [1, 1, 1, 1, 0, 0, 0]
        # TPR 0.5 -> threshold 0.8 -> negatives >= 0.8: {0.85} -> 1/3
        self.assertAlmostEqual(fpr_at_tpr(scores, labels, 0.5), 1 / 3)
        # TPR 1.0 -> threshold 0.6 -> negatives >= 0.6: {0.85} -> 1/3
        self.assertAlmostEqual(fpr_at_tpr(scores, labels, 1.0), 1 / 3)

    def test_requires_both_classes(self):
        with self.assertRaises(ValueError):
            auroc([0.1, 0.2], [1, 1])


if __name__ == "__main__":
    unittest.main()
