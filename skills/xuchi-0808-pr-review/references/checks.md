# More checks for Fine-grained TP, collective participation and effective config

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 24735 · `discussion_r4820583717`

**Check** — When shared experts have distinct sharding rules, make every shared branch return its layout before entering generic dense selectors.

**Example and outcome** — xuchi-0808 observed that shared-expert exclusion worked only because dense selectors followed an elif chain. The merged branch explicitly returns the standard TP rank and size for a nonreplicated shared expert before either dense selector. Keep a regression that fails if the shared weight enters the dense MLP path.
