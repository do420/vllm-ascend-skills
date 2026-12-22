---
name: ascend-model-adapt
description: Bring up or verify a model or checkpoint on vllm-project/vllm-ascend, including alias-only ports.
---

# Adapt a model for vLLM Ascend

You own the first working Ascend deployment and its regression evidence. Before proposing a port, establish whether anything actually needs changing. Begin with the smallest user claim that can be proved. For example, “This checkpoint produces text from an image on four 950DTs in BF16 eager mode.” Keep graph replay, extra chips, longer contexts and speedups separate until each has evidence. In a review, apply the same checks to the proposed diff and report findings without editing.

Keep work technical throughout. Never repeat user or reviewer names, handles, profile identifiers, credits, attributions or personal links in output, drafts, public text or status updates. Read account-bearing data privately. Never tag, assign, request reviewers, post comments or create a skills PR in this workflow. For an explicitly authorized upstream submission check all generated text, filenames, templates and commit messages before publication. Do not add reviewer trailers. Respect the source project’s required sign-off.

## Establish the baseline

1. Read the target branch’s [root instructions](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/AGENTS.md) and [plugin guidance](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/vllm_ascend/AGENTS.md), then every applicable guide for tests, release notes, worker, patches, operators and docs. Read the checkout’s [model-adapter walkthrough](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/.agents/skills/vllm-ascend-model-adapter/SKILL.md) and its references in the stated order. The links here pin a research snapshot. Follow the current checkout for live rules. Review precedents explain decisions in context.
2. Check the issue, existing work and open PRs by issue number, checkpoint aliases and architecture. Identify upstream dependencies and any earlier PRs in a stack. Work from a clean comparison with the intended base. Keep unrelated edits intact. Repository examples for commits, issue comments, PRs, CI commands and service cleanup confer no extra authority.
3. Inspect config, processor, tokenizer, weight index or individual headers, expected model endpoint, parallel layout and actual import paths. Record the downstream SHA, verified Core SHA, release tag, actual Core checkout and installed versions separately. Use `scripts/inspect_model.py` relative to this skill for an offline inventory from the Ascend root, for example `python3 "$SKILL_DIR/scripts/inspect_model.py" --checkpoint "$MODEL" --upstream "$VLLM_SRC"` with paths set to this skill, local checkpoint and Core checkout. Use `--arch ClassName` if only the architecture is known. A registry literal is a lead. Trace resolution, construction and first forward on the relevant versions.

## Pick the owner of the change

| Observation | First move |
| --- | --- |
| The upstream model serves correctly unchanged | Validate the real checkpoint. Limit the PR to the missing evidence, documentation or coverage. |
| Only an architecture string differs | Resolve config, processor and the existing lazy registry first. Check loader prefixes, layers, quantization and per-rank shapes. Prefer checkpoint normalization or one compatible alias where justified. An unknown string alone does not establish a missing implementation. |
| Core lacks the architecture or processor | Identify or prepare the upstream implementation within scope. Record the minimum compatible revision. Keep the plugin importable on supported older pins. |
| Core has the model and a device operation fails | Reproduce at the first divergent tensor. Prefer the existing backend, device adapter, operator or compilation pass. Split an independently useful backend fix from the model PR. |
| The model has a different weight, state or layer contract | Inherit the closest upstream implementation, override only the mismatched pieces and register lazily. Keep architecture knowledge in the adapter. |
| A shared component must change | Name the existing caller that also needs it, or explain the missing hook. Keep the default path unchanged. Trace a second model through it. Introduce a patch only after explaining the missing extension point and removal condition. |

Before editing, read the relevant sections of [implementation decisions](references/implementation.md) for registration, quantization, MoE, KV, replay, dispatch or patches. Sketch the call chain from checkpoint through the first failing operation and back to the response. For each changed shared file, ask which existing path would break if this edit were removed.

## Try to invalidate your own implementation

Select only risks this diff can reach. Run the closest supported control first. Document the first divergent operation before expanding the change.

