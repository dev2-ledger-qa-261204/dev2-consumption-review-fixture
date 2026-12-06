"""Summarize synthetic pull request checks without external dependencies.

Run ``python examples/pr_check_summary.py`` to see a sample summary.
Each check is a (name, outcome) pair; outcomes are passed, failed, pending,
or skipped. A failure takes precedence over pending checks, and skipped checks
alone do not count as a pass.
"""

from collections import Counter
import json


OUTCOMES = ("passed", "failed", "pending", "skipped")


def summarize_checks(checks):
    """Return counts and an overall outcome for an iterable of check pairs."""
    counts = Counter()
    for name, outcome in checks:
        if outcome not in OUTCOMES:
            raise ValueError(f"Unknown outcome for {name!r}: {outcome!r}")
        counts[outcome] += 1

    total = sum(counts.values())
    if not total:
        overall = "no checks"
    elif counts["failed"]:
        overall = "failed"
    elif counts["pending"]:
        overall = "pending"
    elif counts["passed"]:
        overall = "passed"
    else:
        overall = "skipped"

    return {
        "total": total,
        "counts": {outcome: counts[outcome] for outcome in OUTCOMES},
        "overall": overall,
    }


if __name__ == "__main__":
    synthetic_checks = [
        ("unit tests", "passed"),
        ("lint", "passed"),
        ("integration tests", "pending"),
    ]
    print(json.dumps(summarize_checks(synthetic_checks), indent=2))
