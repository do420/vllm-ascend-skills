# More checks for FA3 contracts, mixed KV formats and redundant hot-path work

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 22235 · `discussion_r4610136569`

**Check** — When a fused result is required once selected, decide eligibility at dispatch and give the unsupported route an explicit implementation instead of returning an empty sentinel.

**Example and outcome** — earthmanylf asked for fusion eligibility to be decided before invoking TopK. The MiniMax adapter checks hardware, installed operator support, range and eight-element alignment before calling the fused path. Unaligned requests and decode cases requiring separate postprocessing retain a fallback.
