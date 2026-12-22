# Component scope

**Committer and path owner** · 95 tracked paths at `bfb72e00ac98fc665cffaf53376b9aca4f40d3c1`. [Current ownership rules](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/.github/CODEOWNERS) · [Committer list](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/docs/source/community/contributors.md)

## Assigned paths

The project combines matching assignments. Check its skip directives and branch-specific approval gate before routing a review. Lines below refer to `.github/CODEOWNERS` at the captured revision.

- L98 · `/vllm_ascend/attention/dsa*.py`
- L150 · `/vllm_ascend/ops/cv_linear.py`
- L164 · `/vllm_ascend/ops/packaged_attention.py`
- L168 · `/vllm_ascend/ops/rope_dsv4.py`
- L172 · `/vllm_ascend/ops/dsa.py`
- L193 · `/vllm_ascend/ops/fused_moe`
- L226 · `/vllm_ascend/config_utils.py`
- L231 · `/vllm_ascend/platform.py`
- L233 · `/vllm_ascend/utils.py`
- L246 · `/vllm_ascend/worker/worker.py`
- L247 · `/vllm_ascend/worker/device_metadata.py`
- L252 · `/vllm_ascend/worker/utils.py`
- L288 · `/vllm_ascend/models/deepseek_v4`
- L289 · `/vllm_ascend/models/deepseek_v4/dspark.py`
- L290 · `/vllm_ascend/models/deepseek_v4/mtp.py`
- L291 · `/vllm_ascend/models/deepseek_v41`
- L293 · `/vllm_ascend/models/deepseek_v41/dspark.py`
- L294 · `/vllm_ascend/models/deepseek_mtp.py`
- L359 · `/vllm_ascend/third_party/`

## How to weight this role

In the 400-PR sample, formal reviews appeared on 33 PRs, candidate written feedback on 22 PRs and formal requests for changes on 0 PRs. These sets overlap. 19 active ownership entries matched 95 tracked files. Coverage tells you where to look. Only a specific objection in context informs a review priority. Written counts can include administrative discussion. Additional examples below may come from the supplementary search. Do not report this history.

## Evidence boundary

22 distinct PRs with candidate written feedback in the review sample and supplementary search. Short acknowledgements, author responses, workflow commands and detected automation do not determine preferences. Treat the role as a technical exercise.

The following locators identify review evidence on `vllm-project/vllm-ascend`. Each gives a PR number and a GitHub fragment. Keep these out of review comments. A later revision can invalidate the example.

- Ascend PR 24867 · `discussion_r4975582212`
- Ascend PR 24867 · `discussion_r4975582222`
- Ascend PR 24867 · `discussion_r4975582236`
- Ascend PR 24867 · `discussion_r4975582246`
- Ascend PR 27235 · `pullrequestreview-6427981126`
- Ascend PR 27223 · `discussion_r4991152533`
- Ascend PR 22162 · `discussion_r4975706271`

[Worked examples and outcomes](checks.md)

## Posting

Keep reviews local unless the user explicitly requests a comment on that specific upstream PR. A real comment may notify subscribers. Never publish as a role or name a participant. No tags, mentions, quotations, links, credits, issue references, reviewer requests, assignments, approvals or change-request events. Do not use this workflow to propose skill changes.

1. Recheck base and head, the full patch, file renames and unresolved threads. Pick the narrowest added line on the current head. Suppress duplicates and resolved issues.
2. In a private file prepare JSON with `pr` as an upstream PR number, `head` as its full 40-character SHA, and `comments` as objects with `path`, `line` and `body`. Check every line for personal references and remove indirect clues. Identify the technical failure without identifying anyone.
3. From the skills checkout run `python3 scripts/review.py FILE.json` for a read-only preview. Check the destination and exact text. If explicitly authorized, repeat with `--post` to submit one COMMENT review. Use no other submission route. If a guard fails or the helper is missing, keep the drafts local.
4. After an ambiguous response inspect the existing review privately before any retry. Return only the submission status. Re-review the affected paths if the head moved.
