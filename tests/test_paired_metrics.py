import unittest
from src.paired_metrics import paired_counts

class TestPairedMetrics(unittest.TestCase):
    def test_manuscript_figure_5_counts(self):
        # Synthetic arrays constructed from aggregate Figure 5 counts, not dataset rows.
        starts = ["abstain"] * 170 + ["cite"] * 26
        outcomes = ["abstain"] * 163 + ["cite"] * 7 + ["abstain"] * 7 + ["cite"] * 19
        counts = paired_counts(starts, outcomes)
        self.assertEqual((counts["both_abstain"], counts["lost"], counts["restored"], counts["both_cite"]), (163, 7, 7, 19))
        self.assertEqual(counts["start_false_citations"], 26)
        self.assertEqual(counts["outcome_false_citations"], 26)
    def test_empty_and_invalid(self):
        self.assertIsNone(paired_counts([], [])["loss_rate"])
        with self.assertRaises(ValueError):
            paired_counts(["cite"], [])
        with self.assertRaises(ValueError):
            paired_counts(["other"], ["cite"])

if __name__ == "__main__":
    unittest.main()
