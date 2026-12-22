# More checks for Cross-component contracts, stale state and forward progress

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 24448 · `discussion_r4794012531`

**Check** — When an operator can fall back to inherited normalization, disable custom ops and load a nonzero bias. Check the normalized tensor and residual separately.

**Example and outcome** — zhaochuang001 found that disabling custom operators could skip a loaded ModelSlim bias on 310P. The final RMSNorm adapter reapplies a loaded bias to the normalized result while retaining the residual and the existing rms_norm switch. Tflowers-0129 also identified shapes needing native fallback.

### Ascend PR 21249 · `discussion_r4508692601`

**Check** — For a remote cache handle, align the consumer’s last permissible read with the producer’s release time and exercise a legacy handle without an explicit deadline.

**Example and outcome** — zhaochuang001 showed how a positive consumer grace period could outlive the producer’s block reservation. The connector now checks positive deadlines directly and distinguishes expired handles from other KV load failures, retaining zero as the legacy unknown deadline. Compare both sides at the release boundary.
