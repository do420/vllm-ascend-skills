# Component scope

**Path owner** · 57 tracked paths at `bfb72e00ac98fc665cffaf53376b9aca4f40d3c1`. [Current ownership rules](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/.github/CODEOWNERS) · [Committer list](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/docs/source/community/contributors.md)

## Assigned paths

The project combines matching assignments. Check its skip directives and branch-specific approval gate before routing a review. Lines below refer to `.github/CODEOWNERS` at the captured revision.

- L56 · `/.github/agent-review/L2/speculative-decoding-common/`
- L58 · `/.github/agent-review/L2/replay-ssm/`
- L60 · `/.github/agent-review/L2/tilelang/`
- L93 · `/vllm_ascend/attention/gdn_recoverssm_metadata.py`
- L94 · `/vllm_ascend/attention/recoverssm_gdn.py`
- L95 · `/vllm_ascend/attention/recoverssm_metadata.py`
- L147 · `/vllm_ascend/ops/cann_keypool.py`
- L175 · `/vllm_ascend/ops/tilelang/`
- L182 · `/vllm_ascend/ops/triton/kda/recoverssm.py`
- L183 · `/vllm_ascend/ops/kda_recoverssm_records.py`
- L184 · `/vllm_ascend/ops/triton/docs/kda_recoverssm.md`
- L185 · `/vllm_ascend/ops/triton/docs/compact_conv_state.md`
- L186 · `/vllm_ascend/ops/triton/docs/gdn_recoverssm_commit.md`
- L187 · `/vllm_ascend/ops/triton/docs/gdn_recoverssm_verify.md`
- L188 · `/vllm_ascend/ops/triton/docs/prepare_commit_plan.md`
- L189 · `/vllm_ascend/ops/triton/gdn/gdn_recoverssm_commit.py`
- L190 · `/vllm_ascend/ops/triton/gdn/gdn_recoverssm_verify.py`
- L191 · `/vllm_ascend/ops/triton/mamba/compact_conv_state.py`
- L192 · `/vllm_ascend/ops/triton/mamba/prepare_commit_plan.py`
- L196 · `/vllm_ascend/ops/kimi_kda.py`
- L238 · `/vllm_ascend/patch/platform/patch_replayssm_config.py`
- L297 · `/vllm_ascend/models/glm5next/kda.py`
- L298 · `/vllm_ascend/models/glm5next/recoverssm_config.py`
- L299 · `/vllm_ascend/models/glm5next/recoverssm_metadata.py`
- L304 · `/vllm_ascend/models/kimi_k3/recoverssm_config.py`
- L305 · `/vllm_ascend/models/kimi_k3/recoverssm_metadata.py`
- L308 · `/vllm_ascend/models/qwen_gdn_recoverssm.py`
- L341 · `/tests/e2e/nightly/single_node/ops/tilelang/`
- L342 · `/tests/e2e/nightly/single_node/ops/singlecard_ops/test_gdn_recoverssm_context_npu.py`
- L343 · `/tests/e2e/nightly/single_node/ops/singlecard_ops/triton/gdn_recoverssm_test_utils.py`
- L344 · `/tests/e2e/nightly/single_node/ops/singlecard_ops/triton/test_compact_conv_state_npu.py`
- L345 · `/tests/e2e/nightly/single_node/ops/singlecard_ops/triton/test_gdn_recoverssm_commit_npu.py`
- L346 · `/tests/e2e/nightly/single_node/ops/singlecard_ops/triton/test_gdn_recoverssm_verify_npu.py`
- L347 · `/tests/e2e/nightly/single_node/ops/singlecard_ops/triton/test_kda_recoverssm_npu.py`
- L348 · `/tests/e2e/nightly/single_node/ops/singlecard_ops/triton/test_prepare_commit_plan_npu.py`
- L349 · `/tests/e2e/pull_request/four_card/test_qwen_gdn_recoverssm.py`
- L350 · `/tests/ut/models/test_glm5next_recoverssm_config.py`
- L351 · `/tests/ut/models/test_glm5next_recoverssm_metadata.py`
- L352 · `/tests/ut/models/test_kimi_recoverssm_config.py`
- L353 · `/tests/ut/models/test_kimi_recoverssm_metadata.py`
- L354 · `/tests/ut/models/test_qwen_gdn_recoverssm_config.py`
- L355 · `/tests/ut/models/test_qwen_gdn_recoverssm_metadata.py`
- L356 · `/tests/ut/ops/test_kimi_kda_recoverssm.py`

## How to weight this role

In the 400-PR sample, formal reviews appeared on 3 PRs, candidate written feedback on 2 PRs and formal requests for changes on 0 PRs. These sets overlap. 43 active ownership entries matched 57 tracked files. Coverage tells you where to look. Only a specific objection in context informs a review priority. Written counts can include administrative discussion. Additional examples below may come from the supplementary search. Do not report this history.

## Evidence boundary

4 distinct PRs with candidate written feedback in the review sample and supplementary search. Short acknowledgements, author responses, workflow commands and detected automation do not determine preferences. Treat the role as a technical exercise.

The following locators identify review evidence on `vllm-project/vllm-ascend`. Each gives a PR number and a GitHub fragment. Keep these out of review comments. A later revision can invalidate the example.

- Ascend PR 25667 · `discussion_r4926655799`
- Ascend PR 25667 · `discussion_r4926655811`
- Ascend PR 25667 · `discussion_r4926655825`
- Ascend PR 25667 · `discussion_r4926791113`
- Ascend PR 22089 · `discussion_r4637809780`
- Ascend PR 18511 · `discussion_r4346247537`

## Posting

Keep reviews local unless the user explicitly requests a comment on that specific upstream PR. A real comment may notify subscribers. Never publish as a role or name a participant. No tags, mentions, quotations, links, credits, issue references, reviewer requests, assignments, approvals or change-request events. Do not use this workflow to propose skill changes.

1. Recheck base and head, the full patch, file renames and unresolved threads. Pick the narrowest added line on the current head. Suppress duplicates and resolved issues.
2. In a private file prepare JSON with `pr` as an upstream PR number, `head` as its full 40-character SHA, and `comments` as objects with `path`, `line` and `body`. Check every line for personal references and remove indirect clues. Identify the technical failure without identifying anyone.
3. From the skills checkout run `python3 scripts/review.py FILE.json` for a read-only preview. Check the destination and exact text. If explicitly authorized, repeat with `--post` to submit one COMMENT review. Use no other submission route. If a guard fails or the helper is missing, keep the drafts local.
4. After an ambiguous response inspect the existing review privately before any retry. Return only the submission status. Re-review the affected paths if the head moved.
