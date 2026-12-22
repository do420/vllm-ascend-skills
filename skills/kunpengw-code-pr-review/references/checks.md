# More checks for checkpoint provenance, mixed TP sharding, quantization schemes and MoE

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 27462 · `discussion_r4999332187`

**Check** — For MoE format gates, trace the communicator’s accepted layout and the adapter actually attached to the experts. Attention-only LoRA need not disable an unrelated W2 conversion.

**Example and outcome** — kunpengW-code challenged global LoRA and EPLB exclusions for standard NZ W2. The final shared W4A4 path drops the global LoRA gate, checks packed K alignment before transpose and still bypasses this conversion for EPLB. Distinguish partial adoption from wholesale removal.
