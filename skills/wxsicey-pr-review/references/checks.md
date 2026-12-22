# More checks for patch lifetime, upstream ownership and runner compatibility

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 26866 · `discussion_r4975567500`

**Check** — When speculative execution depends on an unsupported graph primitive, validate that capability independently of adaptive verification or context parallelism.

**Example and outcome** — wxsIcey separated unsupported graph WHILE nodes from context-parallel restrictions in the Core update. The platform now checks draft_early_exit in its own validator, including a startup rejection test. A feature guard tied to an unrelated option can leave an unsupported launch reachable.

### Ascend PR 26385 · `discussion_r4944789927`

**Check** — When a Core upgrade exposes the global group list and stage projections on both sides, derive PP ownership from that representation instead of keeping another map.

**Example and outcome** — wxsIcey asked to derive Mooncake PP ownership from the upstream stage layout. The revision walks stage_groups for each pipeline stage and tests scheduler and worker projections, while EPLB thread shutdown remained a follow-up raised by fangyuchu. Recheck the pinned data classes before preserving separate planner hooks.

### Ascend PR 24402 · `discussion_r4820980229`

**Check** — When upstream has merged a watchdog fix, identify exactly which supported versions still need the patch and verify the live class attributes at each pin.

**Example and outcome** — wxsIcey asked for a version boundary because the watchdog fix already existed upstream. The release diff still imports the patch unconditionally and uses a zero fallback for main_thread_id, which weiguihua2 questioned on the target version. Mocking that attribute cannot establish the label on the actual pinned watchdog.

### Ascend PR 23957 · `discussion_r4820963989`

**Check** — When changing speculative prefix recovery, inspect Core’s per-group drop_eagle_group_ids before introducing a second global rule for which groups lose a block.

**Example and outcome** — wxsIcey pointed to Core’s existing drop_eagle_group_ids contract. The hybrid coordinator now applies the drop by group, and the bulk pooling path uses lookahead hashes where supported. Check reuse at a block boundary with and without a matching draft continuation.

### Ascend PR 23870 · `discussion_r4780092266`

**Check** — For a dummy-weight workaround, trace actual imported bindings and delegate supported dtypes to the original function. Verify named parameter handling on both pins before adding a signature shim.

**Example and outcome** — wxsIcey asked to retain upstream initialization wherever supported and avoid signature workarounds for name. The final wrapper targets NPU sub-16-bit floats and otherwise calls the original initializer with name and seed. Both the defining utility and the dummy loader binding are updated.

### Ascend PR 22545 · `discussion_r4750203035`

**Check** — When cache sizing switches to measured allocations, trace the same number through the recommendation and startup log, checking graph memory is counted exactly once.

**Example and outcome** — wxsIcey noted that the startup breakdown could omit persistent runner allocations already reflected in the recommendation. The worker retains the measured non-KV total and logs it separately from graph memory, with a fallback for an unavailable measurement. Verify the reported and applied budgets together.
