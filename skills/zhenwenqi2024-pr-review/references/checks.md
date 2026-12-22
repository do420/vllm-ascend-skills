# More checks for model boundaries, counterexamples and test economy

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 27326 · `discussion_r5001085010`

**Check** — For staged transfers, consume a prefetched result, attempt a second wait before prefetch and verify distinct follower events on the next step instead of reading a private flag.

**Example and outcome** — zhenwenqi2024 wanted the Core update to exercise Ascend integration without duplicating upstream selector tests. The HiSparse tests now check a repeated wait through the follower API, while a helper hides different forward-state representations. The two-step sequence catches event reuse and stale data across swaps.

### Ascend PR 26966 · `discussion_r4975294935`

**Check** — When removing a DP vote, put one rank above a route threshold and one below it. Permit lockstep drafting only if every reachable route still chooses the same collective.

**Example and outcome** — zhenwenqi2024 showed that standard MC2 could switch to AllToAll on only some ranks across the token cutoff. The backport limits the optimization to FUSED_MC2 routes and propagates the runner’s per-step skip decision to the speculator. Check LM-head synchronization before forcing a draft step.

### Ascend PR 26622 · `discussion_r4956603845`

**Check** — If two mocked TP sizes pad the same logical request to one width and reuse the same DP state, keep the reported reproducer.

**Example and outcome** — zhenwenqi2024 found the TP4 and TP16 rows exercised the same padded dummy-batch decision. The release fix clears the uniform count at the affected transition and the retained TP4 test pads two logical tokens to four. Select extra topologies only when they change the path.

### Ascend PR 26359 · `discussion_r4932944024`

**Check** — When a draft row projection changes process groups, use the layer’s actual TP rank for rank-zero quantization work and trace one bias per group.

**Example and outcome** — zhenwenqi2024 identified a mismatch between draft down-projection reduction groups and the rank used for static W8A8 bias. The adapter now reads the row-parallel layer’s own TP rank. Check that each O-projection group adds its bias exactly once even when target MLP and global groups differ.

### Ascend PR 25988 · `discussion_r4916635602`

**Check** — When extending a distributed cache namespace, change only the resolved stage partition and prove incompatible keys miss. Derive required reports from actual group owners times shard count.

**Example and outcome** — zhenwenqi2024 found that changing stage boundaries could reuse keys covering different layers. The paired-CP namespace includes resolved partitions, PCP, DCP and interleave, and the required writer report count follows the stages owning each group. Nested producer role and short lookup replies also need scheduler-level coverage.

### Ascend PR 25924 · `discussion_r4907864144`

**Check** — When a draft borrows target pages, have the adapter supply the logical span and backing-layer map. Keep validation and application in the shared planner.

**Example and outcome** — zhenwenqi2024 and slippersss questioned accumulation of model-specific backing policy in the common planner. The MiniMax adapter now derives the logical span and owner map, excludes incompatible C8 storage and returns a layout that shared code can apply. Trace the aliases into worker allocation before concluding that pages are actually reused.

### Ascend PR 25904 · `discussion_r4905689844`

**Check** — When testing a clamped budget, retain one input per distinct outcome and use divergent rank readings to prove the collective reconciles them.

**Example and outcome** — Two ranks could turn a 1,024-token budget into 147 and 151 tokens from different free-memory readings. The worker now reduces free bytes with MIN on the world CPU group before scaling. zhenwenqi2024 removed a second zero-free-memory case because both inputs clamped to one, leaving the divergent readings as the important regression.

### Ascend PR 25900 · `discussion_r4905164824`

**Check** — Parameterize flags only on topologies whose executed branch reads them. Keep separate order assertions for asynchronous launch, useful overlap and first consumption.

**Example and outcome** — zhenwenqi2024 noticed that gate-only schedules never read the packed QKV eligibility bit. The matrix now includes that topology once, with both eligibility states reserved for schedules that have QKV. The trace checks asynchronous exchange and wait order.

### Ascend PR 25890 · `discussion_r4908356336`

**Check** — When multiple speculators share replay code, route by the backend available on all of them and exercise FULL_DECODE_ONLY on a speculator lacking architecture metadata.

**Example and outcome** — zhenwenqi2024 found that the multi-module MTP speculator lacks the architecture attribute used by the proposed replay branch. The final route checks attn_backend, excludes ModelSlim C8 targets from CANN FlashAttn and extends precision coverage to PCP as drslark requested. Test the actual selector with automatic KV dtype.

### Ascend PR 25870 · `discussion_r4903468139`

