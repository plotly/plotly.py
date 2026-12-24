# Testing

pytest runs every Python test. Percy compares screenshots of a fixed set of figures in CI. "Testing" in [CONTRIBUTING.md](../CONTRIBUTING.md) gives the basic commands.

## The suites

| Folder | Covers | Needs |
|---|---|---|
| `tests/test_core/` | `graph_objects`, figure methods, subplots, the widget backend | the `dev_core` dependency group |
| `tests/test_optional/` | `px`, figure factories, `mpl_to_plotly`, Kaleido | the `dev` dependency group. `test_kaleido/` also needs Chrome. |
| `tests/test_io/` | `plotly.io` | the `dev` dependency group |
| `tests/test_plotly_utils/` | `_plotly_utils/`, including the validators | the `dev` dependency group |
| `test_init/` | lazy imports, and that a plain figure imports no numpy or pandas | run each file alone with `-x` |
| `tests/percy/` | screenshots of fixed `px` figures | CI only |

## Which test does your change need

| The change affects | Write |
|---|---|
| a figure property, a default, or a return value | a pytest test that asserts on `fig.data`, `fig.layout`, or `fig.to_dict()` |
| `px` data handling | a pytest test that takes the `constructor` or `backend` fixture from `tests/test_optional/test_px/conftest.py`, so the test runs with each dataframe backend |
| an error for bad input | a pytest test with `pytest.raises` and a `match` on the message |
| the rendered look of a figure | a pytest test for the figure JSON, plus a screenshot in the pull request |
| a refactor with no behavior change | nothing new. The existing suites are the test. |

A test that asserts on the figure JSON states the expected value, so it explains itself and it fails with a readable message. Prefer that test whenever an assertion can express the change.

## Update a test before you add one

Find the file that already covers the area and extend it. A new test file for behavior that an existing file owns splits the coverage, and the next reader finds only one half.

Write or modify a test for every behavior change. A bug fix needs a test that fails before the fix.

## What an agent runs, and what it does not

Run the test files that your change affects:

```bash
python -m pytest tests/test_optional/test_px/test_px_input.py
```

Run one test with `-k`:

```bash
python -m pytest tests/test_optional/test_px/test_px_input.py -k "test_numpy_labels"
```

Run the core suite before you hand the work back. The suite is fast.

```bash
python -m pytest tests/test_core
```

`tests/test_optional/test_kaleido/` starts Chrome. If Chrome is not installed, name the tests and let the human run them.

Do not run Percy. The Percy job runs in CI, and a human reviews the screenshot diffs.

A passing test suite does not prove that a visual change is right. If your change changes what a figure looks like, look at the rendered figure before you propose the work. [build-and-tooling.md](build-and-tooling.md) says how. If you cannot see the figure, say so and hand the change to a human. See [boundaries.md](boundaries.md).

## CI failures worth knowing

The files in [.github/workflows/](../.github/workflows/) hold the full set of jobs, and they are the authority. Most job names say what broke. Four failures do not point at their own fix.

| Failed job | What to do |
|---|---|
| `Check changelog` | Add an entry to `CHANGELOG.md`. If the change warrants no entry, ask a human to apply the `no-changelog` label. |
| `Check Python codegen` | Run `python commands.py codegen` and commit the output. Never edit the generated files by hand. |
| `Check JS build` | Build the bundles in `js/` and commit the output. See [build-and-tooling.md](build-and-tooling.md). |
| `Check Python code formatting` | Run `ruff format` on the files that you changed. Use the ruff version that `pyproject.toml` pins. |
