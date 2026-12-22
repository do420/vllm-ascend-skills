# More checks for Mooncake layerwise transfer, metadata reuse and update overhead

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 26227 · `issuecomment-7758676842`

**Check** — When opening a transfer topology for full attention, gate sliding-window specs separately until clipped tails and peer ownership have their own proof.

**Example and outcome** — wangxiaoteng888 identified that generic partition checks would also admit sliding-window requests. The final Mooncake Push implementation retains a rejection when either peer shards a SlidingWindowSpec, while full attention exercises mapping. zhenwenqi2024 removed a redundant both-peers rejection case.
