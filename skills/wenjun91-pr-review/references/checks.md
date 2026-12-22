# More checks for CI fixture shutdown and deployment stability

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 25985 · `pullrequestreview-6328372177`

**Check** — When carrying a performance baseline between branches, compare the exact profile, prior value and new value, then verify the accuracy cutoff is untouched.

**Example and outcome** — wenjun91 checked that the Step3.7-Flash A5 reset matched the backport and left accuracy unchanged. The merged YAML changes only the performance baseline from 1828.1560 to 1725. Verify that a benchmark adjustment does not relax unrelated checks.

### Ascend PR 22381 · `pullrequestreview-6003373669`

**Check** — When dropping weekly gates or adjusting model baselines, document what coverage changes and identify the corresponding configuration and dispatch entries.

**Example and outcome** — czydyy checked that the retired DeepSeek weekly case and dispatch entry disappeared together. wenjun91 approved the configuration change on explicit confirmation but asked for the missing description to explain changes to contexts and accuracy gates. Preserve the reason for reduced coverage even when maintenance is configuration-only.
