# More checks for KV transfer, bounded replay and compiler integration

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 25466 · `pullrequestreview-6294232138`

**Check** — When changing hybrid prefix recovery, test the pure producer, consumer and mixed roles at the exact cache boundary and one token beyond, then identify which jobs actually ran on the candidate revision.

**Example and outcome** — weijinqian0 traced apply_eagle through bulk partial-hit lookup and distinguished passing CPU and A3 shards from pending full CI at the reviewed tip. The release fix disables the drop only for a pure producer and tests reuse of 20 cached tokens from a 21-token request while reserving the final token. Mixed and consumer roles retain the drop.

### Ascend PR 25423 · `discussion_r4884156251`

**Check** — When workers contribute no capacity, perform a provider-backed write and read before declaring the pool operational.

**Example and outcome** — weijinqian0 demonstrated that a zero-capacity A3 worker can pass validation even if no standalone provider exists. The revision adds provider I/O readiness with a real payload alongside the configuration gate and updated migration instructions. Distinguish acceptable worker settings from a pool that can serve data.

### Ascend PR 25316 · `discussion_r4882928832`

**Check** — When wrapping a planner on two pins, call through each supported keyword signature and preserve the original arguments. Validate the owner map before projection drops remote layers.

**Example and outcome** — weijinqian0 identified incompatible planner keyword names across supported Core versions. The wrapper now forwards positional and keyword arguments and attaches an owner map derived from all worker configurations. QwertyJack also checked that shared-buffer reuse remains stage-local.

### Ascend PR 24290 · `pullrequestreview-6277522850`

**Check** — For mixed prefill and decode, derive the fused route from the coordinated token budget and verify behavior immediately above the speculative limit.

**Example and outcome** — weijinqian0 asked for token-based MegaMoE selection on A2. The new predicate compares positive token counts with max_num_seqs times the draft-inclusive width and the forward context passes a coordinated maximum. kunpengW-code also raised lazy symmetric-buffer allocation and dynamic EPLB, which need profiling and route-switch checks beyond the selector tests.
