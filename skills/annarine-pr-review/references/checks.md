# More checks for Worker allocator integration, weight-transfer hooks and sleep/wake

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 22865 · `discussion_r4703063773`

**Check** — Before approving a KV-only memory release, trace the next public wake under default weight settings and verify both retained weights and connector registrations.

**Example and outcome** — Annarine found that KV-only release could succeed with default NZ weights while the next wake rejected the configuration. The revised worker distinguishes retained weights and restores KV registrations, with a regression covering discard and resume under NZ. Static scale restoration was discussed separately.

### Ascend PR 20740 · `discussion_r4520900202`

**Check** — For packed IPC transfers, reuse the same importer throughout one export and test the next receive with a fresh export handle after cleanup.

**Example and outcome** — Annarine observed that reusing the old IPC handle after cleanup would itself violate the refcount contract. The engine now keeps one importer across chunks and the regression starts a fresh export cycle after cleanup. Single-chunk convenience must not leak into multi-chunk consumption.

### Ascend PR 19285 · `discussion_r4490395277`

**Check** — For a detector enabled mid-request, inspect the snapshot after the first sampled append and distinguish a retained prompt from complete generated-token history.

**Example and outcome** — Annarine identified that a late detector’s first stored sample hides earlier output. The revised scope deliberately preserves the prompt from the first prefill but keeps only the sampled output suffix, since device backfill could duplicate an in-flight async token. State the history guarantee precisely.
