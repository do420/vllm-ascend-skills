# Scope of Tflowers-0129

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

Use a source comment only when the user expressly authorizes publishing to the specific PR. Posting can notify participants. An offline review ends with drafts.

1. Inspect the current head, base, full diff and open threads. Resolve renames and find the smallest changed line on the new side. Skip duplicates and stale findings. Keep the role, account names and prior PR references out of the message.
2. Prepare a JSON file with `pr` as an upstream PR number, `head` as its full 40-character current SHA and `comments` as objects with `path`, `line` and `body`. A body should stand alone on its line. One short question often suffices. Give a concrete consequence before requesting a change. State uncertainty honestly.
3. From the skills checkout run `python3 scripts/review.py FILE.json` to validate the draft against the live diff. The helper reports the authenticated sender. Recheck the wording and destination. If authorized, repeat with `--post`. This submits a single COMMENT review under that account. A profile installed by itself can use the GitHub review tool with these same constraints. Never submit an approval, a change-request state or a comment claiming to represent a maintainer.
4. If the head changed, re-review the affected path. After an ambiguous response inspect the review list before any retry. Return the actual review URL or explain exactly why a draft remained local.
