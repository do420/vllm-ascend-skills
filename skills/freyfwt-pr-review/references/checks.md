# More checks for MoE adapters, EPLB freshness and low-bit weight metadata

Use a matching trigger. Reconstruct the current flow before raising it.

### Worked case 1

**Check** — For per-layer refresh callbacks, verify that a single commit touches only that layer and that the actual registered inner model receives the callback.

**Example and outcome** — The review traced asynchronous EPLB commits that repacked every layer on each refresh. The xlite adapter now records dequantization work by layer, translates global indices to MoE indices and attaches the callback to the inner MoE model that EPLB registers. Count work over a complete asynchronous cycle to expose quadratic repetition.

### Worked case 2

**Check** — When batching planner candidates, share validation, risk tolerance, tie ordering and no-op detection with the scalar path. Separate reductions only where numerical order or placement actually differs.

**Example and outcome** — The review challenged a second candidate-selection policy in the batched STAIR implementation. The head factors moment preparation and validation out of the placement routines, batches unlimited placement and defers source resolution for those candidates. Shared selection protects migration ordering and tie behavior.

### Worked case 3

**Check** — For a performance note, separate enabled flags from automatically selected communication paths and record the topology that selects the measured branch.

**Example and outcome** — The review distinguished the EPLB flag from the AllGather route chosen during each forward. The release text reports TP8 and EP, describes the actual dispatch and qualifies the prefill comparison. A user must be able to reconstruct how the path was selected.

### Worked case 4

**Check** — Whenever an optimization deletes a fallback binding, check what older installations must now provide and document the migration as a breaking change if necessary.

**Example and outcome** — The review asked whether the HIXL ctypes compatibility path was still needed. Removing it left EPLB dependent on the supported bindings, so a performance note alone would have hidden an installation change. The merged fragment also carries a breaking entry.

### Worked case 5

**Check** — When grouping expert buffers by layout, compare strides and physical format after byte reinterpretation and validate the initial destination against the source.

**Example and outcome** — The review found that dtype and shape alone conflated physically different expert layouts after upstream byte reinterpretation. The EPLB layout key now incorporates stride and NPU format, and the supplied buffer is compared against the first layer’s actual layout. Use transposed views to exercise the distinction before testing transfer.

### Worked case 6

**Check** — When a dummy step still processes peer tokens, trace both recording gates through suppression and assert that load-window indices advance in lockstep across ranks.

**Example and outcome** — The review traced idle DP load loss to suppression of both EPLB recording gates during dummy execution. The fix preserves recording for idle steps that dispatch real work, keeps ordinary dummy suppression and forces the all-phase setting under DP. Verify load-window progression on the idle and active ranks together.
