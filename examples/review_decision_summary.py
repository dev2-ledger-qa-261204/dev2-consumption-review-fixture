"""Count synthetic pull request review decisions by their state.

Run with ``python3 examples/review_decision_summary.py`` to see a sample summary.
"""

from collections import Counter
import json
from typing import Dict, Iterable, Mapping


def count_review_decisions(reviews: Iterable[Mapping[str, str]]) -> Dict[str, int]:
    """Return the number of review records in each state.

    Each review must have a ``state`` key. State names are counted as provided,
    including states not present in the example data.
    """
    return dict(Counter(review["state"] for review in reviews))


def main() -> None:
    reviews = [
        {"state": "APPROVED"},
        {"state": "CHANGES_REQUESTED"},
        {"state": "APPROVED"},
        {"state": "COMMENTED"},
    ]
    print(json.dumps(count_review_decisions(reviews), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
