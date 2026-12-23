"""Plan one private code review from an Ascend checkout. No GitHub writes."""

import argparse
from fnmatch import fnmatchcase
import json
from pathlib import Path
import re
import runpy
import subprocess
import sys

PROJECT = "vllm-project/vllm-ascend"
SKILLS = Path(__file__).resolve().parents[2]
ROUTER = SKILLS / "ascend-model-adapt/scripts/reviewers.py"
DECISIONS = Path(__file__).resolve().parents[1] / "references/decisions.json"
EXCLUDED = (".github/", "docs/", "release_notes/", ".buildkite/", ".gitlab/")
CONFIG = {"mkdocs.yml", "codecov.yml", ".pre-commit-config.yaml"}


def in_scope(path):
    return (path not in CONFIG and not path.startswith(EXCLUDED)
            and not path.lower().endswith((".md", ".mdx", ".rst", ".adoc")))


def snapshot(pr):
    match = re.fullmatch(rf"(?:https://github\.com/{PROJECT}/pull/)?([1-9]\d*)/?", pr)
    if not match:
        sys.exit("Supply an Ascend PR number or its full GitHub URL.")
    number = match[1]
    data = json.loads(subprocess.run(
        ["gh", "api", "--hostname", "github.com", f"repos/{PROJECT}/pulls/{number}"],
        capture_output=True, check=True,
    ).stdout)
    if data["state"] != "open":
        sys.exit("The PR is no longer open.")
    base, head = data["base"]["sha"], data["head"]["sha"]
    if not all(re.fullmatch("[0-9a-f]{40}", sha) for sha in (base, head)):
        raise ValueError
    return number, base, head, data["user"]["login"].lower()


def base_codeowners(base):
    try:
        result = subprocess.run(
            ["gh", "api", "--hostname", "github.com", "-H", "Accept: application/vnd.github.raw+json",
             f"repos/{PROJECT}/contents/.github/CODEOWNERS?ref={base}"],
            capture_output=True, check=True, timeout=30,
        )
    except (OSError, subprocess.SubprocessError):
        sys.exit("Review unavailable. Could not read CODEOWNERS from the pinned GitHub base.")
    return result.stdout.decode("utf-8-sig")


def learned_decisions(jobs, files, skills=SKILLS):
    updates = skills / "learn-lessons/references/updates"
    stems = {Path(path).stem.lower() for path in files}
    hints = {}
    learner = None
    for path in sorted(updates.glob("*-*.md")):
        pair = path.stem.split("-")
        if len(pair) != 2 or not set(pair) <= jobs.keys():
            continue
        if learner is None:
            learner = runpy.run_path(str(skills / "learn-lessons/scripts/lessons.py"))
        text = path.read_text(encoding="ascii")
        for fields in learner["entries"](text, pair=True).values():
            trigger, inspect, failure, repair, _, control, _, _ = fields
            stem = inspect.split()[0]
            if stem in stems:
                hints[path.stem, stem, trigger] = f"{trigger} {failure} {repair} {control}"
    return list(hints.values())


def precedents(jobs, files):
    # Ownership can span two sides of a boundary or change between revisions.
    return learned_decisions(jobs, files) + [
        case["advice"] for case in json.loads(DECISIONS.read_text())
        if case.get("exact") in files or (
            set(case["pair"]).issubset(jobs)
            and any(fnmatchcase(path, pattern) for path in files for pattern in case["paths"])
        )
    ]


DEFAULT_REVIEWER_IDS = {
    "f515e64ce948bb4c", "cac8aa4cf69b86de", "a2923ca06272a856",
    "596260f8f066a38c", "8bf3ce5d8e260637", "b2d620c794868403",
}


def requested_reviewers(number):
    try:
        result = subprocess.run(
            ["gh", "api", "--hostname", "github.com", "--paginate", "--slurp",
             f"repos/{PROJECT}/pulls/{number}/requested_reviewers?per_page=100"],
            capture_output=True, check=True, timeout=30,
        )
        pages = json.loads(result.stdout)
        return {user["login"].lower() for page in pages for user in page["users"]}
    except (OSError, ValueError, KeyError, TypeError, AttributeError, subprocess.SubprocessError):
        return set()


