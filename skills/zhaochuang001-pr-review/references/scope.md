# Scope of zhaochuang001

**Path owner** · 26 tracked paths at `bfb72e00ac98fc665cffaf53376b9aca4f40d3c1`. [Current ownership rules](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/.github/CODEOWNERS) · [Committer list](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/docs/source/community/contributors.md)

## Assigned paths

The project combines matching assignments. Check its skip directives and branch-specific approval gate before routing a review. Lines below refer to `.github/CODEOWNERS` at the captured revision.

- L91 · `/vllm_ascend/attention/context_parallel`
- L127 · `/vllm_ascend/distributed/kvpp.py`
- L179 · `/vllm_ascend/ops/triton/dcp/`
- L180 · `/vllm_ascend/ops/triton/pcp_kv_cache.py`
- L198 · `/vllm_ascend/ops/recurrent_pcp.py`
- L208 · `/vllm_ascend/worker/v2/spec_decode/pcp_utils.py`
- L245 · `/vllm_ascend/worker/dcp_utils.py`
- L250 · `/vllm_ascend/worker/kvpp_cache.py`
- L266 · `/vllm_ascend/worker/v2/kvpp.py`
- L268 · `/vllm_ascend/worker/v2/pcp_manager.py`

## Evidence boundary

20 distinct PRs with candidate written feedback in the review sample and supplementary search. Short acknowledgements, author responses, workflow commands and detected automation do not determine preferences. Treat the role as a technical exercise.

The following locators identify review evidence on `vllm-project/vllm-ascend`. Each gives a PR number and a GitHub fragment. Keep these out of review comments. A later revision can invalidate the example.

- Ascend PR 24448 · `discussion_r4794012531`
- Ascend PR 21249 · `discussion_r4508692601`
- Ascend PR 24354 · `discussion_r4778499875`
- Ascend PR 24164 · `discussion_r4768933645`
- Ascend PR 24355 · `discussion_r4778500494`
- Ascend PR 25280 · `discussion_r4866263306`
- Ascend PR 25343 · `discussion_r4866265134`

[Worked examples and outcomes](checks.md)

## Posting

Use a source comment only when the user expressly authorizes publishing to the specific PR. Posting can notify participants. An offline review ends with drafts.

1. Inspect the current head, base, full diff and open threads. Resolve renames and find the smallest changed line on the new side. Skip duplicates and stale findings. Keep the role, account names and prior PR references out of the message.
2. Prepare a JSON file with `pr` as an upstream PR number, `head` as its full 40-character current SHA and `comments` as objects with `path`, `line` and `body`. A body should stand alone on its line. One short question often suffices. Give a concrete consequence before requesting a change. State uncertainty honestly.
3. From the skills checkout run `python3 scripts/review.py FILE.json` to validate the draft against the live diff. The helper reports the authenticated sender. Recheck the wording and destination. If authorized, repeat with `--post`. This submits a single COMMENT review under that account. A profile installed by itself can use the GitHub review tool with these same constraints. Never submit an approval, a change-request state or a comment claiming to represent a maintainer.
4. If the head changed, re-review the affected path. After an ambiguous response inspect the review list before any retry. Return the actual review URL or explain exactly why a draft remained local.