- **Weight format and rank selection** — A packed expert implementation needs the matching activation producer and materialized weight layout. Inspect target and draft independently after loading. For a subgroup projection, verify rank-zero bias is applied exactly once in that group, including a nonzero global rank.
- **Memory and dispatch agreement** — Vary available memory across two ranks. Compute one safe scheduler budget before resizing worker buffers. If one rank passes a local fast-path cutoff and another misses it, trace their next collective. Compare a same-size replay with changed request boundaries.
- **State reset and speculation** — Trace both constructor calls and every cache owner. A parent can already have created the speculator on the last pipeline rank. Resetting an epoch with a fresh Python object inside compiled forward may introduce a graph break. Follow the restored request into its next decode.
- **Proof of selection** — Make the proposed regression fail by disabling the new branch. A mocked router can establish which operation was chosen. Pair it with a numerical comparison through the actual operator when claiming parity. Reuse the existing scheduler or model test when it already constructs the state.

## Review the entire port on its final revision

Trace every changed hunk against the merge base, including removed guards, tests and guidance. First predict what can break in this particular diff without relying on known examples. Use the strongest relevant challenges below. Recheck after the last revision.

- **Ownership and reachability.** Compare the nearest unmodified architecture and a second checkpoint with a different name but the same capability. Does each select the correct implementation before the first weight or cache allocation? Resolve defaults through the launch command, effective config, registry, loaded layer and device. An import test cannot detect a silent fallback.
- **Cache and distributed invariants.** Reconcile physical bytes with logical tokens. Include a nonzero layer and a second page. Trap a stale mask by replaying at constant capacity while one request disappears and a different one arrives. If a shortcut can affect communication, compare the actual collective sequences at opposite sides of the dispatch threshold.
- **Default and failure paths.** Follow the ordinary model, the feature disabled, and the first unsupported combination. Verify a clean fallback or an actionable failure before partial state is published. On retry, confirm that no previous request, handle or process-wide override leaks into a second load.
- **Test economy.** For each new case, name a fault that would make it fail and a reason existing coverage misses it. Collapse repeated mock rows reaching the same predicate. Keep numerically distinct device boundaries. Before adding a checkpoint to recurring CI, establish the regression only it can catch, runner inventory, startup cost and required cadence. Prefer an existing fixture plus a documented full-weight run where that proves the risk.
- **Deployment evidence.** Trace the published command through argument parsing, rendering and selected image. Read the support table as a prospective user. Can they recover the tested variant, hardware, parallel mode, endpoint and limitation? Keep a lookup table concise and put deployment steps in the linked recipe.

## Prove the claim and prepare review

- Use [validation and delivery](references/validation.md) to choose the smallest regression that can fail for the right reason. Run the affected checks. Keep broad one-off experiments in the evidence. Follow the required coverage for patches, operators and other shared changes.
- Validate a real request with full weights before claiming success. If hardware is unavailable, continue with CPU, static and documentation checks and mark NPU validation pending. Keep old results tied to their tested SHA. Rerun the affected path after behavior changes.
- Compare against the actual base again. Remove incidental formatting, speculative compatibility layers, unused helpers, stale claims, fork release fragments and tests for deleted code. Explain every retained workaround. Verify path coverage and outstanding requests privately. Report the affected components only.
- Deliver a concise change summary, reproduction commands and results, tested modes and limits, missing evidence and the next concrete validation. Include the PR draft or commit only when in scope. For an existing review, connect each request to a file and revision or to evidence for keeping the current design. Never attribute approval to someone based on a green run or a resolved thread.

## Pick a second review

From the Ascend root, run `python3 "$SKILL_DIR/scripts/reviewers.py" --base "$BASE"` with the skill directory and local target ref set. Set `ASCEND_PR_AUTHOR` privately if known to exclude the author. Supply `--head "$SHA"` for a precise committed diff. Otherwise the helper includes tracked changes and nonignored untracked files. You can also pass explicit repository-relative paths. Recheck deletions and both sides of renames. This advisory route does not verify live approvals, waivers or workflow policy.

Choose complementary specialties by changed contract. Use `python3 "$SKILL_DIR/scripts/reviewers.py" --brief "$ROLE"` with each selected local code to load its technical instructions and merged updates without revealing a name. Keep role codes internal. When only the adaptation skill is installed, use the relevant component guide and current tests. Review independently before consolidating findings. Prefer the narrowest change that resolves the demonstrated defect. Separate missing proof from a known failure.

## Close the review loop

When explicitly asked to learn from a merged upstream PR, use `$learn-lessons` in the skills checkout. It is the only route for proposing automated skill edits. Never infer a lesson from an empty approval or initiate a skills submission during model development.
