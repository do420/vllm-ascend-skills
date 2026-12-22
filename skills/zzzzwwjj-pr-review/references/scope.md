# Scope of zzzzwwjj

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

Use a source comment only when the user expressly authorizes publishing to the specific PR. Posting can notify participants. An offline review ends with drafts.

1. Inspect the current head, base, full diff and open threads. Resolve renames and find the smallest changed line on the new side. Skip duplicates and stale findings. Keep the role, account names and prior PR references out of the message.
2. Prepare a JSON file with `pr` as an upstream PR number, `head` as its full 40-character current SHA and `comments` as objects with `path`, `line` and `body`. A body should stand alone on its line. One short question often suffices. Give a concrete consequence before requesting a change. State uncertainty honestly.
3. From the skills checkout run `python3 scripts/review.py FILE.json` to validate the draft against the live diff. The helper reports the authenticated sender. Recheck the wording and destination. If authorized, repeat with `--post`. This submits a single COMMENT review under that account. A profile installed by itself can use the GitHub review tool with these same constraints. Never submit an approval, a change-request state or a comment claiming to represent a maintainer.
4. If the head changed, re-review the affected path. After an ambiguous response inspect the review list before any retry. Return the actual review URL or explain exactly why a draft remained local.
