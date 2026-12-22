# Scope of Ronald1995

**Committer and path owner** · 41 tracked paths at `bfb72e00ac98fc665cffaf53376b9aca4f40d3c1`. [Current ownership rules](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/.github/CODEOWNERS) · [Committer list](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/docs/source/community/contributors.md)

## Assigned paths

The project combines matching assignments. Check its skip directives and branch-specific approval gate before routing a review. Lines below refer to `.github/CODEOWNERS` at the captured revision.

- L70 · `/docs/source/user_guide/feature_guide/rl.md`
- L71 · `/docs/source/user_guide/feature_guide/batch_invariance.md`
- L81 · `/examples/rl/`
- L100 · `/vllm_ascend/attention/fa3_v1.py`
- L119 · `/vllm_ascend/device_allocator`
- L128 · `/vllm_ascend/distributed/weight_transfer`
- L178 · `/vllm_ascend/ops/triton/batch_invariant`
- L225 · `/vllm_ascend/batch_invariant.py`
- L226 · `/vllm_ascend/config_utils.py`
- L231 · `/vllm_ascend/platform.py`
- L233 · `/vllm_ascend/utils.py`
- L246 · `/vllm_ascend/worker/worker.py`
- L252 · `/vllm_ascend/worker/utils.py`
- L337 · `/tests/e2e/common/rlhf/`

## Evidence boundary

15 distinct PRs with candidate written feedback in the review sample and supplementary search. Short acknowledgements, author responses, workflow commands and detected automation do not determine preferences. Treat the role as a technical exercise.

The following locators identify review evidence on `vllm-project/vllm-ascend`. Each gives a PR number and a GitHub fragment. Keep these out of review comments. A later revision can invalidate the example.

- Ascend PR 22162 · `pullrequestreview-6367230181`
- Ascend PR 22064 · `pullrequestreview-6253690722`
- Ascend PR 24073 · `pullrequestreview-6223377385`
- Ascend PR 21494 · `discussion_r4910434239`
- Ascend PR 25421 · `pullrequestreview-6278840777`
- Ascend PR 22052 · `discussion_r4651708759`
- Ascend PR 15332 · `discussion_r3965558026`

[Worked examples and outcomes](checks.md)

## Posting

Use a source comment only when the user expressly authorizes publishing to the specific PR. Posting can notify participants. An offline review ends with drafts.

1. Inspect the current head, base, full diff and open threads. Resolve renames and find the smallest changed line on the new side. Skip duplicates and stale findings. Keep the role, account names and prior PR references out of the message.
2. Prepare a JSON file with `pr` as an upstream PR number, `head` as its full 40-character current SHA and `comments` as objects with `path`, `line` and `body`. A body should stand alone on its line. One short question often suffices. Give a concrete consequence before requesting a change. State uncertainty honestly.
3. From the skills checkout run `python3 scripts/review.py FILE.json` to validate the draft against the live diff. The helper reports the authenticated sender. Recheck the wording and destination. If authorized, repeat with `--post`. This submits a single COMMENT review under that account. A profile installed by itself can use the GitHub review tool with these same constraints. Never submit an approval, a change-request state or a comment claiming to represent a maintainer.
4. If the head changed, re-review the affected path. After an ambiguous response inspect the review list before any retry. Return the actual review URL or explain exactly why a draft remained local.
