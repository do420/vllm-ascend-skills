# More checks for XLite auxiliary hidden-state selection and cache registration

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 23131 · `discussion_r4704593842`

**Check** — For custom speculative runners, compare unsorted repeated auxiliary layer IDs against Core normalization before allocating output buffers.

**Example and outcome** — lulina identified auxiliary layer IDs that preserved duplicates and config order despite Core normalizing them. xlite now sorts unique IDs and excludes hidden-state-only caches from attention registration using the available layer specs. Verify order and count against the native runner.
