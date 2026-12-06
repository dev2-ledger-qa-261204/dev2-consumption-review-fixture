import unittest

from examples.file_type_summary import NO_EXTENSION, summarize_file_types


class FileTypeSummaryTests(unittest.TestCase):
    def test_counts_final_extensions_case_insensitively(self):
        paths = [
            "src/app.py",
            "tests/test_app.PY",
            "docs/guide.md",
            "archive/data.tar.gz",
            "assets/logo.svg",
        ]
        self.assertEqual(
            summarize_file_types(paths),
            {".py": 2, ".md": 1, ".gz": 1, ".svg": 1},
        )

    def test_groups_files_without_extensions(self):
        paths = ["Makefile", "config/.env", "dir.with.dots/LICENSE", "notes."]
        self.assertEqual(summarize_file_types(paths), {NO_EXTENSION: 4})

    def test_empty_input(self):
        self.assertEqual(summarize_file_types([]), {})

    def test_accepts_an_iterable(self):
        paths = (path for path in ["src/a.py", "src/b.py"])
        self.assertEqual(summarize_file_types(paths), {".py": 2})


if __name__ == "__main__":
    unittest.main()
