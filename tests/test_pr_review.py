"""Exercise the review planner without GitHub or model calls."""

import contextlib
import io
import json
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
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
        self.assertNotIn("precedents", result)
        self.assertFalse(ROUTE["PRIVATE"]["contains_identity"](json.dumps(result), ROSTER))

    def test_requested_reviewers_only_cover_unowned_paths(self):
        owner, author, reviewer = list(ROSTER)[:3]
        tag = chr(64)
        policy = list(ROUTE["rules"](
            f"/owned {tag}{owner}\n/sole {tag}{author}\n# SKIP(owner): /tests\n"
        ))
        paths = ["owned/a.py", "unowned/a.py", "unowned/b.py", "tests/a.py", "sole/a.py"]
        router = dict(ROUTE, deferred=lambda: {ROSTER[reviewer]["id"]})
        with patch.object(subprocess, "run") as run:
            run.return_value.stdout = json.dumps([
                {"users": [{"login": reviewer.upper()}]},
                {"users": [{"login": reviewer}, {"login": author}, {"login": "unmapped"}]},
            ])
            plan = PLAN["route"](paths, policy, author, router, ROSTER,
                                 lambda: PLAN["requested_reviewers"]("22", ROSTER))
        self.assertEqual(run.call_count, 1)
        self.assertEqual(plan["reviewer_source"], "github")
        self.assertEqual(plan["jobs"], {ROSTER[owner]["id"]: [0], ROSTER[reviewer]["id"]: [1, 2]})
        self.assertEqual(plan["fallback"], [3, 4])
        self.assertFalse(ROUTE["PRIVATE"]["contains_identity"](json.dumps(plan), ROSTER))

    def test_default_reviewers_used_only_on_lookup_failure(self):
        with patch.object(subprocess, "run") as run:
            run.return_value.stdout = '[{"users":[]}]'
            self.assertEqual(PLAN["requested_reviewers"]("22", ROSTER), (set(), "github"))
            run.side_effect = subprocess.CalledProcessError(1, "gh")
            plan = PLAN["route"](["unowned/a.py"], [], "example", ROUTE, ROSTER,
                                 lambda: PLAN["requested_reviewers"]("22", ROSTER))
        self.assertEqual(plan["reviewer_source"], "defaults")
        self.assertEqual(plan["jobs"], {key: [0] for key in PLAN["DEFAULT_REVIEWER_IDS"]})
        self.assertEqual(len(plan["jobs"]), 6)
        self.assertEqual(plan["fallback"], [])

    def test_deferred_coverage_and_promotion(self):
        keys = json.loads((SKILLS / "ascend-model-adapt/references/deferred.json").read_text())
        self.assertEqual(len(set(keys)), 12)
        logins = {role["id"]: login for login, role in ROSTER.items()}
        active = next(key for key in logins if key not in keys)
        tag = chr(64)
        policy = list(ROUTE["rules"](
            "/src " + " ".join(tag + logins[k] for k in keys) + f"\n/src/sub {tag}{logins[active]}"))
        paths = ["src/a.py", "src/sub/b.py"]
        with tempfile.TemporaryDirectory() as tmp:
            skills = Path(tmp)
            (skills / "ascend-model-adapt").symlink_to(SKILLS / "ascend-model-adapt")
            folder = skills / "learn-lessons"
            updates = folder / "references/updates"
            updates.mkdir(parents=True)
            (folder / "scripts").symlink_to(SKILLS / "learn-lessons/scripts")
            ledger = updates / (keys[0] + ".reviews")
            router = dict(ROUTE, deferred=lambda: ROUTE["deferred"](skills))
            lines = [f"{i:032x} {i+50:032x}\n" for i in range(10)]
            for content in ["", "".join(lines[:9]), "".join(lines[:9] + [lines[0]])]:
                ledger.write_text(content)
                result = PLAN["route"](paths, policy, "example", router, ROSTER)
                self.assertEqual(result["jobs"], {active: [1]})
                self.assertEqual(result["fallback"], [0, 1])
            ledger.write_text("".join(lines))
            result = PLAN["route"](paths, policy, "example", router, ROSTER)
            self.assertEqual(result["jobs"], {active: [1], keys[0]: [0, 1]})
            self.assertEqual(result["fallback"], [0, 1])
            single = list(ROUTE["rules"](f"/src {tag}{logins[keys[0]]}"))
            self.assertEqual(PLAN["route"](paths, single, "example", router, ROSTER)["fallback"], [])

    def test_decisions_are_scoped_and_private(self):
        ids = {role["id"] for role in ROSTER.values()}
        for case in json.loads(PLAN["DECISIONS"].read_text()):
            first, second = case["pair"]
            self.assertNotEqual(first, second)
            self.assertTrue({first, second} <= ids)
            files = [case["paths"][0].replace("*", "example")]
            jobs = {second: [0], first: [1]}
            tips = PLAN["precedents"](jobs, files + ["other.py"])
            self.assertIn(case["advice"], tips)
            self.assertEqual(PLAN["precedents"](jobs, ["other.py"]), [])
            self.assertEqual(PLAN["precedents"]({second: [0]}, files), [])
            self.assertFalse(ROUTE["PRIVATE"]["contains_identity"](json.dumps(tips), ROSTER))
            self.assertFalse(any(role in json.dumps(tips) for role in ids))

    def test_cache_boundary_needs_both_jobs_and_ignores_author(self):
        case = next(c for c in json.loads(PLAN["DECISIONS"].read_text())
                    if "vllm_ascend/worker/*attn_utils.py" in c["paths"])
        logins = {role["id"]: login for login, role in ROSTER.items()}
        model, worker = (logins[key] for key in case["pair"])
        tag = chr(64)
        policy = list(ROUTE["rules"](f"/adapter {tag}{model}\n/vllm_ascend/worker {tag}{worker}"))
        paths = ["vllm_ascend/worker/v2/attn_utils.py", "adapter/model.py"]
        plan = PLAN["route"](paths, policy, "example", ROUTE, ROSTER)
        self.assertEqual(plan["precedents"], [case["advice"]])
        self.assertNotIn("precedents", PLAN["route"](paths, policy, model, ROUTE, ROSTER))

    def test_group_contract_survives_ownership_change(self):
        path = "vllm_ascend/ops/vocab_parallel_embedding.py"
        plan = PLAN["route"]([path], [], "example", ROUTE, ROSTER)
        self.assertEqual(plan["jobs"], {})
        self.assertEqual(plan["fallback"], [0])
        self.assertEqual(len(plan["precedents"]), 1)
        self.assertIn("rank 1 of 2", plan["precedents"][0])
        self.assertEqual(PLAN["precedents"]({}, ["tests/ut/ops/test_vocab_parallel_embedding.py"]), [])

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
