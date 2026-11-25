# Typing examples

Small apps that show the type annotations plotly.py supports. Each one must
type-check with no errors under both mypy and pyright, against the built
wheel. Run them from the repository root:

```
uv run python commands.py typecheck
```

A line that is meant to be rejected ends with `# type: ignore[...]`. The check
fails if such a line stops being an error.

These files are not pytest tests and pytest does not collect this directory.
The exception is `test_suppressions.py`, a guardrail for the typing rollout
that is removed when the rollout is complete.
