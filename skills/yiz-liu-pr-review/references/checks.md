# More checks for baseline scope, upstream contracts and graph migration

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 24979 · `issuecomment-7482735115`

**Check** — When introducing explicit fusion, honor compilation configuration, missing Triton, batch invariance and uninitialized configuration before caching static eligibility. Leave per-forward checks for genuinely dynamic state.

**Example and outcome** — yiz-liu asked for the opt-out, runtime availability and invariance checks to apply to explicit MulsAdd too. The runner resolves static transform and scale constraints during initialization and preserves a separate check for already fused shared experts. Verify both entry points when fusion is disabled.

### Ascend PR 24599 · `discussion_r4856450505`

**Check** — If a cache epoch uses Python object identity, test creation outside the compiled model boundary with the feature both active and disabled.

**Example and outcome** — yiz-liu flagged creating a new epoch object inside the compiled backbone, even on a path without FlashMLA. The final change moves the reset outside compilation, adds a CPU Dynamo regression and retains host synchronization for the colocated AscendStore kv_both case. zhenwenqi2024 reduced the chunking check to 257 rows, the smallest size spanning the old cutoff.

### Ascend PR 23671 · `discussion_r4850561255`

**Check** — When migrating graph parameter updates, branch on the captured graph’s actual tasks and exercise an empty draft task list as well as a populated one.

**Example and outcome** — yiz-liu challenged a backend-specific condition during the migration to graph-local update tasks. The final guards consult the graph’s task list and tests cover populated and empty lists. Preserve deliberate empty draft metadata instead of inferring update needs from a backend class.

### Ascend PR 21519 · `discussion_r4677712210`

**Check** — When introducing graph padding for a vision encoder, check how the actual attention backend consumes duplicates and zeros before overriding the default copy.

**Example and outcome** — yiz-liu found the FIA length conversion already filters padding in the vision graph path. The final DeepSeek V4.1 encoder reuses the upstream ViT class, declares graph buffers and drops its custom cumulative-length padding. Inspect the replay consumer before adding another metadata transformation.
