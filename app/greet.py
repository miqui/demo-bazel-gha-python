"""CLI that accepts a name and depends on the shared formatter library."""

from __future__ import annotations

import argparse
from typing import Optional, Sequence

from lib.formatter import format_named_greeting


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Greet a specific teammate.")
    parser.add_argument("name", help="Name to greet")
    return parser


def main(argv: Optional[Sequence[str]] = None) -> None:
    args = build_parser().parse_args(argv)
    print(format_named_greeting(args.name))


if __name__ == "__main__":
    main()
