"""Collect public review evidence, then propose only the reviewed lesson edits."""

import argparse
import base64
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

UPSTREAM = "vllm-project/vllm-ascend"
TARGET = "do420/vllm-ascend-skills"
ROSTER = "skills/ascend-model-adapt/references/reviewers.json"
URL = "https://github.com/" + UPSTREAM + "/pull/"
ISSUE = re.compile(r"(?:%s)?([1-9][0-9]*)/?" % re.escape(URL))
PROFILE = re.compile(r"[a-z0-9][a-z0-9-]*-pr-review")
LESSONS = "references/lessons.md"


def require(value, message):
    if not value:
        raise ValueError(message)


def command(*args, cwd=None, stdin=None):
    p = subprocess.run(args, cwd=cwd, input=stdin, capture_output=True, text=True)
    if p.returncode:
        raise ValueError(p.stderr.strip() or p.stdout.strip() or f"{args[0]} failed")
    return p.stdout


def git(repo, *args, stdin=None):
    return command("git", *args, cwd=repo, stdin=stdin).rstrip("\n")


def api(path, pages=False, create=None):
    args = ["gh", "api", "--hostname", "github.com", "repos/" + path]
    if create:
        require(path == TARGET + "/pulls", "Writes are limited to the skills repository")
        args += ["--method", "POST", "--input", "-"]
    if pages:
        args += ["--paginate", "--slurp"]
    data = json.loads(command(*args, stdin=json.dumps(create) if create else None))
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
    return owners | {s.lower() for s in re.findall(r"\[@([\w-]+)\]", active)}


def collect(n):
    prefix = f"{UPSTREAM}/pulls/{n}"
    p = api(prefix)
    require(p["merged_at"] and p["html_url"] == URL + n, "Expected a merged upstream PR")
    author = (p["user"] or {}).get("login", "").lower()
    eligible = roles()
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
            parent = row.get("pull_request_review_id")
            auto = (
                account.get("type") != "User"
                or login in {"vllm-ascend-ci", "coderabbitai", "copilot-pull-request-reviewer"}
                or login.endswith("[bot]")
                or any(x in body.lower() for x in ("<!-- release-note-review-bot", "<!-- ai-review-"))
                or parent in bot_reviews
            )
            if auto and kind == "review":
                bot_reviews.add(row["id"])
            if auto or login == author or login not in eligible:
                exclusions[
                    "automation_or_unknown" if auto else "author" if login == author else "unlisted"
                ] += 1
                continue
            timestamp = row.get("submitted_at") or row.get("created_at")
            state = row.get("state")
            reason = None
            if state in {"DISMISSED", "PENDING"}:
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
        excluded=dict(exclusions),
        records=sorted(events, key=lambda e: e["time"] or ""),
        files=files,
    )


def targets(evidence, roster):
    result = {}
    dismissed = {e["id"] for e in evidence["records"] if e["state"] == "DISMISSED"}
    for event in evidence["records"]:
        login = event["login"]
        if event["skip"] or event.get("pull_request_review_id") in dismissed or login not in roster:
            continue
        name = roster[login]["name"]
        require(name == login + "-pr-review" and PROFILE.fullmatch(name), "Unexpected skill mapping")
        link = event["url"]
        require(link.startswith(evidence["source"] + "#"), "Unexpected source link")
        result.setdefault(name, set()).add(link)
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
            "Expected a single origin and push URL for github.com/" + TARGET,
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
        f"Local HEAD {local[:12]} vs {TARGET}/main {remote[:12]} · {status} "
        f"· {a} local only · {b} remote only · uncommitted edits {dirty}",
        flush=True,
    )
    return remote


def citations_in(text):
    """Compare whole GitHub anchors. A shorter ID can be a prefix of another ID."""
    exact = re.escape(URL) + r"[0-9]+#(?:discussion_r|issuecomment-|pullrequestreview-)[0-9]+(?![\w-])"
    return set(re.findall(exact, text))


