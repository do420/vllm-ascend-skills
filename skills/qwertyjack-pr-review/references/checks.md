# More checks for graph transitions, inherited runner behavior and index arithmetic

Use a matching trigger. Reconstruct the current flow before raising it.

### Worked case 1

**Check** — When a device override disappears and both test rows merely reassert an identical constant, drop that test and retain evidence from the runtime behavior the flag controls.

**Example and outcome** — The review identified the same host-registration behavior across devices. The base adapter now returns only MAPPED, the A5 override disappeared and the test repeating the constant was deleted. Validate the runtime behavior where registration actually happens.
