# More checks for DSpark expert pools, LRC policy and transfer accounting

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 23804 · `discussion_r4780819880`

**Check** — When adding offload policy state, verify the existing batch preparation still runs with the draft expert pool enabled and observe each new method independently.

**Example and outcome** — xuanbozzz found a second prepare_batch definition that hid existing DSpark setup. The LRC change now has a distinct prepare_cache_observation path and keeps scoring parameters inside the layer binding. LookAround0301 treated avoiding map construction on all-hit steps and strengthening the router-term assertion as follow-up work.
