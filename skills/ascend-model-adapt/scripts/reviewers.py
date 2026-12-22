"""Suggest local review skills from a vllm-ascend base branch. No network or GitHub actions."""

import argparse
from fnmatch import fnmatchcase
import json
import os
from pathlib import Path
import subprocess

ROSTER = Path(__file__).resolve().parent.parent / "references" / "reviewers.json"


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


def paths(root, base, head):
    fork = git(root, "merge-base", base, head or "HEAD").strip()
    changed = git(root, "diff", "--no-ext-diff", "--no-textconv", "--name-only", "-z",
                  fork, *([head] if head else []), "--")
    if not head:
        changed += git(root, "ls-files", "-z", "--others", "--exclude-standard")
    return sorted(set(changed.split("\x00")) - {""})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd(), help="Ascend root")
    parser.add_argument("--base", required=True, help="local target ref or SHA, e.g. upstream/main")
    parser.add_argument("--head", help="review only this commit instead of HEAD plus worktree")
    parser.add_argument("--author", default="", help="PR author's GitHub handle to exclude")
    parser.add_argument("files", nargs="*", help="optional explicit repository-relative paths")
    args = parser.parse_args()
    if args.files and args.head:
        parser.error("Pass explicit paths or --head, not both.")
    roster = json.loads(ROSTER.read_text(encoding="utf-8"))
    try:
        def ref(s):
            return git(args.repo, "rev-parse", "--verify", "--end-of-options",
                       s + "^{commit}").strip()
        base = ref(args.base)
        head = ref(args.head) if args.head else None
        policy = list(rules(git(args.repo, "show", base + ":.github/CODEOWNERS")))
        names = args.files or paths(args.repo, base, head)
    except subprocess.CalledProcessError as exc:
        parser.error(exc.stderr.decode(errors="replace").strip() or "Base or merge base unavailable.")
    print("Base", base, "| Advisory path routing only. Verify the live gate separately.")
    if not names:
        print("No changed paths found.")
    for value in names:
        path = Path(value)
        if path.is_absolute() or ".." in path.parts:
            parser.error("Pass paths relative to the repository root.")
        owners, skipped = resolve(path.as_posix(), policy)
        eligible = [x for x in owners if x[1:].lower() != args.author.lstrip("@").lower()]
        print(path.as_posix())
        if not eligible:
            print("  " + ("SKIP" if skipped else "Sole author" if owners else "No matching owner"))
        for login in eligible:
            info = roster.get(login[1:].lower())
            print(" ", login.lstrip("@"), "→", "$" + info["name"] if info else "No local profile")
    print("One matching owner can cover a file. Check outstanding change requests separately.")


if __name__ == "__main__":
    main()
