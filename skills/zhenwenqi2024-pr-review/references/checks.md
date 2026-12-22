# More checks for model boundaries, counterexamples and test economy

Use a matching trigger. Reconstruct the current flow before raising it.

### Worked case 1

**Check** — For staged transfers, consume a prefetched result, attempt a second wait before prefetch and verify distinct follower events on the next step instead of reading a private flag.

**Example and outcome** — The review wanted the Core update to exercise Ascend integration without duplicating upstream selector tests. The HiSparse tests now check a repeated wait through the follower API, while a helper hides different forward-state representations. The two-step sequence catches event reuse and stale data across swaps.

### Worked case 2

**Check** — When removing a DP vote, put one rank above a route threshold and one below it. Permit lockstep drafting only if every reachable route still chooses the same collective.

**Example and outcome** — The review showed that standard MC2 could switch to AllToAll on only some ranks across the token cutoff. The backport limits the optimization to FUSED_MC2 routes and propagates the runner’s per-step skip decision to the speculator. Check LM-head synchronization before forcing a draft step.

### Worked case 3

**Check** — If two mocked TP sizes pad the same logical request to one width and reuse the same DP state, keep the reported reproducer.

**Example and outcome** — The review found the TP4 and TP16 rows exercised the same padded dummy-batch decision. The release fix clears the uniform count at the affected transition and the retained TP4 test pads two logical tokens to four. Select extra topologies only when they change the path.

### Worked case 4

**Check** — When a draft row projection changes process groups, use the layer’s actual TP rank for rank-zero quantization work and trace one bias per group.

**Example and outcome** — The review identified a mismatch between draft down-projection reduction groups and the rank used for static W8A8 bias. The adapter now reads the row-parallel layer’s own TP rank. Check that each O-projection group adds its bias exactly once even when target MLP and global groups differ.

### Worked case 5

**Check** — When extending a distributed cache namespace, change only the resolved stage partition and prove incompatible keys miss. Derive required reports from actual group owners times shard count.

**Example and outcome** — The review found that changing stage boundaries could reuse keys covering different layers. The paired-CP namespace includes resolved partitions, PCP, DCP and interleave, and the required writer report count follows the stages owning each group. Nested producer role and short lookup replies also need scheduler-level coverage.

### Worked case 6

**Check** — When a draft borrows target pages, have the adapter supply the logical span and backing-layer map. Keep validation and application in the shared planner.

**Example and outcome** — The review and the review questioned accumulation of model-specific backing policy in the common planner. The MiniMax adapter now derives the logical span and owner map, excludes incompatible C8 storage and returns a layout that shared code can apply. Trace the aliases into worker allocation before concluding that pages are actually reused.

### Worked case 7

**Check** — When testing a clamped budget, retain one input per distinct outcome and use divergent rank readings to prove the collective reconciles them.

**Example and outcome** — Two ranks could turn a 1,024-token budget into 147 and 151 tokens from different free-memory readings. The worker now reduces free bytes with MIN on the world CPU group before scaling. The review removed a second zero-free-memory case because both inputs clamped to one, leaving the divergent readings as the important regression.

### Worked case 8

**Check** — Parameterize flags only on topologies whose executed branch reads them. Keep separate order assertions for asynchronous launch, useful overlap and first consumption.

**Example and outcome** — The review noticed that gate-only schedules never read the packed QKV eligibility bit. The matrix now includes that topology once, with both eligibility states reserved for schedules that have QKV. The trace checks asynchronous exchange and wait order.

### Worked case 9

**Check** — When multiple speculators share replay code, route by the backend available on all of them and exercise FULL_DECODE_ONLY on a speculator lacking architecture metadata.

**Example and outcome** — The review found that the multi-module MTP speculator lacks the architecture attribute used by the proposed replay branch. The final route checks attn_backend, excludes ModelSlim C8 targets from CANN FlashAttn and extends precision coverage to PCP as the review requested. Test the actual selector with automatic KV dtype.

