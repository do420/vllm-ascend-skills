# More checks for operator generality, compatibility and dispatch

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 27298 · `pullrequestreview-6439942752`

**Check** — When enabling a new chip, trace automatic SoC discovery without an environment override through packaging, operator registration and the first guarded call.

**Example and outcome** — ZT-AIA traced Ascend 960 support back to installation and asked which capabilities had been verified. The revision updates both SoC lookup tables, narrows native registration to compressor_metadata and gates layer normalization on the hardware profile. A new build target alone cannot establish runtime support.

### Ascend PR 25101 · `discussion_r4841267958`

**Check** — When a stream lookup appears redundant, identify which allocation can race queued waits during graph capture. Keep a guarded synchronization only where the demonstrated hazard exists.

**Example and outcome** — ZT-AIA questioned the extra stream lookup. The author described corruption during side-stream capture with task queues enabled. The merged adapter keeps a guarded pre-allocation lookup for arch22 statistics or possible cooperative workspace and removes the later duplicate. The objection did not result in unconditional deletion.

### Ascend PR 23836 · `pullrequestreview-6163426301`

**Check** — When resolving a bundled native symbol collision, verify the ACLNN name across build targets, headers and callers before expanding the change to the Torch interface.

**Example and outcome** — ZT-AIA scoped approval to the ACLNN naming conflict. The merged change renames the bundled Sparse Flash MLA implementation, build references and documentation to the Vllm-suffixed symbol while leaving Torch calls outside the change. Trace symbol ownership at the actual native boundary.

### Ascend PR 23488 · `discussion_r4716989824`

**Check** — When a packaged implementation supplies the required interface, remove wrappers that merely forward its arguments and verify the live import at each caller.

**Example and outcome** — ZT-AIA questioned the wrapper layers around an existing CANN operator. The merged refactor imports situ_mx_quant at its call sites, removes the redundant custom implementation and moves interface checks into an A5 nightly integration job. zhenwenqi2024 also requested removal of the release fragment for this internal replacement.

### Ascend PR 22965 · `pullrequestreview-6182290048`

**Check** — For host workspace estimates, inspect the type of the first product and widen an operand before multiplication even when the destination already has 64 bits.

**Example and outcome** — ZT-AIA limited the review to potential overflow in host calculations. The revised tiling and workspace checks promote an operand to 64 bits before multiplying dimensions and byte widths. Keep conclusions scoped to those arithmetic changes in this larger maintenance patch.
