# Component scope

**Path owner** · 60 tracked paths at `bfb72e00ac98fc665cffaf53376b9aca4f40d3c1`. [Current ownership rules](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/.github/CODEOWNERS) · [Committer list](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/docs/source/community/contributors.md)

## Assigned paths

The project combines matching assignments. Check its skip directives and branch-specific approval gate before routing a review. Lines below refer to `.github/CODEOWNERS` at the captured revision.

- L56 · `/.github/agent-review/L2/speculative-decoding-common/`
- L57 · `/.github/agent-review/L2/speculative-decoding/`
- L206 · `/vllm_ascend/worker/v2/spec_decode`
- L248 · `/vllm_ascend/worker/dspark_utils.py`
- L251 · `/vllm_ascend/worker/spec_decode_utils.py`
- L285 · `/vllm_ascend/models/qwen4_exp/mtp.py`
- L287 · `/vllm_ascend/models/minimax_m3/minimax_m3_dspark.py`
- L289 · `/vllm_ascend/models/deepseek_v4/dspark.py`
- L290 · `/vllm_ascend/models/deepseek_v4/mtp.py`
- L293 · `/vllm_ascend/models/deepseek_v41/dspark.py`
- L294 · `/vllm_ascend/models/deepseek_mtp.py`
- L296 · `/vllm_ascend/models/glm5next/mtp.py`
- L300 · `/vllm_ascend/models/glm5_dspark.py`
- L302 · `/vllm_ascend/models/kimi_k3/kimi_k3_dspark.py`
- L303 · `/vllm_ascend/models/kimi_k3/kimi_k3_mtp.py`
- L310 · `/vllm_ascend/models/step5/mtp.py`
- L315 · `/vllm_ascend/models/llama_eagle3.py`
- L316 · `/vllm_ascend/models/llama_eagle3_vwn.py`
- L318 · `/vllm_ascend/models/quarot_utils.py`
- L319 · `/vllm_ascend/models/qwen3_dflash2.py`
- L320 · `/vllm_ascend/models/qwen3_dspark.py`

## How to weight this role

In the 400-PR sample, formal reviews appeared on 9 PRs, candidate written feedback on 8 PRs and formal requests for changes on 1 PR. These sets overlap. 21 active ownership entries matched 60 tracked files. Coverage tells you where to look. Only a specific objection in context informs a review priority. Written counts can include administrative discussion. Additional examples below may come from the supplementary search. Do not report this history.

## Evidence boundary

13 distinct PRs with candidate written feedback in the review sample and supplementary search. Short acknowledgements, author responses, workflow commands and detected automation do not determine preferences. Treat the role as a technical exercise.

The following locators identify review evidence on `vllm-project/vllm-ascend`. Each gives a PR number and a GitHub fragment. Keep these out of review comments. A later revision can invalidate the example.

- Ascend PR 21137 · `discussion_r4551807187`
- Ascend PR 21137 · `discussion_r4552569763`
- Ascend PR 26358 · `discussion_r4942607042`
- Ascend PR 25839 · `discussion_r4909739919`
- Ascend PR 25004 · `discussion_r4943970059`
- Ascend PR 26253 · `discussion_r4940726955`
- Ascend PR 20426 · `discussion_r4440691071`

[Worked examples and outcomes](checks.md)

## Posting

Keep reviews local unless the user explicitly requests a comment on that specific upstream PR. A real comment may notify subscribers. Never publish as a role or name a participant. No tags, mentions, quotations, links, credits, issue references, reviewer requests, assignments, approvals or change-request events. Do not use this workflow to propose skill changes.

1. Recheck base and head, the full patch, file renames and unresolved threads. Pick the narrowest added line on the current head. Suppress duplicates and resolved issues.
2. In a private file prepare JSON with `pr` as an upstream PR number, `head` as its full 40-character SHA, and `comments` as objects with `path`, `line` and `body`. Check every line for personal references and remove indirect clues. Identify the technical failure without identifying anyone.
3. From the skills checkout run `python3 scripts/review.py FILE.json` for a read-only preview. Check the destination and exact text. If explicitly authorized, repeat with `--post` to submit one COMMENT review. Use no other submission route. If a guard fails or the helper is missing, keep the drafts local.
4. After an ambiguous response inspect the existing review privately before any retry. Return only the submission status. Re-review the affected paths if the head moved.