**Check** — If preparation and refresh already verify gather order and masking, limit a binding regression to dtype, storage lifecycle and unbinding. Avoid copying internal index construction.

**Example and outcome** — zhenwenqi2024 asked to remove a hand-built gather that duplicated coverage through the public preparation path. The revised PCP manager reuses upstream state and aligns global, gathered and padding slot types at table binding. The binding test checks the actual slot dtype across immediate and deferred initialization.

### Ascend PR 25867 · `discussion_r4910646826`

**Check** — When rebinding a live cache, give it a malformed replacement and verify the previous owner and scale views still work after rejection.

**Example and outcome** — zhenwenqi2024 reproduced a failed rebind that could invalidate the previous dense C8 scale view. The layer hook now validates and fills candidate pages before publishing the binding, and dedicated refill logic wraps the generic zeroer. Check recovery with the weights pool unmapped as well as normal startup.

### Ascend PR 25846 · `discussion_r4902523651`

**Check** — For a driver-version fallback, keep one invalid value and one read error, and preserve explicit checks for the first supported version and its prerelease.

**Example and outcome** — The release branch gates early KV pool initialization on A5 or HDK 26.1.0 and later. zhenwenqi2024 noted that two malformed values went through the same InvalidVersion fallback. The merged test retains an empty string and an unreadable-file exception, which exercise distinct paths.

### Ascend PR 25824 · `discussion_r4902870231`

**Check** — Put transfer geometry on the cache adapter and check that manager blocks contain whole interleaves and each interleave contains whole kernel blocks before allowing sharded transfer.

**Example and outcome** — zhenwenqi2024 asked Kimi to supply the kernel transfer geometry instead of extending a model-name condition. The FP8 hook selects the SFA backend block size, the platform checks both divisibility constraints and the planner protects fixed Mooncake pools. BLHNC handling accounts for prepacked C8 views too.

### Ascend PR 25804 · `discussion_r4910360421`

**Check** — When replacing overrides with inherited methods, test inheritance once and observe the nondefault value at the production consumer that could ignore it.

**Example and outcome** — zhenwenqi2024 showed that the standalone dummy-input checks would pass even if determine_available_memory hardcoded randomization off. The revision verifies the inherited methods directly, keeps the update_config state check and asserts profile_run receives randomize_inputs=True from an actual memory-profiling call. Mutate the call argument to evaluate the regression.

### Ascend PR 25763 · `discussion_r4897791118`

**Check** — If a warmup-only fix is covered through the worker, prefer an assertion showing normal observation resumes over another standalone test of the suppression flag.

**Example and outcome** — zhenwenqi2024 questioned a standalone eager history test. The final change exercises warmup suppression in the worker path, restores the prior suppression value and checks observation resumes. The brief review alone does not establish a blanket objection to offload tests.

### Ascend PR 25736 · `discussion_r4896490484`

**Check** — When adding a synchronization flag, identify a real call where it differs from the existing model selector and trace all callers that require the new semantics.

**Example and outcome** — zhenwenqi2024 asked whether model selection and draft voting could actually diverge. The merged helper distinguishes is_draft_model from includes_draft_vote, and MRV2 passes the vote flag when dispatching the target. Verify an idle and a busy rank reach the same draft decision.

### Ascend PR 25711 · `discussion_r4899052972`

**Check** — When a model requests shared allocation, expose the backend capability and route admission and actual allocation through one eligibility predicate. Compare both paths on a mixed group.

**Example and outcome** — zhenwenqi2024 opposed a HY4 name exemption for shared cache allocation. Angazenn then identified that the rebased allocator and budget admission could disagree. Both now use can_use_unified_kv_cache with backend capability checks. Revalidate such declarations after an allocator rebase.

### Ascend PR 25593 · `discussion_r4904087217`

**Check** — For a checkpoint-backed static component, declare its index on the binding and each alias so the common zeroer can skip exactly those bytes.

**Example and outcome** — The QSA MXFP4 route needed compatible checkpoint scales and protection from ordinary cache clearing. kunpengW-code asked for incompatible weights to fail early. zhenwenqi2024 moved static ownership to the cache binding, and owners and aliases now mark component three while the mixed-cache test checks that other components still clear.

### Ascend PR 25584 · `discussion_r4904441081`

**Check** — When only an idle DP caller needs special accounting, use its explicit idle signal for both metadata and recording. Verify state restoration across a profiling run and an idle run.