### Worked case 10

**Check** — If preparation and refresh already verify gather order and masking, limit a binding regression to dtype, storage lifecycle and unbinding. Avoid copying internal index construction.

**Example and outcome** — The review asked to remove a hand-built gather that duplicated coverage through the public preparation path. The revised PCP manager reuses upstream state and aligns global, gathered and padding slot types at table binding. The binding test checks the actual slot dtype across immediate and deferred initialization.

### Worked case 11

**Check** — When rebinding a live cache, give it a malformed replacement and verify the previous owner and scale views still work after rejection.

**Example and outcome** — The review reproduced a failed rebind that could invalidate the previous dense C8 scale view. The layer hook now validates and fills candidate pages before publishing the binding, and dedicated refill logic wraps the generic zeroer. Check recovery with the weights pool unmapped as well as normal startup.

### Worked case 12

**Check** — For a driver-version fallback, keep one invalid value and one read error, and preserve explicit checks for the first supported version and its prerelease.

**Example and outcome** — The release branch gates early KV pool initialization on A5 or HDK 26.1.0 and later. The review noted that two malformed values went through the same InvalidVersion fallback. The merged test retains an empty string and an unreadable-file exception, which exercise distinct paths.

### Worked case 13

**Check** — Put transfer geometry on the cache adapter and check that manager blocks contain whole interleaves and each interleave contains whole kernel blocks before allowing sharded transfer.

**Example and outcome** — The review asked Kimi to supply the kernel transfer geometry instead of extending a model-name condition. The FP8 hook selects the SFA backend block size, the platform checks both divisibility constraints and the planner protects fixed Mooncake pools. BLHNC handling accounts for prepacked C8 views too.

### Worked case 14

**Check** — When replacing overrides with inherited methods, test inheritance once and observe the nondefault value at the production consumer that could ignore it.

**Example and outcome** — The review showed that the standalone dummy-input checks would pass even if determine_available_memory hardcoded randomization off. The revision verifies the inherited methods directly, keeps the update_config state check and asserts profile_run receives randomize_inputs=True from an actual memory-profiling call. Mutate the call argument to evaluate the regression.

### Worked case 15

**Check** — If a warmup-only fix is covered through the worker, prefer an assertion showing normal observation resumes over another standalone test of the suppression flag.

**Example and outcome** — The review questioned a standalone eager history test. The final change exercises warmup suppression in the worker path, restores the prior suppression value and checks observation resumes. The brief review alone does not establish a blanket objection to offload tests.

### Worked case 16

**Check** — When adding a synchronization flag, identify a real call where it differs from the existing model selector and trace all callers that require the new semantics.

**Example and outcome** — The review asked whether model selection and draft voting could actually diverge. The merged helper distinguishes is_draft_model from includes_draft_vote, and MRV2 passes the vote flag when dispatching the target. Verify an idle and a busy rank reach the same draft decision.

### Worked case 17

**Check** — When a model requests shared allocation, expose the backend capability and route admission and actual allocation through one eligibility predicate. Compare both paths on a mixed group.

**Example and outcome** — The review opposed a HY4 name exemption for shared cache allocation. The review then identified that the rebased allocator and budget admission could disagree. Both now use can_use_unified_kv_cache with backend capability checks. Revalidate such declarations after an allocator rebase.

### Worked case 18

**Check** — For a checkpoint-backed static component, declare its index on the binding and each alias so the common zeroer can skip exactly those bytes.

**Example and outcome** — The QSA MXFP4 route needed compatible checkpoint scales and protection from ordinary cache clearing. The review asked for incompatible weights to fail early. The review moved static ownership to the cache binding, and owners and aliases now mark component three while the mixed-cache test checks that other components still clear.

### Worked case 19

**Check** — When only an idle DP caller needs special accounting, use its explicit idle signal for both metadata and recording. Verify state restoration across a profiling run and an idle run.

