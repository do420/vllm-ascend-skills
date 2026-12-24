"""Collect public review evidence, then push only the reviewed lesson edits."""

import argparse
import base64
from collections import Counter
import hashlib
import json
from itertools import combinations
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unicodedata

UPSTREAM = "vllm-project/vllm-ascend"
TARGET = "do420/vllm-ascend-skills"
ROSTER = "skills/ascend-model-adapt/references/reviewers.json"
URL = "https://github.com/" + UPSTREAM + "/pull/"
ISSUE = re.compile(r"(?:%s)?([1-9][0-9]*)/?" % re.escape(URL))
PROFILE = re.compile(r"[a-z0-9][a-z0-9-]*-pr-review")
DEFERRED = "skills/ascend-model-adapt/references/deferred.json"
THRESHOLD = 10
UPDATES = "skills/learn-lessons/references/updates"
DECISIONS = "skills/ascend-pr-review/references/decisions.json"
FIELDS = ("Trigger", "Inspect", "Failure", "Repair", "Probe", "Control", "Outcome", "Comment")
TITLE = "Refine review checks and regression controls"
IDENTITY = "Skills Automation"
EMAIL = "automation" + chr(64) + "skills.invalid"


class Stop(ValueError):
    """Only fixed, non-identifying messages may be printed by the CLI."""


def require(value, message):
    if not value:
        raise Stop(message)


def command(*args, cwd=None, stdin=None, env=None):
    p = subprocess.run(args, cwd=cwd, input=None if stdin is None else stdin.encode("utf-8"),
                       capture_output=True, env=env)
    if p.returncode:
        raise Stop("Git or GitHub operation failed. Check access and connectivity privately.")
    return p.stdout.decode("utf-8").replace("\r\n", "\n")


def git(repo, *args, stdin=None):
    return command("git", *args, cwd=repo, stdin=stdin).rstrip("\n")


def api(path, pages=False):
    args = ["gh", "api", "--hostname", "github.com", "repos/" + path]
    if pages:
        args += ["--paginate", "--slurp"]
    data = json.loads(command(*args))
    return [item for page in data for item in page] if pages else data


def roles():
    def read(path):
        data = api(f"{UPSTREAM}/contents/{path}?ref=main")
        return base64.b64decode(data["content"]).decode()

    owners = set()
    for line in read(".github/CODEOWNERS").splitlines():
        fields = line.split("#", 1)[0].split()
        owners.update(x[1:].lower() for x in fields[1:] if x.startswith("@"))
    people = read("docs/source/community/contributors.md")
    active = people.split("## Committers\n", 1)[1].split("\n## ", 1)[0]
    contacts = re.findall(r"^\|\s*([^|]+)\|\s*\[@([\w-]+)\]", active, re.M)
    require(owners and contacts, "Could not establish current ownership")
    names = set(re.findall("[a-z0-9]+", " ".join(name.lower() for name, _ in contacts)))
    names.update(unicodedata.normalize("NFC", name.strip()).casefold() for name, _ in contacts)
    return owners | {login.lower() for _, login in contacts}, names


