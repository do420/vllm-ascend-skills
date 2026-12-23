# More checks for device APIs, fallback ownership and startup validation

Use a matching trigger. Reconstruct the current flow before raising it.

### Worked case 1

**Check** — When an attention change also adds subprocess helpers to worker.py, identify the execution process that owns them and keep that implementation out of the main worker.

**Example and outcome** — The review challenged placing subprocess helpers in the main worker. The final diff touches only QFA INT8 attention, wrapping both the active operation and zero-token return in the transfer window so idle layers record their load gate. Check the synchronization contract at every early return.

### Worked case 2

**Check** — When attention parameters depend on batch metadata, prepare them in the builder and name the precise runtime condition that makes reuse invalid.

**Example and outcome** — The review asked to move QSA setup into metadata construction. The revised path prepares CANN LightningIndexer metadata and reuses it in token selection, rebuilding if the metadata is absent or active rows differ. Confirm both the reusable case and the row-count mismatch.

### Worked case 3

**Check** — When assigning a specialist attention backend, trace its model consumers and check the active file rule before relying on a broad directory owner.

**Example and outcome** — The review suggested assigning attention backends to the owners of the models that use them. The merged ownership update gives distinct entries to DSA, FlashAttention and SFA files, alongside gate logic and tests. Requests to volunteer in the conversation alone cannot establish active coverage for a particular path.

### Added public fast-path switch

**Check** — Trace how the public value is parsed and reaches dispatch. If eligibility follows from the resolved backend and tensor facts on every supported path, use those facts. If selection expresses a genuine user policy, check existing upstream controls first, then check typed Ascend configuration, defaults and rejection of unsupported explicit overrides.

**Failure case** — A new environment flag duplicates a shape and device predicate. Forcing it on with an unsupported shape enters a kernel that cannot produce a result. Keep the capability check at dispatch and remove the redundant public flag.

**Passing control** — A typed opt-out deliberately selects the existing native path on a device where the fusion is supported. The default still uses the fusion, and an inapplicable explicit selection receives a clear diagnostic.

### A new route justified by operator performance

**Check** — Follow the actual caller into the current operator. Compare the baseline and new route on the claimed device, shape, dtype and batch regime. Check numerical equivalence and measure relevant end-to-end latency when conversions or synchronization move outside the operator.

**Failure case** — A specialized linear route reports a faster kernel for one decode shape. It inserts a cast and synchronization before dispatch, and the same workload is slower overall. Keep the existing route and investigate the cost at the operator that owns it.

**Passing control** — The route is gated to tested shapes, the current operator remains the fallback, and equivalent outputs and a measurable caller-level improvement are shown for the claimed regime.

### Capability gates shared across device adapters

**Check** — Follow the shared selector and platform validation into the changed adapter and an affected sibling. Use the pinned capability definitions to test reachability, and check that a legal input which misses the fusion still reaches a native implementation.

**Failure case** — A common hook uses one adapter's fused workspace limit as a model-wide context limit. Another supported adapter rejects a legal configuration before allocating a cache even though it can use the native implementation. Move the workspace check to device dispatch and keep startup validation for genuine model limits.

**Passing control** — A device-local predicate declines the fusion above its workspace limit and returns the native result. A sibling adapter uses its own capabilities, and startup rejects only configurations that its device cannot serve.
