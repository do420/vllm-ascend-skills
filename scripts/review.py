"""Check a local inline review. Posting requires --post and explicit authorization."""
import argparse
import json
from pathlib import Path
import re
import runpy
import subprocess
import sys

SKILLS = Path(__file__).resolve().parents[1] / "skills"
PRIVACY = runpy.run_path(str(SKILLS / "ascend-model-adapt/scripts/privacy.py"))
LESSONS = runpy.run_path(str(SKILLS / "learn-lessons/scripts/lessons.py"))
REPOSITORY = "vllm-project/vllm-ascend"


def api(endpoint, *, pages=False, payload=None):
    args = ["gh", "api", "--hostname", "github.com", endpoint]
    if pages:
        args += ["--paginate", "--slurp"]
    if payload:
        args += ["--method", "POST", "--input", "-"]
    raw = subprocess.check_output(args, text=True, stderr=subprocess.PIPE, input=json.dumps(payload) if payload else None)
    obj = json.loads(raw)
    return [item for page in obj for item in page] if pages else obj


def additions(diff):
    """Only accept lines added on the new side of a real unified hunk."""
    line = None
    result = set()
    for text in diff.splitlines():
        hunk = re.match(r"@@ -\d+(?:,\d+)? \+(\d+)(?:,\d+)? @@", text)
        if hunk:
            line = int(hunk.group(1))
        elif line is not None:
            if text.startswith("+"):
                result.add(line)
            if text.startswith(("+", " ")):
                line += 1
    return result


def require(value, message):
    if not value:
        raise ValueError(message)


def run(draft, post=False):
    n, sha = draft["pr"], draft["head"]
    require(type(n) is int and n > 0 and re.fullmatch("[0-9a-f]{40}", sha), "Invalid PR or SHA")
    rows = draft["comments"]
    require(isinstance(rows, list) and rows, "Provide at least one comment")
    accounts = {api("user")["login"].lower()} | PRIVACY["protected"]()
    target = f"repos/{REPOSITORY}/pulls/{n}"

    def current():
        pr = api(target)
        require(pr["state"] == "open" and pr["head"]["sha"] == sha, "Closed or stale review")
        return pr

    pr = current()
    base = pr["base"]["sha"]
    print(f"Upstream review {n} at {sha}")
    files = api(target + "/files?per_page=100", pages=True)
    require(len(files) == pr["changed_files"], "Incomplete GitHub file list")
    lines = {f["filename"]: additions(f.get("patch") or "") for f in files}
    previous = api(target + "/comments?per_page=100", pages=True)
    existing = {(r["path"], r.get("line"), r["body"].strip()) for r in previous}
    for row in [pr, *previous, *api(target + "/reviews?per_page=100", pages=True),
                *api(f"repos/{REPOSITORY}/issues/{n}/comments?per_page=100", pages=True)]:
        accounts.add((row.get("user") or {}).get("login", "").lower())
    for field in ("assignees", "requested_reviewers"):
        accounts.update(user["login"].lower() for user in pr.get(field, []))
    names = LESSONS["public_names"](accounts - {""})
    payload = []
    for comment in rows:
        path, num, text = comment["path"], comment["line"], comment["body"].strip()
        require(type(num) is int and num in lines.get(path, set()), "Use a visible added line")
        require(text and PRIVACY["check_comment"](text, names)
                and not PRIVACY["contains_identity"](path, accounts),
                "Remove personal references, links, mentions and attributions")
        key = path, num, text
        require(key not in existing, "Duplicate inline comment")
        existing.add(key)
        payload.append({"path": path, "line": num, "body": text, "side": "RIGHT"})
    require(current()["base"]["sha"] == base, "PR base advanced, compare again")
    data = {"commit_id": sha, "event": "COMMENT", "comments": payload}
    if post:
        api(target + "/reviews", payload=data)
        print("Submitted a comment review.")
    else:
        print("Preview only. No comments submitted.")
        print(json.dumps(data, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("draft", type=Path)
    parser.add_argument("--post", action="store_true", help="Submit this explicitly authorized review")
    args = parser.parse_args()
    try:
        run(json.loads(args.draft.read_text()), args.post)
    except Exception:
        sys.exit("Stopped. Check privacy, authorization, destination, current lines and existing reviews privately.")
