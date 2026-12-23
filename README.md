# vLLM Ascend review skills

Use these Codex skills to adapt a model, review a change or learn from a merged PR. Choose a reviewer role by the behavior your change affects. Each role reviews the diff from its merge base. No skill speaks for a real reviewer or grants approval.

[Reviewer directory](reviewers.md) · [Model adaptation](skills/ascend-model-adapt/SKILL.md) · [Private PR review](skills/ascend-pr-review/SKILL.md) · [Learn lessons](skills/learn-lessons/SKILL.md) · [Method and checks](docs/method.md)

## Review analysis at a glance

Each `+` marks a minimum count. The figures can grow as new reviews and skills are added.

| Metric | Count |
|---|---:|
| **Unique PRs analyzed** | **400+** |
| Distinct PR authors | 188+ |
| Formal review submissions | 5,084+ |
| Inline review comments | 4,893+ |
| Review threads | 2,810+ |
| Discussion comments | 5,193+ |
| **Total review records analyzed** | **15,170+** |
| Code owners | 88+ |
| Active committers | 29+ |
| Repository files mapped | 6,155+ |
| Reviewer skills | 92+ |
| Expanded reviewer profiles | 60+ |
| Decision rules with a failure case and a passing control | 197+ |
| Original inline review examples | 188+ |
| **Total Codex skills** | **95+** |

