# Component scope

**Committer and path owner** · 192 tracked paths at `bfb72e00ac98fc665cffaf53376b9aca4f40d3c1`. [Current ownership rules](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/.github/CODEOWNERS) · [Committer list](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/docs/source/community/contributors.md)

## Assigned paths

The project combines matching assignments. Check its skip directives and branch-specific approval gate before routing a review. Lines below refer to `.github/CODEOWNERS` at the captured revision.

- L117 · `/vllm_ascend/device`
- L193 · `/vllm_ascend/ops/fused_moe`
- L201 · `/vllm_ascend/quantization`
- L206 · `/vllm_ascend/worker/v2/spec_decode`
- L226 · `/vllm_ascend/config_utils.py`
- L231 · `/vllm_ascend/platform.py`
- L233 · `/vllm_ascend/utils.py`
- L246 · `/vllm_ascend/worker/worker.py`
- L252 · `/vllm_ascend/worker/utils.py`
- L262 · `/vllm_ascend/worker/v2/block_table.py`
- L323 · `/vllm_ascend/_310p`

## How to weight this role

In the 400-PR sample, formal reviews appeared on 47 PRs, candidate written feedback on 31 PRs and formal requests for changes on 0 PRs. These sets overlap. 11 active ownership entries matched 192 tracked files. Coverage tells you where to look. Only a specific objection in context informs a review priority. Written counts can include administrative discussion. Additional examples below may come from the supplementary search. Do not report this history.

## Evidence boundary

31 distinct PRs with candidate written feedback in the review sample and supplementary search. Short acknowledgements, author responses, workflow commands and detected automation do not determine preferences. Treat the role as a technical exercise.

The following locators identify review evidence on `vllm-project/vllm-ascend`. Each gives a PR number and a GitHub fragment. Keep these out of review comments. A later revision can invalidate the example.

- Ascend PR 24867 · `discussion_r4985280714`
- Ascend PR 24867 · `discussion_r5013935856`
- Ascend PR 21014 · `discussion_r4641091554`
- Ascend PR 24757 · `discussion_r4822239127`
- Ascend PR 26602 · `discussion_r4985286680`
- Ascend PR 24529 · `discussion_r4820665872`
- Ascend PR 24239 · `discussion_r4766245826`
- Ascend PR 23344 · `discussion_r4735699579`
- Ascend PR 22505 · `discussion_r4692530823`
- Ascend PR 22401 · `discussion_r4639632554`
- Ascend PR 19884 · `discussion_r4735879186`
- Ascend PR 14036 · `discussion_r4638410712`

[Worked examples and outcomes](checks.md)

## Posting

Keep reviews local unless the user explicitly requests a comment on that specific upstream PR. A real comment may notify subscribers. Never publish as a role or name a participant. No tags, mentions, quotations, links, credits, issue references, reviewer requests, assignments, approvals or change-request events. Do not use this workflow to propose skill changes.

1. Recheck base and head, the full patch, file renames and unresolved threads. Pick the narrowest added line on the current head. Suppress duplicates and resolved issues.
2. In a private file prepare JSON with `pr` as an upstream PR number, `head` as its full 40-character SHA, and `comments` as objects with `path`, `line` and `body`. Check every line for personal references and remove indirect clues. Identify the technical failure without identifying anyone.
3. From the skills checkout run `python3 scripts/review.py FILE.json` for a read-only preview. Check the destination and exact text. If explicitly authorized, repeat with `--post` to submit one COMMENT review. Use no other submission route. If a guard fails or the helper is missing, keep the drafts local.
4. After an ambiguous response inspect the existing review privately before any retry. Return only the submission status. Re-review the affected paths if the head moved.
