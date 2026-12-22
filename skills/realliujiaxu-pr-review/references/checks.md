# More checks for deployment fidelity, pinned cache APIs and temporary scheduler patches

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 25420 · `discussion_r4897835153`

**Check** — When a kernel indexes rows with head times head_dim, try a padded row slice with last stride one and require a contiguous view or explicit row-stride handling.

**Example and outcome** — realliujiaxu found that a scale view can have unit last stride but padded rows, while the fused MiniMax kernel uses a fixed head stride. The final guard requires contiguous FP32 V scales of the expected shape. Hold shape and dtype fixed when testing the fallback.

### Ascend PR 20242 · `discussion_r4535924950`

**Check** — Before moving a graph mask outside replay, identify which hook runs on each replay and verify changing live rows inside one captured shape updates dispatch.

**Example and outcome** — realliujiaxu asked whether MC2 could calculate padding before graph replay. The author traced the proposed hook to capture only, so the merged prepare path combines the refreshed is_padding buffer with the reserved MC2 mask without mutating the latter. DFlash now writes live and padded markers separately.
