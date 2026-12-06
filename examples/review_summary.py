def summarize_open_reviews(reviews):
    """Summarize open reviews by author for the public QA fixture."""
    counts = {}
    for review in reviews:
        if review["state"] == "open":
            author = review["author"]
            counts[author] = counts.get(author, 0) + 1
    return sorted(counts.items())
