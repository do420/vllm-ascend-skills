# Component scope

**Committer and path owner** · 426 tracked paths at `bfb72e00ac98fc665cffaf53376b9aca4f40d3c1`. [Current ownership rules](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/.github/CODEOWNERS) · [Committer list](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/docs/source/community/contributors.md)

## Assigned paths

The project combines matching assignments. Check its skip directives and branch-specific approval gate before routing a review. Lines below refer to `.github/CODEOWNERS` at the captured revision.

- L113 · `/vllm_ascend/compilation`
- L114 · `/vllm_ascend/compilation/static_kernel.py`
- L176 · `/vllm_ascend/ops/triton`
- L206 · `/vllm_ascend/worker/v2/spec_decode`
- L215 · `/vllm_ascend/core/kv_cache_config_builder.py`
- L217 · `/vllm_ascend/core/kv_cache_interface.py`
- L218 · `/vllm_ascend/core/kv_cache_placement.py`
- L219 · `/vllm_ascend/core/single_type_kv_cache_manager.py`
- L224 · `/vllm_ascend/ascend_forward_context.py`
- L249 · `/vllm_ascend/worker/encoder_acl_graph.py`
- L260 · `/vllm_ascend/worker/v2/aclgraph_utils.py`
- L264 · `/vllm_ascend/worker/v2/input_batch.py`
- L267 · `/vllm_ascend/worker/v2/model_runner.py`
- L270 · `/vllm_ascend/worker/v2/states.py`

## How to weight this role

In the 400-PR sample, formal reviews appeared on 34 PRs, candidate written feedback on 25 PRs and formal requests for changes on 3 PRs. These sets overlap. 14 active ownership entries matched 426 tracked files. Coverage tells you where to look. Only a specific objection in context informs a review priority. Written counts can include administrative discussion. Additional examples below may come from the supplementary search. Do not report this history.

## Evidence boundary

25 distinct PRs with candidate written feedback in the review sample and supplementary search. Short acknowledgements, author responses, workflow commands and detected automation do not determine preferences. Treat the role as a technical exercise.

The following locators identify review evidence on `vllm-project/vllm-ascend`. Each gives a PR number and a GitHub fragment. Keep these out of review comments. A later revision can invalidate the example.

- Ascend PR 24979 · `issuecomment-7482735115`
- Ascend PR 24599 · `discussion_r4856450505`
- Ascend PR 23671 · `discussion_r4850561255`
- Ascend PR 21519 · `discussion_r4677712210`
- Ascend PR 24867 · `discussion_r5014610977`
- Ascend PR 19819 · `discussion_r4975264708`
- Ascend PR 25308 · `discussion_r4853260951`

[Worked examples and outcomes](checks.md)

## Posting

Keep reviews local unless the user explicitly requests a comment on that specific upstream PR. A real comment may notify subscribers. Never publish as a role or name a participant. No tags, mentions, quotations, links, credits, issue references, reviewer requests, assignments, approvals or change-request events. Do not use this workflow to propose skill changes.

1. Recheck base and head, the full patch, file renames and unresolved threads. Pick the narrowest added line on the current head. Suppress duplicates and resolved issues.
2. In a private file prepare JSON with `pr` as an upstream PR number, `head` as its full 40-character SHA, and `comments` as objects with `path`, `line` and `body`. Check every line for personal references and remove indirect clues. Identify the technical failure without identifying anyone.
3. From the skills checkout run `python3 scripts/review.py FILE.json` for a read-only preview. Check the destination and exact text. If explicitly authorized, repeat with `--post` to submit one COMMENT review. Use no other submission route. If a guard fails or the helper is missing, keep the drafts local.
4. After an ambiguous response inspect the existing review privately before any retry. Return only the submission status. Re-review the affected paths if the head moved.
