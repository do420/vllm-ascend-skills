# More checks for MoE LoRA placement, idle-rank replay and dispatcher ownership

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 26184 · `discussion_r4943390194`

**Check** — For LoRA graph support, change adapter indices after capture and compare against eager output to detect a specialization that bakes in the first route.

**Example and outcome** — voidvelocity asked whether LoRA dispatch worked during replay with changed adapter indices and requested warmup reuse coverage. The revision adds replay and repeated-shape regressions and preserves A5 accumulation across segmented Expand tiles. ShyRa1n also asked for model-level accuracy and JIT evidence.

### Ascend PR 26104 · `discussion_r4924725654`

**Check** — When a warmup adds LoRA cleanup, check the disabled path for state mutation and require a live adapter configuration before removing dummy adapters.

**Example and outcome** — voidvelocity questioned LoRA cleanup with no configuration and the need for unconditional cache work. The V2 capability check now declines the warmup when LoRA is configured, and dummy adapter removal checks both configuration and cleanup support. Follow cached adapter state into the second prompt-logprob projection before enabling that warmup.

### Ascend PR 23881 · `discussion_r4780796853`

**Check** — When the preferred LoRA kernel rejects a shape, trace the case where the fallback lacks its mask too and verify that dispatch cannot silently use an unsupported kernel.

**Example and outcome** — voidvelocity asked about unsupported output shapes when the matmul mask is unavailable and BF16 dispatch on 310P. The revision builds the direct LoRA operators separately and compiles out BF16 device work. Its selector can still choose the kernel when no mask exists, so unsupported slices without a mask need a concrete reachability check.

### Ascend PR 23331 · `discussion_r4734683142`

**Check** — After breaking a circular import, start a clean interpreter with the formerly failing import order, initialize the other package and invoke a deferred entry point.

**Example and outcome** — voidvelocity asked whether a LoRA-first import actually survives the later initialization of device operations. The patch defers runtime imports, uses type-only imports where appropriate and adds a fresh process exercising a deferred entry point with mocked kernels. Successful isolated imports alone cannot establish this transition.
