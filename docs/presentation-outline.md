# Presentation outline

## Slide 1 - Problem

- CI often runs too much work for small changes
- GitHub Actions is great at orchestration but not inherently target-aware

## Slide 2 - Thesis

- Keep GitHub Actions for workflow orchestration
- Use Bazel to express the build and test graph as named targets

## Slide 3 - Demo repo shape

- Small Python repo
- Two Python libraries, two CLIs, unit tests
- A visible shared dependency fanout

## Slide 4 - Baseline

- Show `ci-baseline.yml`
- Message: every change triggers the same full set of steps

## Slide 5 - Target-aware demo

- Show `ci-bazel-demo.yml`
- Message: scenario-driven manual target selection illustrates narrower execution

## Slide 6 - Two scenarios

- Leaf change in `app/greet.py`
- Shared change in `lib/messages.py`

## Slide 7 - Honest limitations

- No automatic changed-target detection in MVP
- No remote cache or remote execution
- No benchmark theater

## Slide 8 - Next step

- Add caching first
- Then add real changed-target detection
