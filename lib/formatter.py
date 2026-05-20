"""Formatting helpers that fan out to multiple application targets."""

from __future__ import annotations

from lib import messages


def format_default_greeting() -> str:
    return format_named_greeting(messages.default_audience())


def format_named_greeting(name: str) -> str:
    audience = messages.normalize_name(name)
    return f"{messages.banner()} Hello, {audience}{messages.punctuation()}"
