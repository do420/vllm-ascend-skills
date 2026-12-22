# Maintaining this collection

Keep each reviewer skill independent and directly usable in a Codex checkout. Use the full lowercase login followed by `-pr-review`. Display the account’s actual case as plain text. Never add GitHub mention syntax, assign reviewers or include cross-references in commit or proposal text.

For eligibility, verify current active path rules plus current committers. Update `owners.json`, `reviewers.md`, the model skill mapping and the affected roles together when ownership changes. Preserve the upstream revision used for each snapshot. Avoid presenting path-derived checks as personal opinions.

For a new objection, establish its configuration, caller, observable failure, smallest correction and an input where it should stay silent. Prefer replacing a weak rule to accumulating near duplicates. Put detailed historical evidence in references. Write original comment examples. Never reproduce user logs, credentials or raw comment archives here.

Read [the evaluation cases](docs/method.md). Run `python3 scripts/validate.py` and the two offline suites in [the usage guide](README.md). For a learning proposal keep the changes inside the affected reviewer folders. Do not change a source project, post a review, merge or impersonate a contributor as a side effect of learning.
