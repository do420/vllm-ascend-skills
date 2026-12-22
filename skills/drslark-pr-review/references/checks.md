# More checks for Speculative model boundaries, draft loading and acceptance quality

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 26938 · `discussion_r4976563499`

**Check** — For a zero-copy operator change, pass the real strided view through dispatch once and assert object identity at the executor.

**Example and outcome** — drslark asked the CPU test to prove the BFG beta view reached TileLang unmodified while keeping the width sweep on actual graph replay. The revision passes strided beta directly, includes record precision in warmup keys and retains an FP32 decay check. An earlier accuracy number from caller-side conversion cannot establish the effect of the revised path.

### Ascend PR 26885 · `discussion_r4971604456`

**Check** — When changing an allocator dtype, assert both produced buffers in a focused regression and leave unrelated configuration tests unchanged.

**Example and outcome** — drslark separated ReplaySSM precision from the unrelated norm epsilon regression and questioned whether the new dtype changed A5 dispatch. The Kimi allocator now requests FP32 and the focused test verifies both decay and normalized-key caches. Check operator eligibility separately when a precision change can move work to a fallback.

### Ascend PR 25885 · `issuecomment-7734692391`

**Check** — If a numeric fix is only reachable from operator tests, trace public registration and reproduce the distinguishing input through the user-facing API.

**Example and outcome** — drslark found no production route to the proposed mean helper. The revision registers aten::mean.dim in batch-invariant mode, reuses the upstream implementation with FP32 reduction, and delegates unsupported cases through the out overload. The public torch.mean overflow check now covers real dispatch without a second dedicated kernel.

### Ascend PR 25160 · `issuecomment-7691735175`

**Check** — When changing both kernel language and verification algorithm, compare old and new backends at fixed algorithm before comparing algorithms on the same backend. Vary configured draft length independently.

**Example and outcome** — drslark wanted the algorithmic change measured separately from the TileLang port, while lijiahang226 questioned serving-time specialization. The operators expose warmup inputs and distinct support and launch checks for chunked verify. Runtime dispatch alone cannot establish which change produced a speedup.

### Ascend PR 24686 · `discussion_r4820177481`

**Check** — When sequential Verify calls allocate identical scratch buffers per layer, check whether the worker can reserve one maximum-sized workspace and confirm pointer reuse during multilayer replay.

**Example and outcome** — drslark asked for a single worker workspace shared across sequential KDA layers and a stable Verify interface. The final TileLang tests compare workspace addresses across layers, capture after warmup and exercise a real fallback on a capture miss. ShyRa1n also pressed for removal of redundant checks and operator-specific documentation.

### Ascend PR 24619 · `discussion_r4853318902`

**Check** — Before accepting verification scratch buffers, multiply bytes by configured requests and local heads. Check sharing across layers and avoid reserving space for a shape the selector cannot reach.

**Example and outcome** — drslark quantified the per-request, per-head scratch cost of chunked KDA verification. The revised implementation acquires a persistent worker resource for eligible configurations and retains recurrent fallback. Tests check reuse, absence of allocation for unreachable shapes and compatibility with the existing Commit path.

### Ascend PR 24159 · `discussion_r4765595937`

**Check** — When deleting a redundant cache-mode rejection, extend the existing successful validator case with the newly accepted connector settings instead of duplicating the entire fixture.

**Example and outcome** — ShyRa1n requested a positive Kimi regression for AscendStore with prefix caching off. drslark asked to fold it into the existing platform validator test, which now varies local and store modes and checks the derived RecoverSSM flag. Removing a rejection deserves coverage through the real validator.

### Ascend PR 24023 · `discussion_r4756277429`

**Check** — Before rejecting missing rotation metadata, distinguish a global target transform from the MTP input transform and check the actual optional directory.

**Example and outcome** — drslark pointed out that the MTP rot.weight flag does not prove a global QuaRot map should exist. The resolver now reads the configured global path first, raises for missing map metadata when an optional directory exists, and permits ordinary nonrotated checkpoints. A separate revert makes the behavior change auditable.

### Ascend PR 23968 · `discussion_r4809240120`

**Check** — When draft count differs from both input batch and graph capacity, enter through real multistep decode and assert metadata and replay parameters agree. Avoid tests that recalculate the implementation’s clamp.

**Example and outcome** — drslark asked to use the prepared request count and drop the extra clamp. The merged draft paths share a count lookup. A regression enters multistep decode with ten source requests, seven active requests and eight replay slots, checking the metadata and FIA consumers together.

### Ascend PR 23448 · `discussion_r4851251180`

**Check** — For reused replay metadata, preserve explicitly supplied draft flags and exercise mixed target prefill and decode while the draft batch remains decode-only.

**Example and outcome** — drslark identified a mixed target batch that could leak prefill status into FULL draft replay. The wrapper now injects optional flags only when supplied and the regression verifies the existing draft flag object survives the call. Exercise draft and target flags with opposite values.

### Ascend PR 22892 · `pullrequestreview-6369747756`

**Check** — If a context-only draft writer consumes an additional module, extend upstream selection with exactly that dependency and isolate model-specific exceptions in the owning adapter.

**Example and outcome** — drslark asked to preserve Core’s module selection and keep the shared Qwen3 extension limited to required norms. The final hook extends the upstream list with each layer’s k_norm, while builder filtering reuses the upstream helper and truncated query stores check capacity. Treat each model-specific retention need separately.

### Ascend PR 22307 · `issuecomment-7089208945`

**Check** — When retiring a runtime switch, search launch matrices and fixtures for explicit old and new values and check versioned recipes against their actual release before editing.

**Example and outcome** — drslark asked to follow the V2-only migration into launch settings and SIT jobs. The cleanup removes redundant runner switches and stale fixtures, while versioned recipes were restored and the PD helper still uses a V1 connector. Distinguish runner generation from adjacent protocol names.

### Ascend PR 21675 · `discussion_r4709885849`

**Check** — When draft attention has multiple backends, pass original query positions to the active builder and keep FIA-specific padding logic behind the same predicate as FIA lengths.

**Example and outcome** — drslark asked to move valid-query arithmetic to the FlashMLA BAND builder. The Kimi draft now gates FIA preparation and partial-window splitting together, excluding FlashMLA and A3 sink paths. Individual windowed layers reject noncausal attention while an unneeded group-wide check was dropped.

### Ascend PR 20271 · `issuecomment-6518928277`

**Check** — If a graph wrapper already delegates missing attributes, remove redundant methods that narrow upstream signatures and exercise the real draft-model keyword call.

**Example and outcome** — drslark traced the lost spec_step_idx argument to a narrow compute_logits wrapper and identified redundant forwarding methods. The merged fix removes the shadowing wrappers and the 310P embedding shim, relying on the existing attribute delegation. Exercise the multi-module MTP caller to check that its actual keyword survives.
