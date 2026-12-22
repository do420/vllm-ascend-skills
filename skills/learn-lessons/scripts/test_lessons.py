"""Offline behavior tests. All network calls are replaced. All git remotes are local."""

import contextlib
import io
import json
from pathlib import Path
import runpy
import tempfile
import unittest
from unittest.mock import patch

import lessons as ll


KEY = "b1157d7ef0de0032"
ROSTER = {"r": {"name": "r-pr-review", "id": KEY}}


def example(link):
    return f"""### Check {ll.fingerprint(link)}

- Trigger speculative decoding reuses a rotary cache.
- Inspect position_ids after the second rejected token.
- Failure the retry reads the discarded slot.
- Repair rewind the cursor before gathering cache rows.
- Probe a static trace finds stale rows after rejection.
- Control fully accepted proposals keep the cursor monotonic.
- Outcome the merged path rewinds before the gather.
- Comment could the retry read a discarded slot here?
"""


class Collector(unittest.TestCase):
    def test_current_roles_exclude_former_members_and_inactive_entries(self):
        at = chr(64)
        policy = f"# /docs {at}skip\n/source {at}active\n"
        people = (
            f"## Committers\n| Full Name | [{at}eligible] |\n"
            f"## Emeritus\n| Old Name | [{at}retired] |\n"
        )
        responses = [{"content": ll.base64.b64encode(t.encode())} for t in (policy, people)]
        with patch.object(ll, "api", side_effect=responses):
            accounts, names = ll.roles()
            self.assertEqual(accounts, {"active", "eligible"})
            self.assertEqual(names, {"full", "name", "full name"})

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
        with patch.object(ll, "roles", return_value=({"r", "a"}, set())), patch.object(ll, "command") as cli:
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
                                event("r", 11, "<!-- review-hub head: fixture -->"),
                            ]
                        ],
                        [
                            [
                                event("r", 12, pull_request_review_id=11),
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
                ll.targets(evidence, ROSTER),
                {KEY: {ll.fingerprint(ll.URL + "1#discussion_r7")}},
            )
            self.assertIn("other", evidence["participants"])
            self.assertIn("a", evidence["participants"])
            self.assertTrue(evidence["records"][-1]["after_merge"])
            self.assertEqual(sum(evidence["excluded"].values()), 7)
            self.assertEqual(evidence["records"][0]["skip"], "context only")
            cli.side_effect = [json.dumps(dict(pr, merged_at=None))]
            with self.assertRaisesRegex(ValueError, "merged"):
                ll.collect("1")

    def test_minimize_private_packet(self):
        src = ll.URL + "21#discussion_r9"
        review = dict(
            participants=["fixtureuser"],
            aliases=["exampleperson"],
            records=[dict(
                login="r", url=src, body="fixtureuser " + chr(64) + "someone " + src,
                diff_hunk="--- ExamplePerson", path="src/fixtureuser/foo.py",
            ), dict(login="a", skip="context only", body="Timing fixed")],
            files=[dict(filename="x", patch="fixtureuser ExamplePerson", raw_url=src)],
        )
        with patch.object(ll, "public_names", side_effect=lambda x: x), patch.object(
            ll, "read_blob", return_value="---\nname: r-pr-review\n---\n\nKeep the caller stable."
        ):
            result = ll.packet(None, None, review, ROSTER, {KEY: [ll.fingerprint(src)]})
        self.assertIsNone(result["records"][1]["profile"])
        self.assertIsNone(result["records"][1]["fingerprint"])
        self.assertEqual(result["records"][0]["profile"], KEY)
        self.assertEqual(result["records"][0]["fingerprint"], ll.fingerprint(src))
        self.assertIn("Keep the caller stable", result["profiles"][KEY])
        self.assertNotRegex(json.dumps(result).lower(), "github.com|exampleperson|fixtureuser|someone|r-pr-review")

    def test_distinct_citation_ids(self):
        a = ll.URL + "77#discussion_r123"
        self.assertNotEqual(ll.fingerprint(a), ll.fingerprint(a + "4"))
        self.assertEqual(len(ll.entries(example(a) + "\n" + example(a + "4"))), 2)
        with self.assertRaises(ValueError):
            ll.entries(example(a) + "\n" + example(a))
        with self.assertRaisesRegex(ValueError, "mapping"):
            ll.targets({"records": []}, dict(ROSTER, second={"name": "second-pr-review", "id": KEY}))

    def test_private_name_check(self):
        response = {"data": {"u0": {"name": "Sample Human", "login": "operator123"}}}
        with patch.object(ll, "command", return_value=json.dumps(response)) as cli:
            names = ll.public_names({"operator123"})
            self.assertTrue({"sample", "human", "operator123"} <= names)
            self.assertNotIn("operator123", str(cli.call_args.args))
            self.assertNotIn("mutation", cli.call_args.kwargs["stdin"])
        with patch.object(ll, "command", return_value='{"errors": [{}]}'):
            with self.assertRaisesRegex(ValueError, "account"):
                ll.public_names({"operator123"})
        with self.assertRaisesRegex(ValueError, "failed") as raised:
            ll.command("git", "unknown-operator123")
        self.assertNotIn("operator123", str(raised.exception))


    def test_redact_non_latin_display_name(self):
        response = {"data": {"u0": {"name": "示例用户名", "login": "demo"}}}
        with patch.object(ll, "command", return_value=json.dumps(response)):
            check = ll.public_names({"demo"})
        self.assertIn("示例用户名", check)
        with patch.object(ll, "sensitive_names", return_value=check):
            data = ll.packet(None, None, dict(records=[], files=[{"patch": "示例用户名 change"}]), {}, {})
            self.assertEqual(data["files"][0]["patch"], "[redacted] change")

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
            ("public_names", lambda users: users | {"firstname", "surname"}),
            (
                "collect",
                lambda n: {
                    "number": n,
                    "source": ll.URL + n,
                    "excluded": {},
                    "participants": ["private-person", "testperson"],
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
        roster.write_text(json.dumps(ROSTER))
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
        result = dict(create, number=22, html_url="https://example.invalid/proposal", state="open")
        self.prs.append(result)
        return result

    def edit(self, session):
        path = session / "draft" / ll.update(KEY)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a") as f:
            if path.stat().st_size:
                f.write("\n")
            f.write(example(self.source))
        return path

    def advance(self, path):
        (self.peer / path).write_text("another change\n")
        ll.git(self.peer, "add", path)
        ll.git(self.peer, "commit", "-qm", "other")
        ll.git(self.peer, "push", "-q", "origin", "main")

    def test_credit_only_proposal_counts_one_pr_and_stops_at_ten(self):
        (self.peer / ll.DEFERRED).write_text(json.dumps([KEY]))
        ledger = Path(ll.UPDATES) / (KEY + ".reviews")
        (self.peer / ledger).parent.mkdir(parents=True)
        previous = "".join(f"{i:032x} {100 + i:032x}\n" for i in range(9))
        (self.peer / ledger).write_text(previous)
        ll.git(self.peer, "add", "skills")
        self.advance("routing")
        rows = [dict(id=i, state=None, url=self.source + str(i), time="2026-01-01", kind="inline",
                     login="r", body="Index the active rows before dispatch", skip=None) for i in range(7)]
        rows[1]["kind"] = "review"
        rows[2]["in_reply_to_id"] = 45
        rows[3]["after_merge"] = True
        rows[4]["skip"] = "no technical text"
        rows[5]["kind"] = "discussion"
        rows[6]["skip"] = "dismissed"
        evidence = dict(source=ll.URL + "12", excluded={}, participants=[], records=rows)
        with patch.object(ll, "collect", return_value=evidence):
            session = ll.prepare(self.repo, "12")
            option = json.loads((session / "review.json").read_text())["credit_options"][KEY]
            self.assertEqual(option["count"], 9)
            self.assertEqual(set(option["records"]), {ll.fingerprint(row["url"]) for row in rows[:2]})
            token = option["token"]
            entry = token + " " + option["records"][0] + "\n"
            path = session / "draft" / ledger
            for bad in [entry + entry, entry.replace(token, "b" * 32),
                        token + " " + ll.fingerprint(rows[2]["url"]) + "\n", entry + "extra\n"]:
                path.write_text(previous + bad)
                with self.assertRaises(ValueError):
                    ll.publish(session, audit=True)
            path.write_text(previous + entry)
            ll.publish(session, audit=True)
            ll.publish(session)
            self.assertTrue(self.prs[0]["draft"])
            ll.git(self.peer, "fetch", "origin", self.prs[0]["head"])
            ll.git(self.peer, "merge", "--no-edit", "FETCH_HEAD")
            self.assertEqual(len(ll.credits((self.peer / ledger).read_text())), 10)
            owners = ll.targets(evidence, ROSTER)
            self.assertFalse(ll.credit_options(self.peer, "HEAD", owners, evidence))
            evidence["source"] += "3"
            self.assertFalse(ll.credit_options(self.peer, "HEAD", owners, evidence))

    def test_pair_lesson_after_individual_checks(self):
        other = "d234567890abcdef"
        pair = KEY + "-" + other
        src = self.source + "2"
        one, two = ll.fingerprint(self.source), ll.fingerprint(src)
        roster = dict(ROSTER, secondary=dict(name="secondary-pr-review", id=other))
        (self.peer / ll.ROSTER).write_text(json.dumps(roster))
        profile = self.peer / "skills/secondary-pr-review/SKILL.md"
        profile.parent.mkdir()
        profile.write_text("Technical checks.")
        for key, url in [(KEY, self.source), (other, src)]:
            target = self.peer / ll.update(key)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(example(url))
        ll.git(self.peer, "add", "skills")
        self.advance("both")
        evidence = dict(source=ll.URL + "12", excluded={}, participants=[],
                        files=[dict(filename="model/position_ids.py")],
                        records=[dict(id=7, state=None, login="r", skip=None, url=self.source),
                                 dict(id=8, state=None, login="secondary", skip=None, url=src)])
        for row in evidence["records"]:
            row["time"] = "2026-01-01T00:00:00Z"
        with patch.object(ll, "collect", return_value=evidence):
            evidence["records"][1]["after_merge"] = True
            self.assertIsNone(ll.prepare(self.repo, "12"))
            evidence["records"][1]["after_merge"] = False
            session = ll.prepare(self.repo, "12")
            self.assertEqual(json.loads((session / "candidates.json").read_text()), {})
            packet = json.loads((session / "review.json").read_text())
            self.assertEqual(packet["pair_sources"], {KEY: [one], other: [two]})
            self.assertEqual(packet["pair_updates"], {pair: ""})
            path = session / "draft" / ll.update(pair)
            valid = example(self.source).replace(one, one + two)
            for bad in [valid.replace(one + two, two + one), valid.replace(two, one),
                        valid.replace("position_ids", "unrelated"), valid.replace("rotary", "surname")]:
                path.write_text(bad)
                with self.assertRaises(ValueError):
                    ll.publish(session, audit=True)
            path.write_text(valid)
            scripts = Path(__file__).resolve().parent
            plan = runpy.run_path(str(scripts.parents[1] / "ascend-pr-review/scripts/plan.py"))
            skills = self.peer / "skills"
            (skills / "learn-lessons/scripts").symlink_to(scripts)
            ll.publish(session, audit=True)
            ll.publish(session)
            self.assertTrue(self.prs[0]["draft"])
            head = self.prs[0]["head"]
            ll.git(self.peer, "fetch", "origin", head)
            ll.git(self.peer, "merge", "--no-edit", "FETCH_HEAD")
            ll.git(self.peer, "push", "origin", "main")
            self.assertIsNone(ll.prepare(self.repo, "12"))
            load = plan["learned_decisions"]
            jobs = {other: [1], KEY: [0]}
            files = ["model/position_ids.py"]
            self.assertEqual(load({KEY: [0]}, files, skills), [])
            self.assertEqual(load(jobs, ["model/else.py"], skills), [])
            hints = load(jobs, files, skills)
            self.assertEqual(len(hints), 1)
            self.assertIn("rewind the cursor", hints[0])
            self.assertNotIn(one, hints[0])
            newer = valid.replace(one + two, "a" * 64).replace("rewind the cursor", "restore the cursor")
            (self.peer / ll.update(pair)).write_text(valid + "\n" + newer)
            self.assertEqual(load(jobs, files, skills), [hints[0].replace("rewind", "restore")])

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
        ll.publish(session, audit=True)
        self.assertFalse(self.prs)
        self.advance("further")
        self.fail_once = True
        with self.assertRaisesRegex(ValueError, "interrupted"):
            ll.publish(session)
        previous_head = git(self.peer, "rev-parse", "HEAD")
        self.advance("unrelated-between-push-and-pr")
        ll.publish(session)
        ll.publish(session)
        self.assertEqual(len(self.prs), 1)
        self.assertTrue(self.prs[0]["draft"])
        self.assertEqual(set(self.prs[0]), {"head", "base", "title", "body", "draft", "number", "html_url", "state"})
        for field in ("title", "body"):
            self.assertNotRegex(self.prs[0][field], r"[@#]|https?://|r-pr-review")
        head = self.prs[0]["head"]
        self.assertNotRegex(git(self.bare, "log", "-1", "--format=%B", head), r"[@#]|https?://")
        self.assertEqual(git(self.bare, "rev-parse", head + "^"), previous_head)
        self.assertEqual(git(self.repo, "status", "--porcelain"), status)
        self.assertEqual(
            set(git(self.bare, "diff", "--name-only", "main..." + head).splitlines()),
            {ll.update(KEY)},
        )
        self.assertRegex(head, r"^learn/[0-9a-f]{20}$")
        self.assertEqual(git(self.bare, "log", "-1", "--format=%an %cn", head), " ".join([ll.IDENTITY]*2))
        self.assertEqual(git(self.bare, "show", head + ":" + ll.update(KEY)), example(self.source).strip())
        self.assertNotRegex(self.output.getvalue(), r"example.invalid|private-person|testperson|github.com|r-pr-review")
        git(self.peer, "fetch", "origin", head)
        git(self.peer, "merge", "--no-edit", "FETCH_HEAD")
        git(self.peer, "push", "origin", "main")
        self.assertIsNone(ll.prepare(self.repo, "12"))
        self.source += "4"
        second = ll.prepare(self.repo, "12")
        notes = self.edit(second)
        ll.publish(second, audit=True)
        notes.write_text(example(self.source))
        with self.assertRaisesRegex(ValueError, "Preserve"):
            ll.publish(second)

    def test_noop_extraneous_path_wrong_evidence_and_conflict(self):
        session = ll.prepare(self.repo, "12")
        ll.publish(session)
        bad = session / "draft" / "extraneous"
        bad.write_text("unrelated")
        with self.assertRaisesRegex(ValueError, "Unexpected edit"):
            ll.publish(session)
        bad.unlink()
        notes = self.edit(session)
        notes.write_text(example(self.source + "4"))
        with self.assertRaisesRegex(ValueError, "evidence"):
            ll.publish(session)
        notes.write_text(example(self.source))
        with self.assertRaisesRegex(ValueError, "audit"):
            ll.publish(session)
        ll.publish(session, audit=True)
        notes.write_text(example(self.source).replace("rotary", "sparse"))
        with self.assertRaisesRegex(ValueError, "audit"):
            ll.publish(session)
        notes.write_text(example(self.source))
        self.advance(self.path + "/SKILL.md")
        with self.assertRaisesRegex(ValueError, "Remote changed"):
            ll.publish(session)
        self.assertFalse(self.prs)
        self.assertEqual(ll.git(self.bare, "branch", "--list", "learn/*"), "")

    def test_private_edits_blocked(self):
        session = ll.prepare(self.repo, "12")
        notes = self.edit(session)
        ll.publish(session, audit=True)
        for value in [
            "private_person", "private person", "privateperson", "testperson", "firstname", "surname",
            "other Name", "reviewer asked", "according to", "requested by", "pull request", "pr1234",
            "owner", "name" + chr(64) + "example.com", chr(64) + "someone", "＠someone",
            "https://example.invalid", "[user](link)", "a%40b", "#" + "123", "someone.example",
            "<user>", "someone\u200b", "testperson-pr-review",
        ]:
            with self.subTest(value=value):
                notes.write_text(example(self.source).replace("rotary", value))
                with self.assertRaises(ValueError):
                    ll.publish(session)
        self.assertFalse(self.prs)
        self.assertEqual(ll.git(self.bare, "branch", "--list", "learn/*"), "")

    def test_stale_source_and_private_session(self):
        session = ll.prepare(self.repo, "12")
        self.assertNotRegex((session / "review.json").read_text(), "private-person|testperson|github.com|r-pr-review")
        self.edit(session)
        ll.publish(session, audit=True)
        self.source += "4"
        with self.assertRaisesRegex(ValueError, "Upstream review changed"):
            ll.publish(session)
        self.assertFalse(self.prs)
        self.assertEqual(ll.git(self.bare, "branch", "--list", "learn/*"), "")

    def test_no_automatic_requests_when_owner_file_appears(self):
        session = ll.prepare(self.repo, "12")
        self.edit(session)
        ll.publish(session, audit=True)
        (self.peer / ".github").mkdir()
        self.advance(".github/CODEOWNERS")
        ll.publish(session)
        self.assertEqual(len(self.prs), 1)
        self.assertTrue(self.prs[0]["draft"])
        for key in ("reviewers", "requested_reviewers", "assignees", "labels"):
            self.assertNotIn(key, self.prs[0])

    def test_retry_rejects_unverified_commit_identity(self):
        session = ll.prepare(self.repo, "12")
        self.edit(session)
        ll.publish(session, audit=True)
        self.fail_once = True
        with self.assertRaisesRegex(ValueError, "interrupted"):
            ll.publish(session)
        git = ll.git
        branch = git(self.bare, "branch", "--format=%(refname)", "--list", "learn/*")
        git(self.peer, "fetch", "origin", branch)
        # Identical files and title with personal commit metadata must still be rejected.
        forged = git(self.peer, "commit-tree", "FETCH_HEAD^{tree}", "-p", "main", "-m", ll.TITLE)
        git(self.peer, "push", "--force", "origin", forged + ":" + branch)
        with self.assertRaisesRegex(ValueError, "metadata"):
            ll.publish(session)
        self.assertFalse(self.prs)


if __name__ == "__main__":
    unittest.main()
