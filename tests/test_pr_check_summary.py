"""Tests for the synthetic pull request check summary example."""

import unittest

from examples.pr_check_summary import summarize_checks


class SummarizeChecksTests(unittest.TestCase):
    def test_empty_input(self):
        self.assertEqual(
            summarize_checks([]),
            {
                "total": 0,
                "counts": {"passed": 0, "failed": 0, "pending": 0, "skipped": 0},
                "overall": "no checks",
            },
        )

    def test_failure_takes_precedence_and_all_outcomes_are_counted(self):
        checks = [
            ("unit tests", "passed"),
            ("lint", "failed"),
            ("integration tests", "pending"),
            ("optional checks", "skipped"),
            ("security", "failed"),
        ]
        self.assertEqual(
            summarize_checks(checks),
            {
                "total": 5,
                "counts": {"passed": 1, "failed": 2, "pending": 1, "skipped": 1},
                "overall": "failed",
            },
        )

    def test_pending_takes_precedence_over_passed(self):
        checks = ((name, outcome) for name, outcome in [
            ("unit tests", "passed"), ("integration tests", "pending")
        ])
        self.assertEqual(summarize_checks(checks)["overall"], "pending")

    def test_passed_and_skipped_checks(self):
        self.assertEqual(
            summarize_checks([("unit tests", "passed"), ("optional", "skipped")])["overall"],
            "passed",
        )
        self.assertEqual(summarize_checks([("optional", "skipped")])["overall"], "skipped")

    def test_unknown_outcome_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Unknown outcome.*lint.*cancelled"):
            summarize_checks([("lint", "cancelled")])


if __name__ == "__main__":
    unittest.main()
