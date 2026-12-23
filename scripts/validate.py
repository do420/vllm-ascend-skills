"""Offline directory, links, naming, evidence and ownership consistency checks."""
import argparse
import json
from pathlib import Path
import re
import runpy
import subprocess

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
MODEL = SKILLS / "ascend-model-adapt"


def check(repo=None):
    data = json.loads((ROOT / "owners.json").read_text())
    roster = json.loads((MODEL / "references/reviewers.json").read_text())
    assert set(roster) == {u.lower() for u in data["people"]}, "Regenerate reviewer mapping"
    ids = set()
    for login, role in roster.items():
        assert set(role) == {"name", "id"} and role["name"] == login + "-pr-review"
        assert re.fullmatch("[a-f0-9]{16}", role["id"]) and role["id"] not in ids
        ids.add(role["id"])
    private = runpy.run_path(str(MODEL / "scripts/privacy.py"))
    planner = runpy.run_path(str(SKILLS / "ascend-pr-review/scripts/plan.py"))
    overrides = [key for keys in planner["REVIEW_MODELS"].values() for key in keys]
    assert len(overrides) == len(set(overrides)) and set(overrides) <= ids
    assert planner["ALWAYS_REVIEW_IDS"] <= planner["REVIEW_MODELS"]["gpt-6.3-astra"]
    learning = runpy.run_path(str(SKILLS / "learn-lessons/scripts/lessons.py"))
    pending = json.loads((MODEL / "references/deferred.json").read_text())
    assert pending == sorted(set(pending)) and set(pending) <= ids
    for item in (SKILLS / "learn-lessons/references/updates").glob("*"):
        keys = item.stem.split("-")
        assert len(keys) in (1, 2) and keys == sorted(set(keys)) and set(keys) <= ids
        assert not item.is_symlink()
        if item.suffix == ".reviews":
            assert item.stem in pending and learning["credits"](item.read_text(encoding="ascii"))
            continue
        assert item.suffix == ".md"
        learning["privacy"](item.read_text(), set(roster), pair=len(keys) == 2)
    probes = 0
    expanded = 0
    dirs = {f.parent.name for f in SKILLS.glob("*/SKILL.md")}
    reviewers = {v["name"] for v in roster.values()}
    assert dirs == reviewers | {"learn-lessons", "ascend-model-adapt", "ascend-pr-review"}
    examples = set()
    for name in sorted(dirs):
        folder = SKILLS / name
        text = (folder / "SKILL.md").read_text()
        assert re.fullmatch("[a-z0-9][a-z0-9-]{0,63}", name) and "--" not in name
        assert text.startswith("---\nname: " + name + "\ndescription: ") and "\n---\n" in text
        assert "$" + name in (folder / "agents/openai.yaml").read_text()
        if name in reviewers:
            assert "## When I would let this through" in text
            role = roster[name[:-len("-pr-review")]]
            assert "../learn-lessons/references/updates/" + role["id"] + ".md" in text
            assert "## Review this revision" in text and "Never reveal identities" in text
            body = re.sub(r"\]\(references/[^)]+\)", "]", text.split("---\n", 2)[-1])
            assert not private["contains_identity"](body, roster), "Remove personal references"
            counts = [int(n or bool(one)) for n, one in re.findall(
                r"^### .* · (?:repeated on at least (\d+) PRs|(one) observed case|code-derived check)$",
                text, re.M)]
            assert counts == sorted(counts, reverse=True), name
            assert text.count("**Try this**") == text.count("**When to stop**") == len(counts), name
            expanded += bool(counts)
            probes += len(counts)
            assert len(re.findall(r"^\d+\. ", text, re.M)) >= 3, name
            comments = re.findall(r"^> (.*)", text, re.M)
            assert len(comments) >= 2, name
            assert not examples.intersection(comments), name
            examples.update(comments)
            assert not re.search(r"(?i)github\.com/|#\d", text)
    for file in ROOT.rglob("*"):
        if ".git" in file.parts or file.suffix not in {".md", ".json", ".yaml", ".py"}:
            continue
        text = file.read_text()
        assert not re.search(r"@[A-Za-z0-9]", text), f"Remove account mention in {file}"
        if file.suffix != ".md":
            continue
        assert not re.search(r"#\d+", text), file
        for target in re.findall(r"\]\(([^)]+)\)", re.sub(r"`[^`\n]+`", "", text)):
            if not target.startswith(("https:", "#")):
                assert (file.parent / target.split("#", 1)[0]).is_file(), (file, target)
    if repo:
        def git(*args):
            return subprocess.check_output(["git", "-C", str(repo), *args]).decode()
        sha = data["upstream"]
        assert git("rev-parse", sha + ":.github/CODEOWNERS").strip() == data["codeownersBlob"]
        co = git("show", sha + ":.github/CODEOWNERS")
        contrib = git("show", sha + ":docs/source/community/contributors.md")
        active = {login.lower() for login in re.findall(r"\[@([\w-]+)\]", contrib.split("## Emeritus")[0])}
        mapping = {}
        for i, line in enumerate(co.splitlines(), 1):
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            pattern, *users = line.split("#")[0].split()
            for u in users:
                if u.startswith("@"):
                    mapping.setdefault(u[1:].lower(), []).append({"line": i, "pattern": pattern})
        assert set(roster) == active | set(mapping), "Owner or active committer mismatch"
        resolver = runpy.run_path(str(MODEL / "scripts/reviewers.py"))
        rules = list(resolver["rules"](co))
        from collections import Counter
        files = git("ls-tree", "--name-only", "-r", "-z", sha).rstrip("\x00").split("\x00")
        counts = Counter(u[1:].lower() for f in files for u in resolver["resolve"](f, rules)[0])
        for login, profile in data["people"].items():
            assert profile["entries"] == mapping.get(login.lower(), []), login
            u = login.lower()
            role = ("Committer and path owner" if u in active and u in mapping
                    else "Committer" if u in active else "Path owner")
            assert profile["role"] == role, login
            assert profile["paths"] == counts[login.lower()], login
        print("Verified", len(mapping), "owners and", len(active), "committers across", len(files), "paths")
    print("Verified", probes, "paired checks across", expanded, "expanded profiles")
    print("Verified", len(dirs), "skills and", len(examples), "unique inline examples")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ascend", type=Path, help="Local upstream clone with the snapshot commit")
    check(parser.parse_args().ascend)
