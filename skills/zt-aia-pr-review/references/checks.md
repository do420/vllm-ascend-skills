# More checks for operator generality, compatibility and dispatch

Use a matching trigger. Reconstruct the current flow before raising it.

### Worked case 1

**Check** — When enabling a new chip, trace automatic SoC discovery without an environment override through packaging, operator registration and the first guarded call.

**Example and outcome** — The review traced Ascend 960 support back to installation and asked which capabilities had been verified. The revision updates both SoC lookup tables, narrows native registration to compressor_metadata and gates layer normalization on the hardware profile. A new build target alone cannot establish runtime support.

### Worked case 2

**Check** — When a stream lookup appears redundant, identify which allocation can race queued waits during graph capture. Keep a guarded synchronization only where the demonstrated hazard exists.

**Example and outcome** — The review questioned the extra stream lookup. The author described corruption during side-stream capture with task queues enabled. The merged adapter keeps a guarded pre-allocation lookup for arch22 statistics or possible cooperative workspace and removes the later duplicate. The objection did not result in unconditional deletion.

### Worked case 3

**Check** — When resolving a bundled native symbol collision, verify the ACLNN name across build targets, headers and callers before expanding the change to the Torch interface.

**Example and outcome** — The review scoped approval to the ACLNN naming conflict. The merged change renames the bundled Sparse Flash MLA implementation, build references and documentation to the Vllm-suffixed symbol while leaving Torch calls outside the change. Trace symbol ownership at the actual native boundary.

### Worked case 4

**Check** — When a packaged implementation supplies the required interface, remove wrappers that merely forward its arguments and verify the live import at each caller.

**Example and outcome** — The review questioned the wrapper layers around an existing CANN operator. The merged refactor imports situ_mx_quant at its call sites, removes the redundant custom implementation and moves interface checks into an A5 nightly integration job. The review also requested removal of the release fragment for this internal replacement.

### Worked case 5

**Check** — For host workspace estimates, inspect the type of the first product and widen an operand before multiplication even when the destination already has 64 bits.

**Example and outcome** — The review limited the review to potential overflow in host calculations. The revised tiling and workspace checks promote an operand to 64 bits before multiplying dimensions and byte widths. Keep conclusions scoped to those arithmetic changes in this larger maintenance patch.
