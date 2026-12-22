"""Offline behavior tests. All network calls are replaced. All git remotes are local."""

import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import lessons as ll


class Collector(unittest.TestCase):
    def test_pagination_and_role_filters(self):
        def event(login, idx, body="Use the real caller", **kwargs):
            return dict(
                id=idx,
                user=dict(type="User", login=login),
                html_url=ll.URL + f"1#discussion_r{idx}",
                body=body,
                **kwargs,
            )

        pr = dict(
            merged_at="2026-01-01",
            html_url=ll.URL + "1",
            changed_files=0,
            user=dict(login="a"),
            base={"sha": "b"},
            head={"sha": "h"},
            merge_commit_sha="m",
        )
        with patch.object(ll, "roles", return_value={"r", "a"}), patch.object(ll, "command") as cli:
            cli.side_effect = list(
                map(
                    json.dumps,
                    [
                        pr,
                        [
                            [
                                event("a", 1),
                                event("r", 2, state="DISMISSED"),
                                event("r", 3, "<!-- release-note-review-bot -->"),
                                event("r", 4, "", state="APPROVED"),
                            ]
                        ],
                        [
                            [
                                event("r", 5, pull_request_review_id=2),
                                event("r", 6, pull_request_review_id=3),
                            ],
                            [event("r", 7, created_at="2026-01-02")],
                        ],
                        [[event("r", 8, "/retest"), event("other", 9), event("vllm-ascend-ci", 10)]],
                        [[]],
                    ],
                )
            )
            evidence = ll.collect("1")
            self.assertTrue(
                all("--paginate" in c.args and "--slurp" in c.args for c in cli.call_args_list[1:])
            )
            self.assertEqual(
                ll.targets(evidence, {"r": {"name": "r-pr-review"}}),
                {"r-pr-review": {ll.URL + "1#discussion_r7"}},
            )
            self.assertTrue(evidence["records"][-1]["after_merge"])
            self.assertEqual(sum(evidence["excluded"].values()), 5)
            cli.side_effect = [json.dumps(dict(pr, merged_at=None))]
            with self.assertRaisesRegex(ValueError, "merged"):
                ll.collect("1")

    def test_distinct_citation_ids(self):
        a = ll.URL + "77#discussion_r123"
        self.assertEqual(ll.citations_in("Example " + a + "4"), {a + "4"})
        self.assertNotIn(a, ll.citations_in(a + "4"))

    def test_wrong_origin_and_fork(self):
        with patch.object(
            ll,
            "git",
            side_effect=[
                "/fake",
                "git\x40github.com:do420/vllm-ascend-skills.git",
                "https://github.com/vllm-project/vllm-ascend.git",
            ],
        ):
            with self.assertRaisesRegex(ValueError, "push URL"):
                ll.verify_origin(Path("/fake"))
        with (
            patch.object(ll, "command", return_value='{"login":"demo"}'),
            patch.object(ll, "api", return_value={"fork": True, "parent": {"full_name": "someone/else"}}),
        ):
            with self.assertRaisesRegex(ValueError, "fork"):
                ll.destination(True)


