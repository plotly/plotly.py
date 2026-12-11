# Build and tooling

## Python

plotly.py supports every Python version in `requires-python` in `pyproject.toml`. The repository uses [uv](https://docs.astral.sh/uv/) for environments and dependencies.

## First-time setup

```bash
uv venv --python 3.12
source .venv/bin/activate
uv sync --extra dev
```

`uv sync` also makes an editable install, so a test run uses your current code. If `uv sync` changes `uv.lock` and you did not change a dependency, discard the change to `uv.lock`.

## Codegen

Run codegen after a change to the Python files under `codegen/`:

```bash
python commands.py codegen
```

Codegen deletes `plotly/graph_objs/` and `plotly/validators/` and writes them again. It also writes `plotly/graph_objects/__init__.py` again. It then runs `ruff format` on the output. Commit the result. The `Check Python codegen` CI job fails when the committed files differ from a fresh run.

## The JavaScript bundles

Build the bundles only after a change under `js/`. Ask the human first, as [boundaries.md](boundaries.md) says.

Many machines here manage node with asdf. If a node command reports "command not found", put the shims on the path first.

```bash
export PATH="$HOME/.asdf/shims:$PATH"
```

```bash
cd js
npm ci
npm run build
```

The build writes `plotly/labextension/` and `plotly/package_data/widgetbundle.js`. Commit the result. The `Check JS build` CI job fails when the committed files differ from a fresh build.

## plotly.js updates

The maintainers update the plotly.js version with `python commands.py updateplotlyjs`. The command downloads files, runs codegen, and runs npm. Do not run it without a request. "Updating to a New Version of plotly.js" in [CONTRIBUTING.md](../CONTRIBUTING.md) gives the steps.

## Look at a figure

Write the figure to an HTML file and open the file in a browser:

```bash
python -c "import plotly.express as px; px.scatter(x=[1, 2], y=[3, 4]).write_html('/tmp/fig.html')"
```

`fig.write_image` needs Kaleido and a Chrome install. If neither is available, use the HTML file.

## Generated files you must never hand-edit

- `plotly/graph_objs/`
- `plotly/validators/`
- `plotly/graph_objects/__init__.py`
- `codegen/resources/plot-schema.json`
- `plotly/package_data/plotly.min.js`
- `plotly/package_data/widgetbundle.js`
- `plotly/labextension/`
- `plotly/package_data/templates/`
- `plotly/offline/_plotlyjs_version.py`

Change the source and run the generator again instead.
