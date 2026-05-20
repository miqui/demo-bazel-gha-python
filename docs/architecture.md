# Architecture note

## Intent

This repo demonstrates a CI story for platform engineers:

- GitHub Actions is the outer automation layer
- Bazel is the target graph and execution layer

The point is not to teach Bazel comprehensively. The point is to make **change scope** visible.

## Why the sample is shaped this way

The Python code is intentionally small, but the dependency graph is chosen to produce a visible fanout:

```text
lib/messages.py
  -> lib/formatter.py
     -> app/hello.py
     -> app/greet.py
     -> tests/test_formatter.py
     -> tests/test_greet_cli.py

lib/messages.py
  -> tests/test_messages.py
```

That gives two useful presentation moments:

1. A change in `app/greet.py` can be framed as a narrow leaf change
2. A change in `lib/messages.py` fans out into multiple downstream build and test targets

## Target inventory

- `//lib:messages` - shared message primitives
- `//lib:formatter` - depends on `//lib:messages`
- `//app:hello_cli` - binary using shared formatter
- `//app:greet_cli` - binary using shared formatter
- `//tests:messages_test` - validates leaf library behavior
- `//tests:formatter_test` - validates shared formatting behavior
- `//tests:greet_cli_test` - validates the narrow greet-only CLI path
- `//tests:unit` - test suite for demo convenience

## File-to-target map

- `app/hello.py` -> `//app:hello_cli`
- `app/greet.py` -> `//app:greet_cli`
- `lib/messages.py` -> `//lib:messages`
- `lib/formatter.py` -> `//lib:formatter`
- `tests/test_messages.py` -> `//tests:messages_test`
- `tests/test_formatter.py` -> `//tests:formatter_test`
- `tests/test_greet_cli.py` -> `//tests:greet_cli_test`

## CI model

### Baseline workflow

The baseline workflow uses plain Python commands and always runs the whole demo. It exists to make the contrast obvious.

### Bazel workflow

The Bazel workflow is a manual demo, not an automated impacted-target engine.

A presenter chooses a scenario and the workflow runs the matching Bazel targets. This is intentionally honest because the MVP goal is to show how Bazel *could* enable narrower execution, without pretending this repository already solves production change analysis.

## Explicit non-goals

- No automatic changed-target detection
- No remote cache or remote execution
- No deploy/release path
- No matrix or benchmark machinery
- No generic Bazel tutorial sprawl

## Extension path

A realistic next iteration would add:

1. cache strategy
2. changed-file to target mapping logic
3. stronger policy around fallback to full-repo execution