def collect(n):
    prefix = f"{UPSTREAM}/pulls/{n}"
    p = api(prefix)
    require(p["merged_at"] and p["html_url"] == URL + n, "Expected a merged upstream PR")
    author = (p["user"] or {}).get("login", "").lower()
    eligible, aliases = roles()
    participants = {author} | eligible
    for key in ("merged_by", "assignee"):
        participants.add((p.get(key) or {}).get("login", "").lower())
    for key in ("requested_reviewers", "assignees"):
        participants.update(item["login"].lower() for item in p.get(key, []))
    exclusions = Counter()
    events, bot_reviews = [], set()
    for kind, path in [
        ("review", prefix + "/reviews"),
        ("inline", prefix + "/comments"),
        ("discussion", f"{UPSTREAM}/issues/{n}/comments"),
    ]:
        for row in api(path + "?per_page=100", pages=True):
            account = row["user"] or {}
            login = account.get("login", "").lower()
            body = (row.get("body") or "").strip()
            participants.add(login)
            # A mention in source text may be a decorator or a nonexistent account.
            # Block it as text, without treating it as an account to query.
            aliases.update(re.findall(r"@([a-z0-9][-a-z0-9]*)", body.lower()))
            parent = row.get("pull_request_review_id")
            auto = (
                account.get("type") != "User"
                or login in {"vllm-ascend-ci", "coderabbitai", "copilot-pull-request-reviewer"}
                or login.endswith("[bot]")
                or any(x in body.lower() for x in ("<!-- release-note-review-bot", "<!-- ai-review-", "<!-- review-hub head:"))
                or parent in bot_reviews
            )
            if auto and kind == "review":
                bot_reviews.add(row["id"])
            if auto or login == author or login not in eligible:
                exclusions[
                    "automation_or_unknown" if auto else "author" if login == author else "unlisted"
                ] += 1
                if auto or not author or login != author or not body:
                    continue
            timestamp = row.get("submitted_at") or row.get("created_at")
            state = row.get("state")
            reason = None
            if login == author:
                reason = "context only"
            elif state in {"DISMISSED", "PENDING"}:
                reason = state.lower()
            elif not body or re.fullmatch(
                r"(?:/\w+.*|lgtm|approved?|thanks|ok|done|fixed|looks good)[. !]*", body, re.I
            ):
                reason = "no technical text"
            event = {
                key: row[key]
                for key in (
                    "id",
                    "path",
                    "original_line",
                    "commit_id",
                    "original_commit_id",
                    "diff_hunk",
                    "in_reply_to_id",
                    "pull_request_review_id",
                )
                if key in row
            }
            event.update(
                kind=kind,
                login=login,
                state=state,
                url=row["html_url"],
                time=timestamp,
                after_merge=bool(timestamp and timestamp > p["merged_at"]),
                body=body,
                skip=reason,
            )
            events.append(event)
    files = api(prefix + "/files?per_page=100", pages=True)
    require(len(files) == p["changed_files"], "File list truncated. Inspect Git history before learning.")
    return dict(
        number=n,
        source=p["html_url"],
        merged=p["merged_at"],
        base=p["base"]["sha"],
        head=p["head"]["sha"],
        merge=p["merge_commit_sha"],
        participants=sorted(participants - {""}),
        aliases=sorted(aliases),
        excluded=dict(exclusions),
        records=sorted(events, key=lambda e: e["time"] or ""),
        files=files,
    )


def fingerprint(link):
    return hashlib.sha256(("review-v1:" + link).encode()).hexdigest()[:32]


def targets(evidence, roster):
    result = {}
    by_id = {}
    for login, profile in roster.items():
        key, name = profile.get("id", ""), profile["name"]
        require(
            name == login + "-pr-review" and PROFILE.fullmatch(name)
            and re.fullmatch("[a-f0-9]{16}", key) and key not in by_id,
            "Unexpected skill mapping. Refresh the roster.",
        )
        by_id[key] = name
    dismissed = {e["id"] for e in evidence["records"] if e["state"] == "DISMISSED"}
    for event in evidence["records"]:
        login = event["login"]
        if event["skip"] or event.get("pull_request_review_id") in dismissed or login not in roster:
            continue
        link = event["url"]
        require(
            re.fullmatch(re.escape(evidence["source"]) + r"#(?:discussion_r|issuecomment-|pullrequestreview-)[0-9]+", link),
            "Unexpected source link",
        )
        result.setdefault(roster[login]["id"], set()).add(fingerprint(link))
    return result


def verify_origin(repo):
    require(
        Path(git(repo, "rev-parse", "--show-toplevel")).resolve() == repo,
        "Pass the root of the skills checkout",
    )
    for opts in ([], ["--push"]):
        urls = git(repo, "remote", "get-url", *opts, "--all", "origin").splitlines()
        require(
            len(urls) == 1
            and re.fullmatch(
                r"(?:https://github\.com/|git\x40github\.com:|ssh://git\x40github\.com/)"
                + re.escape(TARGET)
                + r"(?:\.git)?/?",
                urls[0],
                re.I,
            ),
            "Expected a single skills origin and push URL",
        )


def latest(repo):
    verify_origin(repo)
    git(repo, "fetch", "--no-tags", "origin", "refs/heads/main:refs/remotes/origin/main")
    remote = git(repo, "rev-parse", "refs/remotes/origin/main")
    local = git(repo, "rev-parse", "HEAD")
    a, b = map(int, git(repo, "rev-list", "--count", "--left-right", local + "..." + remote).split())
    status = "diverged" if a and b else "ahead" if a else "behind" if b else "current"
    dirty = bool(git(repo, "status", "--porcelain"))
    print(
        f"Local HEAD {local[:12]} vs shared main {remote[:12]} · {status} "
        f"· {a} local only · {b} remote only · uncommitted edits {dirty}",
        flush=True,
    )
    return remote


