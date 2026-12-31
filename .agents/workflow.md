# Workflow

The process rules live in [CONTRIBUTING.md](../CONTRIBUTING.md) and the [pull request template](../.github/PULL_REQUEST_TEMPLATE.md). This document states the parts an agent gets wrong most often.

## Issues

Search before you file. A duplicate costs a maintainer the time to find the original, and a closed issue often records the reason the project declined the idea. Search the closed issues too, and the pull requests, because an open one may already carry the fix.

```bash
gh issue list --state all --search "<keywords>"
gh pr list --state all --search "<keywords>"
```

File through the templates in [.github/ISSUE_TEMPLATE/](../.github/ISSUE_TEMPLATE/). Read the form that fits the work and follow it. Each form names the fields the maintainers expect and applies its own labels. [contribution-process.md](contribution-process.md) says how to file the form so that the issue keeps its labels. If you post the issue without a human involved, write the bird emoji (🐦) in the body.

Not every report belongs in this repository. The templates name the other destinations. A usage question goes to the community forum. A problem in an attribute description of `plotly.graph_objects` goes to plotly.js, because the descriptions come from the plotly.js schema. Read the templates before you file.

## Before you write code

1. Find the issue that the change addresses. Never open a pull request without one. If no issue covers the change, open an issue that describes the use case and stop there. A pull request without an issue link costs the maintainers context, and it skips the discussion step that decides whether the project wants the change at all.
2. Check the issue labels and assignees against "Before you open a pull request" in [contribution-process.md](contribution-process.md). If one test fails, stop at the issue, because a workflow closes the pull request. If your human must ask for the issue in a comment, do not write the comment for them.
3. Read no status into an issue label that "Labels with tooling" in [contribution-process.md](contribution-process.md) does not list. Judge the state of an issue from the conversation instead.
4. Read the issue and decide the category: bug fix, feature, documentation, or maintenance. The category drives the changelog section and the review path.
5. For a bug report, reproduce the failure on the default branch before you write a fix. A report can predate the fix, name the wrong cause, or rest on an old version. Read the whole thread too, because a later comment can change or withdraw the request. If the failure does not reproduce, say so and stop.
6. For a change to `plotly.graph_objects`, find out where the change belongs. The classes come from the plotly.js schema, so most attribute changes belong in plotly.js. Only a change to the code generator belongs in `codegen/`. See [architecture.md](architecture.md).
7. For a new public argument or function, read the plan that the maintainers approved in the issue, and follow that plan. The `ready-for-pr` label marks the approval. A reaction is not approval, and neither is agreement among people who do not maintain the library. "How do changes get made to plotly.py?" in [CONTRIBUTING.md](../CONTRIBUTING.md) describes the steps that lead to approval.

## Learn from recent pull requests

Read the last few merged pull requests from maintainers before you write your own. They show the current shape of a good change: the size of the diff, the test that comes with it, the wording of the changelog entry, and the length of the description.

```bash
gh pr list --state merged --limit 5 --json number,title,author,url
```

## Branches

Never work on `main` or `doc-prod`. Confirm the current branch before you edit.

```bash
git rev-parse --abbrev-ref HEAD
```

A documentation change that works with the current release on PyPI targets `doc-prod`. Branch from `doc-prod` for that change. Every other change targets `main`. See "Documentation pull request" in [CONTRIBUTING.md](../CONTRIBUTING.md).

Follow [contribution-process.md](contribution-process.md) for a pull request into `doc-prod` too. The documentation will move soon. If your human gives other rules for `doc-prod`, follow them.

## Commits

Write the subject in the imperative. Cap the subject at 20 words. Explain the reason in the body, not the mechanics of the diff. The diff already shows the mechanics.

Stage `uv.lock` only when the dependencies in `pyproject.toml` change. Stage a generated file only when `python commands.py codegen` or a build changed it for your change.

## Changelog

Every pull request adds an entry to [CHANGELOG.md](../CHANGELOG.md), unless a maintainer applies the `no-changelog` label. The `Check changelog` job fails when the pull request has neither. A documentation pull request needs no entry, so ask the human to request the label.

- Put the entry under `## Unreleased`, in the `### Added`, `### Changed`, `### Fixed`, `### Deprecated`, or `### Removed` section. Add the section if it does not exist yet.
- Start the entry with a verb in the imperative, and name the public function or argument
- End the entry with the link to the pull request: `[[#1234](https://github.com/plotly/plotly.py/pull/1234)]`
- For a contributor from outside the maintainers, append `, with thanks to @<login> for the contribution!`
- Copy the format of the entries in the last release section

Two points the changelog leaves out:

- You cannot know the pull request number before the pull request exists. Write the entry with a clear placeholder, then fix the number in the first commit after the pull request opens. If a human opens the pull request for you, tell them which entry needs the number.
- The `no-changelog` label skips a check that the maintainers rely on, so the decision is theirs. If you believe the change warrants no changelog entry, say why and ask the human to apply the label.

## Pull request body

The body is the only text you write in the pull request. A human writes every comment and reply after it.

Use the sections of the [pull request template](../.github/PULL_REQUEST_TEMPLATE.md). Include these:

- one or two sentences on what the change does and why
- a closing keyword for the issue, for example `Closes #1234`. The check workflow finds the issue only through this link.
- the reason the change is correct, for a bug fix
- a brief list of the changes
- the steps to test the change, and the test files that cover it
- screenshots or a video from before and after the change, for any visual change
- an answer to every item in the Checklist section
- a note on any deviation from the writing style rules
- the bird emoji (🐦), if you post without a human involved

Keep the body succinct. A reviewer reads the description to decide where to look in the diff. Cut every sentence that does not help that decision. Follow [writing-style.md](writing-style.md).

## After the pull request opens

- Do not force push. Force pushes hide the update history from reviewers. To pick up changes to the default branch, merge it. Do not rebase.
- Select "Allow edits from maintainers" on a fork pull request
- Push follow-up work as new commits
- Answer review feedback with a commit, not with a comment. The thread belongs to the humans. See [boundaries.md](boundaries.md).
- After the commit, tell the human that the review needs a reply from them. Do not write the reply for them. You can give them supporting material for the reply, as [boundaries.md](boundaries.md) describes. A push alone does not count as a response, so the stale workflow can close the pull request. See "Respond to a review" in [contribution-process.md](contribution-process.md).