**Example and outcome** — The review traced dummy scheduling through profiling, idle data-parallel steps and rebuilt draft metadata. The revised runner scopes idle marking and EPLB recording to the same explicit flag, restores prior state and inherits the upstream dummy preparation contract. Keep calibration failures distinct from ordinary idle behavior.

### Worked case 20

**Check** — When a draft-capture matrix duplicates a decode route, check whether either state changes projection choice or collective order before retaining both rows.

**Example and outcome** — The SFA revision orders pending DCP history, indexer work and O-projection gathers, and keeps the DCP query route on local weights. The review requested removing draft-capture and history-failure tests without elaborating. Both functions remain in the merged patch, so treat this as a case-specific simplification request.

### Worked case 21

**Check** — When validating unified cache views, calculate each expected byte offset independently and ensure two accidental aliases would fail the test even if they share a data pointer.

**Example and outcome** — The review showed how an isolation test could miss distinct views sharing the same starting pointer. The refactor checks component byte offsets for hidden, convolution and KV views and carries negotiated layouts into draft configuration. Compare each slice with independent geometry before using aliasing to exempt a write check.

### Worked case 22

**Check** — When worker startup depends on runner-specific eligibility, put the predicate on the runner and test a second runner that lacks the hook.

**Example and outcome** — The review asked the V2 runner to own the TP restrictions for Triton warmup. The worker now consults an optional capability and declines when the encoder-only runner lacks it. This revision still sizes warmup from local free memory, which later required collective reconciliation in Ascend PR 25904.

### Worked case 23

**Check** — When adding a model to a shared PLE whitelist, check whether the config adapter can declare its disk-offload and validation policy before platform validation runs.

**Example and outcome** — The review proposed delegating PLE policy to the Qwen adapter. The merged platform still extends its architecture list with Qwen4MoeForConditionalGeneration, while config, parser and renderer backports are separate. Treat the delegation as a review proposal and check which validation hook exists before imposing it.

### Worked case 24

**Check** — When enabling device-length attention for a new target, expose a capability on the adapter and separately validate shared and independently allocated draft tables.

**Example and outcome** — Kimi GQA DSpark can have a replicated draft even with a DCP-sharded target. The revision keeps windowed layers separate and limits shared-table coverage checks to actual shared drafts. The review requested a model capability for device-length FlashAttention, now declared on Kimi configuration and consumed by platform selection.

### Worked case 25

**Check** — When an ordered TopK producer returns indices and counts together, reuse matching device counts and force an incompatible pair to verify the recount fallback.

**Example and outcome** — The review requested reuse of device TopK counts already supplied by CANN. The fused prefill path checks count compatibility with ordered indices and recounts on mismatch, with tests for storage reuse. The review also requested A5 replay evidence when the counts change.

### Worked case 26

**Check** — For overlap tests, make the mock switch change observable stream state and assert it inside the operation. Removing the switch must fail even if the event trace looks right.

**Example and outcome** — The review found that removing the TopK stream switch left both mocked cases green. The new fixture tracks the current stream and asserts where selection actually executes, in addition to event order. The other test dimensions were reduced to settings the dispatch reads.

### Worked case 27

**Check** — For a kernel substitution, swap production dispatch back to the old entry and check whether the proposed regression fails before keeping mocks.

**Example and outcome** — The review demonstrated that the proposed mocks still passed after switching production compute back to the faulty implementation. The merged fix couples the CANN compute and metadata functions and passes MXFP4 mode five directly. A candidate-block check on the affected 36-Cube-core device distinguishes the implementations.

### Worked case 28

**Check** — When a small buffer-reuse change adds a separate token-count and dtype matrix, identify the distinct mutation each case detects before retaining the matrix.

**Example and outcome** — The review requested removal of an extra parameterized DSpark test. The surviving five-line change relies on the rotary operation writing into its input view, so the normalized KV buffer can be returned without concatenation. Recheck the write-back contract if that rotary implementation changes.

### Worked case 29

