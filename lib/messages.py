"""Shared message primitives used by multiple demo targets."""

from __future__ import annotations


def default_audience() -> str:
    return "platform engineer"


def normalize_name(name: str) -> str:
    cleaned = name.strip()
    return cleaned or "friend"


def punctuation() -> str:
    return "!"


def banner() -> str:
    return "[demo]"
