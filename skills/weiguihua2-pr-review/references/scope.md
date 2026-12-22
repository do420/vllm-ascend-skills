# Scope of weiguihua2

**Committer and path owner** · 44 tracked paths at `bfb72e00ac98fc665cffaf53376b9aca4f40d3c1`. [Current ownership rules](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/.github/CODEOWNERS) · [Committer list](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/docs/source/community/contributors.md)

## Assigned paths

The project combines matching assignments. Check its skip directives and branch-specific approval gate before routing a review. Lines below refer to `.github/CODEOWNERS` at the captured revision.

- L91 · `/vllm_ascend/attention/context_parallel`
- L127 · `/vllm_ascend/distributed/kvpp.py`
- L132 · `/vllm_ascend/distributed/kv_transfer/sparse_kv_offload`
- L137 · `/vllm_ascend/hisparse`
- L179 · `/vllm_ascend/ops/triton/dcp/`
- L180 · `/vllm_ascend/ops/triton/pcp_kv_cache.py`
- L198 · `/vllm_ascend/ops/recurrent_pcp.py`
- L208 · `/vllm_ascend/worker/v2/spec_decode/pcp_utils.py`
- L245 · `/vllm_ascend/worker/dcp_utils.py`
- L250 · `/vllm_ascend/worker/kvpp_cache.py`
- L266 · `/vllm_ascend/worker/v2/kvpp.py`
- L268 · `/vllm_ascend/worker/v2/pcp_manager.py`

## Evidence boundary

15 distinct PRs with candidate written feedback in the review sample and supplementary search. Short acknowledgements, author responses, workflow commands and detected automation do not determine preferences. Treat the role as a technical exercise.

The following locators identify review evidence on `vllm-project/vllm-ascend`. Each gives a PR number and a GitHub fragment. Keep these out of review comments. A later revision can invalidate the example.

- Ascend PR 25817 · `discussion_r4908428302`
- Ascend PR 25375 · `discussion_r4873852476`
- Ascend PR 24765 · `discussion_r4824987883`
- Ascend PR 24588 · `discussion_r4809468957`
- Ascend PR 23038 · `discussion_r4874585009`
- Ascend PR 21693 · `discussion_r4570688647`
- Ascend PR 18174 · `discussion_r4240718304`

[Worked examples and outcomes](checks.md)

## Posting

Use a source comment only when the user expressly authorizes publishing to the specific PR. Posting can notify participants. An offline review ends with drafts.

1. Inspect the current head, base, full diff and open threads. Resolve renames and find the smallest changed line on the new side. Skip duplicates and stale findings. Keep the role, account names and prior PR references out of the message.
2. Prepare a JSON file with `pr` as an upstream PR number, `head` as its full 40-character current SHA and `comments` as objects with `path`, `line` and `body`. A body should stand alone on its line. One short question often suffices. Give a concrete consequence before requesting a change. State uncertainty honestly.
3. From the skills checkout run `python3 scripts/review.py FILE.json` to validate the draft against the live diff. The helper reports the authenticated sender. Recheck the wording and destination. If authorized, repeat with `--post`. This submits a single COMMENT review under that account. A profile installed by itself can use the GitHub review tool with these same constraints. Never submit an approval, a change-request state or a comment claiming to represent a maintainer.
4. If the head changed, re-review the affected path. After an ambiguous response inspect the review list before any retry. Return the actual review URL or explain exactly why a draft remained local.
