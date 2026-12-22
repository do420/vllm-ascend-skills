"""Local-only evaluation of technical routing and incremental updates."""
import contextlib
import io
import json
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
MODEL = SKILLS / "ascend-model-adapt"
ROUTE = runpy.run_path(str(MODEL / "scripts/reviewers.py"))
ROSTER = json.loads(ROUTE["ROSTER"].read_text())


class Routing(unittest.TestCase):
    def test_every_role_has_a_private_brief(self):
        for profile in ROSTER.values():
            brief = ROUTE["brief"](profile["id"], ROSTER)
            self.assertIn("full merge-base diff", brief)
            self.assertIn("nearby valid case", brief)
            self.assertNotIn(profile["id"], brief)
            self.assertNotIn("-pr-review", brief)
            self.assertFalse(ROUTE["PRIVATE"]["contains_identity"](brief, ROSTER))

    def test_updates_reach_only_the_matching_role(self):
        first, second = list(ROSTER.values())[:2]
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            for profile in (first, second):
                shutil.copytree(SKILLS / profile["name"], base / profile["name"])
            updated = base / "learn-lessons/references/updates" / (first["id"] + ".md")
            updated.parent.mkdir(parents=True)
            marker = "f" * 32
            updated.write_text("### Check " + marker + "\n\n- Probe compare second page strides.\n")
            matching = ROUTE["brief"](first["id"], ROSTER, base)
            self.assertIn("compare second page strides", matching)
            self.assertNotIn(marker, matching)
            self.assertNotIn("compare second page strides", ROUTE["brief"](second["id"], ROSTER, base))
            updated.write_text("Unexpected reference " + chr(64) + "test")
            with self.assertRaises(ValueError):
                ROUTE["brief"](first["id"], ROSTER, base)

    def test_route_hides_logins_and_paths(self):
        first, second = list(ROSTER)[:2]
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            (base / ".github").mkdir()
            owners = ["unknown-person", first, second]
            policy = "/src " + " ".join(chr(64) + x for x in owners) + "\n"
            (base / ".github/CODEOWNERS").write_text(policy)
            for args in [["init", "-q"], ["add", "."], ["-c", "user.name=test", "-c",
                         "user.email=test" + chr(64) + "example.invalid", "commit", "-qm", "setup"]]:
                subprocess.run(["git", "-C", directory, *args], check=True, capture_output=True)
            argv = ["route", "--repo", directory, "--base", "HEAD", "--author", first, "src/" + first]
            output = io.StringIO()
            with patch.object(sys, "argv", argv), contextlib.redirect_stdout(output):
                ROUTE["main"]()
            result = output.getvalue()
            self.assertNotIn(ROSTER[first]["id"], result)
            self.assertIn(ROSTER[second]["id"], result)
            self.assertIn("private path", result)
            self.assertIn("No local profile", result)
            self.assertFalse(ROUTE["PRIVATE"]["contains_identity"](result, owners))


if __name__ == "__main__":
    unittest.main()
