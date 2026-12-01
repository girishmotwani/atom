# Findings

## Accepted implementation evidence

The baseline already selected two default models and three runs each. This phase makes child update suppression the shared default and continues after ordinary required-Go and diagnostic-control failures, retaining failure evidence/nonzero exit and explicit strict mode. The newly continuing selected-build timeout path preserves its existing candidate source-fingerprint check. See [verification](phase-01-defaults-and-continuation/verification.md) and [TDD evidence](phase-01-defaults-and-continuation/tdd-log.md): 495 affected Python tests passed. No source changes have followed that verification.

## Prompt-budget cause and tracked repair

The [original partial report](phase-01-defaults-and-continuation/review.md) had Gemini 3/3 and Claude 0/3. The [log investigation](phase-01-defaults-and-continuation/claude-exit-investigation.md) proves Claude rejected 251127/251127/251123 tokens against a 200000 budget, not a timeout. The caller-prepared full-file packet was too large.

The requested durable repair is logged on existing #14: https://github.com/girishmotwani/atom/issues/14#issuecomment-7311769584. It requires safe error classification, avoiding identical doomed queued calls, coverage-preserving evidence adjustment or an approved alternate, bounded attempts and honest outcomes. Automatic recovery is tracked, not implemented in this accepted source diff.

## Focused primary and alternate history

The approved smaller packet contains 140248 UTF-8 bytes; the exact logical prompt is 212009 bytes (formerly 575272). All 18 changed files remain in the full diff, with focused module declarations, complete changed definitions, helpers and approved spec instead of whole-file copies. This is not equivalent whole-file context or an authoritative token estimate. Snapshot hashes before and after primary and alternate match.

[Focused primary report and triage](phase-01-defaults-and-continuation/review-focused.md): Claude completed 3/3 readable reviews; Gemini completed three calls but only 2/3 readable reviews. Gemini run 3 was invalid JSON. Claude's oversized-prompt blocker was removed for these three calls.

[Approved alternate attempt](phase-01-defaults-and-continuation/review-focused-fallback.md): GPT-5.4 availability probe exited 1, so no alternate review calls occurred. Underlying probe cause is not established by the safe report. At that point the two-model/three-usable-reviews-each goal was unmet. The subsequently approved supplementary run below completes it.

The local audit wrapper initially misparsed the primary Markdown rows as zero counts and skipped the approved alternate. Its metadata was corrected against the unchanged actual report and explicit unreadable-run list, then the single already-approved alternate was attempted. This was an audit-wrapper bug, not an Atom participation bug or a repeat of the primary run.

## Developer triage on 2026-12-01

Source-integrity finding: accepted limitation, not a blocker or requested repair. The developer explicitly considers tool-generated file modifications acceptable and chose to ignore this concern. Ordinary/non-candidate runs do not fingerprint changed Go files across tool checks (review.py:354-374); captured diff bytes remain frozen. Existing candidate/selected-compiler protections remain unchanged. No broader fingerprinting work or removal of current checks is authorized.

Compiler diagnostics: follow-up approved and added to the body of [issue #14](https://github.com/girishmotwani/atom/issues/14), under Compiler diagnostic bounds and framing. Failed control details enter prompts unbounded/unframed (toolchain.py:112-113); the same details can make large Markdown tables (report.py:953-955). The repair now explicitly covers per-diagnostic/aggregate bounds, untrusted-data framing, visible reduction with privacy-safe retained evidence, final-request budget reassessment, readable reports and focused edge-case tests. This is tracked work, not implemented automatic recovery or a selected truncation design.

All returned messages were read individually and consolidated with evidence and rejection reasons in the focused report. High-severity triage is now resolved by the developer's risk acceptance. No source fixes were requested. The subsequent supplementary Gemini result below resolves the missing readable response. No unresolved critical/high findings remain after the developer's explicit source-integrity risk acceptance.

## Remaining limits

PR #34's isolated ping combined MCP exclusions and update suppression; it did not establish the sole historical timeout cause. This phase removes an update-related startup variable, not every failure. Root Go checks were explicitly not run (no go.mod); this is not Go atom check, race or native Linux/macOS evidence. The installed package/plugin remains unchanged; live calls used the checkout via child-only PYTHONPATH. The developer subsequently authorized conditional commit/push/PR publication after review and fresh verification; installation and merge remain outside scope.


## Completed independent review and fresh shipping verification

The developer approved up to three supplementary Gemini attempts, stopping at first success. [Attempt 1](phase-01-defaults-and-continuation/review-gemini-retry.md) completed successfully with one probe and one review, no findings; attempts 2 and 3 were not launched. Gemini now has three readable focused reviews across the original two plus this supplementary one; Claude has three readable focused reviews. Both models differ from author GPT-6.1 Sol. Earlier failed/unreadable/alternate attempts remain recorded, not relabelled as successful.

The regenerated focused context retains the same 75 complete definitions/helpers, module declarations/imports, spec and verification scope. Presentation differs: 141035-byte context and 212525-byte logical prompt; exact hashes are in the supplementary report. Full 18-file source/diff snapshot remains unchanged. This is not a new whole-file or token-fit guarantee.

No unresolved critical/high findings remain: the sole high-severity source-integrity concern was explicitly accepted by the developer. Compiler diagnostics/report bounds remain tracked on #14, not silently fixed or claimed complete. Fresh pre-publication affected verification passed 495 cases in 73.11s (0:01:13); complete output is appended to verification.md. This is Python boundary evidence, not Go atom check, full-project coverage or cross-platform execution.
