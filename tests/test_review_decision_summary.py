import unittest

from examples.review_decision_summary import count_review_decisions


class CountReviewDecisionsTests(unittest.TestCase):
    def test_counts_multiple_states_and_repeated_decisions(self):
        reviews = [
            {"state": "APPROVED"},
            {"state": "CHANGES_REQUESTED"},
            {"state": "APPROVED"},
            {"state": "COMMENTED"},
            {"state": "DISMISSED"},
        ]

        self.assertEqual(
            count_review_decisions(reviews),
            {"APPROVED": 2, "CHANGES_REQUESTED": 1, "COMMENTED": 1, "DISMISSED": 1},
        )

    def test_empty_input_has_no_counts(self):
        self.assertEqual(count_review_decisions([]), {})

    def test_accepts_a_generator_and_preserves_state_names(self):
        reviews = ({"state": state} for state in ("CUSTOM", "CUSTOM", "approved"))

        self.assertEqual(count_review_decisions(reviews), {"CUSTOM": 2, "approved": 1})


if __name__ == "__main__":
    unittest.main()