**Example and outcome** — zhenwenqi2024 traced dummy scheduling through profiling, idle data-parallel steps and rebuilt draft metadata. The revised runner scopes idle marking and EPLB recording to the same explicit flag, restores prior state and inherits the upstream dummy preparation contract. Keep calibration failures distinct from ordinary idle behavior.

### Ascend PR 25390 · `discussion_r4873366412`

**Check** — When a draft-capture matrix duplicates a decode route, check whether either state changes projection choice or collective order before retaining both rows.

**Example and outcome** — The SFA revision orders pending DCP history, indexer work and O-projection gathers, and keeps the DCP query route on local weights. zhenwenqi2024 requested removing draft-capture and history-failure tests without elaborating. Both functions remain in the merged patch, so treat this as a case-specific simplification request.

### Ascend PR 25388 · `discussion_r4908355933`

**Check** — When validating unified cache views, calculate each expected byte offset independently and ensure two accidental aliases would fail the test even if they share a data pointer.

**Example and outcome** — zhenwenqi2024 showed how an isolation test could miss distinct views sharing the same starting pointer. The refactor checks component byte offsets for hidden, convolution and KV views and carries negotiated layouts into draft configuration. Compare each slice with independent geometry before using aliasing to exempt a write check.

### Ascend PR 25279 · `discussion_r4856759686`

**Check** — When worker startup depends on runner-specific eligibility, put the predicate on the runner and test a second runner that lacks the hook.

**Example and outcome** — zhenwenqi2024 asked the V2 runner to own the TP restrictions for Triton warmup. The worker now consults an optional capability and declines when the encoder-only runner lacks it. This revision still sizes warmup from local free memory, which later required collective reconciliation in Ascend PR 25904.

### Ascend PR 24922 · `discussion_r4828993935`

**Check** — When adding a model to a shared PLE whitelist, check whether the config adapter can declare its disk-offload and validation policy before platform validation runs.

**Example and outcome** — zhenwenqi2024 proposed delegating PLE policy to the Qwen adapter. The merged platform still extends its architecture list with Qwen4MoeForConditionalGeneration, while config, parser and renderer backports are separate. Treat the delegation as a review proposal and check which validation hook exists before imposing it.

### Ascend PR 24901 · `discussion_r4856881187`

**Check** — When enabling device-length attention for a new target, expose a capability on the adapter and separately validate shared and independently allocated draft tables.

**Example and outcome** — Kimi GQA DSpark can have a replicated draft even with a DCP-sharded target. The revision keeps windowed layers separate and limits shared-table coverage checks to actual shared drafts. zhenwenqi2024 requested a model capability for device-length FlashAttention, now declared on Kimi configuration and consumed by platform selection.

### Ascend PR 24871 · `discussion_r4855634244`

**Check** — When an ordered TopK producer returns indices and counts together, reuse matching device counts and force an incompatible pair to verify the recount fallback.

**Example and outcome** — zhenwenqi2024 requested reuse of device TopK counts already supplied by CANN. The fused prefill path checks count compatibility with ordered indices and recounts on mismatch, with tests for storage reuse. ShyRa1n also requested A5 replay evidence when the counts change.

### Ascend PR 24709 · `discussion_r4825350550`

**Check** — For overlap tests, make the mock switch change observable stream state and assert it inside the operation. Removing the switch must fail even if the event trace looks right.

**Example and outcome** — zhenwenqi2024 found that removing the TopK stream switch left both mocked cases green. The new fixture tracks the current stream and asserts where selection actually executes, in addition to event order. The other test dimensions were reduced to settings the dispatch reads.

### Ascend PR 24632 · `discussion_r4808820775`

**Check** — For a kernel substitution, swap production dispatch back to the old entry and check whether the proposed regression fails before keeping mocks.

**Example and outcome** — zhenwenqi2024 demonstrated that the proposed mocks still passed after switching production compute back to the faulty implementation. The merged fix couples the CANN compute and metadata functions and passes MXFP4 mode five directly. A candidate-block check on the affected 36-Cube-core device distinguishes the implementations.

### Ascend PR 24564 · `discussion_r4873039908`

**Check** — When a small buffer-reuse change adds a separate token-count and dtype matrix, identify the distinct mutation each case detects before retaining the matrix.

**Example and outcome** — zhenwenqi2024 requested removal of an extra parameterized DSpark test. The surviving five-line change relies on the rotary operation writing into its input view, so the normalized KV buffer can be returned without concatenation. Recheck the write-back contract if that rotary implementation changes.

### Ascend PR 24381 · `discussion_r4827578771`

