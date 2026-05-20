# Example change: shared library fanout

## Changed file

`lib/messages.py`

## Story

A developer changes shared message behavior such as fallback naming, punctuation, or banner formatting.

## Demo takeaway

This is the wider-impact scenario used by `ci-bazel-demo.yml`.

Selected Bazel targets:

- `//lib:messages`
- `//lib:formatter`
- `//app:hello_cli`
- `//app:greet_cli`
- `//tests:messages_test`
- `//tests:formatter_test`
- `//tests:greet_cli_test`

## Why this matters

This scenario makes the shared dependency fanout visible. A single low-level change affects multiple downstream targets.
