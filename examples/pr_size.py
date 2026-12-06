"""Example pull request size labels for the synthetic review fixture."""


def pull_request_size(additions: int, deletions: int) -> str:
    """Label a change by total changed lines using example thresholds."""
    if additions < 0 or deletions < 0:
        raise ValueError("line counts must be non-negative")

    changed_lines = additions + deletions
    if changed_lines <= 50:
        return "small"
    if changed_lines <= 200:
        return "medium"
    return "large"
