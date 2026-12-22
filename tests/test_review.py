import contextlib
import io
import unittest
from unittest.mock import patch
from scripts import review


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.comment = {"path": "a.py", "line": 42, "body": "Does the native branch restore the input dtype?"}
        self.draft = {"pr": 1, "head": "a" * 40, "comments": [self.comment]}
        self.calls = []
        self.phase = 0
        self.changed = False
        self.existing = []
        self.file = {"filename": "a.py", "patch": "@@ -20,2 +41,3 @@ def f():\n old\n+new\n x"}

    def api(self, path, pages=False, payload=None):
        if path == "user":
            return {"login": "fixture"}
        if pages:
            return [self.file] if "/files?" in path else self.existing
        if payload:
            self.calls.append(payload)
            return {"html_url": "https://example.invalid/"}
        self.phase += 1
        head = "b" * 40 if self.phase > 1 and self.changed else "a" * 40
        return dict(state="open", head={"sha": head}, base={"sha": "c" * 40}, changed_files=1)

    def invoke(self, post=True):
        with patch.object(review, "api", self.api), contextlib.redirect_stdout(io.StringIO()):
            review.run(self.draft, post)

    def test_preview_and_comment(self):
        self.invoke(False)
        self.assertEqual(self.calls, [])
        self.invoke()
        self.assertEqual(self.calls, [{"commit_id": "a" * 40, "event": "COMMENT",
                                       "comments": [dict(self.comment, side="RIGHT")]}])

    def test_stale_head(self):
        self.changed = True
        with self.assertRaises(ValueError):
            self.invoke()
        self.assertFalse(self.calls)

    def test_invalid_comments(self):
        for body in ("", chr(64) + "somebody", "see " + chr(35) + "27"):
            self.comment["body"] = body
            with self.assertRaises(ValueError):
                self.invoke()
        self.comment.update(body="Any caller?", line=43)
        with self.assertRaises(ValueError):
            self.invoke()
        self.comment.update(line=42)
        self.existing = [dict(self.comment)]
        with self.assertRaises(ValueError):
            self.invoke()
        self.assertFalse(self.calls)

    def test_diff(self):
        patch_text = "@@ -3 +4,2 @@\n-a\n+b\n+c\n@@ -8 +15,2 @@\n a\n+z"
        self.assertEqual(review.additions(patch_text), {4, 5, 16})


if __name__ == "__main__":
    unittest.main()
