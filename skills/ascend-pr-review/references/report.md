# Private review report

Use the sections below in order. Keep headings and badge meanings stable. Write the entire review report and its comment drafts in English. Use one row per specialist and one row per distinct verified item. Keep drafts short enough to scan.

## 🔍 PR review · `<short head>`

**<overall badge> <verdict>** · <one sentence explaining the decision>

Private Codex simulation. GitHub review status is unchanged.

| Badge | Meaning |
|---|---|
| ✅ Approved | In-scope review complete and no required changes |
| 🔴 Changes requested | Confirmed regression or violated requirement |
| 💬 Commented | Material open question, evidence gap or unresolved decision |
| ⚪ Incomplete | Specialist failed, unavailable or skipped required coverage |

Use 💬 Commented overall if material incomplete coverage prevents approval and no blocker was confirmed. Keep each specialist's simulated verdict even if the coordinator changes a finding. Say what changed in its result cell. Use ⚪ Incomplete for a missing specialist result.

### 👥 Specialist reviews

| Profile · skill | Model · effort | Reviewed scope | Verdict | Summary |
|---|---|---|---|---|
| `<profile>` · `<skill>` | <model> · <effort> | <files or unambiguous group> | <badge and verdict> | <one line and verified finding numbers> |

Summarize coordinator coverage below the table. Attribute only simulated profiles in the private report. Keep the actual comment drafts free of identities.

### 🧵 Review comments

| # | Type | Target | Comment |
|---|---|---|---|
| 1 | 🔴 Blocking | `path.py:42` | <specific failure, effect and smallest correction> |
| 2 | ❓ Question | PR description · Performance | <question about the actual claim or tradeoff> |

Use 🔴 **Blocking**, ⚠️ **Concern**, ❓ **Question**, 🧪 **Evidence requested**, and 💡 **Suggestion**. Order blockers first. Use only rows warranted by evidence. With no comments, use one row with ✅ **No findings**.

For code comments, link the `path:line` target to the verified new-side line at the full pinned head in GitHub. Where the issue spans files, comes from a deletion without a new anchor, or concerns claimed behavior, use a named component, **PR description · section**, or **Entire PR**. Write comments as if addressed to a contributor. Make a concern and its consequence concrete, ask a real question, or request a specific correction or test. Escape pipes inside cells.

Check PR-description claims within the reviewed scope. For NPU evidence, request the smallest result that resolves the issue. For example, ask for comparable base/head decode latency on the same device, model, batch size and input/output lengths when a claimed speedup comes from a different workload. A measured slowdown can justify a change request when it violates a stated requirement or produces a verified unacceptable regression. A missing measurement is an evidence request. Preserve optional ideas as suggestions. Avoid demanding hardware results for unrelated changes.

### 📋 Coverage and next action

State what was verified statically, any actual runtime checks and what remains open. For verified fixes, offer the existing local-fix choices. Keep evidence requests and informational questions out of automatic fix selections. For an unresolved A/B implementation choice, ask for explicit selection.
