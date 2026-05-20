import io
import unittest
from contextlib import redirect_stdout

from app.greet import main


class GreetCliTest(unittest.TestCase):
    def test_main_prints_named_greeting(self) -> None:
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            main(["Platform Team"])

        self.assertEqual(buffer.getvalue().strip(), "[demo] Hello, Platform Team!")


if __name__ == "__main__":
    unittest.main()
