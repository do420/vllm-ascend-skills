# Scope of Foriv

**Path owner** · 234 tracked paths at `bfb72e00ac98fc665cffaf53376b9aca4f40d3c1`. [Current ownership rules](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/.github/CODEOWNERS) · [Committer list](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/docs/source/community/contributors.md)

## Assigned paths

The project combines matching assignments. Check its skip directives and branch-specific approval gate before routing a review. Lines below refer to `.github/CODEOWNERS` at the captured revision.

- L339 · `/tests/e2e/nightly/single_node/ops`
- L340 · `/tests/e2e/nightly/single_node/ops/singlecard_ops/triton/`
- L342 · `/tests/e2e/nightly/single_node/ops/singlecard_ops/test_gdn_recoverssm_context_npu.py`
- L343 · `/tests/e2e/nightly/single_node/ops/singlecard_ops/triton/gdn_recoverssm_test_utils.py`
- L344 · `/tests/e2e/nightly/single_node/ops/singlecard_ops/triton/test_compact_conv_state_npu.py`
- L345 · `/tests/e2e/nightly/single_node/ops/singlecard_ops/triton/test_gdn_recoverssm_commit_npu.py`
- L346 · `/tests/e2e/nightly/single_node/ops/singlecard_ops/triton/test_gdn_recoverssm_verify_npu.py`
- L347 · `/tests/e2e/nightly/single_node/ops/singlecard_ops/triton/test_kda_recoverssm_npu.py`
- L348 · `/tests/e2e/nightly/single_node/ops/singlecard_ops/triton/test_prepare_commit_plan_npu.py`

## Evidence boundary

18 distinct PRs with candidate written feedback in the review sample and supplementary search. Short acknowledgements, author responses, workflow commands and detected automation do not determine preferences. Treat the role as a technical exercise.

The following locators identify review evidence on `vllm-project/vllm-ascend`. Each gives a PR number and a GitHub fragment. Keep these out of review comments. A later revision can invalidate the example.

- Ascend PR 18613 · `issuecomment-6768788138`
- Ascend PR 23727 · `issuecomment-7538899704`
- Ascend PR 25143 · `issuecomment-7538169264`
- Ascend PR 22346 · `issuecomment-7191006985`
- Ascend PR 24990 · `issuecomment-7538337857`
- Ascend PR 24605 · `issuecomment-7406813354`
- Ascend PR 24535 · `issuecomment-7606367817`
- Ascend PR 20770 · `pullrequestreview-5751882540`

[Worked examples and outcomes](checks.md)

## Posting

Use a source comment only when the user expressly authorizes publishing to the specific PR. Posting can notify participants. An offline review ends with drafts.

1. Inspect the current head, base, full diff and open threads. Resolve renames and find the smallest changed line on the new side. Skip duplicates and stale findings. Keep the role, account names and prior PR references out of the message.
2. Prepare a JSON file with `pr` as an upstream PR number, `head` as its full 40-character current SHA and `comments` as objects with `path`, `line` and `body`. A body should stand alone on its line. One short question often suffices. Give a concrete consequence before requesting a change. State uncertainty honestly.
3. From the skills checkout run `python3 scripts/review.py FILE.json` to validate the draft against the live diff. The helper reports the authenticated sender. Recheck the wording and destination. If authorized, repeat with `--post`. This submits a single COMMENT review under that account. A profile installed by itself can use the GitHub review tool with these same constraints. Never submit an approval, a change-request state or a comment claiming to represent a maintainer.
4. If the head changed, re-review the affected path. After an ambiguous response inspect the review list before any retry. Return the actual review URL or explain exactly why a draft remained local.
