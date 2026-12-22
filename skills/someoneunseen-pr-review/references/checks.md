# More checks for Deployment recipes, variant expansion and multi-host launch order

Use a matching trigger. Reconstruct the current flow before raising it.

### Worked case 1

**Check** — When a runbook reuses a local config, distinguish identical contents from identical storage and spell out which hosts create the file.

**Example and outcome** — The review distinguished a shared configuration template from a shared filesystem. The Step-5 recipe now generates metadata on P0, writes local copies on each host or writes once when storage and settings are shared, and exports the same hash seed across engines.

### Worked case 2

**Check** — When a preset launches only part of a topology, place the manual steps and readiness checks before the first command that depends on the missing hosts.

**Example and outcome** — The review found the Kimi 8P+8D procedure introduced the second Prefill group too late. The new A3 recipe labels its manual start, supplies P4–P7 setup and waits for 16 providers before either group starts. Check shared memory on each Decode host before creating the container.

### Worked case 3

**Check** — When a deployment can create or reuse storage, compare the rendered initialization flag with the prose for both modes and require an unambiguous stop condition for an existing pool.

**Example and outcome** — The review caught disagreement between the PR description and the SSD initialization template. The landed DeepInfer recipe explicitly warns that the new-pool option reinitializes dedicated media at startup and separates an existing-pool path that requires force_new_disk to be false. Check the generated settings before assuming a runbook is safe to reuse.

### Worked case 4

**Check** — When adding a measured overlay, resolve the merged recipe with MTP on and off and check that strategy, variant and hardware claims match the measured topology.

**Example and outcome** — The review flagged a TP2 preset that lacked a single-node strategy and duplicated a variant. The merged recipe marks 910B verified, declares single_node_tp and isolates measured options in a preset. The remove_args entry for dtype remains, so check whether the rendered base command even emits that argument.

### Worked case 5

**Check** — For an overlay synchronized to an existing tutorial, check whether the user-facing behavior actually changed before requesting a release fragment.

**Example and outcome** — The review requested no release note for the GLM recipe alignment. The merged patch changes a single recipe, including separate launch arguments and ranks for direct and pooled deployments. Verify each rendered topology before treating this as a recipe-only synchronization.

### Worked case 6

**Check** — For recipe overrides, compare the final memory fraction with the tutorial at the same batch budget and hardware even when the review snippet and prose disagree.

**Example and outcome** — The review questioned a memory utilization value and supplied a conflicting example. The resulting Qwen3.8 overlay sets 0.9 in the 66,000-token eager preset. Check the rendered arguments for the affected variant instead of copying the suggested snippet blindly.

### Worked case 7

**Check** — When updating role-level preset defaults, retain the explicit single empty instance mapping for each role that still needs a launch.

**Example and outcome** — The review requested explicit default instances for both roles. The Qwen3.5 A5 presets retain one empty instance mapping for Prefill and Decode while merging role-specific environment settings. Check what the recipe renderer receives after YAML inheritance.

### Worked case 8

**Check** — For MemCache workers sharing a host with a provider, verify the client-only setting and configuration readability before the container starts.

**Example and outcome** — The review found missing topology, NIC and MemCache prerequisites in the A3 recipe. The merged preset spells out Prefill DP1/TP16 and Decode DP8/TP2, sets role-specific host IPs, documents the HCCN mount and checks the client configuration before launch. Zero-capacity workers are explicitly client-only.

### Worked case 9

**Check** — After removing a preset, search for its name, old context length and conditions in fallback guidance so users cannot select a deleted configuration.

**Example and outcome** — The review noticed that deleting the shorter A2 preset left readers looking for a 133,120-token configuration. The final Qwen3.8 guide retains the 262,144-token example and removes the obsolete advice. Follow the preset name through user-facing text as well as YAML.

### Worked case 10

**Check** — When only a Python launcher was validated, restrict supported_frontends to Python and inspect what the renderer would otherwise select.

