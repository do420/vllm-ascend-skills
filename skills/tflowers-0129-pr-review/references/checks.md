# More checks for fresh-worker startup, mixed MoE routes, compiled state and minimal production regressions

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 26602 · `discussion_r4985286680`

**Check** — To test a compilation-only cache bypass, warm the cache, verify fresh views under compilation and confirm the original eager objects survive. Leave mutation cases to their owning tests.

**Example and outcome** — Tflowers-0129 identified overlapping coverage of packed expert views. The compilation test warms the eager cache, observes fresh compiled views and then confirms the original eager list survives. Replacement and in-place mutation checks remain separate.

### Ascend PR 24529 · `discussion_r4820665872`

**Check** — When a connector changes recurrent caching policy, compare the state index producer and consumer at the first token of a new block with local prefix caching disabled.

**Example and outcome** — Tflowers-0129 found that AscendStore with local prefix caching disabled could produce state indices inconsistent with the upstream KDA builder at a block transition. The revision restored the upstream prefix policy and made aligned table selection depend on the effective cache mode. Exercise a request crossing the page boundary in the store-only configuration.

### Ascend PR 24239 · `discussion_r4766245826`

**Check** — Check both the local partition’s minimum width and alignment against the actual vector mask. Include an aligned input smaller than the minimum to distinguish the two guards.

**Example and outcome** — Tflowers-0129 distinguished the kernel’s fixed vector mask from its repeat stride. The shared-expert guard checks local gate-up width of at least 128 and alignment to 64, with a separate SiTU path. A width of 64 satisfies alignment but fails the minimum.

### Ascend PR 23344 · `discussion_r4735699579`

**Check** — When a large packed tensor overflows, trace upstream writes and widen the index before the first dangerous multiplication at every producer.

**Example and outcome** — Tflowers-0129 traced a large-offset fix backward through GDN prefill. The fallback builds w and u before the corrected read, and the KKT producer also computed packed offsets in int32. The revision widens offsets in wy_fast and chunk_scaled_dot_kkt as well as downstream consumers.

### Ascend PR 22505 · `discussion_r4692530823`

**Check** — When a layer is reachable through several aliases, load one fully qualified target into the real wrapper and compare adapted and baseline outputs from the alternate caller.

**Example and outcome** — Tflowers-0129 found that a fully qualified LoRA allowlist wrapped the projection under self_attn but could leave the DSA alias unadapted. The final regression loads the adapter through short, full and alias module names and runs DSA. The revision also moves adapter handling and the compressor owner cache into LoRA-specific code.

### Ascend PR 22401 · `discussion_r4639632554`

**Check** — For fused LayerNorm, test a high-offset low-variance row against the reference and inspect whether subtracting two large moments destroys the small variance.

**Example and outcome** — Tflowers-0129 demonstrated cancellation in K LayerNorm for BF16 rows with a large mean and narrow spread. The fused kernel now sums squared centered values and includes a matching regression. Q still uses the distinct RMSNorm formula.

### Ascend PR 19884 · `discussion_r4735879186`

**Check** — When a proxy decides fallback from the first choice, try two prompts with opposite cache outcomes and ensure every result is handled or route the batch through the ordinary path.

**Example and outcome** — Tflowers-0129 exposed a batched completion where inspecting only the first choice could hide a later cache miss. The proxy routes batched prompts and multiple choices through P/D and distinguishes a zero-output miss from loss after output. Verify the mixed hit and miss case before treating one choice as representative.

### Ascend PR 14036 · `discussion_r4638410712`

**Check** — For decoder retries, deliver a recompute marker and terminal sentinel together, then a successful second response and verify stale parser state cannot terminate the retry.

**Example and outcome** — Tflowers-0129 identified a recomputed frame sharing one chunk with the previous attempt’s terminal sentinel. Both proxy test suites exercise retries and non-streaming end-of-file handling, with no parsed document treated as a 502. Keep parser state local to the attempt while retaining the generated continuation.
