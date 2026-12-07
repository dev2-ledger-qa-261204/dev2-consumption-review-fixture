<!-- coderabbit-ai-generated:v1 -->

# Synthetic review queue

This dependency-free page provides fictional pull requests for testing review state filters.

Run from the repository root:

```sh
python3 -m http.server 8000 --directory verify-fixture
```

Open http://localhost:8000/. The filter should show all four pull requests initially, two awaiting review, one with changes requested, and one approved.
