# More checks for worker startup across pins, real MoE call sites and distributed memory ownership

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 27235 · `pullrequestreview-6427981126`

**Check** — When backporting a collective fallback, compare all topology outcomes with main, especially ranks that disagree or fail the probe.

**Example and outcome** — linfeng-yuan asked for the release backport to track the topology fixes on main. The Engram guard gathers per-rank CLOS status on the CPU group before the native probe. Uniform absence selects HostRegister UVA, while disagreement and probe failures raise instead of silently selecting a different path.