class GitWorkflow(unittest.TestCase):
    def setUp(self):
        stack = contextlib.ExitStack()
        self.addCleanup(stack.close)
        self.output = stack.enter_context(contextlib.redirect_stdout(io.StringIO()))
        root = Path(stack.enter_context(tempfile.TemporaryDirectory())).resolve()
        self.repo, self.bare, self.peer = root / "src", root / "upstream.git", root / "peer"
        self.path = "skills/r-pr-review"
        self.source = ll.URL + "12#discussion_r7"
        self.prs = []
        self.fail_once = False
        for key, value in [
            ("verify_origin", lambda _: None),
            ("api", self.github),
            (
                "collect",
                lambda n: {
                    "number": n,
                    "source": ll.URL + n,
                    "excluded": {},
                    "records": [dict(id=7, state=None, login="r", skip=None, url=self.source)],
                },
            ),
        ]:
            stack.enter_context(patch.object(ll, key, value))
        stack.enter_context(patch.object(tempfile, "tempdir", str(root)))
        git = ll.git
        git(root, "init", "-q", "-b", "main", "--bare", str(self.bare))
        git(root, "clone", "-q", str(self.bare), str(self.repo))
        self.identity(self.repo)
        roster = self.repo / ll.ROSTER
        roster.parent.mkdir(parents=True)
        roster.write_text('{"r":{"name":"r-pr-review"}}')
        profile = self.repo / self.path
        profile.mkdir()
        (profile / "SKILL.md").write_text("---\nname: r-pr-review\ndescription: review\n---\n\nFirst rule.\n")
        git(self.repo, "add", ".")
        git(self.repo, "commit", "-qm", "start")
        git(self.repo, "push", "-q", "origin", "main")
        git(root, "clone", "-q", str(self.bare), str(self.peer))
        self.identity(self.peer)

    def identity(self, path):
        ll.git(path, "config", "user.name", "local fixture")
        ll.git(path, "config", "user.email", "fixture" + chr(64) + "example.invalid")

    def github(self, path, create=None):
        self.assertTrue(path.startswith(ll.TARGET + "/pulls"))
        if not create:
            return self.prs
        if self.fail_once:
            self.fail_once = False
            raise ValueError("interrupted")
        result = dict(create, html_url="https://example.invalid/proposal", state="open")
        self.prs.append(result)
        return result

    def edit(self, session):
        path = session / "draft" / self.path
        with (path / "SKILL.md").open("a") as f:
            f.write("\nTest the real caller. [Notes](references/lessons.md)\n")
        (path / "references").mkdir()
        (path / ll.LESSONS).write_text("Context " + self.source + "\n")

    def advance(self, path):
        (self.peer / path).write_text("another change\n")
        ll.git(self.peer, "add", path)
        ll.git(self.peer, "commit", "-qm", "other")
        ll.git(self.peer, "push", "-q", "origin", "main")

    def test_dirty_divergent_and_moving_base_with_post_retry(self):
        git = ll.git
        (self.repo / "personal").write_text("private")
        git(self.repo, "add", "personal")
        git(self.repo, "commit", "-qm", "local")
        (self.repo / "draft").write_text("private")
        git(self.repo, "add", "draft")
        status = git(self.repo, "status", "--porcelain")
        self.advance("upstream")
        session = ll.prepare(self.repo, "12")
        self.assertIn("diverged", self.output.getvalue())
        self.edit(session)
        self.advance("further")
        self.fail_once = True
        with self.assertRaisesRegex(ValueError, "interrupted"):
            ll.publish(session)
        previous_head = git(self.peer, "rev-parse", "HEAD")
        self.advance("unrelated-between-push-and-pr")
        ll.publish(session)
        ll.publish(session)
        self.assertEqual(len(self.prs), 1)
        for field in ("title", "body"):
            self.assertNotRegex(self.prs[0][field], r"[@#]|https?://|r-pr-review")
        head = self.prs[0]["head"]
        self.assertNotRegex(git(self.bare, "log", "-1", "--format=%B", head), r"[@#]|https?://")
        self.assertEqual(git(self.bare, "rev-parse", head + "^"), previous_head)
        self.assertEqual(git(self.repo, "status", "--porcelain"), status)
        self.assertEqual(
            set(git(self.bare, "diff", "--name-only", "main..." + head).splitlines()),
            {self.path + "/SKILL.md", self.path + "/" + ll.LESSONS},
        )
        git(self.peer, "fetch", "origin", head)
        git(self.peer, "merge", "--no-edit", "FETCH_HEAD")
        git(self.peer, "push", "origin", "main")
        self.assertIsNone(ll.prepare(self.repo, "12"))

    def test_noop_extraneous_path_wrong_evidence_and_conflict(self):
        session = ll.prepare(self.repo, "12")
        ll.publish(session)
        bad = session / "draft" / "extraneous"
        bad.write_text("unrelated")
        with self.assertRaisesRegex(ValueError, "Unexpected edit"):
            ll.publish(session)
        bad.unlink()
        self.edit(session)
        notes = session / "draft" / self.path / ll.LESSONS
        notes.write_text(self.source + "4")
        with self.assertRaisesRegex(ValueError, "Missing new evidence"):
            ll.publish(session)
        notes.write_text(self.source + " " + self.source + "4")
        with self.assertRaisesRegex(ValueError, "Missing new evidence"):
            ll.publish(session)
        notes.write_text(self.source + " " + chr(64) + "reviewer")
        with self.assertRaisesRegex(ValueError, "tags"):
            ll.publish(session)
        notes.write_text(self.source)
        self.advance(self.path + "/SKILL.md")
        with self.assertRaisesRegex(ValueError, "Remote changed"):
            ll.publish(session)
        self.assertFalse(self.prs)
        self.assertEqual(ll.git(self.bare, "branch", "--list", "learn/*"), "")


if __name__ == "__main__":
    unittest.main()
