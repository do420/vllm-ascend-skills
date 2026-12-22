# More checks for CI selection, runner assets and documentation checks

Use a matching trigger. Reconstruct the current flow before raising it.

### Ascend PR 26638 · `discussion_r4956913260`

**Check** — When a release branch enters the image build choices, check the scheduled build-and-push workflow alongside manual dispatch.

**Example and outcome** — zhangxinyuehfad found that adding the release branch to manual image choices left the scheduled build out of sync. The merged change adds the same release candidate across three workflow files. Trace both triggers to the image the runner actually consumes.
