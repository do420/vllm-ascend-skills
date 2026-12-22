# More checks for PCP and DCP layout transitions, KV shard identity and communication cost

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 25389 · `discussion_r4868753216`

**Check** — For PCP with DCP, select projection weight mode from global prefill metadata. Check draft verification stays local and a rank lacking local prefill still enters the group’s required gather.

**Example and outcome** — li1how showed that draft verification can look like chunked prefill while operating on the replicated query route. The final implementation uses global KV gather metadata to choose full projection weights only for prefill. Tests cover empty local prefill and pending query gathers so ranks cannot accidentally disagree.
