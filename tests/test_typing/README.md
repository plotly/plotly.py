# Typing examples

Small apps that show the type annotations plotly.py supports.
Each one must type-check with no errors against the built wheel.
Run them from the repository root:

```
uv run python commands.py typecheck
```

A line that is meant to be rejected ends with `# type: ignore[...]  # ty: ignore[...]`: the first comment is read by mypy and pyright, the second by ty.
The check fails if such a line stops being an error.

These files are not pytest tests and pytest does not collect this directory.