def push_main(repo, commit):
    login = json.loads(command("gh", "api", "--hostname", "github.com", "user"))["login"]
    require(login.lower() == TARGET.split("/")[0].lower(), "Use the shared repository owner's GitHub login")
    verify_origin(repo)
    git(repo, "-c", "credential.helper=", "-c", "credential.helper=!gh auth git-credential",
        "-c", "push.pushOption=", "push", "--no-follow-tags", "--no-signed",
        "--recurse-submodules=no", f"https://github.com/{TARGET}.git", f"{commit}:refs/heads/main")


def update(key):
    return f"{UPDATES}/{key}.md"


def entries(text, pair=False):
    """Parse a complete lesson file. Restrict punctuation, never the technical vocabulary."""
    if not text:
        return {}
    require(text.endswith("\n") and "\r" not in text, "Expected one final line break")
    result = {}
    for block in text[:-1].split("\n\n### Check "):
        if not result:
            require(block.startswith("### Check "), "Missing check heading")
            block = block[len("### Check "):]
        lines = block.split("\n")
        key = lines[0]
        require(re.fullmatch("[0-9a-f]{64}" if pair else "[0-9a-f]{32}", key) and key not in result,
                "Invalid or repeated fingerprint")
        require(len(lines) == len(FIELDS) + 2 and not lines[1], "Expected eight fields after a blank line")
        fields = []
        for name, line in zip(FIELDS, lines[2:]):
            prefix = "- " + name + " "
            require(line.startswith(prefix), "Missing or misordered field")
            value = line[len(prefix):]
            require(
                12 <= len(value) <= 400 and re.fullmatch(
                    r"[a-z][a-z0-9_]*(?:,? [a-z0-9_]+){2,}[.?]", value
                ) and not re.search(r"(?:^| )[0-9]+(?=[ ,.?])|[0-9]{5,}|__|(?:^| )_|_(?:[ ,.?])", value),
                "Use short lower-case technical prose, no tags, numbers, quotes, links or markup",
            )
            fields.append(value)
        require(len(set(fields)) == len(fields), "Give each field a distinct technical purpose")
        result[key] = fields
    return result


def public_names(accounts):
    """Read public names in batches. No mutations or identity-bearing command arguments."""
    names = set(accounts)
    users = sorted(u for u in accounts if re.fullmatch(r"[a-z0-9][a-z0-9-]{0,38}", u))
    for start in range(0, len(users), 60):
        group = users[start:start + 60]
        fields = [f'u{i}: user(login: "{u}") {{ login name }}' for i, u in enumerate(group)]
        result = json.loads(command(
            "gh", "api", "--hostname", "github.com", "graphql", "--input", "-",
            stdin=json.dumps({"query": "query { " + " ".join(fields) + " }"}),
        ))
        require(not result.get("errors") and len(result["data"]) == len(group),
                "Cannot complete private account checks")
        for item in result["data"].values():
            require(item and item.get("login"), "Incomplete account data")
            names.add(item["login"].lower())
            if item.get("name"):
                names.add(unicodedata.normalize("NFC", item["name"].strip()).casefold())
                names.update(re.findall("[a-z0-9]+", item["name"].lower()))
    return names


def privacy(text, names, pair=False):
    # Revalidate the entire blob, including old context a hosting service may show.
    fields = [v for values in entries(text, pair).values() for v in values]
    prose = " ".join(fields)
    require(not re.search(
        r"\b(?:github|gitlab|http|https|www|mailto|email|dot|com|org|noreply|url|dm|"
        r"author\w*|reviewer\w*|maintainer\w*|owner\w*|contributor\w*|participant\w*|"
        r"account\w*|username\w*|handle|person|people|thanks|credit\w*|attribution|according|"
        r"said|says|asked|suggested|requested|approved|endorsed|contact|ping|assign|mention|"
        r"mr|mrs|ms|dr|she|he|him|her|his|their|they|our|my|mine|we|i|you|your|"
        r"issue\d*|pr\d*|sha\d*|commit\w*|pull request|co authored|signed off|reviewed by)\b",
        prose.replace("_", " "),
    ), "Remove attribution, references, contacts and personal language")
    tokens = re.findall("[a-z0-9]+", prose)
    # Match both usernames and separated forms of names, including snake case.
    blocked = {re.sub("[^a-z0-9]", "", name.lower()) for name in names} - {""}
    for width in range(1, 5):
        require(not blocked.intersection("".join(tokens[i:i+width]) for i in range(len(tokens))),
                "Possible personal identifier. Rephrase the technical rule privately.")


