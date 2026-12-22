# More checks for KV allocation geometry, graph lifecycle and attention memory

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 25715 · `discussion_r4925666041`

**Check** — When a speculative path views target storage directly, invalidate cached validation on each attention rebind and recheck physical layout before graph capture.

**Example and outcome** — drslark pressed for reuse of upstream DFly proposal flow and less duplicate test setup. zhenwenqi2024 caught draft block width being inferred before target cache auto-fit and asked for distinct replay histories and weighted partitions. The revision takes width from the final table and routes draft sampling through the upstream mechanism. Angazenn’s storage review led to invalidating validation state on rebinding, checking contiguous storage and validating before capture.

### Ascend PR 24075 · `discussion_r4764073655`

**Check** — When admission and pool sizing count tuple slots, verify they derive height from the same layout helper and compare both results with multiple draft layers.

**Example and outcome** — Angazenn asked whether admission could reuse pool sizing logic. The author showed that both read the same tuple height from the DeepSeek-V4 layout helper, and the regression compares admission with planner sizing including trailing MTP slots. A shared source of geometry can remove the need for another wrapper.

### Ascend PR 23674 · `discussion_r4996590032`

**Check** — When a collector stops reordering or aligning specs, consolidate its tests around preserved order and page identity and put model-specific transformations in the builder suite.

**Example and outcome** — Angazenn found worker fixtures still aimed at collector alignment after page layout moved to the planner. The final worker test checks preserved order and owner pages, while the GLM5Next test checks the native geometry through worker and planner. Move assertions to the point where the decision remains observable.
