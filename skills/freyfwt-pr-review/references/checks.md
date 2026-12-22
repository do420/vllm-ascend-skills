# More checks for MoE adapters, EPLB freshness and low-bit weight metadata

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 26452 · `discussion_r4958534286`

**Check** — For per-layer refresh callbacks, verify that a single commit touches only that layer and that the actual registered inner model receives the callback.

**Example and outcome** — freyfwt traced asynchronous EPLB commits that repacked every layer on each refresh. The xlite adapter now records dequantization work by layer, translates global indices to MoE indices and attaches the callback to the inner MoE model that EPLB registers. Count work over a complete asynchronous cycle to expose quadratic repetition.

### Ascend PR 26451 · `discussion_r4973098898`

**Check** — When batching planner candidates, share validation, risk tolerance, tie ordering and no-op detection with the scalar path. Separate reductions only where numerical order or placement actually differs.

**Example and outcome** — freyfwt challenged a second candidate-selection policy in the batched STAIR implementation. The head factors moment preparation and validation out of the placement routines, batches unlimited placement and defers source resolution for those candidates. Shared selection protects migration ordering and tie behavior.

### Ascend PR 26254 · `discussion_r4940099451`

**Check** — For a performance note, separate enabled flags from automatically selected communication paths and record the topology that selects the measured branch.

**Example and outcome** — freyfwt distinguished the EPLB flag from the AllGather route chosen during each forward. The release text reports TP8 and EP, describes the actual dispatch and qualifies the prefill comparison. A user must be able to reconstruct how the path was selected.

### Ascend PR 25138 · `discussion_r4960445864`

**Check** — Whenever an optimization deletes a fallback binding, check what older installations must now provide and document the migration as a breaking change if necessary.

**Example and outcome** — freyfwt asked whether the HIXL ctypes compatibility path was still needed. Removing it left EPLB dependent on the supported bindings, so a performance note alone would have hidden an installation change. The merged fragment also carries a breaking entry.

### Ascend PR 24500 · `discussion_r4784697278`

**Check** — When grouping expert buffers by layout, compare strides and physical format after byte reinterpretation and validate the initial destination against the source.

**Example and outcome** — freyfwt found that dtype and shape alone conflated physically different expert layouts after upstream byte reinterpretation. The EPLB layout key now incorporates stride and NPU format, and the supplied buffer is compared against the first layer’s actual layout. Use transposed views to exercise the distinction before testing transfer.

### Ascend PR 24348 · `pullrequestreview-6169583388`

**Check** — When a dummy step still processes peer tokens, trace both recording gates through suppression and assert that load-window indices advance in lockstep across ranks.

**Example and outcome** — freyfwt traced idle DP load loss to suppression of both EPLB recording gates during dummy execution. The fix preserves recording for idle steps that dispatch real work, keeps ordinary dummy suppression and forces the all-phase setting under DP. Verify load-window progression on the idle and active ranks together.