**Example and outcome** — The review warned that a missing frontend declaration could generate a Rust command for a Python deployment. The Hy4 Flash recipe now limits frontend generation to Python and documents the separate PD and colocated configurations. Check the rendered command as well as the model declaration.

### Worked case 11

**Check** — After adding a Prefill node, resolve both roles’ inherited KV settings and compare them with the actual parallel sizes and ports.

**Example and outcome** — The review caught a mismatch between the additional Prefill topology and inherited KV settings. The recipe explicitly clears the inherited pp_size values, sets per-role KV ports and documents the communication resource path as a manual fallback. Inspect the rendered topology after merging both roles.

### Worked case 12

**Check** — For a new hardware preset, render the standalone JSON installation path and verify its image and installation method match the intended device.

**Example and outcome** — The review found that the standalone JSON installer selected a GPU image for an Ascend preset. The recipe disables pip installation and supplies Ascend Docker settings for the A3 and MXFP8 variants. Validate the install command produced independently of the tutorial.

### Worked case 13

**Check** — When a preset relies on internal load balancing, set the topology explicitly and verify secondary hosts get the expected headless role without conflicting manual flags.

**Example and outcome** — The review asked for explicit topology and removal of arguments generated by the renderer. The six-host MiniMax preset now sets internal load balancing, Prefill DP1 and Decode DP8, with a headless secondary Prefill host. Compare generated and manual launches by role.

### Worked case 14

**Check** — When enabling EPLB in a preset, vary the host count and verify physical experts divide the resulting EP group. Pin DP per variant where topology inference breaks that invariant.

**Example and outcome** — The review identified an expert-divisibility failure when prefill node counts changed under EPLB. The updated DeepSeek presets pin DP4 for PCP4 and DP16 for PCP1, with explicit redundant expert settings. Resolve the actual expert group before varying the node count.

### Worked case 15

**Check** — When a direct launch preset depends on DP8, set the role’s DP explicitly and inspect independently defined PCP and wide-EP variants before copying changes.

**Example and outcome** — The review requested explicit DP8 and noted that the extended presets already had separate declarations. The direct DeepSeek-V4.1-Flash preset gained the missing value alongside the Prefill EPLB settings. Check the resolved settings of each preset before applying the same edit across variants.

### Worked case 16

**Check** — When adding a checkpoint variant, trace selection through the rendered launch, environment passthrough and mount paths so no role silently loads the previous revision.

**Example and outcome** — The review found several presets that advertised the 1214 checkpoint yet launched the older 1017 path. The merged recipe uses MODEL_PATH in launches, mounts and environment passthrough for the affected pool variants. Verify the concrete path on every Prefill and Decode host.

### Worked case 17

**Check** — For a new recipe variant, render it explicitly and verify its selected frontend exists in the image even when the hardware default points elsewhere.

**Example and outcome** — The review found that explicitly choosing C8 could still select a Rust frontend absent from Ascend images. The recipe now pins Python on the supported variants and presets, records capture sizes and explains the three-token graph MTP mode. Check rendered commands for every explicit variant as well as the default.

### Worked case 18

**Check** — Before revising a recipe from a release tutorial, compare the latest main overlay and keep only the missing hardware, default or behavior clarification.

**Example and outcome** — The review asked to start from the current Qwen recipe rather than an older variant definition. The final patch only clarifies that MXFP8 blocks must be multiples of 512 and describes the optional reasoning parser’s output field. Reconcile existing hardware defaults before adding configuration changes.

### Worked case 19

**Check** — For a distributed recipe, trace each role’s configuration from the host mount to its in-container environment variable and eliminate contradictory working-directory assumptions.

**Example and outcome** — The review found conflicting Mooncake file paths in MiniMax-M3 deployment instructions. The recipe and runbook now agree on the same absolute path inside each container and separate role-specific configuration. Verify that the actual shell and container launches resolve the same file.
