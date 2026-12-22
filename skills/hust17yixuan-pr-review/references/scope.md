# Component scope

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

## How to weight this role

In the 400-PR sample, formal reviews appeared on 6 PRs, candidate written feedback on 1 PR and formal requests for changes on 0 PRs. These sets overlap. 11 active ownership entries matched 18 tracked files. Coverage tells you where to look. Only a specific objection in context informs a review priority. Written counts can include administrative discussion. Additional examples below may come from the supplementary search. Do not report this history.

## Evidence boundary

1 distinct PRs with candidate written feedback in the review sample and supplementary search. Short acknowledgements, author responses, workflow commands and detected automation do not determine preferences. Treat the role as a technical exercise. The written sample is narrow. Test these hypotheses in the changed path and avoid generalizing style preferences.

The following locators identify review evidence on `vllm-project/vllm-ascend`. Each gives a PR number and a GitHub fragment. Keep these out of review comments. A later revision can invalidate the example.

- Ascend PR 20878 · `discussion_r4478118696`
- Ascend PR 20878 · `discussion_r4488169434`
- Ascend PR 20878 · `discussion_r4488447738`
- Ascend PR 20878 · `discussion_r4490339672`

## Posting

Keep reviews local unless the user explicitly requests a comment on that specific upstream PR. A real comment may notify subscribers. Never publish as a role or name a participant. No tags, mentions, quotations, links, credits, issue references, reviewer requests, assignments, approvals or change-request events. Do not use this workflow to propose skill changes.

1. Recheck base and head, the full patch, file renames and unresolved threads. Pick the narrowest added line on the current head. Suppress duplicates and resolved issues.
2. In a private file prepare JSON with `pr` as an upstream PR number, `head` as its full 40-character SHA, and `comments` as objects with `path`, `line` and `body`. Check every line for personal references and remove indirect clues. Identify the technical failure without identifying anyone.
3. From the skills checkout run `python3 scripts/review.py FILE.json` for a read-only preview. Check the destination and exact text. If explicitly authorized, repeat with `--post` to submit one COMMENT review. Use no other submission route. If a guard fails or the helper is missing, keep the drafts local.
4. After an ambiguous response inspect the existing review privately before any retry. Return only the submission status. Re-review the affected paths if the head moved.
