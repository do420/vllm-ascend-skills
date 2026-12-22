# More checks for support matrices, deployment documentation and reproducible version claims

Use a matching trigger. Reconstruct the current flow before raising it.

### Worked case 1

**Check** — When a recipe targets a final release whose guide still shows candidate images, pin the guide and label the actual image independently.

**Example and outcome** — The review identified the intended Qwen3.6 release as 0.34.0. The recipe uses versioned tutorial links and explicitly identifies the release-candidate images in those examples. Compare the hardware-specific tabs with the rendered launch instructions.

### Worked case 2

**Check** — When documenting a hardware limit, use the product name readers can match to the rest of the deployment guide.

**Example and outcome** — The review requested the conventional Atlas 300I Duo name. The note names W4A4 and W4A8 as unsupported on that device and links Qwen3-14B users to a W8A8SC-310 example. Keep device-specific limitations next to the working alternative.

### Worked case 3

**Check** — When a runner drops a feature, name the last supporting runner, the flag to remove and the supported replacement setup.

**Example and outcome** — The review wanted a short migration instruction once Model Runner V2 dropped DSA-CP. The merged note identifies V1 as the supported legacy runner, names enable_dsa_cp for removal and links directly to PCP setup. Keep the upgrade action near the support boundary.

### Worked case 4

**Check** — Place deployment choices beside hardware in a support matrix and verify that the group spans still align with each model’s status cells.

**Example and outcome** — The review treated prefill-decode disaggregation as a deployment choice. The restored matrix places that column directly after hardware and before graph modes across the tables. Check the group headers and status cells together whenever a column moves.
