"""Suggest local review skills from a vllm-ascend base branch. No network or GitHub actions."""

import argparse
from fnmatch import fnmatchcase
import json
import os
from pathlib import Path
import re
import runpy
import subprocess

PRIVATE = runpy.run_path(str(Path(__file__).with_name("privacy.py")))

ROSTER = Path(__file__).resolve().parent.parent / "references" / "reviewers.json"


def deferred(directory=ROSTER.parents[2]):
    pending = set(json.loads((directory / "ascend-model-adapt/references/deferred.json").read_text()))
    folder = directory / "learn-lessons"
    if not (folder / "scripts/lessons.py").is_file():
        return pending
    learner = None
    for key in sorted(pending):
        path = folder / "references/updates" / (key + ".reviews")
        if path.is_file() and not path.is_symlink():
            if learner is None:
                learner = runpy.run_path(str(folder / "scripts/lessons.py"))
            try:
                if len(learner["credits"](path.read_text(encoding="ascii"))) >= learner["THRESHOLD"]:
                    pending.remove(key)
            except (ValueError, OSError):
                continue  # An invalid ledger must never enable a job.
    return pending


def git(root, *args):
    return subprocess.run(
        ["git", "-C", str(root), *args],
        check=True,
        env={**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_TERMINAL_PROMPT": "0"},
        capture_output=True,
    ).stdout.decode("utf-8", "surrogateescape")


def rules(text):
    """Interpret the active rules and the project's pending and skip comments."""
    lines = [s.strip() for s in text.splitlines()]
    for index, line in enumerate(lines):
        if not line:
            continue
        status, parts = "active", line.split()
        if line.startswith("#"):
            comment = line[1:].lstrip()
            if comment.startswith("SKIP(owner):"):
                parts, status = [comment.partition(":")[2].strip()], "skip"
            elif comment.startswith("TODO(owner):"):
                status = "pending"
                parts = comment.partition(":")[2].split()[:1]
                following = lines[index + 1] if index + 1 < len(lines) else ""
                if following.startswith("# /"):
                    parts.extend(following[2:].split()[1:])
            else:
                continue
        if parts:
            yield status, parts[0].strip("/"), [x for x in parts[1:] if x.startswith("@")]


def matches(pattern, path):
    if "*" not in pattern:
        return path == pattern or path.startswith(pattern + "/")
    parts, tokens = path.split("/"), pattern.split("/")
    return len(parts) == len(tokens) and all(fnmatchcase(p, g) for p, g in zip(parts, tokens))


def resolve(path, policy):
    names, skip = [], False
    for status, pattern, handles in policy:
        if not matches(pattern, path):
            continue
        if status == "skip":
            names, skip = [], True
        elif status == "active" and handles:
            names += handles
            skip = False
        elif status == "pending" and not names and not skip:
            names = handles.copy()
    return list(dict.fromkeys(names)), skip


def paths(root, base, head, *, fork=None):
    if fork is None:
        fork = git(root, "merge-base", base, head or "HEAD").strip()
    changed = git(root, "diff", "--no-ext-diff", "--no-textconv", "--no-renames", "--name-only", "-z",
                  fork, *([head] if head else []), "--")
    if not head:
        changed += git(root, "ls-files", "-z", "--others", "--exclude-standard")
    return sorted(set(changed.split("\x00")) - {""})


def brief(key, roster, directory=ROSTER.parents[2]):
    """Read the selected instructions locally without printing a routing name or file path."""
    if not re.fullmatch("[0-9a-f]{16}", key):
        raise ValueError
    login, profile = next((u, r) for u, r in roster.items() if r["id"] == key)
    if not re.fullmatch("[a-z0-9-]+", login) or profile["name"] != login + "-pr-review":
        raise ValueError
    folder = directory / profile["name"]
    text = (folder / "SKILL.md").read_text(encoding="utf-8").split("\n---\n", 1)[1].strip()
    # Replace local links with plain labels. The base checkout supplies live owner policy.
    text = re.sub(r"\[([^\]]+)\]\(references/[^)]+\)", r"\1", text)
    text = re.sub(r"Before deciding, read [^\n]+", "Use the applicable updates below if any.", text)
    text = re.sub(r"If the current path needs another concrete case, [^\n]+\n\n", "", text)
    text = text.replace("Check the component scope for boundaries.", "Verify the component boundaries.")
    text = text.replace("allows the posting protocol", "allows a separate checked comment review "
                        "using scripts/review.py from the skills checkout")
    updates = directory / "learn-lessons/references/updates" / (key + ".md")
    if updates.is_file():
        latest = re.sub(r"^### Check [0-9a-f]{32}$", "### Additional check",
                        updates.read_text(encoding="ascii"), flags=re.M)
        text += "\n\n" + latest.strip()
    if PRIVATE["contains_identity"](text, roster):
        raise ValueError
    return text


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd(), help="Ascend root")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--brief", help="Read a local role by its opaque routing code")
    mode.add_argument("--base", help="local target ref or SHA, e.g. upstream/main")
    parser.add_argument("--head", help="review only this commit instead of HEAD plus worktree")
    parser.add_argument("--author", default=os.getenv("ASCEND_PR_AUTHOR", ""), help=argparse.SUPPRESS)
    parser.add_argument("files", nargs="*", help="optional explicit repository-relative paths")
    args = parser.parse_args()
    if args.files and args.head:
        parser.error("Pass explicit paths or --head, not both.")
    roster = json.loads(ROSTER.read_text(encoding="utf-8"))
    if args.brief is not None:
        try:
            print(brief(args.brief, roster))
        except (OSError, KeyError, ValueError, StopIteration, IndexError):
            parser.error("No safe local instructions found. Check the selected installation.")
        return
    try:
        def ref(s):
            return git(args.repo, "rev-parse", "--verify", "--end-of-options",
                       s + "^{commit}").strip()
        base = ref(args.base)
        head = ref(args.head) if args.head else None
        policy = list(rules(git(args.repo, "show", base + ":.github/CODEOWNERS")))
        names = args.files or paths(args.repo, base, head)
    except (OSError, subprocess.CalledProcessError):
        parser.error("Check the local checkout and base ref privately.")
    print("Base", base, "| Advisory path routing only. Verify the live gate separately.")
    if not names:
        print("No changed paths found.")
    protected = set(roster) | {x.lstrip("@").lower() for _, _, owners in policy for x in owners}
    pending = deferred()
    descriptions = {}
    for index, value in enumerate(names, start=1):
        path = Path(value)
        if path.is_absolute() or ".." in path.parts:
            parser.error("Pass paths relative to the repository root.")
        owners, skipped = resolve(path.as_posix(), policy)
        eligible = [x for x in owners if x[1:].lower() != args.author.lstrip("@").lower()]
        print("Changed file", index, "·", "private path" if
              PRIVATE["contains_identity"](value, protected) else path.as_posix())
        if not eligible:
            print("  " + ("SKIP" if skipped else "Sole author" if owners else "No matching owner"))
        for login in eligible:
            info = roster.get(login[1:].lower())
            if not info or not re.fullmatch("[a-f0-9]{16}", info["id"]):
                print("  No local profile")
                continue
            key = info["id"]
            if key in pending:
                print("  Coordinator coverage")
                continue
            if key not in descriptions:
                try:
                    descriptions[key] = brief(key, roster).splitlines()[0].removeprefix("# Review ")
                except (OSError, KeyError, ValueError, StopIteration, IndexError):
                    descriptions[key] = "Install the matching profile to read its checks"
            print("  Role", key, "·", descriptions[key])
    print("One matching owner can cover a file. Check outstanding change requests separately.")


if __name__ == "__main__":
    main()
