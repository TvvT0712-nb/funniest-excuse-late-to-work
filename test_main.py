"""Gate tests: UTF-8 text, 1-140 characters, not only whitespace."""

import unittest

from main import LINE


class GateTest(unittest.TestCase):
    def test_length_within_gate(self) -> None:
        self.assertGreaterEqual(len(LINE), 1)
        self.assertLessEqual(len(LINE), 140)

    def test_single_line_not_blank(self) -> None:
        self.assertTrue(LINE.strip())
        self.assertNotIn("\n", LINE)

    def test_utf8_encodable(self) -> None:
        self.assertEqual(LINE.encode("utf-8").decode("utf-8"), LINE)


if __name__ == "__main__":
    unittest.main()