**Check** — After graph capture, reload changed calibration and assert that the captured reciprocal keeps its original address while its values and quantization result update.

**Example and outcome** — zhenwenqi2024 found that replacing an MXFP8 reciprocal after graph capture left the quantizer reading old calibration. The final implementation copies into the existing buffer and tests both its address and changed values. ShyRa1n also pressed for a reference exposing FP32 rounding differences in scale computation.

### Ascend PR 24148 · `discussion_r4862053008`

**Check** — When an expert backend assumes packed scales or shared experts, make the producing scheme declare the contract and test target and draft layouts independently.

**Example and outcome** — zhenwenqi2024 separated DeepSeek V4.1’s activation producer from generic DeepGEMM expert selection. The revised quantization adapter declares a packed-weight contract, and target and draft retain distinct layout metadata. A backend request without matching weights must not be enough to select the expert implementation.

### Ascend PR 24105 · `discussion_r4799948490`

**Check** — When two sampler paths agree on greedy output, instrument which kernel launches on each side of the vocabulary cutoff. Compare draft seeds with and without an actual logits cache.

**Example and outcome** — zhenwenqi2024 challenged an assertion that recomputed the selector while both kernels returned the same greedy answer. The revised test observes kernel launches and the two implementations agree on when a draft cache column contributes to the seed. Fused sampling is gated to A2 and A3 within 524,288 vocabulary entries.

### Ascend PR 23997 · `discussion_r4973477432`

**Check** — When testing staged cache rows, use one decode followed by a prefill with different first pages. Let the real staging path compute IDs so omitting the decode offset fails visibly.

**Example and outcome** — zhenwenqi2024 showed that mocked staging could supply the expected IDs while masking an incorrect mixed-batch offset. The final regression uses distinct first pages to expose missing decode offsets, and the shared HiSparse resolver handles resident pages. Exercise mixed Prefill and Decode through real row selection.

### Ascend PR 23971 · `discussion_r4940431169`

**Check** — If a sparse-cache producer always emits bitmap metadata, validate the same layout for all-hit batches and preserve physical row zero as valid data.

**Example and outcome** — zhenwenqi2024 challenged a plain K alternative to the engine’s K plus eight bitmap plan and noted that row zero can contain real data. The fused C8 interface validates the extra eight words, and the tests exercise resident row zero and bitmap boundaries. Compare the producer and consumer layouts even for all-hit followers.

### Ascend PR 23557 · `pullrequestreview-6087734515`

**Check** — When changing a custom op schema, compare exact C++ signatures across Meta and PrivateUse1, specify mutation separately and smoke-test the installed extension before mocked execution.

**Example and outcome** — zhenwenqi2024 traced A2 and A3 import failures to different C++ reference qualifiers across dispatch keys. The LoRA Meta bindings now take matching references while the operator schema marks only the output mutable. A real extension import can expose registration failures before device tests start.

### Ascend PR 23353 · `pullrequestreview-6071089613`

**Check** — For multistream exclusions inside SuperKernel, check whether the outer capture is active and whether the existing context manager can pair every exit, including exceptions.

**Example and outcome** — zhenwenqi2024 proposed using the existing context manager only inside full-model SuperKernel capture. The final patch still uses explicit begin and end calls around indexer and shared-expert multistream work, with a missing overlap option defaulting to false. Verify nesting and exit behavior rather than assuming the suggested implementation landed.

### Ascend PR 23323 · `pullrequestreview-6067972487`

**Check** — For a reused aligned top-k buffer, choose a narrower logical width, exchange rows through the real TP fixture, compact twice and verify every padded column retains its sentinel.

**Example and outcome** — zhenwenqi2024 requested a regression that distinguishes logical top-k width from aligned storage through the actual TP exchange. Both target and MTP initialize the buffer to minus one and the test verifies untouched padding after a second compact reuse. Check the consumer after a second step, not just allocation.

### Ascend PR 23117 · `pullrequestreview-6048820949`

**Check** — When a shared pool reuses checkpoint data, try equal dimensions and different weight revisions and verify every peer uses a stable checkpoint identity before sharing.

**Example and outcome** — zhenwenqi2024 challenged a MemFabric handshake keyed only by Engram layer IDs and primes. The revised contract requires an immutable checkpoint revision and documents the revision flag for local data, while the regression retains the legacy identity behavior. Test collisions between two checkpoints with identical geometry.

### Ascend PR 23022 · `pullrequestreview-6096424212`

**Check** — When changing compressed page sizes, hold the manager block fixed and enable PCP only on prefill. Derive peer page scales separately and exercise both transfer directions.

