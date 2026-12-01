# Findings

## Accepted limitation

Ordinary/non-candidate review paths do not fingerprint changed Go files across tool checks. The captured diff remains frozen, but tool-generated working-file changes are not detected on these paths. The developer explicitly accepts generated-file changes and declined broader fingerprinting as a blocker. Existing candidate snapshot and in-use executable checks remain intact.

## Follow-up outside this PR

Failed control diagnostics are included in prompts without size bounds or clear data framing; long diagnostics also make Markdown tables unwieldy. Bounded/framed diagnostic handling and related prompt-budget recovery are tracked in [issue #14](https://github.com/girishmotwani/atom/issues/14), not implemented by this phase.

## Verification limits

The affected Python suites passed 495 cases; see [verification](phase-01-defaults-and-continuation/verification.md). No root Go module exists, so this is not Go atom check, race or native Linux/macOS evidence. Update suppression removes a startup variable, not every possible reviewer failure. No installed-package refresh is included.

No unresolved critical/high findings remain after the developer's risk acceptance. See the [review summary](phase-01-defaults-and-continuation/review.md) for participation and triage.