Review records include formal submissions, inline comments and discussion comments, including author replies and automation. Threads group inline comments and are counted separately. Some code owners are also committers. See the [counting method](docs/method.md#sample-and-attribution) for details.

## Install

Use Python 3.9 or newer and Git. Authenticated GitHub operations also require the GitHub CLI. Run the installer from a checkout you intend to keep.

```sh
git clone https://github.com/do420/vllm-ascend-skills.git
cd vllm-ascend-skills
python3 scripts/install.py
```

The installer links each folder into `$CODEX_HOME/skills`, normally `~/.codex/skills`. It refuses collisions. To install a subset, pass exact skill IDs as arguments to the installer. Include `learn-lessons` alongside copied profiles to load shared updates. For example, `python3 scripts/install.py ascend-model-adapt learn-lessons`. Use `--copy` if links are unavailable. Copies require manual refresh and `ASCEND_SKILLS_REPO` pointing to this checkout for learning. Start a new Codex session after installation. Update a clean linked checkout with `git pull --ff-only`.

## Three workflows

### Bring up a checkpoint

> Use $ascend-model-adapt on the supplied checkpoint and target hardware. Trace the upstream implementation at both pins before editing. Find the first failing call, implement the smallest independently useful mode, and show what evidence would distinguish successful use from a silent fallback.

From the Ascend source root, set `SKILL_DIR` to the installed model adaptation folder. Both commands below are local. Replace the architecture and base. Set `ASCEND_PR_AUTHOR` privately if author exclusion is needed.

```sh
SKILL_DIR="${CODEX_HOME:-$HOME/.codex}/skills/ascend-model-adapt"
python3 "$SKILL_DIR/scripts/inspect_model.py" --arch Inkling2LoopForConditionalGeneration
python3 "$SKILL_DIR/scripts/reviewers.py" --base upstream/main
```

Add `--head HEAD` to route a committed diff only. The owner helper uses the repository's combined path rules and skip markers. It prints technical specialties and local role codes. Use `python3 "$SKILL_DIR/scripts/reviewers.py" --brief "$ROLE"` with a selected code to load the instructions without printing account names. Validate ownership against the target branch for real approvals.

### Get an independent review

When `$ascend-model-adapt` opens a PR, it starts `$ascend-pr-review` once in the same chat. For a PR opened elsewhere, use the prompt below from an Ascend checkout with GitHub CLI access. If upgrading an existing linked installation, run `python3 scripts/install.py ascend-pr-review` in the updated skills checkout and start a new session.

> Use $ascend-pr-review on this PR. Show me the findings and ask before fixing anything.

The plan assigns each implementation and regression-test file to every installed profile listed for it in CODEOWNERS. Two fixed specialists review every in-scope file, including files with no installed owner profile. A profile that is also a code owner gets one combined job. GitHub review requests are separate from this routing. The coordinator covers any assignment to a deferred profile, including shared files. Each of the twelve deferred profiles becomes eligible for automatic delegation after ten substantive reviews on distinct merged PRs are recorded by `$learn-lessons` and the skills are refreshed. Subagents review in batches of up to three. Private subagent names combine the GitHub profile handle, model and effort. The default is GPT-6.1 Terra at medium, with selected profiles using GPT-6.2 Sol or GPT-6.3 Astra at medium. The parent verifies their findings and reports coverage gaps. CI, docs and release notes are excluded. Reply **Yes** for all verified fixes, select finding numbers or give custom instructions. Changes stay local. The workflow never posts a review or pushes fixes.

When advice conflicts, the coordinator checks [relevant past decisions](skills/ascend-pr-review/references/decisions.json) against the current diff. It recommends one fix and explains which input decides the issue. Unresolved alternatives require an explicit choice, even if you answer **Yes** to all verified fixes.

Use the [directory](reviewers.md) to select a kernel, cache, quantization or documentation specialist. Invocation IDs preserve the full login in lowercase. The final private Codex report lists each specialist profile and exact skill, reviewed scope, simulated verdict and result. Keep profile attribution out of exportable drafts, proposals and public reports. Simulated verdicts carry no GitHub review status.

The optional [inline review helper](scripts/review.py) accepts a JSON file containing `pr`, full `head` SHA and `comments` with `path`, new-side `line` and `body`. Run `python3 scripts/review.py draft.json` for a read-only preview. It checks the head, changed lines, duplicates, personal references, links and account tags. Review wording for indirect references before submission. Posting requires explicit authorization for that source PR and the separate `--post` switch. The only supported event is COMMENT under the authenticated account. Normal GitHub notifications can follow any actual posting. Never sign as a simulated reviewer.

### Learn from a merge

> Use $learn-lessons on the merged Ascend PR I provided. Check the original objections against the final code. Validate each new rule on a failing and a passing case. Compare this checkout with the shared repository and open one draft skills PR for verified improvements.

This is an **invoked workflow**. It does not monitor merges in the background. Give a merged upstream PR number or URL. For exploration say “dry run only.” The skill uses a fresh worktree, leaves unrelated local changes alone, rechecks main, then audits only the technical additions and their evidence fingerprints. A changed file, stale source or failed privacy check stops submission. No actionable lesson means no PR. Publishing requires write access here or an existing writable fork. Nothing in this workflow posts to the source PR.

Each run checks for competing requests across threads and follows the revisions to the merged behavior. A verified decision can be proposed on its own or alongside individual lessons. After merge and refresh, the coordinator loads the learned guidance only when both roles and a matching filename stem recur. Unresolved disagreements stay out of the rules.

The proposal uses a neutral commit identity, fixed title and body, a generated branch and only opaque filenames under `skills/learn-lessons/references/updates/`. The review instructions load those checks after merge and refresh. Never manually submit a lesson or request reviewers. Keep the proposal in draft. No personal references, names, quotations, profile links or tags belong in the content.

These safeguards prevent deliberate mentions. The mapping is public, so opaque IDs are pseudonyms. GitHub still displays the authenticated actor and can notify subscribers. Automated filters cannot recognize every indirect reference. The learning workflow also requires a prose review before submission.

## Maintain the kit

```sh
python3 scripts/validate.py
python3 -B -m unittest discover -s tests
python3 -B -m unittest discover -s skills/learn-lessons/scripts
```

To verify the ownership snapshot, pass `--ascend /path/to/vllm-ascend` to the validator. For scope and evidence limits see [how the profiles were built](docs/method.md).
