# More checks for Native operator regressions, nightly execution and device parity

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 24990 · `issuecomment-7538337857`

**Check** — For an operator that reuses output storage, request the complete device regression file on the tested head and nightly toolchain, including transitions between live and padded rows.

**Example and outcome** — The kernel now clears the exact scale-padding range during quantization, including tails that start inside a 32-byte block. Foriv requested the whole A5 test file on the exact revision and nightly stack. The author reported 17 passes, including coverage where output rows switch from valid to padding and back.

### Ascend PR 24605 · `issuecomment-7406813354`

**Check** — When GDN metadata changes, include the downstream preparation suite on each affected device and report the actual FLA, Triton, CANN and Core versions with the test summaries.

**Example and outcome** — Foriv requested the full downstream GDN preparation suite on A3 and A5 with the actual FLA version. The builder now selects the recurrent route before choosing the native two-dimensional state table and keeps the common-kernel speculative path during one-token capture. Compare short replay and full capture while preserving the legacy 310P route.

### Ascend PR 24535 · `issuecomment-7606367817`

**Check** — For a fused operator changing a shared residual path, run the complete affected files on each claimed device at the same SHA. Report passes, failures and skips separately per device.

**Example and outcome** — Foriv requested complete nightly files for the fused Kimi expert addition and both related residual operators. The implementation guards deferred addition by dtype, layout and feature eligibility. Foriv reported 192 passes and no skips on A5 at 811a1df7, explicitly limiting that approval to the A5 operator scope.

### Ascend PR 20770 · `pullrequestreview-5751882540`

**Check** — For a rotary-mode backport, compare the native backend’s accepted mode names on the target release and exclude unrelated tests that depend on main-only code.

**Example and outcome** — Foriv confirmed the release branch needed the RoPE mode change independently of a main-only DFlash test. The single-file backport selects half for NeoX and interleave for the other native path. Check branch-specific reachability before importing related tests.
