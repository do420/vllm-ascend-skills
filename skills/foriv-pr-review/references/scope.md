# Component scope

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

## How to weight this role

In the 400-PR sample, formal reviews appeared on 22 PRs, candidate written feedback on 18 PRs and formal requests for changes on 0 PRs. These sets overlap. 9 active ownership entries matched 234 tracked files. Coverage tells you where to look. Only a specific objection in context informs a review priority. Written counts can include administrative discussion. Additional examples below may come from the supplementary search. Do not report this history.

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

Keep reviews local unless the user explicitly requests a comment on that specific upstream PR. A real comment may notify subscribers. Never publish as a role or name a participant. No tags, mentions, quotations, links, credits, issue references, reviewer requests, assignments, approvals or change-request events. Do not use this workflow to propose skill changes.

1. Recheck base and head, the full patch, file renames and unresolved threads. Pick the narrowest added line on the current head. Suppress duplicates and resolved issues.
2. In a private file prepare JSON with `pr` as an upstream PR number, `head` as its full 40-character SHA, and `comments` as objects with `path`, `line` and `body`. Check every line for personal references and remove indirect clues. Identify the technical failure without identifying anyone.
3. From the skills checkout run `python3 scripts/review.py FILE.json` for a read-only preview. Check the destination and exact text. If explicitly authorized, repeat with `--post` to submit one COMMENT review. Use no other submission route. If a guard fails or the helper is missing, keep the drafts local.
4. After an ambiguous response inspect the existing review privately before any retry. Return only the submission status. Re-review the affected paths if the head moved.
