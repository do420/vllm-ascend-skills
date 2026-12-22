# Component scope

**Path owner** · 146 tracked paths at `bfb72e00ac98fc665cffaf53376b9aca4f40d3c1`. [Current ownership rules](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/.github/CODEOWNERS) · [Committer list](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/docs/source/community/contributors.md)

## Assigned paths

The project combines matching assignments. Check its skip directives and branch-specific approval gate before routing a review. Lines below refer to `.github/CODEOWNERS` at the captured revision.

- L16 · `/.markdownlint.yaml`
- L18 · `/.clang-format`
- L31 · `/.agents/`
- L32 · `/.claude/`
- L33 · `/AGENTS.md`
- L34 · `/CLAUDE.md`
- L35 · `/GEMINI.md`
- L36 · `/.github/copilot-instructions.md`
- L43 · `/.github/agent-review/`
- L44 · `/.github/workflows/ai_review.yml`
- L45 · `/.github/workflows/_schedule_ai_review_image_build.yaml`
- L46 · `/.github/workflows/dockerfiles/Dockerfile.ai-review`
- L47 · `/.github/workflows/scripts/ai_review.py`
- L48 · `/.github/workflows/scripts/tests/test_ai_review.py`
- L49 · `/.github/agent-review/L0/general.md`
- L61 · `/.github/agent-review/L2/agent-instructions/`
- L68 · `/docs/source/getting_started`
- L75 · `/.readthedocs.yaml`
- L77 · `/mkdocs.yml`
- L80 · `/examples/`

## How to weight this role

In the 400-PR sample, formal reviews appeared on 4 PRs, candidate written feedback on 3 PRs and formal requests for changes on 0 PRs. These sets overlap. 20 active ownership entries matched 146 tracked files. Coverage tells you where to look. Only a specific objection in context informs a review priority. Written counts can include administrative discussion. Additional examples below may come from the supplementary search. Do not report this history.

## Evidence boundary

8 distinct PRs with candidate written feedback in the review sample and supplementary search. Short acknowledgements, author responses, workflow commands and detected automation do not determine preferences. Treat the role as a technical exercise.

The following locators identify review evidence on `vllm-project/vllm-ascend`. Each gives a PR number and a GitHub fragment. Keep these out of review comments. A later revision can invalidate the example.

- Ascend PR 26230 · `pullrequestreview-6388089173`
- Ascend PR 26730 · `discussion_r4959592520`
- Ascend PR 26586 · `discussion_r4957561401`
- Ascend PR 26586 · `discussion_r4957561402`

[Worked examples and outcomes](checks.md)

## Posting

Keep reviews local unless the user explicitly requests a comment on that specific upstream PR. A real comment may notify subscribers. Never publish as a role or name a participant. No tags, mentions, quotations, links, credits, issue references, reviewer requests, assignments, approvals or change-request events. Do not use this workflow to propose skill changes.

1. Recheck base and head, the full patch, file renames and unresolved threads. Pick the narrowest added line on the current head. Suppress duplicates and resolved issues.
2. In a private file prepare JSON with `pr` as an upstream PR number, `head` as its full 40-character SHA, and `comments` as objects with `path`, `line` and `body`. Check every line for personal references and remove indirect clues. Identify the technical failure without identifying anyone.
3. From the skills checkout run `python3 scripts/review.py FILE.json` for a read-only preview. Check the destination and exact text. If explicitly authorized, repeat with `--post` to submit one COMMENT review. Use no other submission route. If a guard fails or the helper is missing, keep the drafts local.
4. After an ambiguous response inspect the existing review privately before any retry. Return only the submission status. Re-review the affected paths if the head moved.
