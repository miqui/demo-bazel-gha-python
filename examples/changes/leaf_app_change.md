# Example change: leaf app change

## Changed file

`app/greet.py`

## Story

A developer tweaks the CLI argument help text or output behavior in the greet-only command.

## Demo takeaway

This is the narrow-impact scenario used by `ci-bazel-demo.yml`.

Selected Bazel targets:

- `//app:greet_cli`
- `//tests:greet_cli_test`

## Why this matters

The baseline workflow still runs the full suite, but the Bazel demo can talk about a scoped target decision.
