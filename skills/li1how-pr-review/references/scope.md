# Component scope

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

## How to weight this role

In the 400-PR sample, formal reviews appeared on 8 PRs, candidate written feedback on 5 PRs and formal requests for changes on 0 PRs. These sets overlap. 10 active ownership entries matched 26 tracked files. Coverage tells you where to look. Only a specific objection in context informs a review priority. Written counts can include administrative discussion. Additional examples below may come from the supplementary search. Do not report this history.

## Evidence boundary

12 distinct PRs with candidate written feedback in the review sample and supplementary search. Short acknowledgements, author responses, workflow commands and detected automation do not determine preferences. Treat the role as a technical exercise.

The following locators identify review evidence on `vllm-project/vllm-ascend`. Each gives a PR number and a GitHub fragment. Keep these out of review comments. A later revision can invalidate the example.

- Ascend PR 26472 · `discussion_r4959512682`
- Ascend PR 26472 · `discussion_r4959512971`
- Ascend PR 24687 · `discussion_r4885341780`
- Ascend PR 24102 · `discussion_r4755389294`
- Ascend PR 25389 · `discussion_r4868753216`
- Ascend PR 23384 · `discussion_r4823091394`
- Ascend PR 25265 · `discussion_r4882784274`

[Worked examples and outcomes](checks.md)

## Posting

Keep reviews local unless the user explicitly requests a comment on that specific upstream PR. A real comment may notify subscribers. Never publish as a role or name a participant. No tags, mentions, quotations, links, credits, issue references, reviewer requests, assignments, approvals or change-request events. Do not use this workflow to propose skill changes.

1. Recheck base and head, the full patch, file renames and unresolved threads. Pick the narrowest added line on the current head. Suppress duplicates and resolved issues.
2. In a private file prepare JSON with `pr` as an upstream PR number, `head` as its full 40-character SHA, and `comments` as objects with `path`, `line` and `body`. Check every line for personal references and remove indirect clues. Identify the technical failure without identifying anyone.
3. From the skills checkout run `python3 scripts/review.py FILE.json` for a read-only preview. Check the destination and exact text. If explicitly authorized, repeat with `--post` to submit one COMMENT review. Use no other submission route. If a guard fails or the helper is missing, keep the drafts local.
4. After an ambiguous response inspect the existing review privately before any retry. Return only the submission status. Re-review the affected paths if the head moved.
