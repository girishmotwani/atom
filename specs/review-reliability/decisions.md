# Decisions

## Scope and approvals

The developer requested three reviews per each of two distinct models, continuation after Go-tool failures, and default child CLI update suppression. The two-model/three-run defaults already existed and remain overridable.

The developer selected nonzero exit after failed Go checks while still producing model reviews and the report. The approved [design](phase-01-defaults-and-continuation/design-spec.md) preserves strict opt-in, explicit Python False, source/compiler integrity checks and existing report fields. No automatic retries, alternate-model recovery or token-budget preflight are implemented.

## Evidence choice

Approved focused failing Python regressions and bounded reuse of merged #34 startup-control evidence instead of a new live-model spike. [Regression proof](regression-evidence.md) demonstrates missing default update flags and zero model dispatch after failed Go checks. Prior startup evidence did not establish the sole historical timeout cause.

This repository's tooling is Python and has no root Go module. Use the affected pytest suites and documentation checks rather than inventing Go atom check or race evidence. The [test specification](phase-01-defaults-and-continuation/test-spec.md) maps all ten approved behaviors; [TDD evidence](phase-01-defaults-and-continuation/tdd-log.md) and [verification](phase-01-defaults-and-continuation/verification.md) preserve actual command output.

## Implementation judgments

Retained the CLI flag as an idempotent compatibility spelling; explicit False is a programmatic override, not a new update-enable CLI option. Default suppression is forwarded through the shared invocation APIs without changing deadlines or MCP policy.

Migrated old default fail-before-model assertions to explicit strict mode and added non-strict dispatch/evidence checks. Preserved explicit-False invocation tests. Fixed a forwarding test's incomplete toolchain double using the real typed evidence object and used clean model replies in PR failure-policy tests so extraction errors cannot mask the exit contract. These expectation changes implement the approved policy, not weakened tests.

Typed control setup failures become failed diagnostic evidence. Executable verification during selected/control checks remains outside that catch. A failing source-mutation regression required moving the existing final candidate fingerprint check beyond the controls-only branch so newly continuing selected-build timeouts retain protection. No general snapshot policy was added.

Updated directly dependent canonical/packaged guidance and kept JSON schema 3. No new dependencies, installed-package refresh or unrelated source changes.

## Review disposition and publication

Independent reviewers differ from author GPT-6.1 Sol. Claude Sonnet 5.5 supplied three readable focused reviews; Gemini 3.8 Flash supplied two plus one successful separately approved supplementary review. The supplementary run stopped after its first success, with no findings. Failed or unreadable attempts were not counted as usable opinions.

The developer explicitly accepted tool-generated working-file changes and chose not to expand ordinary-path fingerprinting. Compiler-diagnostic bounds/framing and report readability were assigned to #14. Other reviewer concerns were rejected with reasons in the [review summary](phase-01-defaults-and-continuation/review.md). No unresolved critical/high findings remained.

The developer authorized commit, push and PR publication after review and fresh verification. The affected suites passed 495 cases immediately before the implementation commit. Opened PR #35; merging remains a human-only gate.

## PR artifact cleanup

At the developer's request, removed standalone investigation and per-attempt review reports unrelated to the behavior this PR changes. Replaced the operational chronology with concise review, findings and decisions. Retained the feature design, regression proof, test mapping, TDD output and verification. Issue #14 retains the separate diagnostic-recovery repair requirements.

This cleanup changes documentation only: no production code, tests, new model calls or history rewriting. Validate relative links, whitespace and unchanged non-artifact paths, then commit and push this scoped cleanup to PR #35 without merging.

Cleanup validation: python tools\check_links.py reported 673 relative links, all resolving; git diff --check exited 0. Verified all four removed reports are absent, retained Markdown has no references to them, and all seven changed paths are feature audit documents. Production/test/guidance files are unchanged, so the prior 495-case verification remains applicable; no redundant code test or model batch was run for documentation cleanup.
