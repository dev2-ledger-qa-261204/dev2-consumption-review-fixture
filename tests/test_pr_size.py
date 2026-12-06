import unittest

from examples.pr_size import pull_request_size


class PullRequestSizeTests(unittest.TestCase):
    def test_size_boundaries(self):
        for additions, deletions, expected in [
            (0, 0, "small"),
            (30, 20, "small"),
            (50, 1, "medium"),
            (100, 100, "medium"),
            (200, 1, "large"),
        ]:
            with self.subTest(additions=additions, deletions=deletions):
                self.assertEqual(pull_request_size(additions, deletions), expected)

    def test_negative_counts_are_rejected(self):
        for additions, deletions in [(-1, 0), (0, -1)]:
            with self.subTest(additions=additions, deletions=deletions):
                with self.assertRaises(ValueError):
                    pull_request_size(additions, deletions)


if __name__ == "__main__":
    unittest.main()
