# More checks for draft replay metadata, adaptive verification and isolating performance effects

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 25004 · `discussion_r4943970059`

**Check** — When replacing global batch access with a per-forward batch, verify which history a non-dummy draft-only call requires and vary draft length independently of the target.

**Example and outcome** — slippersss questioned whether draft-only preparation still reads the correct history after switching PCP layout to runtime context. The revision propagates PCP context through unpadding and includes a regression separating draft padding and slots from global KVPP history. Check replicated draft behavior independently of sharded target metadata.
