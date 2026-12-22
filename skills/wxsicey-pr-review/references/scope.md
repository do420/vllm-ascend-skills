# Scope of wxsIcey

**Committer and path owner** · 120 tracked paths at `bfb72e00ac98fc665cffaf53376b9aca4f40d3c1`. [Current ownership rules](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/.github/CODEOWNERS) · [Committer list](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/docs/source/community/contributors.md)

## Assigned paths

The project combines matching assignments. Check its skip directives and branch-specific approval gate before routing a review. Lines below refer to `.github/CODEOWNERS` at the captured revision.

- L37 · `/vllm_ascend/AGENTS.md`
- L39 · `/vllm_ascend/patch/AGENTS.md`
- L113 · `/vllm_ascend/compilation`
- L206 · `/vllm_ascend/worker/v2/spec_decode`
- L226 · `/vllm_ascend/config_utils.py`
- L231 · `/vllm_ascend/platform.py`
- L233 · `/vllm_ascend/utils.py`
- L236 · `/vllm_ascend/patch`
- L246 · `/vllm_ascend/worker/worker.py`
- L248 · `/vllm_ascend/worker/dspark_utils.py`
- L251 · `/vllm_ascend/worker/spec_decode_utils.py`
- L252 · `/vllm_ascend/worker/utils.py`

## Evidence boundary

24 distinct PRs with candidate written feedback in the review sample and supplementary search. Short acknowledgements, author responses, workflow commands and detected automation do not determine preferences. Treat the role as a technical exercise.

The following locators identify review evidence on `vllm-project/vllm-ascend`. Each gives a PR number and a GitHub fragment. Keep these out of review comments. A later revision can invalidate the example.

- Ascend PR 26866 · `discussion_r4975567500`
- Ascend PR 26385 · `discussion_r4944789927`
- Ascend PR 24402 · `discussion_r4820980229`
- Ascend PR 23957 · `discussion_r4820963989`
- Ascend PR 23870 · `discussion_r4780092266`
- Ascend PR 22545 · `discussion_r4750203035`
- Ascend PR 23826 · `discussion_r4748437036`

[Worked examples and outcomes](checks.md)

## Posting

Use a source comment only when the user expressly authorizes publishing to the specific PR. Posting can notify participants. An offline review ends with drafts.

1. Inspect the current head, base, full diff and open threads. Resolve renames and find the smallest changed line on the new side. Skip duplicates and stale findings. Keep the role, account names and prior PR references out of the message.
2. Prepare a JSON file with `pr` as an upstream PR number, `head` as its full 40-character current SHA and `comments` as objects with `path`, `line` and `body`. A body should stand alone on its line. One short question often suffices. Give a concrete consequence before requesting a change. State uncertainty honestly.
3. From the skills checkout run `python3 scripts/review.py FILE.json` to validate the draft against the live diff. The helper reports the authenticated sender. Recheck the wording and destination. If authorized, repeat with `--post`. This submits a single COMMENT review under that account. A profile installed by itself can use the GitHub review tool with these same constraints. Never submit an approval, a change-request state or a comment claiming to represent a maintainer.
4. If the head changed, re-review the affected path. After an ambiguous response inspect the review list before any retry. Return the actual review URL or explain exactly why a draft remained local.
