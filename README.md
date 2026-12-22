# vLLM Ascend review skills

Independent Codex skills for a model port, a focused second review and learning from a merged change. The collection covers 92 reviewer roles. Pick the people relevant to the changed files. Their public work informs the simulations. None of these skills speaks for a real reviewer or confers approval.

[Reviewer directory](reviewers.md) · [Model adaptation](skills/ascend-model-adapt/SKILL.md) · [Learn lessons](skills/learn-lessons/SKILL.md) · [Method and checks](docs/method.md)

## Install

Use Python 3.9 or newer and Git. Authenticated GitHub operations also require the GitHub CLI. Run the installer from a checkout you intend to keep.

```sh
git clone https://github.com/do420/vllm-ascend-skills.git
cd vllm-ascend-skills
python3 scripts/install.py
```

The installer links each folder into `$CODEX_HOME/skills`, normally `~/.codex/skills`. It refuses collisions. To install a subset, pass exact skill IDs as arguments to the installer. For example, `python3 scripts/install.py ascend-model-adapt learn-lessons`. Use `--copy` if links are unavailable. Copies require manual refresh and `ASCEND_SKILLS_REPO` pointing to this checkout for learning. Start a new Codex session after installation. Update a clean linked checkout with `git pull --ff-only`.

## Three workflows

### Bring up a checkpoint

> Use $ascend-model-adapt on the supplied checkpoint and target hardware. Trace the upstream implementation at both pins before editing. Find the first failing call, implement the smallest independently useful mode, and show what evidence would distinguish successful use from a silent fallback.

From the Ascend source root, set `SKILL_DIR` to the installed model adaptation folder. Both commands below are local. Replace the architecture, base and author with the actual ones.

```sh
SKILL_DIR="${CODEX_HOME:-$HOME/.codex}/skills/ascend-model-adapt"
python3 "$SKILL_DIR/scripts/inspect_model.py" --arch Inkling2LoopForConditionalGeneration
python3 "$SKILL_DIR/scripts/reviewers.py" --base upstream/main --author YOUR_LOGIN
```

Add `--head HEAD` to route a committed diff only. The owner helper uses the repository's combined path rules and skip markers. Validate ownership against the target branch for real approvals.

### Get an independent review

> Use $zhenwenqi2024-pr-review and $zzzzwwjj-pr-review independently against upstream/main. Challenge the model boundary, test choices, device API and fallback contract. Trace actual callers, deduplicate findings and draft inline comments. Leave them local.

Use the [directory](reviewers.md) to select a kernel, cache, quantization or documentation specialist. Invocation IDs preserve the full login in lowercase. The role header and display name retain account capitalization.

The optional [inline review helper](scripts/review.py) accepts a JSON file containing `pr`, full `head` SHA and `comments` with `path`, new-side `line` and `body`. Run `python3 scripts/review.py draft.json` for a read-only preview. It checks the head, changed lines, duplicates and account tags. Posting requires explicit authorization for that source PR and the separate `--post` switch. The only supported event is COMMENT under the authenticated account. Normal GitHub notifications can follow any actual posting. Never sign as a simulated reviewer.

### Learn from a merge

> Use $learn-lessons on the merged Ascend PR I provided. Check the original objections against the final code. Validate each new rule on a failing and a passing case. Compare this checkout with the shared repository and open one skills PR for verified improvements.

This is an **invoked workflow**. It does not monitor merges in the background. Give a merged upstream PR number or URL. For exploration say “dry run only.” The skill uses a fresh worktree, leaves unrelated local changes alone, rechecks main, then proposes only the changed reviewer instructions and their supporting evidence. No actionable lesson means no PR. Publishing requires write access here or an existing writable fork. Nothing in this workflow posts to the source PR.

After a skills PR is merged, update the checkout. Keep the API output and session directory private. The shared commit and PR descriptions omit account names, source links and mention syntax.

## Maintain the kit

```sh
python3 scripts/validate.py
python3 -B -m unittest discover -s tests
python3 -B -m unittest discover -s skills/learn-lessons/scripts
```

To verify the ownership snapshot, pass `--ascend /path/to/vllm-ascend` to the validator. For scope and evidence limits see [how the profiles were built](docs/method.md).
