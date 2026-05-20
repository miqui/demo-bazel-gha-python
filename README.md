# Bazel + GitHub Actions target-aware Python demo

This repo is a small demo for platform engineers who want to show a simple division of labor:

- **GitHub Actions orchestrates CI**
- **Bazel provides target awareness**

The example stays intentionally small and honest. The Bazel workflow in this repo is a **manual, scenario-driven MVP**. It does **not** implement production-grade changed-target detection.

## What this demonstrates

- A naive GitHub Actions baseline that runs the whole Python demo on every change
- A Bazel-oriented workflow that manually selects a narrower set of impacted targets for a demo scenario
- Shared dependency fanout from `//lib:messages` into other targets so impact is visible in presentations

## Repo structure

- `MODULE.bazel` - Bzlmod setup for `rules_python`
- `.bazelrc` - small local defaults
- `.github/workflows/ci-baseline.yml` - naive full-repo CI comparison
- `.github/workflows/ci-bazel-demo.yml` - manual scenario-based Bazel demo workflow
- `app/` - CLI entrypoints
- `lib/` - shared Python libraries
- `tests/` - unit tests
- `docs/` - architecture note, demo script, scenario matrix, presentation outline
- `examples/changes/` - example change scenarios used in the walkthrough

## Target graph

Primary demo targets:

- `//lib:messages`
- `//lib:formatter`
- `//app:hello_cli`
- `//app:greet_cli`
- `//tests:unit`

Fanout:

```text
//lib:messages
  └── //lib:formatter
        ├── //app:hello_cli
        ├── //app:greet_cli
        ├── //tests:formatter_test
        └── //tests:greet_cli_test

//lib:messages
  └── //tests:messages_test
```

## Demo scenarios

1. **Leaf/app change**
   - Example file: `app/greet.py`
   - Narrow impact: `//app:greet_cli`, `//tests:greet_cli_test`
2. **Shared library change**
   - Example file: `lib/messages.py`
   - Wider impact through shared dependency fanout

See `docs/scenario-matrix.md` and `examples/changes/` for details.

## File-to-target map

- `app/hello.py` -> `//app:hello_cli`
- `app/greet.py` -> `//app:greet_cli`
- `lib/messages.py` -> `//lib:messages`
- `lib/formatter.py` -> `//lib:formatter`
- `tests/test_messages.py` -> `//tests:messages_test`
- `tests/test_formatter.py` -> `//tests:formatter_test`
- `tests/test_greet_cli.py` -> `//tests:greet_cli_test`

## Workflows

### 1) Naive baseline

`.github/workflows/ci-baseline.yml`

This workflow intentionally runs everything every time:

- `python -m unittest discover ...`
- `python -m app.hello`
- `python -m app.greet "Platform Team"`

### 2) Bazel demo workflow

`.github/workflows/ci-bazel-demo.yml`

This workflow is triggered manually with one of three scenarios:

- `leaf_app_change`
- `shared_lib_change`
- `full_repo`

The workflow then runs a **preselected** set of Bazel targets for that scenario.

## Local usage

### Python baseline commands

```bash
python3 -m unittest discover -s tests -p 'test_*.py' -v
python3 -m app.hello
python3 -m app.greet Demo
```

### Bazel commands

If Bazel or Bazelisk is installed:

```bash
bazel build //app:hello_cli //app:greet_cli
bazel test //tests:unit
bazel run //app:greet_cli -- Demo
```

## MVP boundaries

This repo intentionally does **not** include:

- remote cache
- remote execution
- deployment or release steps
- matrix builds
- benchmark theater
- production-grade automatic change-impact analysis

## Next obvious optimization

If this were extended beyond MVP, the next step would be **caching** and then a real changed-target detection strategy.

## Verification status

- Python code and baseline commands were validated locally
- Bazel files were scaffolded, but local Bazel execution was **not** verified in this environment because Bazel/Bazelisk is not installed locally
