# Contributing

Thank you for your interest in contributing to plotly.py!
We are actively looking for diverse contributors with diverse background and skills.

This guide starts with a general description of the different ways to contribute to plotly.py,
then explains the technical aspects of preparing your contribution.

## Code of Conduct

Please note that all contributos are required to abide by our [Code of Conduct](CODE_OF_CONDUCT.md).

## Different Ways to Contribute

There are many ways to contribute to plotly.py.
To do any effectively,
it is important to understand the structure of the code and the repository.

-   The [`plotly.graph_objects`](https://plotly.com/python/graph-objects/) module (usually imported as `go`)
    is [generated from the plotly.js schema](https://plotly.com/python/figure-structure/),
    so changes to be made in this package need to be contributed to [plotly.js](https://github.com/plotly/plotly.js)
    or to the code generation system in `./codegen/`.
    Code generation creates traces and layout classes that have a direct correspondence to their JavaScript counterparts,
    while higher-level methods that work on figures regardless of the current schema (e.g., `BaseFigure.for_each_trace`)
    are defined in `plotly/basedatatypes.py`.
    Additional helper methods such as `update_layout` `add_trace` are also defined there for the `Figure` object.

-   The [`plotly.express`](https://plotly.com/python/plotly-express/) module (usually imported as `px`)
    is a high-level API that uses `graph_objects` under the hood.
    Its code is in `plotly/express/`.
    Plotly Express functions generally concern themselves with formatting data and creating figures out of `plotly.graph_objects` instances;
    they are designed to be consistent with each other and to do as little computation in Python as possible.

-   Other pure-Python submodules include `plotly.io` (a low-level interface for displaying, reading and writing figures)
    and `plotly.subplots` (helper function for layout of multi-plot figures)

-   Tests are found in `tests`.
    These are organized in subdirectories according to what they test:
    see the "Setup" section below for more details.

-   Documentation is found in `doc/`, and its structure is described in [its README file](doc/README.md).
    The documentation is a great place to start contributing,
    since you can add or modify examples without setting up a full environment.

Code and documentation are not the only way to contribute:
you can also help by:

-   Reporting bugs at <https://github.com/plotly/plotly.py/issues>. Please take a moment to see if your problem has already been reported, and if so, add a reaction or new information to the existing issue; we will try to prioritize those that affect the most people.

-   Submitting feature requests (also at <https://github.com/plotly/plotly.py/issues>). Again, please add a reaction or new information to an existing issue if the feature you want has already been requested.

-   Helping other users on the community forum at <https://community.plot.ly/>.

If you'd like to know more,
we recommend reading [How to Contribute to Open Source](https://opensource.guide/how-to-contribute/).

## How do changes get made to plotly.py?

This project has a strong commitment to backwards compatibility. Thus a change to the current behavior of the library is limited to a major release, or the maintainers do not accept it. The exception is a bug fix for a case where the current output is incorrect, nonsensical, or otherwise problematic.

The [contribution flowchart](#contribution-flowchart) at the end of this document shows these steps as a diagram. The basic process for adding new features or fixing bugs is as follows:

1. **Discussion** - A user creates an issue to discuss the use case for the new feature or bug fix
    - Search the open and closed issues first. A closed issue often records the reason that an idea was declined.
    - New issues must use one of the provided templates. Those not using a template will be closed.
    - Issues that report or request the following could be approved:
        - A bug or regression that could affect many users
        - A feature that will improve or expand the library
        - A performance problem in a realistic figure
        - A documentation page that is wrong or incomplete
    - Issues that report or request the following are usually declined:
        - A problem that no user ran into, found only in the code or with a tool
        - A refactor, rename, formatting change, or syntax update
        - A typo in code comments, tests, or other text that users do not see
        - A change to current behavior outside a major release, unless the current output is incorrect
    - Only a maintainer can approve an issue. Reactions and agreement from other users do not count as approval.
    - If a maintainer adds the `needs-info` label, reply in a comment with the information. If the issue author does not reply in a set number of days, a workflow closes the issue.
2. **Issue Approval** - Work should not begin until the plan from the discussion is approved. Maintainers will add the `ready-for-pr` label at this point.
    - A maintainer can confirm a bug but leave the issue without the `ready-for-pr` label. Pull requests for such an issue will not be accepted until a maintainer adds the label.
    - Anyone can work on a `ready-for-pr` issue that has no assignee
    - To reserve an issue, comment on the issue and ask for it. A maintainer then assigns you. Only an assignee can open a pull request for an assigned issue.
    - An issue can have more than one assignee. Any of them can work on the issue.
    - If you can no longer work on the issue, say so in the issue so that a maintainer can assign someone else
    - If an assignee opens no pull request for the issue in a set number of days, a workflow removes the assignee
    - If a `ready-for-pr` issue has no assignee and no new pull request for several months, a workflow removes the label
3. **Pull Request** - Anyone can now create a pull request for an unassigned issue. For an assigned issue, only an assignee can. Every pull request needs a linked issue. Pull requests without a linked issue will not be accepted.
    - Link the issue with a [closing keyword](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/using-keywords-in-issues-and-pull-requests) in the pull request body, for example `Closes #1234`
    - The linked issue must be open and have the `ready-for-pr` label
    - A pull request for an issue that is assigned only to other users will be closed
    - A workflow checks each new pull request and closes it if a check fails. Fix the problem, then ask a maintainer to reopen the pull request.
    - The check runs again when a pull request reopens. To accept a pull request that fails the check, a maintainer must add the `skip-issue-check` label before reopening it. Otherwise the pull request will be closed again.
    - Keep the pull request to the approved plan. Open a new issue for other changes.
    - If a coding agent wrote the change, review the code and look at the rendered figure before you open the pull request. See [Communicating with others](#communicating-with-others).
4. **Review** - Maintainers will review the pull request, working with the original authors to ensure the code is ready for merging
    - After a maintainer review, respond with a comment or a review. A push or a reaction alone does not count as a response.
    - If the author does not respond, a workflow adds the `stale` label and posts a warning, and later closes the pull request

## Communicating with others

Everyone in this project talks with people, not with their tools. A human must write every comment and every review in an issue or a pull request.

- An agent can write the opening post of an issue or a pull request. You are responsible for the content and should review it before submitting.
- Write every later comment, reply, and answer to a review yourself, in your own words
- You can use a tool to translate or proofread text that you wrote. Keep the result close to your own words.
- Do not paste text from an agent into a comment
- You can include supporting material that an agent produced, such as reproduction steps, a table of findings, or test output. Write the rest of the comment yourself.
- Do not let an agent post comments for you
- Write every review of a pull request yourself. Do not post a review that an agent wrote.
- You are responsible for every change in your pull request, including changes that an agent wrote. Understand each change and be able to explain it yourself.

## Using a coding agent

If you prepare a contribution with a coding agent, point it at [AGENTS.md](AGENTS.md). That file and the [.agents](.agents/) folder state the rules an agent follows in this repository, including the steps it must leave to a human.

## Setup

This section explains how to set up a development environment so that you can contribute code and/or tests.
Note that if you are modifying a single documentation page,
you can do it directly on GitHub by clicking on the "Edit this page on GitHub" link without cloning the repository.

### Get a Local Copy of the Project

We use Git and GitHub to manage our project;
if you are not familiar with them,
there are great resources like <https://try.github.io/> to get you started.

The first step is to [fork the repository](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/fork-a-repo) on GitHub
so that you have your own copy to work with.
Once you have done that,
you can run the following command to get a local copy of your repository
(replacing `your_github_id` with your GitHub ID):

```bash
git clone https://github.com/your_github_id/plotly.py.git
```

You can then go into that newly-forked repository using:

```bash
cd plotly.py
```

### Create a Virtual Environment

Next,
you should create a *virtual environment* for the project
so that packages you install won't affect other projects you are working on.
We recommend using [`uv`](https://docs.astral.sh/uv/) for this:

```bash
uv venv --python 3.12
source .venv/bin/activate
```

Alternatively,
you can use [conda](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html#creating-an-environment-with-commands)
or [virtualenv](https://docs.python-guide.org/en/latest/dev/virtualenvs/)
to create and manage your virtual environment;
see those tools' documentation for more information.

### Install Packages

If you are using `uv`,
you can install all of the packages needed for developing and testing plotly.py with this command:

```bash
uv sync --group dev
```

If you are using `conda` or `virtualenv`,
or if `uv sync` does not work as you expect,
you can install all packages with pip 25.1.1 or later:

```bash
pip install -e . --group dev
```

If you're testing local changes in Jupyter Lab or Jupyter Notebook, you'll want to run these commands when you're setting up your development environment:
```bash
pip install jupyter
jupyter labextension develop .
```
If you don't run that command, your figure will not render in the Jupyter Lab/ Jupyter Notebook editors. 

If you're changing any of the code under the `js/` directory, you'll also want to run these commands:
```
cd js/
npm ci
npm run build
```

These commands also create an *editable install* of plotly.py
so that you can test your changes iteratively without having to rebuild the plotly.py package explicitly;
for more information please see
[the `pip` documentation on editable installs](https://pip.pypa.io/en/stable/topics/local-project-installs/#editable-installs)
Please note that the single quotes are needed to escape the `[]` characters.

### Formatting

This repo uses [ruff](https://astral.sh/ruff) to format Python code consistently.
(Ruff is included in `pyproject.toml`,
so you should have installed it already if you've been following along.)
You can run ruff prior to making a PR with:

```bash
ruff check .
```

### Making Your Change

Do *not* work in the `main` branch directly.
Instead,
create a new branch for your work with the following command
(replacing `your-branch` with a meaningful name):

```bash
git checkout -b your-branch
```

Once you have made your changes and tested them,
push your changes to your fork of the plotly.py repository on GitHub
and create your pull request.

> **Managing `uv.lock`**
>
> Please do _not_ commit changes to `uv.lock`
> unless you have added, removed, or changed dependencies in `pyproject.toml`.

## Opening a pull request

When creating your pull request, please follow the guidelines below. 

### Code pull request

- *Make sure you have reviewed the full [contributing notes (this file)](https://github.com/plotly/plotly.py/blob/main/CONTRIBUTING.md) and understand the structure of the package.*
- The PR links an open issue with the `ready-for-pr` label, as [How do changes get made to plotly.py?](#how-do-changes-get-made-to-plotlypy) describes.
- If your PR modifies code of `plotly.graph_objects`, the modifications should be made to the code generator, *not* the generated files.
- You have added tests or modified existing tests, as needed.
- For a new feature, you have added documentation examples (please see the doc checklist as well).
- You have added a changelog entry to `CHANGELOG.md` if changing anything substantial.
  - The CI job "Check changelog" will fail if the PR does not update `CHANGELOG.md`. To bypass this check for PRs which don't require a changelog entry (e.g. docs updates), add the `no-changelog` label to the PR.
- For a new feature or a change in behavior, you have updated the relevant docstrings in the code.

### Documentation pull request

- *Make sure you have reviewed the [`doc/README.md`](https://github.com/plotly/plotly.py/blob/main/doc/README.md) file.*
- This change runs in the current version of Plotly on PyPI and targets the `doc-prod` branch OR it targets the `main` branch.
- If this PR modifies the first example in a page or adds a new one, it is a `px` example if at all possible.
- Every new/modified example has a descriptive title and motivating sentence or paragraph.
- Every new/modified example is independently runnable.
- Every new/modified example is optimized for short line count and focuses on the Plotly/visualization-related aspects of the example rather than the computation required to produce the data being visualized.
- Meaningful/relatable datasets are used for all new examples instead of randomly-generated data where possible.
- The random seed is set if using randomly-generated data.
- New/modified remote datasets are loaded from https://plotly.github.io/datasets and added to https://github.com/plotly/datasets.
- Large computations are avoided in the new/modified examples in favour of loading remote datasets that represent the output of such computations.
- Imports are `plotly.graph_objects as go`, `plotly.express as px`, and/or `plotly.io as pio`.
- Data frames are always called `df`.
- `fig = <something>` is called high up in each new/modified example (either `px.<something>` or `make_subplots` or `go.Figure`).
- Liberal use is made of `fig.add_*` and `fig.update_*` rather than `go.Figure(data=..., layout=...)`.
- Specific adders and updaters like `fig.add_shape` and `fig.update_xaxes` are used instead of big `fig.update_layout` calls.
- `fig.show()` is at the end of each example.
- `plotly.plot()` and `plotly.iplot()` are not used in any example.
- Named colors are used instead of hex codes wherever possible.
- Code blocks are marked with `&#96;&#96;&#96;python`.


### Testing

We use [pytest](https://docs.pytest.org/) for managing and running tests.
You are strongly encouraged to write or modify tests whenever you add or change functionality;
we are more likely to review and merge PRs with tests than ones without.

If you have installed all the dependencies as explained above,
you can run all the tests with:

```bash
python -m pytest tests
```

During development,
you can speed things up by running only the tests in a particular file:

```bash
python -m pytest tests/test_io/test_to_from_json.py
```

See [pytest's documentation](https://docs.pytest.org/) for more details.

## Advanced

### Generating the JavaScript Bundles for Jupyter

If you make changes to any files in the `js/` directory,
you must run `npm install && npm run build` in the `js/` directory to rebuild the FigureWidget and JupyterLab extension.
You must then commit the build artifacts produced in `plotly/labextension`.
A CI job will verify that this step has been done correctly.

### Jupyter

The `js/` directory contains Javascript code which helps use Plotly in Jupyter notebooks.
Two kinds of Jupyter support are included:

1.  **Mime Renderer JupyterLab extension**:
    This is the default renderer for Plotly `Figure()` objects in Jupyter notebooks.
    The Plotly mime renderer JupyterLab extension is used automatically by JupyterLab (and Jupyter Notebook)
    when it sees the MIME type `application/vnd.plotly.v1+json` in the notebook output.
    The MIME renderer loads `plotly.js` a single time and references it each time a Plotly figure is used in the notebook,
    which allows us to avoid embedding `plotly.js` in the notebook output.
    The JupyterLab extension source code is located at `js/src/mimeExtension.ts`
    and the compiled extension code is located at `plotly/labextension` in the built Python package.
    The command `jupyter-builder build` (which is one of the steps called by `npm run build`) compiles the extension
    and places the build artifacts in `plotly/labextension`. 

2.  **FigureWidget**:
    This is a more interactive method for rendering Plotly charts in notebooks.
    FigureWidget is used by creating a `FigureWidget` object inside the notebook code in place of a `Figure`.
    It supports communication between the Javascript frontend and Python backend,
    but requires the installation of an additional Python package called `anywidget`.
    The FigureWidget source code is located at `js/src/widget.ts`,
    and is included in the built Python package at `plotly/package_data/widgetbundle.js`. 

### Updating to a New Version of plotly.js

We typically update the plotly.js version in plotly.py after every new plotly.js release.

_Usually, the mostly-automated steps below are sufficient. However, in some cases, manual changes may be needed. For example, [plotly.js/#7580](https://github.com/plotly/plotly.js/pull/7580) required [#5464](https://github.com/plotly/plotly.py/pull/5464) and [#5465](https://github.com/plotly/plotly.py/pull/5465). This is most often the case when plotly.js is updated to accept additional value types for an attribute; plotly.py has its own validation layer which may need to be updated. When in doubt, test out a new plotly.js feature in plotly.py to verify that everything works._

Steps to update plotly.js:

1. Create a new branch off of `main`.

2. Manually update the version of the `plotly.js` dependency in `js/package.json`.

3. Run the `updateplotlyjs` command:

    ```bash
    python commands.py updateplotlyjs
    ```

    This command does the following:

    - Downloads new versions of `plot-schema.json` and `plotly.min.js` from the [`plotly.js` npm package](https://www.npmjs.com/package/plotly.js)
and places them in `codegen/resources/` and `plotly/package_data/`, respectively.
    - Updates `plotly/offline/_plotlyjs_version.py` with the new version
    - Regenerates all of the classes under `graph_objs/` (`go.Figure`, `go.Layout`, etc.), and `plotly/validators/_validators.json`, based on the new schema 
    - Regenerates the built-in themes in `plotly/package_data/templates/` with `templategen`
    - Runs `npm install` in `js/` to update `js/package-lock.json`
    - Runs `npm run build` in `js/` to rebuild the JupyterLab extension and FigureWidget bundles, which updates the artifacts in `plotly/labextension` and `plotly/package_data/widgetbundle.js`.

    > Note: To skip the `npm` steps entirely (e.g. if `npm` isn't available), you can set the `SKIP_NPM=1` environment variable:
    >
    > ```bash
    > SKIP_NPM=1 python commands.py updateplotlyjs
    > ```
    >
    > However, before proceeding further, you'll still need to somehow run `npm install && npm run build` in `js/` before committing, so that the lockfile and build artifacts stay in sync with `js/package.json`.

    If the new plotly.js version adds a trace type, add it to the built-in themes, then run `python commands.py codegen`:

    - If the trace has a colorbar, add its path to `colorscale_parent_paths` in `templategen/utils/__init__.py`
    - If the trace has markers and lines like `scatter`, add it to `presentation()` in `templategen/definitions.py`

4. Commit the updated files under:
    - `codegen/resources/`
    - `js/`
    - `plotly/graph_objs/`
    - `plotly/labextension/`
    - `plotly/offline/`
    - `plotly/package_data/`

5. To double-check that the update worked properly, you can use this one-liner:

    ```bash
    pip install -e . && python -c "import plotly.graph_objects as go; fig = go.Figure([go.Scatter(y=[2,1,3])]); fig.show()"
    ```

    The plot will open in a browser window; hover over the Plotly logo in the modebar in the upper-right corner to verify that the plotly.js version is correct.

6. Open a PR into `main`.

7. Add a changelog entry to `CHANGELOG.md` with a link to the PR. We typically mention the version update, link to the plotly.js GitHub release page, and list out the most important changes. Follow the format of previous plotly.js version bump changelog updates.

### Using a Development Version of Plotly.js

To test plotly.py against a local repository of `plotly.js`, prepare the package by running the following commands
*in your local plotly.js repository*:

```bash
npm run build
npm pack
mv plotly.js-*.tgz plotly.js.tgz
```

You can then run the following command
*in your local plotly.py repository*:

```bash
python commands.py updateplotlyjsdev /path/to/your/plotly.js/
```

## Documentation for `commands.py`

`commands.py` serves as an entry point for utilities to help with plotly.py development.

Usage: `python commands.py <subcommand> <args>`

| Subcommand | Purpose |
|------------|---------|
| `codegen [--noformat]` | Regenerate Python files according to `plot-schema.json`, then regenerate the built-in themes with `templategen`. `--noformat` skips formatter step. |
| `lint` | Lint all Python code in `plotly/`. |
| `format` | Format all Python code in `plotly/`. |
| `updateplotlyjs` | Update `plotly.min.js` and `plot-schema.json` to match the `plotly.js` version specified in `js/package.json`, run codegen to regenerate the Python files, then run `npm install` in `js/` to refresh `js/package-lock.json`. Set `SKIP_NPM=1` to skip the npm step. |
| `updateplotlyjsdev PATH` | Update `plot-schema.json` and `plotly.min.js` from the local plotly.js repository at `PATH`. Then, run codegen to regenerate the Python files. |
| `bumpversion X.Y.Z` | Update the plotly.py version number to X.Y.Z across all files where it needs to be updated. |

## Contribution flowchart

This flowchart shows the steps in [How do changes get made to plotly.py?](#how-do-changes-get-made-to-plotlypy), from a new issue to a merged pull request.

```mermaid
flowchart TD
    A([Idea or bug]) --> B{Does an issue exist?}
    B -- Yes --> C[Comment on the issue]
    B -- No --> D[Open an issue from a template]
    D --> E{Used a template?}
    E -- No --> X1([Issue closed])
    E -- Yes --> F[Discussion with maintainers]
    C --> F
    F --> G{Maintainer decision}
    G -- Not valid or out of scope --> X2([Issue declined])
    G -- Needs more information --> NI{Author replies?}
    NI -- Yes --> F
    NI -- No --> X5([Issue closed])
    G -- Valid, not a priority now --> W["Issue stays open without ready-for-pr"]
    W -. Maintainers revisit later .-> H
    G -- Valid and ready --> H["Maintainer adds ready-for-pr label"]
    H --> J{Is the issue assigned?}
    J -- No --> M["Open a PR with Closes #N"]
    J -- To you --> M
    J -- Only to other users --> K([Pick another issue])
    H -. No PR for months .-> W
    Z([PR opened outside this process]) --> N1
    M --> N1{Links an issue?}
    N1 -- No --> X3([PR closed])
    N1 -- Yes --> N2{"Issue open, with ready-for-pr?"}
    N2 -- No --> X3
    N2 -- Yes --> N3{Assigned only to other users?}
    N3 -- Yes --> X3
    N3 -- No --> O[Maintainer review]
    O --> P{Maintainer feedback?}
    P -- No --> R([Merged])
    P -- Yes --> Q{Author responds?}
    Q -- Yes --> S[Author updates the PR]
    S --> O
    Q -- No --> T["Stale label and warning"]
    T --> U{Author responds?}
    U -- Yes --> S
    U -- No --> X4([PR closed])
```
