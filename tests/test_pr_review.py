"""Exercise the review planner without GitHub or model calls."""

import contextlib
import io
import json
from pathlib import Path
import runpy
import subprocess
import sys
import unittest
from unittest.mock import patch

SKILLS = Path(__file__).resolve().parents[1] / "skills"
ROUTE = runpy.run_path(str(SKILLS / "ascend-model-adapt/scripts/reviewers.py"))
ROSTER = json.loads(ROUTE["ROSTER"].read_text())

PLAN = runpy.run_path(str(SKILLS / "ascend-pr-review/scripts/plan.py"))


class ReviewPlan(unittest.TestCase):
    def test_grouping_scope_and_privacy(self):
        author, first, second = list(ROSTER)[:3]
        tag = chr(64)
        policy = list(ROUTE["rules"](
            f"/src {tag}{first} {tag}{author}\n/src/sub {tag}{first} {tag}{second}\n"
            f"/other {tag}unmapped\n/sole {tag}{author}\n# SKIP(owner): /tests\n"
        ))
        paths = ["src/a.py", "src/sub/b.py", "other/a.c", "sole/model.py", "tests/t.py",
                 f"src/{first}.py", "src/info.md", "docs/conf.py", "release_notes/fragments/a.yaml",
                 ".github/workflows/lint.yaml"]
        result = PLAN["route"](paths, policy, author, ROUTE, ROSTER)
        self.assertEqual(result["files"], paths[:5])
        self.assertEqual(result["jobs"], {ROSTER[first]["id"]: [0, 1], ROSTER[second]["id"]: [1]})
        self.assertEqual(result["fallback"], [2, 3, 4])
        self.assertEqual((result["excluded"], result["private"]), (4, 1))
        self.assertFalse(ROUTE["PRIVATE"]["contains_identity"](json.dumps(result), ROSTER))

    def test_keep_specialist_rules_and_lessons(self):
        for role in ROSTER.values():
            brief = ROUTE["brief"](role["id"], ROSTER)
            extra = "### Additional check\n\n- Probe compare the final page."
            compact = PLAN["compact"](brief + "\n\n" + extra)
            self.assertTrue(compact.endswith(extra))
            self.assertIn(brief.split("## When I would let this through")[1].split("## How I comment")[0], compact)
            self.assertLess(len(compact), len(brief))
            self.assertNotIn("posting protocol", compact)

    def test_check_fails_closed_on_either_revision(self):
        base, head = "a" * 40, "b" * 40
        data = dict(state="open", user=dict(login="example"), base=dict(sha=base), head=dict(sha=head))
        url = "https://github.com/" + PLAN["PROJECT"] + "/pull/" + "22"
        with patch.object(subprocess, "run") as run, contextlib.redirect_stdout(io.StringIO()):
            run.return_value.stdout = json.dumps(data)
            with patch.object(sys, "argv", ["plan", url, "--check", base, head]):
                PLAN["main"]()
            self.assertEqual(run.call_count, 1)
            for pair in [(head, head), (base, base)]:
                with patch.object(sys, "argv", ["plan", "22", "--check", *pair]), self.assertRaises(SystemExit):
                    PLAN["main"]()
            run.return_value.stdout = json.dumps(dict(data, state="closed"))
            with self.assertRaises(SystemExit):
                PLAN["snapshot"]("22")
            run.reset_mock()
            with self.assertRaises(SystemExit):
                PLAN["snapshot"]("https://example.invalid/repo/pull/22")
            run.assert_not_called()


if __name__ == "__main__":
    unittest.main()
