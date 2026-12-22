# More checks for HiSparse hot paths, rank agreement and CI execution

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 25817 · `discussion_r4908428302`

**Check** — When each sparse bucket rescans all active tags, benchmark increasing active-state counts and large sparse lists while recording total scans and end-to-end time.

**Example and outcome** — weiguihua2 questioned repeated scans of all active Hot tags, and ShyRa1n requested measurements around dispatch thresholds including host costs. The final invalidator supports contiguous ranges, scalar buckets and reusable flag windows with explicit stale-flag checks. Include multiple active states when evaluating each path.

### Ascend PR 25375 · `discussion_r4873852476`

**Check** — For a new peer-topology flag, identify whether the connector can derive it from the existing layout before adding another mirrored setting.

**Example and outcome** — The Mooncake layerwise backport isolates stacked PCP/DCP layouts by namespace and limits supported DCP spans to PCP or PCP times TP. weiguihua2 requested fewer explicit topology settings. The author deferred that simplification and the peer-size fields are still documented, so deployments need matching peer values.

### Ascend PR 24765 · `discussion_r4824987883`

**Check** — After a long prefix hit, fit the remaining prefill exactly into a graph bucket. Check checkpoint dispatch before the worker guard and preserve supported decode replay.

**Example and outcome** — weiguihua2 identified a prefix hit leaving only 256 prefill tokens that could enter FULL replay and reach an unsupported checkpoint path. The dispatch regression exercises a 1,792-token hit, resolving prefill to PIECEWISE or uncaptured mode while preserving FULL decode. The worker still explicitly rejects unsupported checkpoint contexts.

### Ascend PR 24588 · `discussion_r4809468957`

**Check** — For a stream-ordering fix, add a regression that observes the stream active at wait submission and the final join. Counting calls alone can miss incorrect capture ordering.

**Example and outcome** — weiguihua2 requested unit coverage for the DSA overlap change. The code now queues auxiliary waits before entering the side-stream scope. The fixture observes the active stream and checks that the main stream ultimately joins the auxiliary work.

### Ascend PR 23038 · `discussion_r4874585009`

**Check** — For hybrid recurrent state and sparse attention, preserve the default layout implementation and isolate physical packing overrides in the hybrid layout.

**Example and outcome** — weiguihua2 questioned excess padding and requested a shared base with a hybrid specialization. The merged Kimi path introduces HiSparseLayout and HybridSFAHiSparseLayout, preserves ordinary grouping and checks separate physical page sizes and recurrent strides. Derive packing from the complete set of page units.

### Ascend PR 21693 · `discussion_r4570688647`

**Check** — For a new PCP path, hold graph shape fixed while varying live local tokens and verify downstream indexing after restoring the global sequence.

**Example and outcome** — weiguihua2 questioned graph behavior under PCP. The Qwen revision adds capture-specific metadata construction, keeps TopK and GBSA at the captured local extent and tests changing live-token counts. The recurrent path also has to agree with restored global state, so verify both sides of the gather.

### Ascend PR 18174 · `discussion_r4240718304`

**Check** — When changing a fitted scheduling cost, exercise both prediction and inversion and check the first scheduling step where measured history becomes available.

**Example and outcome** — weiguihua2 requested unit coverage for the online chunk calibration change. The predictor now fits nonnegative coefficients, uses chunk length in the linear term and updates the inverse calculation. The tests constrain fitted values and check when synchronous and asynchronous schedulers first consult the predictor.
