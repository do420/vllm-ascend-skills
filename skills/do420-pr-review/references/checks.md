# More checks for Model integration, differential controls and 950DT verification

Use a matching trigger. Reconstruct the current flow before raising it.

### Worked case 1

**Check** — For admission fixes, skip a still-running request for one scheduling step and check whether it retains its resource slot. Exercise every scheduler override that owns the decision.

**Example and outcome** — The review checked premature LoRA admission in three scheduler overrides. The merged code counts adapter IDs across self.running, including requests temporarily skipped for pipeline output or encoder capacity. Verify that an adapter remains reserved until its request actually exits.