def prepare(repo, n):
    remote = latest(repo)
    evidence = collect(n)
    roster = json.loads(git(repo, "show", remote + ":" + ROSTER))
    owners = targets(evidence, roster)
    session = Path(tempfile.mkdtemp(prefix=f"ascend-lessons-{n}-")).resolve()
    (session / "review.json").write_text(json.dumps(evidence, indent=2, ensure_ascii=False))
    print("Private evidence", session / "review.json")
    print("Eligible records", len(evidence["records"]), "· excluded", evidence["excluded"])
    tracked = set(git(repo, "ls-tree", "-r", "--name-only", remote).splitlines())
    for name in list(owners):
        path = f"skills/{name}/{LESSONS}"
        if f"skills/{name}/SKILL.md" not in tracked:
            print("Missing remote profile, skipping", name)
            del owners[name]
            continue
        if path in tracked:
            known = git(repo, "show", remote + ":" + path)
            if owners[name] <= citations_in(known):
                del owners[name]
    if not owners:
        print("No new mapped owner evidence. No publication.")
        return
    (session / "source.json").write_text(json.dumps(dict(repo=str(repo), base=remote, number=n)))
    git(repo, "worktree", "add", "--detach", str(session / "draft"), remote)
    print("Session", session)
    print("Edit only in", session / "draft")
    for skill, links in sorted(owners.items()):
        print(skill, len(links), "candidate messages")
    return session


def changed(work):
    tracked = git(work, "diff", "--name-only", "-z", "HEAD", "--")
    extra = git(work, "ls-files", "-z", "--others", "--exclude-standard")
    return set((tracked + extra).split("\0")) - {""}


def check(work, owners):
    paths = changed(work)
    skills = set()
    for path in paths:
        parts = path.split("/", 2)
        require(
            len(parts) == 3
            and parts[0] == "skills"
            and parts[1] in owners
            and parts[2] in ("SKILL.md", LESSONS),
            f"Unexpected edit {path}",
        )
        f = work / path
        require(f.is_file() and f.resolve() == f, f"Use a regular file {path}")
        skills.add(parts[1])
    citations = []
    tracked = set(git(work, "ls-tree", "-r", "--name-only", "-z", "HEAD").split("\0"))
    for name in sorted(skills):
        doc, notes = (f"skills/{name}/{filename}" for filename in ("SKILL.md", LESSONS))
        require({doc, notes} <= paths, f"Update both the skill and its evidence for {name}")
        before = git(work, "show", "HEAD:" + doc)
        after = (work / doc).read_text()
        require(
            before.split("\n---\n", 1)[0] == after.split("\n---\n", 1)[0]
            and before.strip() != after.strip()
            and f"]({LESSONS})" in after,
            f"Preserve metadata, link the evidence and update a rule for {name}",
        )
        old = git(work, "show", "HEAD:" + notes) if notes in tracked else ""
        new = (work / notes).read_text()
        require(new.startswith(old), "Keep previous lesson evidence intact")
        added = citations_in(new[len(old):]) - citations_in(old)
        require(added and added <= owners[name], f"Missing new evidence from this reviewer for {name}")
        citations += sorted(added)
    return sorted(paths), sorted(skills), citations


def destination(fork):
    if not fork:
        return "do420", "origin"
    login = json.loads(command("gh", "api", "--hostname", "github.com", "user"))["login"]
    require(re.fullmatch(r"[A-Za-z0-9-]+", login), "Invalid GitHub login")
    slug = login + "/" + TARGET.split("/")[1]
    info = api(slug)
    require(
        info.get("fork")
        and info["parent"]["full_name"].lower() == TARGET
        and info["full_name"].lower() == slug.lower()
        and info["permissions"]["push"],
        "Expected a writable fork of " + TARGET,
    )
    return login, f"https://github.com/{slug}.git"


