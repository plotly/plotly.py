# Code style

ruff owns the formatting of Python code. This document covers the judgment calls that the formatter cannot make.

## Formatting

`pyproject.toml` pins the ruff version in the `dev_core` dependency group. Use that version, because a different version can format the same code differently.

Run the formatter on every Python file that you add or change:

```bash
ruff format <path>
```

The whole repository already passes `ruff format --check .`, so the formatter changes only the lines that you wrote. The `Check Python code formatting` CI job runs the same check.

Run the linter on the same files:

```bash
ruff check <path>
```

The repository does not pass `ruff check .`, and CI does not run the linter. The "Formatting" section of [CONTRIBUTING.md](../CONTRIBUTING.md) shows `ruff check .`, but that command reports the old findings in every file. Fix a finding in a line that you wrote. Leave the findings in the other lines alone.

## Python versions

Write code that runs on the oldest Python version in `requires-python`. Do not use a feature from a newer version, such as `tomllib` or `typing.Self` on Python 3.10.

Use f-strings in the lines that you add. Do not convert the rest of the file. A pull request that modernizes a whole file hides the real change from the reviewer.

## Optional dependencies

numpy, pandas, and the other dataframe libraries are optional. A figure built from plain lists must import none of them. `test_init/test_dependencies_not_imported.py` enforces this.

- Import an optional module inside the function that needs it, or get it with `get_module` from `_plotly_utils/optional_imports.py`
- In `plotly/express/`, use the narwhals API (`narwhals.stable.v1`) for dataframe work. Do not call pandas, polars, or pyarrow directly. A direct call breaks the other backends.

## Extend what exists

Update the existing function instead of adding a helper beside it. A new helper that overlaps an old one leaves the reader with two ways to do one thing, and the old one keeps its callers.

Before you write a helper, search for the behavior:

- `_plotly_utils/utils.py` and `plotly/utils.py` for the general helpers
- `plotly/express/_core.py` for argument processing and dataframe handling in `px`
- `plotly/colors/` and `_plotly_utils/colors/` for color conversion and the color scales

## Do not rename for taste

Keep the diff focused on behavior. Rename an identifier only when the change makes the old name actively wrong. A rename spreads the diff across files and blocks `git blame`.

Do not abbreviate words that the codebase spells out. Write `figure`, not `fg`.

## Comments

- Do not rewrite a comment when the replacement means the same thing. Leave the author's phrasing alone.
- Delete a comment that restates the code. `# add the trace` above `fig.add_trace(trace)` is noise.
- Code must be self-documenting where possible
- An inline comment gives the reason for the code, not a translation of it
- A docstring is a contract: what the unit does, what the caller supplies, what it returns, and how it fails. See [writing-style.md](writing-style.md).
- Default to no comment. A comment must earn its place for a future maintainer reading the code cold. It must explain *why* something non-obvious is there, never how it was discovered. Naming the specific call site, flag, or test that motivated a defensive line is noise.

## Docstrings

Use the numpydoc sections that `plotly/basedatatypes.py` uses. Write the text by the rules in [writing-style.md](writing-style.md):

```python
def scale_sizes(sizes, max_size):
    """
    Scale marker sizes so that the largest size equals max_size.

    Parameters
    ----------
    sizes: list of float
        Marker sizes, each zero or more
    max_size: float
        Size of the largest marker, in pixels

    Returns
    -------
    list of float
        The scaled sizes. An empty input returns an empty list.
    """
```

The `px` functions build their docstrings from `plotly/express/_doc.py`. Put the text for a new `px` argument in the `docs` dictionary in that file, not in the function.

## Markdown

- Default to writing long sentences without line breaks. Only add line breaks for long lines if the surrounding text uses them.

## Efficiency beats cleverness

A figure can carry a million points, and `px` processes a whole dataframe on every call. So the code that runs per row pays for every abstraction.

- Use a vectorized dataframe or numpy operation over a column. Do not loop over rows in Python.
- Do not convert a column to a Python list when the next step accepts the column
- Do not copy a dataframe without a reason. Never mutate the dataframe or the lists that the caller passed in.
- Walk the data once. A short expression that hides a second pass, or an O(n²) scan, costs more than ten plain lines that scan once.
- Never reach for a clever construct to save a line in a hot path. The reviewer must see the cost of the code from the shape of the code.

Outside the data paths, clarity wins. Argument checks and figure layout run once per call, so write them for the reader.
