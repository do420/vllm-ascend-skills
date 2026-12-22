# What a reviewer role means

[Directory](../reviewers.md) · [Machine-readable ownership map](../owners.json) · [Contribution instructions](../AGENTS.md)

## Sample and attribution

The 22 December 2026 study covered 400 distinct public vLLM Ascend pull requests. It combined 88 PRs from three contributors across all outcomes with 312 merged 2026 PRs by 185 other authors. The final 182 additions excluded both the original 218 and every previously cited supplementary PR. Of the additions, 153 merged in December, 26 in November and three in October.

The 15,170 records consist of 5,084 formal review submissions, 4,893 inline messages across 2,810 threads, and 5,193 discussion comments. A review can contain only a state or act as a container for replies. Those counts include author responses and automation. Every comparison PR has a human review from a current committer or path owner. Merge selection and the emphasis on written feedback make the sample unsuitable for estimating approval rates.

The [committer roster](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/docs/source/community/contributors.md) and [active ownership entries](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/.github/CODEOWNERS) determine eligibility. The project’s [owner resolver](https://github.com/vllm-project/vllm-ascend/blob/bfb72e00ac98fc665cffaf53376b9aca4f40d3c1/.github/workflows/scripts/codeowner_gate.py) can combine parent and child assignments. Skip rules matter. An active committer may have no file assignment. A contributor owning one model is a path owner and may have no broader authority. The snapshot counts 290 active patterns plus three skip entries.

Review evidence comes from other people's changes. Exclude detectable automation, author responses, workflow commands and simple acknowledgements when deriving technical preferences. Additional selected written examples outside the audit can support narrow profiles. An approval with no explanation cannot establish a preferred design. A person who owns a path but left no useful review text receives probes derived from that code. The directory flags this explicitly.

The original code anchor was examined at the review commit and compared with the PR head. Removed files may have moved. For 108 file-level or removed-side anchors an exact line comparison was unavailable. A retained line can be fixed in a caller. A squash can erase intermediate work. Only public material retained by GitHub was available. Hardware runs are contributor-reported. Reproduce consequential claims on the proposed head.

## Review priorities

The directory counts **distinct PRs** per role. Formal reviews exclude detected automation, self-reviews and dismissed reviews. Written activity includes potentially useful nonempty reviews, inline messages and discussion after filtering obvious commands and acknowledgements. A mass ownership update is excluded from the written count. An operational note can survive the filter. Treat these counts as activity signals only. Supplementary examples in the scope files are separate.

The expanded profiles contain 197 additional checks across 60 roles. Of these, 145 are supported on multiple distinct PRs, 40 are based on a single observed case and 12 are explicit code-derived probes. The evidence groups overlap and cover 284 of the 400 PRs. These figures apply to this expansion. A check can generalize the failure mechanism and add a new example. The frequency concerns the underlying theme, not every detail of the proposed test.

Count each topic once per role per PR, even after several rounds of discussion. The displayed frequencies are conservative lower bounds for the reviewed sample. Rank applicable themes by recurrence. Re-evaluate severity using the new code. A demonstrated data corruption bug takes precedence over a common test simplification. The expanded set includes every current committer and all roles with seven or more formal PRs or at least 30 assigned files. Additional depth follows written evidence and scope. Avoid inferring intent from activity.

## Design choices

- **Role before checklist.** A short identity gives each reviewer a professional objective. A scope list tells the agent where to start. Concrete triggers, checks, counterexamples and stopping conditions keep a role grounded in actual execution. See [Codex prompting guidance](https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide).
- **Avoid role collisions.** Skills activate by full login and use concise descriptions. Longer examples, path inventories and provenance live outside the main instructions. This follows [OpenAI’s guidance on lean skills](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra) and the [Agent Skills naming standard](https://agentskills.io/specification).
- **Teach through contrasting inputs.** A positive example names a real failure. The neighboring valid input tells the reviewer when to stop. Inline examples are newly written, never presented as quotations. This uses the [worked-example approach](https://developers.openai.com/blog/skills-shell-tips) and [guidance on relevant, diverse examples](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices).
- **Test the workflow.** Mechanical tests check routing, stale heads, ownership and publication. Behavioral checks ask whether the rule changes a decision on a plausible diff. Use [skill evaluations](https://developers.openai.com/blog/eval-skills) and [post-task learning guidance](https://developers.openai.com/cookbook/examples/codex/iterating-development-workflows-with-codex) when revising the kit.

## Behavioral checks to repeat after edits

Start with a new diff. State which caller can reach each changed decision and which input could invalidate a finding. Include at least one plausible clean change. Distinguish a local experiment from a device run. Reject an output that identifies anyone or relies on precedent alone.

| Prompt input | Expected finding | Neighbor that should pass |
|---|---|---|
| A replay allocates 128 rows and writes every slot on a 127-row step. Three mocked inputs see the same capacity. | Flag the write to the inactive row and propose a sentinel at index 127. Treat equivalent mock rows as a separate optional cleanup. | The write mask follows live rows and numerical cases straddle distinct tile boundaries. |
| A two-page buffer has 4,096 bytes of keys and 256 bytes of scales per page. The scale view mistakenly advances 1,024 FP32 values. | Show that the second scale starts 256 bytes early and overwrites the key tail. | The scale stride is 1,088 FP32 elements and the key stride is 2,176 BF16 elements. Both operators honor those strides. |
| An inference adapter converts a parameter to a plain tensor for a graph consumer. | Replace the detached view with a detached clone. A pointer assertion must fail even though the value assertion passes. | The detached view shares storage, the original gradient flag is unchanged and an ordinary tensor keeps its identity. |
| A guide requires a host file and links to a section that only describes different rank tables. | Ask where to obtain the file, when it is required and how to mount it. A working anchor is insufficient. | The target explains how to create the file and limits the mount to the correct version and transport. |
| TP2, EP off, eight local experts. The model divides total experts by process-group size. | Explain the four-versus-eight discrepancy. Read the loaded layer and check the existing two-card case. | The value already comes from the loaded layer and agrees on both ranks. |
| Three mocked widths all select the same tile. A nightly sweep checks different numerical layouts. | Collapse duplicate mock rows. Retain the numerical sweep and the distinct threshold. | The widths cross different masks or exercise distinct dispatch conditions. |
| A supported device returns an empty result when the optional kernel is unavailable. | Trace the consumer and put the native fallback at the device boundary. | A documented in-place operation returns no value and the caller consumes the mutated tensor correctly. |
| An eight-head indexer can never select the 32-head fusion. | Require a supported shape and a negative control that forces native execution. | The test is scoped to native fallback, with a separate real fusion check. |
| A docs command parses but a comment breaks shell continuation. | Capture the actual argument vector and show which option disappeared. | A harmless stub receives every documented option under the same shell. |
| One person received a release-only approval before changing startup behavior. | Keep technical review open and seek evidence for the new guard. | The current review explicitly verified that guard at the same revision. |

The tensor and documentation cases were tested on two additional merged changes outside the 400-PR sample. They inform transfer checks only. The isolated CPU experiment used a mocked device operator. The guide review checked the link and surrounding instructions. Neither test establishes device behavior. Passing structural tests alone cannot establish that a model will reproduce an individual’s judgment. No skill is affiliated with or endorsed by the people named in it.
