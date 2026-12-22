# More checks for Triton and TileLang dispatch, numerical parity, dynamic JIT cost and operator tests

Use a matching trigger. Reconstruct the current flow before raising it.

### Worked case 1

**Check** — When a kernel launch uses a literal grid size, determine whether the loops depend on that exact count and reuse the established program limit if the work is grid-strided.

**Example and outcome** — The review questioned a literal launch grid of 32 for C2 prefill. The author explained that both loops stride by the program count and switched to the existing MQA row program limit. Keep performance choices separate from required tensor geometry.

### Worked case 2

**Check** — When a new compression kernel appears only in definitions, documentation or tests, identify the executing model caller and disclose any companion dependency before accepting end-to-end results.

**Example and outcome** — The review asked where the standalone model reached the segmented QSA writer. The operator patch retained the kernel and direct tests, while the author identified model dispatch as a companion change. Establish actual kernel selection on the combined tree before attributing a model speedup.

### Worked case 3

**Check** — For a new operator, document mutation, invalid rows, supported modes and its real caller. Keep dated JIT sweeps and competing-PR coordination in review evidence.

**Example and outcome** — The review requested a durable QSA operator contract rather than dated timings and duplicate ownership notes. The resulting document covers the in-place live-prefix operation, zeroed rows and real graph caller. Nightly tests separate semantic dtype boundaries from layout cases.

### Worked case 4

**Check** — When an accelerator kernel advances a pointer by one element, pass a stepped one-dimensional view and verify the wrapper handles or rejects its stride before launch.

**Example and outcome** — The review traced how a one-dimensional view could violate contiguous indexing assumptions in the fused QSA preparation kernels. The wrappers reject noncontiguous length and slot vectors. The sorted GBSA path makes a targeted copy of strided compact rows, preserving the normal contiguous fast path.

### Worked case 5

**Check** — When passing candidate indices across layers, map producer and consumer to actual pipeline stages. Without transport, preserve the fallback and construct its metadata before first decode.

**Example and outcome** — The review questioned the lifetime of index candidates when producer and consumer sit on different pipeline stages. The final DeepSelect guidance keeps pipeline and context parallel configurations on QLI or QSLI. Test the earliest decode needing the fallback before omitting any fallback metadata.

### Worked case 6

**Check** — If a graph captures addresses for a new record pair, validate both buffers at launch and capture, including a same-shape view with the wrong stride.

**Example and outcome** — The review asked for validation before either verify launches or commit captures record addresses. The A3 KDA revision makes both decay and normalized-key records required and rejects noncontiguous buffers before use. The tests fill real records even when bypassing verify. Recheck dtype against the current allocator before applying this older BF16 contract.

### Worked case 7

**Check** — When two Triton schedules compute identical outputs, try one kernel with a schedule parameter and check both dispatch choices for numerical parity and compilation reuse.

**Example and outcome** — The review asked whether two HC combine schedules needed two kernels. The implementation uses one kernel parameterized by streams per program and keeps the per-stream specialization for shared weights. Measure dispatch on each chip before transferring a shape-specific threshold.

### Worked case 8

**Check** — For a scatter kernel that increments the slot pointer by one, pass a one-dimensional stride-two view and verify correct addressing or rejection before launch.

**Example and outcome** — The review challenged the assumption that flattening a sliced slot vector gives unit stride. The MiniMax MXFP4 scatter wrapper now requires contiguous one-dimensional slot mappings and checks scale-cache shape against key slot capacity and width. Vary one layout property at a time to isolate the guard.

### Worked case 9

**Check** — When bounding row-strided kernel arithmetic, check the final column of the last row and widen the row index before multiplying by the stride.

**Example and outcome** — The review identified that a 10,240-wide row can start within int32 and still overflow at its last column. The HC gate kernel now widens row indices before multiplication when the maximum element offset requires it. Tests cover group width 513 on either side of the 1,024-row transition.
