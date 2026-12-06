"""Summarize synthetic changed file paths by their final file extension.

Run with ``python3 examples/file_type_summary.py`` to see the example output.
Extensions are case insensitive; dotfiles without a suffix and names ending in
a dot are grouped with files that have no extension.
"""

from collections import Counter
from pathlib import PurePosixPath
from typing import Iterable


NO_EXTENSION = "(no extension)"


def summarize_file_types(paths: Iterable[str]) -> dict[str, int]:
    """Count each path by its final suffix, including the leading dot."""
    counts: Counter[str] = Counter()
    for path in paths:
        suffix = PurePosixPath(path).suffix.lower()
        counts[suffix if len(suffix) > 1 else NO_EXTENSION] += 1
    return dict(counts)


if __name__ == "__main__":
    changed_files = [
        "src/app.py",
        "tests/test_app.py",
        "docs/guide.MD",
        "assets/logo.svg",
        "Makefile",
    ]
    for extension, count in sorted(summarize_file_types(changed_files).items()):
        print(f"{extension}: {count}")