def read_blob(work, base, path):
    if not git(work, "ls-tree", base, "--", path):
        return ""
    return command("git", "cat-file", "blob", base + ":" + path, cwd=work)


def sensitive_names(roster, evidence):
    accounts = set(roster) | set(evidence["participants"]) | {TARGET.split("/")[0]}
    return public_names(accounts) | set(evidence.get("aliases", []))


def evidence_digest(evidence):
    # Verify against a fresh read without saving the raw participant list or thread URLs.
    return hashlib.sha256(json.dumps(evidence, sort_keys=True).encode()).hexdigest()


def packet(repo, remote, evidence, roster, candidates):
    """Minimize private working data. Never include this packet in the proposal."""
    names = sensitive_names(roster, evidence)
    mask = re.compile(r"(?<![a-z0-9])(?:" + "|".join(
        re.escape(x) for x in sorted(names, key=len, reverse=True) if x
    ) + r")(?![a-z0-9])", re.I)

    def redact(text):
        text = unicodedata.normalize("NFC", text)
        text = re.sub(r"https?://\S+|[\w.+-]*@[\w.-]+", "[redacted]", text, flags=re.I)
        return mask.sub("[redacted]", text)

    data = {k: evidence[k] for k in ("base", "head", "merge", "merged", "excluded") if k in evidence}
    data["records"] = []
    for event in evidence["records"]:
        key = roster.get(event["login"], {}).get("id")
        if event.get("skip") == "context only":
            key = None
        elif key not in candidates:
            continue
        row = {k: v for k, v in event.items() if k not in ("url", "login")}
        for field in ("body", "path", "diff_hunk"):
            if field in row:
                row[field] = redact(row[field])
        row.update(profile=key, fingerprint=fingerprint(event["url"]) if key else None)
        data["records"].append(row)
    data["files"] = [
        {k: redact(f[k]) for k in ("filename", "previous_filename", "patch", "status") if k in f}
        for f in evidence.get("files", [])
    ]
    data["profiles"] = {}
    for profile in roster.values():
        key = profile["id"]
        if key in candidates:
            text = read_blob(repo, remote, f"skills/{profile['name']}/SKILL.md")
            current = text.split("\n---\n", 1)[-1] + "\n" + read_blob(repo, remote, update(key))
            data["profiles"][key] = redact(current)
    return data


def pair_sources(owners, evidence):
    # Only decisions observable before the merge can explain its outcome.
    eligible = {fingerprint(row["url"]) for row in evidence["records"]
                if row.get("time") and not row.get("after_merge")}
    return {key: sorted(values & eligible) for key, values in owners.items() if values & eligible}


def credits(text):
    """One opaque PR token and one supporting record per line."""
    result = {}
    for line in text.splitlines(keepends=True):
        require(re.fullmatch(r"[a-f0-9]{32} [a-f0-9]{32}\n", line), "Invalid review evidence")
        pr, record = line.split()
        require(pr not in result and record not in result.values(), "Duplicate review evidence")
        result[pr] = record
    require(len(result) <= THRESHOLD, "Review threshold already reached")
    return result


def credit_options(repo, ref, owners, evidence):
    pending = set(json.loads(read_blob(repo, ref, DEFERRED) or "[]"))
    eligible = {fingerprint(e["url"]) for e in evidence["records"]
                if e.get("kind") in {"review", "inline"} and e.get("time")
                and not e.get("after_merge") and not e.get("in_reply_to_id")
                and not e.get("skip") and e.get("body", "").strip()}
    result = {}
    for key in sorted(pending.intersection(owners)):
        records = sorted(owners[key] & eligible)
        if not records:
            continue
        prior = credits(read_blob(repo, ref, f"{UPDATES}/{key}.reviews"))
        token = fingerprint("routing:" + key + ":" + evidence["source"])
        if token not in prior and len(prior) < THRESHOLD:
            result[key] = dict(token=token, records=records, count=len(prior))
    return result


