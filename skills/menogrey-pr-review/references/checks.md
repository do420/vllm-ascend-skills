# More checks for recurring CI cost, quantization defaults and patch lifetime

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 25938 · `discussion_r4908189936`

**Check** — When overriding process-group construction, compare CPU and device timeout propagation independently and test the timeout on the backend that performs the long wait.

**Example and outcome** — menogrey asked whether device timeouts also needed propagation. The patch specifically passes cpu_timeout to Gloo creation and tests a configured two-hour value. Document the slow weight-loading wait separately from device collectives.
