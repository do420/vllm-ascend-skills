# More checks for CI test routing, offline assets and concurrent runners

Use a matching trigger. Reconstruct the current flow before raising it.

### Worked case 1

**Check** — For shared CI image tags, trace manual and scheduled writers as well as push filters, then verify release consumers pull the intended image.

**Example and outcome** — The review pointed out that restricting push triggers leaves manual release builds able to target a shared lint tag. The merged workflow adds only the main branch filter under push. Inspect the dispatch route and the branch-specific tag consumers before claiming that overwrites are fully prevented.

### Worked case 2

**Check** — When introducing a multi-card PR test, verify the exact new path in both the runner configuration and estimated-time table, then check the joint feature settings reach that job.

**Example and outcome** — The review checked the timing and routing entries for the new two-card test. The runner requests host copies of admitted draft counts only when batch sharding needs them, then carries the counts into sampling. The DSpark test enables sharding and adaptive verification together.