def session_permissions(session, initialize=False):
    if os.name != "nt":
        return session.stat().st_mode & 0o077 == 0
    # Windows exposes access through ACLs rather than POSIX mode bits.
    script = r"""
$ErrorActionPreference = 'Stop'
$path = $env:ASCEND_LESSONS_SESSION
$user = [Security.Principal.WindowsIdentity]::GetCurrent().User
$acl = [IO.Directory]::GetAccessControl($path)
$allowed = @($user.Value, 'S-1-5-18', 'S-1-5-32-544')
$kind = [Security.Principal.SecurityIdentifier]
if ($env:ASCEND_LESSONS_LOCK -eq '1') {
    $acl.SetAccessRuleProtection($true, $false)
    foreach ($entry in $acl.GetAccessRules($true, $false, $kind)) {
        if ($entry.AccessControlType -eq 'Allow' -and $entry.IdentityReference.Value -notin $allowed) {
            $acl.RemoveAccessRuleSpecific($entry)
        }
    }
    $rule = [Security.AccessControl.FileSystemAccessRule]::new(
        $user, 'FullControl', 'ContainerInherit,ObjectInherit', 'None', 'Allow')
    $acl.SetAccessRule($rule)
    [IO.Directory]::SetAccessControl($path, $acl)
    $acl = [IO.Directory]::GetAccessControl($path)
}
$others = $acl.GetAccessRules($true, $true, $kind) | Where-Object {
    $_.AccessControlType -eq 'Allow' -and $_.IdentityReference.Value -notin $allowed
}
if ($acl.GetOwner($kind).Value -eq $user.Value -and -not $others) { 'private' }
"""
    env = dict(os.environ, ASCEND_LESSONS_SESSION=str(session), ASCEND_LESSONS_LOCK=str(int(initialize)))
    return command("powershell.exe", "-NoProfile", "-NonInteractive", "-Command", script, env=env).strip() == "private"


def prepare(repo, n):
    remote = latest(repo)
    evidence = collect(n)
    roster = json.loads(git(repo, "show", remote + ":" + ROSTER))
    owners = targets(evidence, roster)
    tracked = set(git(repo, "ls-tree", "-r", "--name-only", remote).splitlines())
    candidates = {}
    for profile in roster.values():
        key = profile["id"]
        if key not in owners or f"skills/{profile['name']}/SKILL.md" not in tracked:
            continue
        unseen = owners[key] - entries(read_blob(repo, remote, update(key))).keys()
        if unseen:
            candidates[key] = sorted(unseen)
    print("Records", len(evidence["records"]), "· excluded", sum(evidence["excluded"].values()))
    sources = pair_sources(owners, evidence)
    pairs = {}
    for left, right in combinations(sorted(sources), 2):
        key = left + "-" + right
        old = read_blob(repo, remote, update(key)) if update(key) in tracked else ""
        used = entries(old, pair=True)
        count = sum(k[:32] in sources[left] and k[32:] in sources[right] for k in used)
        if count < len(sources[left]) * len(sources[right]):
            pairs[key] = old
    options = credit_options(repo, remote, owners, evidence)
    if not candidates and not pairs and not options:
        print("No new mapped evidence. No publication.")
        return
    review = packet(repo, remote, evidence, roster, owners)
    review["credit_options"] = options
    if pairs:
        review["pair_sources"] = sources
        review["pair_updates"] = pairs
        review["decisions"] = json.loads(read_blob(repo, remote, DECISIONS) or "[]")
        print("Pairs to compare", len(pairs))
    session = Path(tempfile.mkdtemp(prefix="lesson-")).resolve()
    require(session_permissions(session, initialize=True), "Expected a private session directory")
    (session / "review.json").write_text(json.dumps(review, ensure_ascii=False, indent=2))
    state = dict(repo=str(repo), base=remote, number=n, evidence=evidence_digest(evidence))
    (session / "source.json").write_text(json.dumps(state))
    (session / "candidates.json").write_text(json.dumps(candidates))
    git(repo, "-c", "core.autocrlf=false", "worktree", "add", "--detach", str(session / "draft"), remote)
    print("Private session token", session.name)
    print("Eligible new records", sum(map(len, candidates.values())))
    return session


def changed(work):
    tracked = git(work, "diff", "--no-renames", "--name-only", "-z", "HEAD", "--")
    extra = git(work, "ls-files", "-z", "--others", "--exclude-standard")
    return set((tracked + extra).split("\0")) - {""}


