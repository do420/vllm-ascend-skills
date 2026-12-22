# Component scope

**Committer and path owner** · 518 tracked paths at `bfb72e00ac98fc665cffaf53376b9aca4f40d3c1`. [Current ownership rules](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/.github/CODEOWNERS) · [Committer list](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/docs/source/community/contributors.md)

## Assigned paths

The project combines matching assignments. Check its skip directives and branch-specific approval gate before routing a review. Lines below refer to `.github/CODEOWNERS` at the captured revision.

- L125 · `/vllm_ascend/distributed/eplb`
- L177 · `/vllm_ascend/ops/triton/eplb.py`
- L193 · `/vllm_ascend/ops/fused_moe`
- L194 · `/vllm_ascend/ops/fused_moe/eplb.py`
- L195 · `/vllm_ascend/ops/fused_moe/force_eplb.py`
- L239 · `/vllm_ascend/patch/platform/patch_eplb.py`
- L240 · `/vllm_ascend/patch/platform/patch_fused_moe.py`
- L241 · `/vllm_ascend/patch/worker/patch_fused_moe.py`
- L263 · `/vllm_ascend/worker/v2/eplb.py`
- L329 · `/release_notes/`

## How to weight this role

In the 400-PR sample, formal reviews appeared on 40 PRs, candidate written feedback on 17 PRs and formal requests for changes on 13 PRs. These sets overlap. 10 active ownership entries matched 518 tracked files. Coverage tells you where to look. Only a specific objection in context informs a review priority. Written counts can include administrative discussion. Additional examples below may come from the supplementary search. Do not report this history.

## Evidence boundary

17 distinct PRs with candidate written feedback in the review sample and supplementary search. Short acknowledgements, author responses, workflow commands and detected automation do not determine preferences. Treat the role as a technical exercise.

The following locators identify review evidence on `vllm-project/vllm-ascend`. Each gives a PR number and a GitHub fragment. Keep these out of review comments. A later revision can invalidate the example.

- Ascend PR 21316 · `discussion_r4510898795`
- Ascend PR 21316 · `discussion_r4510980697`
- Ascend PR 20726 · `pullrequestreview-5781048184`
- Ascend PR 20704 · `pullrequestreview-5746241019`
- Ascend PR 26452 · `discussion_r4958534286`
- Ascend PR 26451 · `discussion_r4973098898`
- Ascend PR 26254 · `discussion_r4940099451`
- Ascend PR 25138 · `discussion_r4960445864`
- Ascend PR 24500 · `discussion_r4784697278`
- Ascend PR 24348 · `pullrequestreview-6169583388`

[Worked examples and outcomes](checks.md)

## Posting

Keep reviews local unless the user explicitly requests a comment on that specific upstream PR. A real comment may notify subscribers. Never publish as a role or name a participant. No tags, mentions, quotations, links, credits, issue references, reviewer requests, assignments, approvals or change-request events. Do not use this workflow to propose skill changes.

1. Recheck base and head, the full patch, file renames and unresolved threads. Pick the narrowest added line on the current head. Suppress duplicates and resolved issues.
2. In a private file prepare JSON with `pr` as an upstream PR number, `head` as its full 40-character SHA, and `comments` as objects with `path`, `line` and `body`. Check every line for personal references and remove indirect clues. Identify the technical failure without identifying anyone.
3. From the skills checkout run `python3 scripts/review.py FILE.json` for a read-only preview. Check the destination and exact text. If explicitly authorized, repeat with `--post` to submit one COMMENT review. Use no other submission route. If a guard fails or the helper is missing, keep the drafts local.
4. After an ambiguous response inspect the existing review privately before any retry. Return only the submission status. Re-review the affected paths if the head moved.
