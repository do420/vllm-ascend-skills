# More checks for expert transfer, real dispatch boundaries and physical stride validation

Use a matching trigger. Reconstruct the current flow before raising it.

### Worked case 1

**Check** — When a cache dtype halves element size, isolate the affected layers and unchanged allocations before inferring total memory or bandwidth gains.

**Example and outcome** — The review separated full-attention KV payload savings from end-to-end bandwidth and checked that the named checkpoint actually carries C8 metadata. The final guide pairs A2 and A3 with INT8 W8A8C8, reserves MXFP8 for 950 devices and keeps recurrent state and padding outside the claimed byte reduction.