def check(work, owners, roster, evidence):
    paths = changed(work)
    by_path = {update(k): k for k in owners}
    sources = pair_sources(owners, evidence)
    by_path.update({update(a + "-" + b): (a, b) for a, b in combinations(sorted(sources), 2)})
    options = credit_options(work, "HEAD", owners, evidence)
    by_path.update({f"{UPDATES}/{key}.reviews": key for key in options})
    require(paths <= by_path.keys(), "Unexpected edit. Use only mapped update files")
    require(not git(work, "diff", "--cached", "--name-only"), "Leave the draft index empty")
    names = sensitive_names(roster, evidence) if paths else set()
    blobs, added = {}, set()
    for path in sorted(paths):
        key = by_path[path]
        f = work / path
        require(f.is_file() and f.resolve() == f and not f.stat().st_mode & 0o111,
                "Use regular non-executable files only")
        text = f.read_bytes().decode("ascii")
        old = read_blob(work, "HEAD", path)
        require(text.startswith(old), "Preserve previous checks verbatim")
        if path.endswith(".reviews"):
            option = options[key]
            ledger = credits(text)
            require(len(ledger) == option["count"] + 1 and
                    ledger.get(option["token"]) in option["records"], "Unverified review evidence")
            added.add(option["token"])
            blobs[path] = text
            continue
        pair = isinstance(key, tuple)
        privacy(text, names, pair)
        checks = entries(text, pair)
        new = checks.keys() - entries(old, pair).keys()
        if pair:
            left, right = key
            stems = {Path(f["filename"]).stem.lower() for f in evidence["files"] if f.get("status") != "removed"}
            require(all(checks[k][1].split()[0] in stems for k in new), "Inspect a changed file stem")
            valid = all(k[:32] in sources[left] and k[32:] in sources[right]
                        and k[:32] != k[32:] for k in new)
        else:
            valid = new <= owners[key]
        require(new and valid and new.isdisjoint(added), "Missing or mismatched new evidence")
        added.update(new)
        blobs[path] = text
    return blobs, sorted(added)


def build_tree(work, remote, blobs):
    """Use a private temporary index and feed only checked bytes. Never stage the checkout."""
    with tempfile.TemporaryDirectory() as directory:
        env = dict(os.environ, GIT_INDEX_FILE=str(Path(directory) / "index"))
        command("git", "read-tree", remote, cwd=work, env=env)
        for path, text in blobs.items():
            oid = git(work, "hash-object", "-w", "--stdin", stdin=text)
            command("git", "update-index", "--add", "--cacheinfo", f"100644,{oid},{path}", cwd=work, env=env)
        return command("git", "write-tree", cwd=work, env=env).strip()


def verify_commit(repo, pushed, remote, blobs, watched):
    """Check the exact commit before pushing it to shared main."""
    raw = command("git", "cat-file", "commit", pushed, cwd=repo)
    headers, message = raw.split("\n\n", 1)
    signature = re.escape(f"{IDENTITY} <{EMAIL}>") + r" [0-9]+ [+-][0-9]{4}"
    match = re.fullmatch(
        r"tree [a-f0-9]+\nparent ([a-f0-9]+)\nauthor " + signature + r"\ncommitter " + signature,
        headers,
    )
    require(match and message == TITLE + "\n", "Unsafe commit provenance or commit metadata")
    parent = match[1]
    require(git(repo, "merge-base", parent, remote) == parent, "Unrelated commit base")
    require(not git(repo, "diff", "--name-only", parent, remote, "--", *watched),
            "Remote changed a reviewed file. Prepare again.")
    paths = set(git(repo, "diff", "--no-renames", "--name-only", "-z", parent, pushed).split("\0")) - {""}
    require(paths == blobs.keys(), "Unexpected commit files")
    for path, text in blobs.items():
        require(git(repo, "ls-tree", pushed, "--", path).startswith("100644 blob ")
                and read_blob(repo, pushed, path) == text, "Remote content differs from the audited draft")


