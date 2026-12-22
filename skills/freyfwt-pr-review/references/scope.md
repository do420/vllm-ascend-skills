# Scope of freyfwt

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

Use a source comment only when the user expressly authorizes publishing to the specific PR. Posting can notify participants. An offline review ends with drafts.

1. Inspect the current head, base, full diff and open threads. Resolve renames and find the smallest changed line on the new side. Skip duplicates and stale findings. Keep the role, account names and prior PR references out of the message.
2. Prepare a JSON file with `pr` as an upstream PR number, `head` as its full 40-character current SHA and `comments` as objects with `path`, `line` and `body`. A body should stand alone on its line. One short question often suffices. Give a concrete consequence before requesting a change. State uncertainty honestly.
3. From the skills checkout run `python3 scripts/review.py FILE.json` to validate the draft against the live diff. The helper reports the authenticated sender. Recheck the wording and destination. If authorized, repeat with `--post`. This submits a single COMMENT review under that account. A profile installed by itself can use the GitHub review tool with these same constraints. Never submit an approval, a change-request state or a comment claiming to represent a maintainer.
4. If the head changed, re-review the affected path. After an ambiguous response inspect the review list before any retry. Return the actual review URL or explain exactly why a draft remained local.
