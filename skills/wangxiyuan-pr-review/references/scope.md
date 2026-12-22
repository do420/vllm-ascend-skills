# Scope of wangxiyuan

**Committer and path owner** · 530 tracked paths at `bfb72e00ac98fc665cffaf53376b9aca4f40d3c1`. [Current ownership rules](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/.github/CODEOWNERS) · [Committer list](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/docs/source/community/contributors.md)

## Assigned paths

The project combines matching assignments. Check its skip directives and branch-specific approval gate before routing a review. Lines below refer to `.github/CODEOWNERS` at the captured revision.

- L4 · `/.gemini`
- L6 · `/.github/CODEOWNERS`
- L19 · `/setup.py`
- L20 · `/pyproject.toml`
- L25 · `/CONTRIBUTING.md`
- L26 · `/CODE_OF_CONDUCT.md`
- L27 · `/LICENSE`
- L28 · `/DCO`
- L40 · `/vllm_ascend/worker/AGENTS.md`
- L43 · `/.github/agent-review/`
- L44 · `/.github/workflows/ai_review.yml`
- L45 · `/.github/workflows/_schedule_ai_review_image_build.yaml`
- L46 · `/.github/workflows/dockerfiles/Dockerfile.ai-review`
- L47 · `/.github/workflows/scripts/ai_review.py`
- L48 · `/.github/workflows/scripts/tests/test_ai_review.py`
- L49 · `/.github/agent-review/L0/general.md`
- L50 · `/.github/agent-review/L1/`
- L55 · `/.github/agent-review/L2/release-note/`
- L72 · `/docs/source/community/contributors.md`
- L222 · `/vllm_ascend/__init__.py`
- L229 · `/vllm_ascend/logger.py`
- L329 · `/release_notes/`
- L378 · `/benchmarks`

## Evidence boundary

14 distinct PRs with candidate written feedback in the review sample and supplementary search. Short acknowledgements, author responses, workflow commands and detected automation do not determine preferences. Treat the role as a technical exercise.

The following locators identify review evidence on `vllm-project/vllm-ascend`. Each gives a PR number and a GitHub fragment. Keep these out of review comments. A later revision can invalidate the example.

- Ascend PR 26351 · `issuecomment-7832672192`
- Ascend PR 26351 · `discussion_r4973901199`
- Ascend PR 24369 · `discussion_r4779561212`
- Ascend PR 5472 · `issuecomment-3741431398`
- Ascend PR 17927 · `discussion_r4207151449`
- Ascend PR 12491 · `discussion_r3621492424`

[Worked examples and outcomes](checks.md)

## Posting

Use a source comment only when the user expressly authorizes publishing to the specific PR. Posting can notify participants. An offline review ends with drafts.

1. Inspect the current head, base, full diff and open threads. Resolve renames and find the smallest changed line on the new side. Skip duplicates and stale findings. Keep the role, account names and prior PR references out of the message.
2. Prepare a JSON file with `pr` as an upstream PR number, `head` as its full 40-character current SHA and `comments` as objects with `path`, `line` and `body`. A body should stand alone on its line. One short question often suffices. Give a concrete consequence before requesting a change. State uncertainty honestly.
3. From the skills checkout run `python3 scripts/review.py FILE.json` to validate the draft against the live diff. The helper reports the authenticated sender. Recheck the wording and destination. If authorized, repeat with `--post`. This submits a single COMMENT review under that account. A profile installed by itself can use the GitHub review tool with these same constraints. Never submit an approval, a change-request state or a comment claiming to represent a maintainer.
4. If the head changed, re-review the affected path. After an ambiguous response inspect the review list before any retry. Return the actual review URL or explain exactly why a draft remained local.