def route(paths, policy, author, router, roster, load_reviewers=None):
    names = set(roster) | {author} | {u[1:].lower() for _, _, users in policy for u in users}
    profiles = {
        login: role["id"] for login, role in roster.items()
        if role.get("name") == login + "-pr-review"
        and re.fullmatch("[a-f0-9]{16}", role.get("id", ""))
        and (SKILLS / role["name"] / "SKILL.md").is_file()
    }
    files, jobs, unassigned = [], {}, []
    excluded = private = 0
    supplemental = source = None
    for path in paths:
        if not in_scope(path):
            excluded += 1
            continue
        if router["PRIVATE"]["contains_identity"](path, names):
            private += 1
            continue
        index = len(files)
        files.append(path)
        users, _ = router["resolve"](path, policy)
        roles = {profiles[u[1:].lower()] for u in users if u[1:].lower() in profiles}
        if not roles:
            if supplemental is None:
                requested = load_reviewers() if load_reviewers else set()
                supplemental = {profiles[login] for login in requested & profiles.keys()}
                source = "github" if supplemental else "defaults"
                if not supplemental:
                    supplemental = DEFAULT_REVIEWER_IDS & set(profiles.values())
            roles = supplemental
        if not roles:
            unassigned.append(index)
        for key in sorted(roles):
            jobs.setdefault(key, []).append(index)
    # Keep conflict guidance for assignments the coordinator will cover.
    hints = precedents(jobs, files)
    coordinator = set()
    for key in router["deferred"]():
        coordinator.update(jobs.pop(key, ()))
    plan = dict(files=files, jobs=jobs, coordinator=sorted(coordinator), unassigned=unassigned,
                excluded=excluded, private=private)
    if source is not None:
        plan["reviewer_source"] = source
    if hints:
        if router["PRIVATE"]["contains_identity"](" ".join(hints), names):
            raise ValueError
        plan["precedents"] = hints
    return plan


def compact(brief):
    # The shared review prompt covers process and output. Preserve the specialist's
    # decisions, examples and any additional checks appended by the learner.
    return re.sub(r"^## (?:Review this revision|Return the review)\n.*?(?=^##+ |\Z)",
                  "", brief, flags=re.M | re.S).strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__, prog="plan.py")
    parser.add_argument("pr", nargs="?")
    parser.add_argument("--check", nargs=2, metavar=("BASE", "HEAD"))
    parser.add_argument("--brief", metavar="ROLE")
    args = parser.parse_args()
    if args.brief is not None and (args.pr or args.check):
        parser.error("Use --brief separately.")
    if args.brief is None:
        number, base, head, author = snapshot(args.pr or "")
        if args.check:
            if args.check != [base, head]:
                sys.exit("PR changed. Refresh the review before continuing.")
            print("Revision current.")
            return
    if not ROUTER.is_file():
        sys.exit("Install ascend-model-adapt alongside this skill.")
    router = runpy.run_path(str(ROUTER))
    roster = json.loads(router["ROSTER"].read_text())
    if args.brief is not None:
        print(compact(router["brief"](args.brief, roster)))
        return
    git = router["git"]
    root = Path.cwd()
    if git(root, "rev-parse", "--show-prefix").strip():
        sys.exit("Run from the Ascend checkout root.")
    try:
        fork = git(root, "merge-base", base, head).strip()
    except subprocess.CalledProcessError:
        git(root, "fetch", "--quiet", "--no-tags", "--no-write-fetch-head", "--no-recurse-submodules",
            f"https://github.com/{PROJECT}.git", base, f"refs/pull/{number}/head")
        fork = git(root, "merge-base", base, head).strip()
    policy = list(router["rules"](base_codeowners(base)))
    paths = router["paths"](root, base, head)
    plan = route(paths, policy, author, router, roster, lambda: requested_reviewers(number))
    print(json.dumps(dict(base=base, head=head, fork=fork, **plan), separators=(",", ":")))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, IndexError, StopIteration, TypeError, subprocess.CalledProcessError):
        sys.exit("Review unavailable. Check GitHub access, the Ascend checkout and installed skills privately.")
