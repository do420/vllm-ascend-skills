# More checks for Context-parallel index pages, scales and collectives

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 26525 · `discussion_r4956428220`

**Check** — Before using an image option as an allocation bound, check whether the processor enforces it with resizing disabled and with nested image kwargs.

**Example and outcome** — wzx0726 showed that disabling resize bypasses max_image_tokens even for aligned images. The cache estimator now uses an explicit token limit only when resizing applies and otherwise falls back to the processor budget. The 64-token example returns 8,000 when resize is off, which is still a processor estimate.
