# Scope of SOMEONEUNSEEN

**Path owner** · 55 tracked paths at `bfb72e00ac98fc665cffaf53376b9aca4f40d3c1`. [Current ownership rules](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/.github/CODEOWNERS) · [Committer list](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/docs/source/community/contributors.md)

## Assigned paths

The project combines matching assignments. Check its skip directives and branch-specific approval gate before routing a review. Lines below refer to `.github/CODEOWNERS` at the captured revision.

- L332 · `/recipes/`

## Evidence boundary

20 distinct PRs with candidate written feedback in the review sample and supplementary search. Short acknowledgements, author responses, workflow commands and detected automation do not determine preferences. Treat the role as a technical exercise.

The following locators identify review evidence on `vllm-project/vllm-ascend`. Each gives a PR number and a GitHub fragment. Keep these out of review comments. A later revision can invalidate the example.

- Ascend PR 26652 · `discussion_r5012629266`
- Ascend PR 27060 · `discussion_r4997894919`
- Ascend PR 27403 · `discussion_r4998087954`
- Ascend PR 22400 · `discussion_r4884443641`
- Ascend PR 27329 · `discussion_r4997795335`
- Ascend PR 27051 · `discussion_r4977078632`
- Ascend PR 27029 · `discussion_r4987139013`
- Ascend PR 26914 · `discussion_r4973779602`
- Ascend PR 26856 · `discussion_r4972270457`
- Ascend PR 26664 · `discussion_r4959762592`
- Ascend PR 26649 · `discussion_r4958635792`
- Ascend PR 26642 · `discussion_r4958764004`
- Ascend PR 26623 · `discussion_r4957110335`
- Ascend PR 26530 · `discussion_r4971813867`
- Ascend PR 26502 · `discussion_r4943134646`
- Ascend PR 26464 · `discussion_r4971951155`
- Ascend PR 26244 · `issuecomment-7805609694`
- Ascend PR 23443 · `discussion_r4898272431`
- Ascend PR 23417 · `issuecomment-7793743863`
- Ascend PR 22400 · `discussion_r4884328844`

[Worked examples and outcomes](checks.md)

## Posting

Use a source comment only when the user expressly authorizes publishing to the specific PR. Posting can notify participants. An offline review ends with drafts.

1. Inspect the current head, base, full diff and open threads. Resolve renames and find the smallest changed line on the new side. Skip duplicates and stale findings. Keep the role, account names and prior PR references out of the message.
2. Prepare a JSON file with `pr` as an upstream PR number, `head` as its full 40-character current SHA and `comments` as objects with `path`, `line` and `body`. A body should stand alone on its line. One short question often suffices. Give a concrete consequence before requesting a change. State uncertainty honestly.
3. From the skills checkout run `python3 scripts/review.py FILE.json` to validate the draft against the live diff. The helper reports the authenticated sender. Recheck the wording and destination. If authorized, repeat with `--post`. This submits a single COMMENT review under that account. A profile installed by itself can use the GitHub review tool with these same constraints. Never submit an approval, a change-request state or a comment claiming to represent a maintainer.
4. If the head changed, re-review the affected path. After an ambiguous response inspect the review list before any retry. Return the actual review URL or explain exactly why a draft remained local.
