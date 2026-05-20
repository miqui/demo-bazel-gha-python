"""CLI that depends on the shared formatter library."""

from __future__ import annotations

from lib.formatter import format_default_greeting


def main() -> None:
    print(format_default_greeting())


if __name__ == "__main__":
    main()
