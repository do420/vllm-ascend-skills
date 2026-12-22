# More checks for AI review automation, CI state transitions and agent instruction scope

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 26230 · `pullrequestreview-6388089173`

**Check** — When adding operator guidance, route the agent from a short local instruction to the detailed operator guide and avoid loading niche procedures on unrelated tasks.

**Example and outcome** — MrZ20 approved while questioning how much operator detail should enter broadly loaded agent instructions. The change puts eligibility, dispatch-key and graph-miss guidance into TileLang-specific guides and a review checklist, with links from the operator instructions. A cached specialization still needs an eligible device and batch.
