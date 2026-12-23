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
    def test_model_configuration_covers_only_dispatched_profiles(self):
        expected = {
            "gpt-6.3-astra": {"58adb5d5fa3a1737", "a2923ca06272a856", "2e73792219342251"},
            "gpt-6.2-sol": {
                "2da1ed35a8552a7d", "832a4b9fe9d3c417", "8bf3ce5d8e260637",
                "e6a27d44d8119919", "596260f8f066a38c", "f515e64ce948bb4c",
            },
        }
        overrides = {key: model for model, keys in expected.items() for key in keys}
        logins = [login for login, role in ROSTER.items() if role["id"] in overrides]
        terra = next(login for login in ROSTER if login not in logins and ROSTER[login]["id"] not in ROUTE["deferred"]())
        deferred = "2e73792219342251"
        policy = list(ROUTE["rules"]("/src " + " ".join(chr(64) + login for login in [*logins, terra])))
        plan = PLAN["route"](["src/a.py", "src/b.py"], policy, "example",
                             dict(ROUTE, deferred=lambda: {deferred}), ROSTER)
        self.assertEqual(plan["agent_defaults"], {"model": "gpt-6.1-terra", "reasoning_effort": "medium"})
        self.assertEqual(plan["model_overrides"], {key: model for key, model in overrides.items() if key != deferred})
        self.assertEqual(plan["jobs"][ROSTER[terra]["id"]], [0, 1])
        self.assertNotIn(deferred, plan["jobs"])
        self.assertEqual(plan["coordinator"], [0, 1])
        self.assertFalse(ROUTE["PRIVATE"]["contains_identity"](json.dumps(plan), ROSTER))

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
        self.assertEqual(result["jobs"], {
            ROSTER[author]["id"]: [0, 1, 3], ROSTER[first]["id"]: [0, 1],
            ROSTER[second]["id"]: [1],
            **{key: list(range(5)) for key in PLAN["ALWAYS_REVIEW_IDS"]},
        })
        self.assertEqual(result["unassigned"], [])
        self.assertEqual((result["excluded"], result["private"]), (4, 1))
        self.assertNotIn("precedents", result)
        self.assertFalse(ROUTE["PRIVATE"]["contains_identity"](json.dumps(result), ROSTER))

    def test_fixed_profiles_cover_every_file_once_including_owned_paths(self):
        fixed = {"58adb5d5fa3a1737", "a2923ca06272a856"}
        fixed_logins = [login for login, role in ROSTER.items() if role["id"] in fixed]
        self.assertEqual(fixed, PLAN["ALWAYS_REVIEW_IDS"])
        owner = next(login for login in ROSTER if ROSTER[login]["id"] not in fixed | ROUTE["deferred"]())
        tag = chr(64)
        policy = list(ROUTE["rules"](
            f"/owned {tag}{owner} {tag}{fixed_logins[0]}\n# SKIP(owner): /tests"
        ))
        paths = ["owned/a.py", "unowned/b.py", "tests/c.py", "docs/excluded.py"]
        with patch.object(subprocess, "run") as run:
            plan = PLAN["route"](paths, policy, fixed_logins[0], ROUTE, ROSTER)
            run.assert_not_called()
        self.assertEqual(plan["jobs"], {ROSTER[owner]["id"]: [0], **{key: [0, 1, 2] for key in fixed}})
        self.assertEqual(plan["model_overrides"], {key: "gpt-6.3-astra" for key in fixed})
        self.assertEqual(plan["unassigned"], [])
        self.assertEqual(plan["excluded"], 1)
        self.assertNotIn("missing_required", plan)

    def test_deferred_role_reaches_coordinator_until_tenth_review(self):
        deferred = ROUTE["deferred"]()
        owner, role = next((login, role) for login, role in ROSTER.items() if role["id"] in deferred)
        active, other = next((login, role) for login, role in ROSTER.items() if role["id"] not in deferred)
        tag = chr(64)
        policy = list(ROUTE["rules"](f"/model {tag}{owner}\n/model/shared {tag}{active}"))
        paths = ["model/a.py", "model/shared/b.py", "unowned/c.py"]
        with tempfile.TemporaryDirectory() as directory:
            skills = Path(directory)
            (skills / "ascend-model-adapt").symlink_to(SKILLS / "ascend-model-adapt")
            learner = skills / "learn-lessons"
            updates = learner / "references/updates"
            updates.mkdir(parents=True)
            (learner / "scripts").symlink_to(SKILLS / "learn-lessons/scripts")
            ledger = updates / (role["id"] + ".reviews")
            router = dict(ROUTE, deferred=lambda: ROUTE["deferred"](skills))
            lines = [f"{i:032x} {i+50:032x}\n" for i in range(10)]
            for count in (0, 9, 10):
                with self.subTest(count=count):
                    ledger.write_text("".join(lines[:count]))
                    plan = PLAN["route"](paths, policy, owner, router, ROSTER)
                    jobs = {other["id"]: [1], **{k: [0, 1, 2] for k in PLAN["ALWAYS_REVIEW_IDS"]}}
                    if count == 10:
                        jobs[role["id"]] = [0, 1]
                    self.assertEqual(plan["jobs"], jobs)
                    self.assertEqual(plan["coordinator"], [] if count == 10 else [0, 1])
                    self.assertEqual(plan["unassigned"], [])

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

    def test_cache_boundary_needs_both_jobs_and_includes_author_profile(self):
        case = next(c for c in json.loads(PLAN["DECISIONS"].read_text())
                    if "vllm_ascend/worker/*attn_utils.py" in c["paths"])
        logins = {role["id"]: login for login, role in ROSTER.items()}
        model, worker = (logins[key] for key in case["pair"])
        tag = chr(64)
        policy = list(ROUTE["rules"](f"/adapter {tag}{model}\n/vllm_ascend/worker {tag}{worker}"))
        paths = ["vllm_ascend/worker/v2/attn_utils.py", "adapter/model.py"]
        plan = PLAN["route"](paths, policy, "example", ROUTE, ROSTER)
        self.assertEqual(plan["precedents"], [case["advice"]])
        self.assertEqual(PLAN["route"](paths, policy, model, ROUTE, ROSTER)["precedents"], [case["advice"]])

    def test_group_contract_survives_ownership_change(self):
        path = "vllm_ascend/ops/vocab_parallel_embedding.py"
        plan = PLAN["route"]([path], [], "example", ROUTE, {})
        self.assertEqual(plan["jobs"], {})
        self.assertEqual(plan["unassigned"], [0])
        self.assertEqual(plan["missing_required"], 2)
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

    def test_codeowners_is_read_from_exact_base_via_github_cli(self):
        base = "a" * 40
        with patch.object(subprocess, "run") as run:
            run.return_value.stdout = b"# base owners\n"
            self.assertEqual(PLAN["base_codeowners"](base), "# base owners\n")
            args = run.call_args.args[0]
            self.assertEqual(args[:2], ["gh", "api"])
            self.assertIn("Accept: application/vnd.github.raw+json", args)
            self.assertEqual(args[-1], f"repos/{PLAN['PROJECT']}/contents/.github/CODEOWNERS?ref={base}")
            run.side_effect = subprocess.CalledProcessError(1, "gh")
            with self.assertRaisesRegex(SystemExit, "Could not read CODEOWNERS"):
                PLAN["base_codeowners"](base)

    def test_codeowners_prefers_exact_local_blob_and_falls_back(self):
        base = "a" * 40
        with patch.object(subprocess, "run") as run:
            def local(ref):
                self.assertEqual(ref, base + ":.github/CODEOWNERS")
                return "\ufeff# local owners\n"

            self.assertEqual(PLAN["base_codeowners"](base, local), "# local owners\n")
            run.assert_not_called()

            def missing(_):
                raise subprocess.CalledProcessError(128, "git")

            run.return_value.stdout = b"# fetched owners\n"
            self.assertEqual(PLAN["base_codeowners"](base, missing), "# fetched owners\n")
            self.assertTrue(run.call_args.args[0][-1].endswith("?ref=" + base))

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


    def test_shared_body_redacts_references_and_preserves_metrics(self):
        body = "## Performance\nReviewerExample " + chr(64) + "example\n950DT, TP2, 12 ms\nhttps://example.invalid/log"
        path = Path(PLAN["save_body"](body, {"reviewerexample"}))
        try:
            captured = path.read_text(encoding="utf-8")
            self.assertIn("## Performance\n", captured)
            self.assertIn("950DT, TP2, 12 ms", captured)
            self.assertNotRegex(captured.lower(), "reviewerexample|https://|" + chr(64) + "example")
            self.assertEqual(path.stat().st_mode & 0o777, 0o600)
        finally:
            path.unlink()

    def test_check_rejects_a_description_edit_with_unchanged_code(self):
        base, head = "a" * 40, "b" * 40
        body = "950DT latency 12 ms"
        data = dict(state="open", user=dict(login="example"), base=dict(sha=base), head=dict(sha=head), body=body)
        digest = PLAN["body_fingerprint"](body)
        argv = ["plan", "22", "--check", base, head, "--body-fingerprint", digest]
        with patch.object(subprocess, "run") as run, patch.object(sys, "argv", argv):
            with contextlib.redirect_stdout(io.StringIO()):
                run.return_value.stdout = json.dumps(data)
                PLAN["main"]()
            run.return_value.stdout = json.dumps(dict(data, body="950DT latency 22 ms"))
            with self.assertRaisesRegex(SystemExit, "description changed"):
                PLAN["main"]()


if __name__ == "__main__":
    unittest.main()