**Check** — After graph capture, reload changed calibration and assert that the captured reciprocal keeps its original address while its values and quantization result update.

**Example and outcome** — The review found that replacing an MXFP8 reciprocal after graph capture left the quantizer reading old calibration. The final implementation copies into the existing buffer and tests both its address and changed values. The review also pressed for a reference exposing FP32 rounding differences in scale computation.

### Worked case 30

**Check** — When an expert backend assumes packed scales or shared experts, make the producing scheme declare the contract and test target and draft layouts independently.

**Example and outcome** — The review separated DeepSeek V4.1’s activation producer from generic DeepGEMM expert selection. The revised quantization adapter declares a packed-weight contract, and target and draft retain distinct layout metadata. A backend request without matching weights must not be enough to select the expert implementation.

### Worked case 31

**Check** — When two sampler paths agree on greedy output, instrument which kernel launches on each side of the vocabulary cutoff. Compare draft seeds with and without an actual logits cache.

**Example and outcome** — The review challenged an assertion that recomputed the selector while both kernels returned the same greedy answer. The revised test observes kernel launches and the two implementations agree on when a draft cache column contributes to the seed. Fused sampling is gated to A2 and A3 within 524,288 vocabulary entries.

### Worked case 32

**Check** — When testing staged cache rows, use one decode followed by a prefill with different first pages. Let the real staging path compute IDs so omitting the decode offset fails visibly.

**Example and outcome** — The review showed that mocked staging could supply the expected IDs while masking an incorrect mixed-batch offset. The final regression uses distinct first pages to expose missing decode offsets, and the shared HiSparse resolver handles resident pages. Exercise mixed Prefill and Decode through real row selection.

### Worked case 33

**Check** — If a sparse-cache producer always emits bitmap metadata, validate the same layout for all-hit batches and preserve physical row zero as valid data.

**Example and outcome** — The review challenged a plain K alternative to the engine’s K plus eight bitmap plan and noted that row zero can contain real data. The fused C8 interface validates the extra eight words, and the tests exercise resident row zero and bitmap boundaries. Compare the producer and consumer layouts even for all-hit followers.

### Worked case 34

**Check** — When changing a custom op schema, compare exact C++ signatures across Meta and PrivateUse1, specify mutation separately and smoke-test the installed extension before mocked execution.

**Example and outcome** — The review traced A2 and A3 import failures to different C++ reference qualifiers across dispatch keys. The LoRA Meta bindings now take matching references while the operator schema marks only the output mutable. A real extension import can expose registration failures before device tests start.

### Worked case 35

**Check** — For multistream exclusions inside SuperKernel, check whether the outer capture is active and whether the existing context manager can pair every exit, including exceptions.

**Example and outcome** — The review proposed using the existing context manager only inside full-model SuperKernel capture. The final patch still uses explicit begin and end calls around indexer and shared-expert multistream work, with a missing overlap option defaulting to false. Verify nesting and exit behavior rather than assuming the suggested implementation landed.

### Worked case 36

**Check** — For a reused aligned top-k buffer, choose a narrower logical width, exchange rows through the real TP fixture, compact twice and verify every padded column retains its sentinel.

**Example and outcome** — The review requested a regression that distinguishes logical top-k width from aligned storage through the actual TP exchange. Both target and MTP initialize the buffer to minus one and the test verifies untouched padding after a second compact reuse. Check the consumer after a second step, not just allocation.

### Worked case 37

**Check** — When a shared pool reuses checkpoint data, try equal dimensions and different weight revisions and verify every peer uses a stable checkpoint identity before sharing.

**Example and outcome** — The review challenged a MemFabric handshake keyed only by Engram layer IDs and primes. The revised contract requires an immutable checkpoint revision and documents the revision flag for local data, while the regression retains the legacy identity behavior. Test collisions between two checkpoints with identical geometry.

### Worked case 38

**Check** — When changing compressed page sizes, hold the manager block fixed and enable PCP only on prefill. Derive peer page scales separately and exercise both transfer directions.

