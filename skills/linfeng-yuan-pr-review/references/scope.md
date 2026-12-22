# Scope of linfeng-yuan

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

Use a source comment only when the user expressly authorizes publishing to the specific PR. Posting can notify participants. An offline review ends with drafts.

1. Inspect the current head, base, full diff and open threads. Resolve renames and find the smallest changed line on the new side. Skip duplicates and stale findings. Keep the role, account names and prior PR references out of the message.
2. Prepare a JSON file with `pr` as an upstream PR number, `head` as its full 40-character current SHA and `comments` as objects with `path`, `line` and `body`. A body should stand alone on its line. One short question often suffices. Give a concrete consequence before requesting a change. State uncertainty honestly.
3. From the skills checkout run `python3 scripts/review.py FILE.json` to validate the draft against the live diff. The helper reports the authenticated sender. Recheck the wording and destination. If authorized, repeat with `--post`. This submits a single COMMENT review under that account. A profile installed by itself can use the GitHub review tool with these same constraints. Never submit an approval, a change-request state or a comment claiming to represent a maintainer.
4. If the head changed, re-review the affected path. After an ambiguous response inspect the review list before any retry. Return the actual review URL or explain exactly why a draft remained local.
