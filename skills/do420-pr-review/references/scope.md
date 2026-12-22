# Component scope

**Path owner** · 11 tracked paths at `bfb72e00ac98fc665cffaf53376b9aca4f40d3c1`. [Current ownership rules](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/.github/CODEOWNERS) · [Committer list](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/docs/source/community/contributors.md)

## Assigned paths

The project combines matching assignments. Check its skip directives and branch-specific approval gate before routing a review. Lines below refer to `.github/CODEOWNERS` at the captured revision.

- L259 · `/vllm_ascend/worker/v2/model_states/diffusion_gemma.py`
- L306 · `/vllm_ascend/models/mistral5/`
- L311 · `/vllm_ascend/models/clef_flash.py`
- L312 · `/vllm_ascend/models/d3.py`
- L314 · `/vllm_ascend/models/lfm2_vl.py`

## How to weight this role

In the 400-PR sample, formal reviews appeared on 4 PRs, candidate written feedback on 5 PRs and formal requests for changes on 0 PRs. These sets overlap. 5 active ownership entries matched 11 tracked files. Coverage tells you where to look. Only a specific objection in context informs a review priority. Written counts can include administrative discussion. Additional examples below may come from the supplementary search. Do not report this history.

## Evidence boundary

9 distinct PRs with candidate written feedback in the review sample and supplementary search. Short acknowledgements, author responses, workflow commands and detected automation do not determine preferences. Treat the role as a technical exercise.

The following locators identify review evidence on `vllm-project/vllm-ascend`. Each gives a PR number and a GitHub fragment. Keep these out of review comments. A later revision can invalidate the example.

- Ascend PR 26647 · `pullrequestreview-6409032662`
- Ascend PR 26301 · `issuecomment-7760626219`
- Ascend PR 24160 · `discussion_r4757410527`
- Ascend PR 23440 · `pullrequestreview-6170858800`
- Ascend PR 24002 · `pullrequestreview-6153050707`

[Worked examples and outcomes](checks.md)

## Posting

Keep reviews local unless the user explicitly requests a comment on that specific upstream PR. A real comment may notify subscribers. Never publish as a role or name a participant. No tags, mentions, quotations, links, credits, issue references, reviewer requests, assignments, approvals or change-request events. Do not use this workflow to propose skill changes.

1. Recheck base and head, the full patch, file renames and unresolved threads. Pick the narrowest added line on the current head. Suppress duplicates and resolved issues.
2. In a private file prepare JSON with `pr` as an upstream PR number, `head` as its full 40-character SHA, and `comments` as objects with `path`, `line` and `body`. Check every line for personal references and remove indirect clues. Identify the technical failure without identifying anyone.
3. From the skills checkout run `python3 scripts/review.py FILE.json` for a read-only preview. Check the destination and exact text. If explicitly authorized, repeat with `--post` to submit one COMMENT review. Use no other submission route. If a guard fails or the helper is missing, keep the drafts local.
4. After an ambiguous response inspect the existing review privately before any retry. Return only the submission status. Re-review the affected paths if the head moved.