def submit(repo, session, remote, owners, roster, evidence, audit=False):
    work = session / "draft"
    blobs, _ = check(work, owners, roster, evidence)
    if not blobs:
        print("No substantive updates. No push.")
        return
    base = git(work, "rev-parse", "HEAD")
    watched = [*blobs, ROSTER, DEFERRED]
    touched = {key for path in blobs for key in Path(path).stem.split("-")}
    if any("-" in Path(path).stem for path in blobs):
        watched.extend([DECISIONS, "skills/ascend-pr-review/scripts/plan.py"])
        watched.extend(update(key) for key in touched)
    for profile in roster.values():
        if profile["id"] in touched:
            profile_path = f"skills/{profile['name']}/SKILL.md"
            require(git(repo, "ls-tree", remote, "--", profile_path), "Missing target skill")
            watched.append(profile_path)
    seal = hashlib.sha256(json.dumps(blobs, sort_keys=True).encode()).hexdigest()
    stamp = session / "audit"
    if not audit:
        require(stamp.exists() and stamp.read_text() == seal, "Run the privacy audit on these exact edits first")
        if all(read_blob(repo, remote, path) == text for path, text in blobs.items()):
            print("Audited updates already present on shared main.")
            return
    require(git(repo, "merge-base", base, remote) == base
            and not git(repo, "diff", "--name-only", base, remote, "--", *watched),
            "Remote changed a reviewed file. Preserve this draft, prepare again and reconcile.")
    if audit:
        stamp.write_text(seal)
        print("Privacy checks passed for", len(blobs), "files.")
        return
    tree = build_tree(work, remote, blobs)
    env = dict(os.environ, GIT_AUTHOR_NAME=IDENTITY, GIT_AUTHOR_EMAIL=EMAIL,
               GIT_COMMITTER_NAME=IDENTITY, GIT_COMMITTER_EMAIL=EMAIL)
    commit = command("git", "commit-tree", tree, "-p", remote, "-m", TITLE, cwd=work, env=env).strip()
    verify_commit(repo, commit, remote, blobs, watched)
    require(git(repo, "ls-remote", "origin", "refs/heads/main") == f"{remote}\trefs/heads/main",
            "Shared main moved. Retry from the same session.")
    push_main(repo, commit)
    git(repo, "fetch", "--no-tags", "origin", "refs/heads/main:refs/remotes/origin/main")
    require(git(repo, "merge-base", commit, "refs/remotes/origin/main") == commit,
            "Could not verify the commit on shared main")
    print("Pushed audited updates to shared main", commit[:12])


def publish(session, audit=False):
    state = json.loads((session / "source.json").read_text())
    repo = Path(state["repo"]).resolve()
    n = state["number"]
    require(re.fullmatch("[1-9][0-9]*", n), "Invalid PR number")
    remote = latest(repo)
    work = session / "draft"
    require(
        work.resolve() == work
        and Path(git(work, "rev-parse", "--show-toplevel")).resolve() == work
        and git(work, "rev-parse", "HEAD") == state["base"]
        and git(work, "rev-parse", "--path-format=absolute", "--git-common-dir")
        == git(repo, "rev-parse", "--path-format=absolute", "--git-common-dir"),
        "Expected the original detached draft worktree",
    )
    evidence = collect(n)
    require(state["evidence"] == evidence_digest(evidence),
            "Upstream review changed. Prepare again against the new evidence.")
    roster = json.loads(git(repo, "show", remote + ":" + ROSTER))
    submit(repo, session, remote, targets(evidence, roster), roster, evidence, audit)


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise Stop("Invalid arguments. See help for the accepted commands.")


def main():
    parser = Parser(description=__doc__, prog="lessons.py")
    sub = parser.add_subparsers(dest="action", required=True)
    first = sub.add_parser("prepare")
    first.add_argument("pr")
    first.add_argument(
        "--repo",
        type=Path,
        default=Path(os.getenv("ASCEND_SKILLS_REPO") or Path(__file__).resolve().parents[3]),
    )
    for action in ("audit", "publish"):
        last = sub.add_parser(action)
        last.add_argument("session")
    args = parser.parse_args()
    if args.action == "prepare":
        m = ISSUE.fullmatch(args.pr)
        require(m, "Pass an upstream PR number or full upstream PR URL")
        prepare(args.repo.expanduser().resolve(), m.group(1))
    else:
        require(re.fullmatch(r"lesson-[a-z0-9_]{8}", args.session), "Use the private session token")
        session = Path(tempfile.gettempdir()).resolve() / args.session
        require(session.resolve() == session and session_permissions(session),
                "Expected a private session directory")
        publish(session, audit=args.action == "audit")


if __name__ == "__main__":
    try:
        main()
    except Stop as exc:
        sys.exit(f"Stopped. {exc}")
    except Exception:
        sys.exit("Stopped. Check the private session, tool access and source data. No details disclosed.")
