# More checks for RL weight transfer, session recovery and runtime tensor preservation

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 25966 · `discussion_r4942491020`

**Check** — When a transfer fixture changes checkpoint provenance, verify pack and unpack through both IPC and HCCL with the resolved layout.

**Example and outcome** — Liccol asked for IPC and HCCL pack/unpack evidence in addition to layout discovery. The CI helper prioritizes local and shared directories, then tries the cached ModelScope snapshot before the fallback. It can use a quantized index to generate BF16 inputs, so finding the index alone leaves transfer correctness unproven.

### Ascend PR 24745 · `issuecomment-7506503150`

**Check** — When pruning reload tests, retain or identify a mixed draft-to-target transition if the change claims to refresh shared weights after switching update targets in one engine.

**Example and outcome** — Liccol warned that draft-only reloads lose same-engine switching between target and draft. The final common IPC and HCCL helper updates the draft and then restores its initial state, checking graph execution and storage, but that sequence does not exercise a target update in between. Inspect the surviving update plan before claiming mixed coverage.
