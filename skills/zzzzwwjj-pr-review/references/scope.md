# Component scope

**Committer and path owner** · 47 tracked paths at `bfb72e00ac98fc665cffaf53376b9aca4f40d3c1`. [Current ownership rules](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/.github/CODEOWNERS) · [Committer list](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/docs/source/community/contributors.md)

## Assigned paths

The project combines matching assignments. Check its skip directives and branch-specific approval gate before routing a review. Lines below refer to `.github/CODEOWNERS` at the captured revision.

- L22 · `/.gitmodules`
- L117 · `/vllm_ascend/device`
- L123 · `/vllm_ascend/distributed/device_communicators`
- L133 · `/vllm_ascend/distributed/parallel_state.py`
- L134 · `/vllm_ascend/distributed/utils.py`
- L143 · `/vllm_ascend/ops/__init__.py`
- L144 · `/vllm_ascend/ops/activation.py`
- L146 · `/vllm_ascend/ops/bailing_moe_linear_attn.py`
- L151 · `/vllm_ascend/ops/fused_rms_norm_gated.py`
- L158 · `/vllm_ascend/ops/layernorm.py`
- L161 · `/vllm_ascend/ops/mm_encoder_attention.py`
- L166 · `/vllm_ascend/ops/register_custom_ops.py`
- L169 · `/vllm_ascend/ops/rotary_embedding.py`
- L170 · `/vllm_ascend/ops/transformers_rms_norm.py`
- L223 · `/vllm_ascend/ascend_config.py`
- L224 · `/vllm_ascend/ascend_forward_context.py`
- L226 · `/vllm_ascend/config_utils.py`
- L228 · `/vllm_ascend/envs.py`
- L231 · `/vllm_ascend/platform.py`
- L233 · `/vllm_ascend/utils.py`
- L246 · `/vllm_ascend/worker/worker.py`
- L252 · `/vllm_ascend/worker/utils.py`
- L258 · `/vllm_ascend/worker/v2/model_states`
- L259 · `/vllm_ascend/worker/v2/model_states/diffusion_gemma.py`
- L261 · `/vllm_ascend/worker/v2/attn_utils.py`
- L262 · `/vllm_ascend/worker/v2/block_table.py`
- L264 · `/vllm_ascend/worker/v2/input_batch.py`
- L267 · `/vllm_ascend/worker/v2/model_runner.py`
- L270 · `/vllm_ascend/worker/v2/states.py`
- L271 · `/vllm_ascend/worker/v2/utils.py`
- L278 · `/vllm_ascend/models/common/ops/fused_norm_quant.py`

## How to weight this role

In the 400-PR sample, formal reviews appeared on 64 PRs, candidate written feedback on 23 PRs and formal requests for changes on 12 PRs. These sets overlap. 31 active ownership entries matched 47 tracked files. Coverage tells you where to look. Only a specific objection in context informs a review priority. Written counts can include administrative discussion. Additional examples below may come from the supplementary search. Do not report this history.

## Evidence boundary

23 distinct PRs with candidate written feedback in the review sample and supplementary search. Short acknowledgements, author responses, workflow commands and detected automation do not determine preferences. Treat the role as a technical exercise.

The following locators identify review evidence on `vllm-project/vllm-ascend`. Each gives a PR number and a GitHub fragment. Keep these out of review comments. A later revision can invalidate the example.

- Ascend PR 25300 · `discussion_r4854605478`
- Ascend PR 21771 · `discussion_r4599862158`
- Ascend PR 21062 · `discussion_r4478304089`
- Ascend PR 27089 · `discussion_r5012588596`
- Ascend PR 22665 · `discussion_r4737185898`
- Ascend PR 21014 · `discussion_r4911320240`
- Ascend PR 24365 · `discussion_r4810779575`

[Worked examples and outcomes](checks.md)

## Posting

Keep reviews local unless the user explicitly requests a comment on that specific upstream PR. A real comment may notify subscribers. Never publish as a role or name a participant. No tags, mentions, quotations, links, credits, issue references, reviewer requests, assignments, approvals or change-request events. Do not use this workflow to propose skill changes.

1. Recheck base and head, the full patch, file renames and unresolved threads. Pick the narrowest added line on the current head. Suppress duplicates and resolved issues.
2. In a private file prepare JSON with `pr` as an upstream PR number, `head` as its full 40-character SHA, and `comments` as objects with `path`, `line` and `body`. Check every line for personal references and remove indirect clues. Identify the technical failure without identifying anyone.
3. From the skills checkout run `python3 scripts/review.py FILE.json` for a read-only preview. Check the destination and exact text. If explicitly authorized, repeat with `--post` to submit one COMMENT review. Use no other submission route. If a guard fails or the helper is missing, keep the drafts local.
4. After an ambiguous response inspect the existing review privately before any retry. Return only the submission status. Re-review the affected paths if the head moved.