**Example and outcome** — The review found that equal manager blocks could hide different compressed-page counts when only prefill uses PCP. The patch separates per-attention sizing and tests composite allocation, metadata, pull and push paths. Compare each cache’s real geometry on both sides instead of inferring it from the main KV block.

### Worked case 39

**Check** — When replay depends on a dynamic peer mask, activate a previously empty peer with a winning candidate so a stale capture must produce the wrong output.

**Example and outcome** — The review showed that removing active peers on replay could leave a captured mask bug undetected. The revision now reactivates a peer absent at capture. The review also requested the FP32 boundary, so 24 ranks exercise exact mask bits and 25 force a full scan. Operator correctness and the reported throughput variance remain separate questions.

### Worked case 40

**Check** — When a diagnostic path embeds parallel ranks, write the same request and wave from two ranks through the real writer and confirm neither directory nor payload identity collides.

**Example and outcome** — The review checked that two PCP ranks dumping the same request and wave produce distinct directories. The writer now reads PCP rank from the manager first, emits separate PCP and DCP components and warns when a bound manager cannot supply the rank. Check the payload fields and readers alongside the changed path.

### Worked case 41

**Check** — For host buffers allocated in a layer constructor, force a later weight load to fail before model assignment and verify each recorded owner releases its registration.

**Example and outcome** — The review identified UVA buffers registered before the completed model became available to shutdown. The loader now records owners and closes them on a partial failure, and the PLE adapter delegates to sync_lookup with the compatible input and output signature. Test failures after registration but before model assignment.

### Worked case 42

**Check** — When a connector’s only platform specialization is worker choice, enter through the connector factory and assert the selected worker before duplicating upstream transfer tests.

**Example and outcome** — The review found two round-trip tests that bypassed the tiering connector’s worker selection. The new connector constructs AscendECCPUWorker through its factory and checks P2P settings across old and new option names. A direct worker test would miss misrouting at connector creation.

### Worked case 43

**Check** — When a hot-reload consumer skips unchanged versions, replace file contents without changing mtime and verify the next applied revision refreshes the consumer.

**Example and outcome** — The review found that two configuration edits with the same mtime could leave detectors stale. The loader advances a revision on application and the processor separately tracks the applied version. Disabling detection clears output state while preserving prompts for re-enablement.

### Worked case 44

**Check** — When splitting a manager block across smaller kernel blocks, verify both halves of a null block remain invalid and the next real block still maps correctly.

**Example and outcome** — The review flagged a possible second block expansion on 310P and a DFlash null-block edge case. The revision includes a null manager block spanning two kernel blocks and updates the slot-mapping launch tests. The review also called out table sizing when encoder context exceeds decoder context.

### Worked case 45

**Check** — When delaying a transfer across steps, bind launch to the runner lifecycle and confirm repeated metadata construction cannot start a second transfer for the same state.

**Example and outcome** — The review questioned tying D2H planning and launch to metadata builder invocation. The revised offload path moves the transfer to the runner’s step boundary, carries settled prefix lengths and binds slots to owner generations. Exercise reuse or cancellation when the request state changes between steps.

### Worked case 46

**Check** — For a multimodal processor change, compare the actual prompt replacements with pruning enabled and disabled instead of calling the mocked upstream flag.

**Example and outcome** — The review found two tests calling a monkeypatched upstream attribute as a function although the pin exposes a flag. The revised Qwen processor adjusts the flag for video pruning, and the retained regression invokes the prompt-update path. Inspect the complete video placeholder and neighboring image updates.

### Worked case 47

**Check** — When subclassing a runner, trace what the parent already initialized and verify custom speculator construction occurs once per shared request state unless the selected implementation changes.

**Example and outcome** — The review caught a second custom speculator construction against the same RequestState. The runner now reuses Core’s instance when the configured class is unchanged, reinitializes only when needed and reads existing NumPy counters. Compare the object identity and initialization count through the real parent constructor.
