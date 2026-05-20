import unittest

from lib.formatter import format_default_greeting, format_named_greeting


class FormatterTest(unittest.TestCase):
    def test_format_default_greeting_uses_shared_defaults(self) -> None:
        self.assertEqual(
            format_default_greeting(),
            "[demo] Hello, platform engineer!",
        )

    def test_format_named_greeting_uses_shared_normalization(self) -> None:
        self.assertEqual(format_named_greeting("  Maya "), "[demo] Hello, Maya!")

    def test_format_named_greeting_handles_blank_names(self) -> None:
        self.assertEqual(format_named_greeting("   "), "[demo] Hello, friend!")


if __name__ == "__main__":
    unittest.main()
