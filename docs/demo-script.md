# Demo script

## Audience

Platform engineers evaluating whether Bazel can make CI more target-aware while still using GitHub Actions as the orchestration layer.

## 5-minute walkthrough

### 1. Start with the baseline

Show `.github/workflows/ci-baseline.yml`.

Narration:

> This is the control case. GitHub Actions checks out the repo, sets up Python, then runs the entire test and smoke-test sequence on every change.

### 2. Show the target graph

Open `README.md` or `docs/architecture.md`.

Narration:

> The repo is tiny, but we have a meaningful graph: `messages` feeds `formatter`, which feeds both CLIs and the demo tests.

### 3. Show the leaf change scenario

Open `examples/changes/leaf_app_change.md`.

Narration:

> If the change is isolated to `app/greet.py`, the likely impact is the `//app:greet_cli` target and its narrow CLI test.

Open `.github/workflows/ci-bazel-demo.yml` and point at the `leaf_app_change` case.

Narration:

> In the Bazel demo workflow, we manually choose that scenario and run only the affected CLI target plus its narrow CLI test. This is not automatic detection; it is a presentation-friendly MVP.

### 4. Show the shared library fanout scenario

Open `examples/changes/shared_lib_change.md`.

Narration:

> If `lib/messages.py` changes, the impact fans out. Now the owning shared target, the formatter, both CLIs, and tests are relevant.

Point at the `shared_lib_change` case in the workflow.

Narration:

> Same orchestrator, but Bazel gives us named targets that let us describe a narrower, graph-aware execution plan.

### 5. End with the honest caveat

Narration:

> This repo does not implement production-grade changed-target detection. That is deliberately out of scope. The demo is about the shape of the solution and the roles of GitHub Actions versus Bazel.

## Closing line

> GitHub Actions is the workflow shell. Bazel is the graph. The win is not "using Bazel in CI" in the abstract; it is being able to talk about and run CI at the target level.
