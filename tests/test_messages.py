import unittest

from lib.messages import banner, default_audience, normalize_name, punctuation


class MessagesTest(unittest.TestCase):
    def test_default_audience_is_platform_engineer(self) -> None:
        self.assertEqual(default_audience(), "platform engineer")

    def test_normalize_name_trims_whitespace(self) -> None:
        self.assertEqual(normalize_name("  Sam  "), "Sam")

    def test_normalize_name_falls_back_for_blank_values(self) -> None:
        self.assertEqual(normalize_name("   "), "friend")

    def test_shared_message_primitives_are_stable(self) -> None:
        self.assertEqual(banner(), "[demo]")
        self.assertEqual(punctuation(), "!")


if __name__ == "__main__":
    unittest.main()
