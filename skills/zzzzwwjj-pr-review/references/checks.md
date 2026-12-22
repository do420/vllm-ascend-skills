# More checks for device APIs, fallback ownership and startup validation

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 25300 · `discussion_r4854605478`

**Check** — When an attention change also adds subprocess helpers to worker.py, identify the execution process that owns them and keep that implementation out of the main worker.

**Example and outcome** — zzzzwwjj challenged placing subprocess helpers in the main worker. The final diff touches only QFA INT8 attention, wrapping both the active operation and zero-token return in the transfer window so idle layers record their load gate. Check the synchronization contract at every early return.

### Ascend PR 21771 · `discussion_r4599862158`

**Check** — When attention parameters depend on batch metadata, prepare them in the builder and name the precise runtime condition that makes reuse invalid.

**Example and outcome** — zzzzwwjj asked to move QSA setup into metadata construction. The revised path prepares CANN LightningIndexer metadata and reuses it in token selection, rebuilding if the metadata is absent or active rows differ. Confirm both the reusable case and the row-count mismatch.

### Ascend PR 21062 · `discussion_r4478304089`

**Check** — When assigning a specialist attention backend, trace its model consumers and check the active file rule before relying on a broad directory owner.

**Example and outcome** — zzzzwwjj suggested assigning attention backends to the owners of the models that use them. The merged ownership update gives distinct entries to DSA, FlashAttention and SFA files, alongside gate logic and tests. Requests to volunteer in the conversation alone cannot establish active coverage for a particular path.
