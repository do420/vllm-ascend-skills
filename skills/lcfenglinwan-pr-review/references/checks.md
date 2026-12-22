# More checks for MX quantization constraints, KV dtype handling and distributed attention

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 23155 · `discussion_r4869979739`

**Check** — Before adding a direct model-level fusion, demonstrate which existing compiler pattern fails to match the production graph and why.

**Example and outcome** — lcfenglinwan asked why the existing RMSNormDynamicMXQuantPattern pass could not handle this fusion, and yiz-liu questioned the producer abstraction. The merged GLM change still uses an explicit MXFP8 producer behind a maybe helper with group-size checks. Its cached producer registry warrants a second configuration in the same process when checking eligibility.
