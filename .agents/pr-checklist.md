# Pull request checklist

Walk this list before you hand the work back. Answer each item with evidence, not with an assumption.

## Before a pull request exists

- [ ] An issue covers the change
- [ ] The issue has the `ready-for-pr` label, and it has no assignee or lists your human as an assignee
- [ ] A human asked for the pull request. If nobody asked, you stopped and told your human.
- [ ] A human reviewed the code and can explain each change without your help
- [ ] You saw the rendered figure, for any change that changes what a figure looks like
- [ ] You read the last few merged pull requests by library maintainers and matched their shape
- [ ] The branch targets `main`, or `doc-prod` for a documentation change that works with the current release

## The change

- [ ] The diff covers the requested task and nothing else
- [ ] The change extends existing logic. No new helper duplicates an old one.
- [ ] No data path gained a Python loop over rows, a needless copy, or an extra pass over the data
- [ ] The change reuses existing argument names, attribute names, and values
- [ ] Backwards compatibility holds, or the pull request argues that the old output was wrong
- [ ] The code runs on the oldest Python version in `requires-python`
- [ ] A figure from plain lists still imports no numpy or pandas
- [ ] No identifier changed name without a behavioral reason
- [ ] No comment changed without a correctness reason
- [ ] `uv.lock` changed only when a dependency changed
- [ ] The docstrings describe each new or changed behavior
- [ ] A new feature has a documentation example under `doc/python/`
- [ ] A documentation change follows the "Documentation pull request" list in [CONTRIBUTING.md](../CONTRIBUTING.md)

## Generated output

- [ ] No generated file has a hand edit
- [ ] `python commands.py codegen` ran after any change under `codegen/`, and the output is committed
- [ ] The bundles in `plotly/labextension/` and `plotly/package_data/widgetbundle.js` are rebuilt, if the diff touches `js/`

## Checks that ran

- [ ] `ruff format` ran on every Python file that you added or changed
- [ ] `ruff check` reports no finding in a line that you wrote
- [ ] `python -m pytest` passes for every test file that your change affects
- [ ] `python -m pytest tests/test_core` passes

Paste the real output. If a check failed, say so.

## Handed to the human

- [ ] Named the tests that you could not run, for example the Kaleido tests without Chrome
- [ ] Named the Percy snapshots that the change can move, if any

## Paperwork

- [ ] `CHANGELOG.md` has an entry that follows [workflow.md](workflow.md), and you said which entry needs its pull request number
- [ ] The pull request body links the issue with a closing keyword and names the tests
- [ ] Every item in the Checklist section of the pull request template is true
- [ ] The pull request body is succinct, and it holds no sentence a reviewer can skip
- [ ] Every body or comment that you posted without a human involved holds the bird emoji (🐦)
- [ ] Prose follows [writing-style.md](writing-style.md)
- [ ] Any rule the next agent needs goes to `.agents/` in its own pull request, not this one

## Boundaries

- [ ] You ran no force push, no `gh pr merge`, and no command that rewrites history
- [ ] You posted no review, and no comment on any issue or pull request
- [ ] You drafted no comment, reply, or review for the human to post. Supporting material, such as reproduction steps or a table of findings, is permitted.
- [ ] Every action from the "ask before" list got explicit permission
- [ ] Your report states what ran, what failed, and what you skipped
