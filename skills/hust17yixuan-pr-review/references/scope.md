# Scope of hust17yixuan

**Path owner** · 18 tracked paths at `bfb72e00ac98fc665cffaf53376b9aca4f40d3c1`. [Current ownership rules](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/.github/CODEOWNERS) · [Committer list](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/docs/source/community/contributors.md)

## Assigned paths

The project combines matching assignments. Check its skip directives and branch-specific approval gate before routing a review. Lines below refer to `.github/CODEOWNERS` at the captured revision.

- L102 · `/vllm_ascend/attention/flashmla.py`
- L106 · `/vllm_ascend/attention/mla_v1.py`
- L155 · `/vllm_ascend/ops/kda.py`
- L156 · `/vllm_ascend/ops/kda_state_copy_plan.py`
- L157 · `/vllm_ascend/ops/kimi_pixel_norm.py`
- L160 · `/vllm_ascend/ops/mla.py`
- L196 · `/vllm_ascend/ops/kimi_kda.py`
- L197 · `/vllm_ascend/ops/kimi_mla.py`
- L301 · `/vllm_ascend/models/kimi_k3`
- L302 · `/vllm_ascend/models/kimi_k3/kimi_k3_dspark.py`
- L303 · `/vllm_ascend/models/kimi_k3/kimi_k3_mtp.py`

## Evidence boundary

1 distinct PRs with candidate written feedback in the review sample and supplementary search. Short acknowledgements, author responses, workflow commands and detected automation do not determine preferences. Treat the role as a technical exercise. The written sample is narrow. Test these hypotheses in the changed path and avoid generalizing style preferences.

The following locators identify review evidence on `vllm-project/vllm-ascend`. Each gives a PR number and a GitHub fragment. Keep these out of review comments. A later revision can invalidate the example.

- Ascend PR 20878 · `discussion_r4478118696`
- Ascend PR 20878 · `discussion_r4488169434`
- Ascend PR 20878 · `discussion_r4488447738`
- Ascend PR 20878 · `discussion_r4490339672`

## Posting

Use a source comment only when the user expressly authorizes publishing to the specific PR. Posting can notify participants. An offline review ends with drafts.

1. Inspect the current head, base, full diff and open threads. Resolve renames and find the smallest changed line on the new side. Skip duplicates and stale findings. Keep the role, account names and prior PR references out of the message.
2. Prepare a JSON file with `pr` as an upstream PR number, `head` as its full 40-character current SHA and `comments` as objects with `path`, `line` and `body`. A body should stand alone on its line. One short question often suffices. Give a concrete consequence before requesting a change. State uncertainty honestly.
3. From the skills checkout run `python3 scripts/review.py FILE.json` to validate the draft against the live diff. The helper reports the authenticated sender. Recheck the wording and destination. If authorized, repeat with `--post`. This submits a single COMMENT review under that account. A profile installed by itself can use the GitHub review tool with these same constraints. Never submit an approval, a change-request state or a comment claiming to represent a maintainer.
4. If the head changed, re-review the affected path. After an ambiguous response inspect the review list before any retry. Return the actual review URL or explain exactly why a draft remained local.