def submit(repo, session, remote, n, owners, fork=False):
    work = session / "draft"
    paths, names, urls = check(work, owners)
    if not paths:
        print("No substantive updates. No publication.")
        return
    git(work, "add", "--", *paths)
    git(work, "diff", "--cached", "--check")
    for path in paths:
        diff = git(work, "diff", "--cached", "--no-textconv", "--no-ext-diff", "-U0", "--", path)
        for line in diff.splitlines():
            if not line.startswith("+") or line.startswith("+++ b/"):
                continue
            require(not re.search(r"@[\w-]|#\d", line), "Remove account tags and issue shorthand")
            if path.endswith("SKILL.md"):
                require("github.com/" not in line.lower(), "Keep source URLs in evidence files")

    require(
        git(work, "diff", "--cached", "--name-only", "-z").split("\0")[:-1] == paths,
        "Index contains unexpected paths",
    )
    base = git(work, "rev-parse", "HEAD")
    if base != remote:
        touched = set(git(work, "diff", "--name-only", "-z", base, remote).split("\0"))
        require(
            not touched.intersection(paths + [ROSTER]),
            "Remote changed a reviewed file. Preserve this draft, prepare again and reconcile.",
        )
        patch = git(work, "diff", "--cached", "--binary", "--no-ext-diff", "--no-textconv") + "\n"
        fresh = Path(tempfile.mkdtemp(dir=session, prefix="latest-"))
        git(repo, "worktree", "add", "--detach", str(fresh), remote)
        git(fresh, "apply", "--index", "-", stdin=patch)
        require(check(fresh, owners) == (paths, names, urls), "Remote changed the proposed edits")
        work = fresh
    modes = git(work, "diff", "--cached", "--summary").splitlines()
    require(
        all(line.strip().startswith("create mode 100644 ") for line in modes), "Unexpected file mode change"
    )
    tree = git(work, "write-tree")
    title = f"Learn reviewer checks from Ascend PR {n}"
    key = hashlib.sha256("\n".join(urls).encode()).hexdigest()[:12]
    branch = f"learn/ascend-{n}-{key}"
    ref = "refs/heads/" + branch
    login, push_to = destination(fork)
    head = f"{login}:{branch}" if fork else branch
    existing = api(f"{TARGET}/pulls?state=all&base=main&head={login}%3Alearn%2Fascend-{n}-{key}")
    verify_origin(repo)
    live = git(repo, "ls-remote", push_to, ref)
    if existing and not live:
        print("Earlier proposal, branch no longer available. Inspect before retrying.", existing[0]["html_url"])
        return
    if live:
        git(repo, "fetch", "--no-tags", push_to, ref)
        pushed = git(repo, "rev-parse", "FETCH_HEAD")
        parents = git(repo, "show", "-s", "--format=%P", pushed).split()
        require(len(parents) == 1, "A lesson branch must have a single parent")
        parent = parents[0]
        require(git(repo, "merge-base", parent, remote) == parent, "Lesson branch has an unrelated base")
        previous = set(git(repo, "diff", "--no-renames", "--name-only", "-z", parent, pushed).split("\0")) - {""}
        require(
            previous == set(paths)
            and not git(repo, "diff", "--name-only", parent, remote, "--", *paths, ROSTER)
            and not git(repo, "diff", "--name-only", pushed, tree, "--", *paths),
            "A remote branch has different edits. Inspect before retrying.",
        )
    else:
        commit = git(work, "commit-tree", tree, "-p", remote, "-m", title)
        git(repo, "push", "--no-follow-tags", push_to, f"{commit}:{ref}")
    if existing:
        print("Existing proposal", existing[0]["state"], existing[0]["html_url"])
        return
    body = (
        f"Ascend PR {n} informed updates to {len(names)} reviewer skill(s). "
        "Each change pairs a decision rule with evidence and a counterexample. "
        "Review the trigger, scope and test results in the changed files."
    )
    created = api(TARGET + "/pulls", create=dict(head=head, base="main", title=title, body=body))
    print("Opened", created["html_url"])


def publish(session, fork=False):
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
    prior = json.loads((session / "review.json").read_text())
    require(prior == evidence, "Upstream review changed. Prepare again against the new evidence.")
    roster = json.loads(git(repo, "show", remote + ":" + ROSTER))
    submit(repo, session, remote, n, targets(evidence, roster), fork)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    first = sub.add_parser("prepare")
    first.add_argument("pr")
    first.add_argument(
        "--repo",
        type=Path,
        default=Path(os.getenv("ASCEND_SKILLS_REPO") or Path(__file__).resolve().parents[3]),
    )
    last = sub.add_parser("publish")
    last.add_argument("session", type=Path)
    last.add_argument("--fork", action="store_true", help="Use the authenticated user’s existing fork")
    args = parser.parse_args()
    if args.action == "prepare":
        m = ISSUE.fullmatch(args.pr)
        require(m, "Pass an upstream PR number or full vllm-project/vllm-ascend PR URL")
        prepare(args.repo.expanduser().resolve(), m.group(1))
    else:
        publish(args.session.expanduser().resolve(), args.fork)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, IndexError) as exc:
        sys.exit(f"Stopped: {exc}")
