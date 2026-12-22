"""Use python3 scripts/test_prd.py. Only test-specific temporary paths are written."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class RevisionTests(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.base = Path(work.name)
        self.docs = self.base / "history"
        self.seed = self.base / "first.md"
        self.seed.write_text("# Title\n\nFirst rule\n\nSecond rule\n", encoding="utf-8")

    def call(self, *args, ok=True):
        result = subprocess.run([sys.executable, str(Path(__file__).with_name("prd.py")),
                                 "--dir", str(self.docs), *args],
                                capture_output=True, encoding="utf-8")
        self.assertEqual(result.returncode, 0 if ok else 2, result.stderr)
        return result.stdout

    def save(self, revision, prior=None, *args, ok=True):
        base_args = ["--body", str(self.seed)] if not prior else ["--from", prior]
        return self.call("--version", revision, "--product", "2.2.2",
                         "--status", "draft", "--what", "change " + revision,
                         "--why", "editing", "--evidence", "F1 pending",
                         *base_args, *args, ok=ok)

    def snapshots(self):
        return {f.name: f.read_bytes() for f in self.docs.glob("*.md")}

    def test_full_history_and_numeric_order(self):
        self.save("1.0")
        prev = "1.0"
        for v in ["1.1", "1.2", "1.10", "2.0", "2.2", "2.2.2"]:
            old = self.snapshots()
            self.save(v, prev, "--replace", "First" if prev == "1.0" else prev, v)
            new = self.snapshots()
            self.assertEqual(len(new), len(old) + 1)
            self.assertTrue(old.items() <= new.items())
            prev = v
        last = new["PRD-v2.2.2.md"].decode()
        self.assertIn("2.2.2 rule\n\nSecond rule", last)
        self.assertIn("累计版本记录 · 7", last)
        self.assertIn("PRD-v1.10.md", last)
        self.assertIn("change 1.0", last)
        self.assertIn("7 snapshots", self.call("--check"))

    def test_version_and_anchors(self):
        self.save("1.0")
        before = self.snapshots()
        for v, prev in [("1.0", "1.0"), ("1.0.0", "1.0"), ("0.9", "1.0"),
                        ("../file", "1.0"), ("01.1", "1.0"), ("1.2", "1.1")]:
            self.save(v, prev, ok=False)
        for anchor in ["missing", "", "rule"]:
            self.save("1.1", "1.0", "--replace", anchor, "new", ok=False)
        self.assertEqual(before, self.snapshots())

    def test_preview_and_status_only(self):
        self.save("1.0", None, "--lang", "en")
        before = self.snapshots()
        diff = self.save("1.1", "1.0", "--replace", "Second", "Third", "--dry-run")
        self.assertIn("+Third rule", diff)
        self.assertEqual(before, self.snapshots())
        self.save("1.1", "1.0", "--status", "verified")
        latest = self.snapshots()["PRD-v1.1.md"].decode()
        self.assertIn("Second rule", latest)
        self.assertIn("Revision history · 2", latest)
        self.assertIn("verified", latest)
        self.call("--check")

    def test_gaps_and_broken_history(self):
        self.save("1.0")
        self.save("1.1", "1.0")
        first = self.docs / "PRD-v1.0.md"
        first.rename(self.base / "detached.md")
        self.call("--check", ok=False)
        self.save("1.2", "1.1", ok=False)
        (self.base / "detached.md").rename(first)
        first.write_text(first.read_text(encoding="utf-8").replace("editing", "other"),
                         encoding="utf-8")
        self.call("--check", ok=False)
        self.assertEqual(len(self.snapshots()), 2)


if __name__ == "__main__":
    unittest.main()
