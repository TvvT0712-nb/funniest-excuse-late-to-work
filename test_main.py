"""Gate + brief tests for the one-line late-to-work excuse revision.

Gate (kit RULES): /output/entry.txt is UTF-8 text of 1 to 140
characters, not only white space. Brief: a funny excuse for being
late to work, setup and punchline, original twist, tight and
sayable to a boss, relatable and harmless.
"""

import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from main import LINE  # noqa: E402

CLICHES = ("traffic", "alarm", "overslept", "grandma", "dog ate")


class TestLine(unittest.TestCase):
    def test_gate_length(self):
        self.assertTrue(1 <= len(LINE) <= 140)
        self.assertTrue(LINE.strip())

    def test_single_line_single_sentence(self):
        self.assertNotIn("\n", LINE)
        self.assertEqual(LINE.count("."), 1)
        self.assertTrue(LINE.endswith("."))

    def test_no_cliches(self):
        for word in CLICHES:
            self.assertNotIn(word, LINE.lower())

    def test_excuse_framing_and_punch_last(self):
        self.assertIn("late", LINE.lower())
        # The punch phrase lands at the very end, not mid-line.
        self.assertTrue(LINE.endswith("in person."))

    def test_program_writes_entry(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = pathlib.Path(tmp) / "entry.txt"
            env = {"ENTRY_OUT": str(out), "PATH": os.environ.get("PATH", "")}
            subprocess.run(
                [sys.executable, "-P", "-s", str(ROOT / "main.py")],
                check=True,
                env=env,
                timeout=30,
            )
            text = out.read_text(encoding="utf-8")
            self.assertEqual(text, LINE)
            self.assertTrue(1 <= len(text) <= 140)


if __name__ == "__main__":
    unittest.main()
