# Component scope

**Path owner** · 55 tracked paths at `bfb72e00ac98fc665cffaf53376b9aca4f40d3c1`. [Current ownership rules](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/.github/CODEOWNERS) · [Committer list](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/docs/source/community/contributors.md)

## Assigned paths

The project combines matching assignments. Check its skip directives and branch-specific approval gate before routing a review. Lines below refer to `.github/CODEOWNERS` at the captured revision.

- L332 · `/recipes/`

## How to weight this role

In the 400-PR sample, formal reviews appeared on 21 PRs, candidate written feedback on 20 PRs and formal requests for changes on 0 PRs. These sets overlap. 1 active ownership entries matched 55 tracked files. Coverage tells you where to look. Only a specific objection in context informs a review priority. Written counts can include administrative discussion. Additional examples below may come from the supplementary search. Do not report this history.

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

Keep reviews local unless the user explicitly requests a comment on that specific upstream PR. A real comment may notify subscribers. Never publish as a role or name a participant. No tags, mentions, quotations, links, credits, issue references, reviewer requests, assignments, approvals or change-request events. Do not use this workflow to propose skill changes.

1. Recheck base and head, the full patch, file renames and unresolved threads. Pick the narrowest added line on the current head. Suppress duplicates and resolved issues.
2. In a private file prepare JSON with `pr` as an upstream PR number, `head` as its full 40-character SHA, and `comments` as objects with `path`, `line` and `body`. Check every line for personal references and remove indirect clues. Identify the technical failure without identifying anyone.
3. From the skills checkout run `python3 scripts/review.py FILE.json` for a read-only preview. Check the destination and exact text. If explicitly authorized, repeat with `--post` to submit one COMMENT review. Use no other submission route. If a guard fails or the helper is missing, keep the drafts local.
4. After an ambiguous response inspect the existing review privately before any retry. Return only the submission status. Re-review the affected paths if the head moved.