**Example and outcome** — zhenwenqi2024 found that equal manager blocks could hide different compressed-page counts when only prefill uses PCP. The patch separates per-attention sizing and tests composite allocation, metadata, pull and push paths. Compare each cache’s real geometry on both sides instead of inferring it from the main KV block.

### Ascend PR 22749 · `discussion_r4754784671`

**Check** — When replay depends on a dynamic peer mask, activate a previously empty peer with a winning candidate so a stale capture must produce the wrong output.

**Example and outcome** — zhenwenqi2024 showed that removing active peers on replay could leave a captured mask bug undetected. The revision now reactivates a peer absent at capture. ShyRa1n also requested the FP32 boundary, so 24 ranks exercise exact mask bits and 25 force a full scan. Operator correctness and the reported throughput variance remain separate questions.

### Ascend PR 22034 · `issuecomment-7237353313`

**Check** — When a diagnostic path embeds parallel ranks, write the same request and wave from two ranks through the real writer and confirm neither directory nor payload identity collides.

**Example and outcome** — zhenwenqi2024 checked that two PCP ranks dumping the same request and wave produce distinct directories. The writer now reads PCP rank from the manager first, emits separate PCP and DCP components and warns when a bound manager cannot supply the rank. Check the payload fields and readers alongside the changed path.

### Ascend PR 21751 · `discussion_r4584180042`

**Check** — For host buffers allocated in a layer constructor, force a later weight load to fail before model assignment and verify each recorded owner releases its registration.

**Example and outcome** — zhenwenqi2024 identified UVA buffers registered before the completed model became available to shutdown. The loader now records owners and closes them on a partial failure, and the PLE adapter delegates to sync_lookup with the compatible input and output signature. Test failures after registration but before model assignment.

### Ascend PR 21643 · `discussion_r4824462548`

**Check** — When a connector’s only platform specialization is worker choice, enter through the connector factory and assert the selected worker before duplicating upstream transfer tests.

**Example and outcome** — zhenwenqi2024 found two round-trip tests that bypassed the tiering connector’s worker selection. The new connector constructs AscendECCPUWorker through its factory and checks P2P settings across old and new option names. A direct worker test would miss misrouting at connector creation.

### Ascend PR 21346 · `discussion_r4562932814`

**Check** — When a hot-reload consumer skips unchanged versions, replace file contents without changing mtime and verify the next applied revision refreshes the consumer.

**Example and outcome** — zhenwenqi2024 found that two configuration edits with the same mtime could leave detectors stale. The loader advances a revision on application and the processor separately tracks the applied version. Disabling detection clears output state while preserving prompts for re-enablement.

### Ascend PR 20758 · `discussion_r4552919998`

**Check** — When splitting a manager block across smaller kernel blocks, verify both halves of a null block remain invalid and the next real block still maps correctly.

**Example and outcome** — zhenwenqi2024 flagged a possible second block expansion on 310P and a DFlash null-block edge case. The revision includes a null manager block spanning two kernel blocks and updates the slot-mapping launch tests. ShyRa1n also called out table sizing when encoder context exceeds decoder context.

### Ascend PR 20289 · `discussion_r4585395152`

**Check** — When delaying a transfer across steps, bind launch to the runner lifecycle and confirm repeated metadata construction cannot start a second transfer for the same state.

**Example and outcome** — zhenwenqi2024 questioned tying D2H planning and launch to metadata builder invocation. The revised offload path moves the transfer to the runner’s step boundary, carries settled prefix lengths and binds slots to owner generations. Exercise reuse or cancellation when the request state changes between steps.

### Ascend PR 19698 · `discussion_r4936696519`

**Check** — For a multimodal processor change, compare the actual prompt replacements with pruning enabled and disabled instead of calling the mocked upstream flag.

**Example and outcome** — zhenwenqi2024 found two tests calling a monkeypatched upstream attribute as a function although the pin exposes a flag. The revised Qwen processor adjusts the flag for video pruning, and the retained regression invokes the prompt-update path. Inspect the complete video placeholder and neighboring image updates.

### Ascend PR 19306 · `discussion_r4972087034`

**Check** — When subclassing a runner, trace what the parent already initialized and verify custom speculator construction occurs once per shared request state unless the selected implementation changes.

**Example and outcome** — zhenwenqi2024 caught a second custom speculator construction against the same RequestState. The runner now reuses Core’s instance when the configured class is unchanged, reinitializes only when needed and reads existing NumPy counters. Compare the object identity and initialization count through the real parent constructor.
