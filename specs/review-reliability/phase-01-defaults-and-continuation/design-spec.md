---
project: review-reliability
phase: phase-01-defaults-and-continuation
date: 2026-11-30
status: approved
---

# Reliable default review dispatch

## Purpose

Make ordinary atom review runs attempt the existing two-model, three-review-per-
model workload despite failed Go checks, with child CLI updates disabled by
default. Preserve failed-check evidence and nonzero exit status rather than
confusing a completed review with passing Go checks.

## Evidence base

Established:

- The [untouched baseline](../baseline.md) passed 240 existing CLI, invocation,
  Go-gate and compatible-control continuation tests on merged PR #34.
- [Focused regressions](../regression-evidence.md) produced three expected
  assertion failures: absent --no-auto-update on the default eight child calls,
  and zero rather than six reviews after failed Go evidence in Markdown/JSON
  modes. At proof time, production code had not been changed.
- The developer approved regression-first evidence and reusing #34's
  [startup-control proof](../../review-startup-controls/phase-01-no-auto-update/design-spec.md).
  Its [isolated ping](../../phase-tracking-guidance/phase-01-command-alignment/probe-isolated-result.md)
  proves acceptance of the child flag under the recorded combined configuration,
  not that updates were the sole timeout cause.
- Source inspection shows compatible-control checks are another blocking path;
  their failures must not silently restore a Go prerequisite for default review.

Assumptions/limits:

- Availability is external. This change cannot guarantee six successful model
  replies, eliminate every startup timeout, or make unavailable models available.
- Broad Go-failure continuation and new defaults still require implementation
  tests. The red proof is not a claim that the new behavior already works.

## Public surface and responsibilities

Callers continue using atom review with an explicit supported source. No new CLI
switch or exported type is needed. Retain the existing two default model IDs and
three runs per model, and retain explicit --model/--runs overrides.

Change no_auto_update's keyword-only default to True throughout run_review,
invoke_models, probe_models, probe_command and review_command. Preserve their
positional parameters. An explicit False remains a programmatic override; the
CLI defaults to suppression and retains --no-auto-update as a compatible,
idempotent spelling. Do not introduce a new update-enable switch.

Keep --strict-toolchain as an explicit fail-before-models mode. Keep
--skip-toolchain as a way to omit checks entirely. The normal path collects and
reports Go evidence rather than treating failed gates as permission to skip
model review.

Use the existing GateResult, ToolchainEvidence, CommandRunner, report renderers
and bounded executor. No general retry, fallback-model or startup-options layer.

## Behavior

1. With no model/count overrides, request three reviews from each of the two
   existing distinct default models. Availability probes are separate: two
   successful probes plus six review calls. Keep bounded concurrency, ordering,
   stdin prompts, structured response extraction and 60/600-second deadlines.
   Failed availability remains partial/no-model evidence; do not silently retry
   or substitute another model to manufacture complete participation.
2. Omitted --no-auto-update now suppresses child updates on every probe and
   review call. Append the child flag exactly once. Explicit old flag use stays
   valid. Named MCP exclusions and fixed evidence compose independently; no local
   server names, saved settings or installations change.
3. By default, required Go gate failures do not abort model dispatch. This
   includes completed nonzero commands, unavailable tools, command timeouts and
   recorded runner errors. Preserve applicable checks and their genuine
   failed/skipped results rather than replacing them with a fake pass. Preserve
   the existing dependency-driven skips in the compatible-control path.
4. After Go-required-check failure, render the full normal Markdown/JSON review
   on stdout, show an explicit check-failure/continued-review warning on stderr,
   and exit nonzero even if all model replies are usable and empty. Model
   participation remains separate: do not mark complete replies partial merely
   because Go checks failed. Existing incomplete/unusable-review failures remain.
5. Prompts/reports retain failed/skipped Go evidence. Only genuinely passed
   checks justify exclusions; a failed check never proves its category clean.
   Failure summaries remain visible and no blanket exception suppression is used.
6. Existing compatible-control checks become diagnostic rather than a condition
   for default model review. Preserve successful control evidence and its
   existing degraded meaning. Failed/skipped control gates remain visible but
   do not stop model dispatch. A typed control-selection/setup failure is
   explicit failed control evidence, not a successful fallback. Never label
   control checks passed unless all applicable control gates actually passed.
   Preserve snapshot and executable-integrity checks before model dispatch.
7. With --strict-toolchain explicitly selected, failed required Go gates still
   raise ToolchainGateFailed before any model calls and exit nonzero. Existing
   option conflicts and skip-toolchain behavior remain. Standalone atom check,
   phase quality gates and shipping requirements are not relaxed.
8. Invalid arguments/configuration, unusable diff/context inputs, unverifiable
   explicitly selected compiler identity, source-fingerprint mismatches and PR
   preparation/cleanup errors remain explicit errors. Continuing after Go gate
   results is not permission to review an unidentified or changed snapshot.
9. Working/staged/branch and PR review share the new defaults. Temporary PR
   checkout cleanup, fixed-evidence privacy, response errors, findings agreement
   and report shapes remain intact. Reuse existing control result fields rather
   than adding a broad new report schema for this policy.
10. Update help, README and directly affected canonical/packaged review guidance
    so Go checks are described as best-effort evidence by default, failed checks
    still mean nonzero status, and update suppression requires no flag. Historical
    phase artifacts remain historical; do not rewrite their old default claims.

## Error handling and concurrency

Keep typed failures at their boundaries. Only diagnostic control setup failures
are translated into explicit failed control evidence; do not catch arbitrary
exceptions or source-integrity errors. Retain the existing failure text/context
rather than silently choosing another compiler or reporting unperformed checks
as passing. A model-probe failure still excludes that model's submissions and
keeps the existing missing-participation diagnostics.

No new threads, shared mutable state, cancellation mechanism or persistent
configuration. Existing bounded executor/runner lifecycle owns the calls. Scope
is per invocation; do not mutate a supplied runner or process-wide environment.
Use existing deterministic lifecycle tests rather than claiming Go race evidence
for Python code.

## Test obligations

Map all numbered behavior to focused tests or existing applicable coverage before
production changes. Implement one independently red behavior at a time.

- Watch the existing default-suppression and continuation regressions turn green.
- Add actual fake-runner gate integration for failed build/vet/test/format and
  missing/timed-out required tools, then assert real model dispatch and evidence.
- Protect strict opt-in, explicit false API use, compatibility flag, MCP/fixed-
  evidence composition, CLI default six submissions, and PR mode/cleanup.
- Cover failed/skipped control gates and typed unavailable-control setup; preserve
  selected/control diagnostics without claiming compatible success. Guard source
  changes and unverifiable explicit selected-toolchain identity as hard stops.
- Update old stop-on-failure/default-false expectations only where this approved
  contract changes them. Preserve equivalent strict-mode and explicit-false
  protections; record every such intentional test migration in decisions.md.
- Run the smallest red/green targets, then the directly affected review, report,
  toolchain, continuation, PR, invocation and guidance tests together. Run link
  and whitespace checks including new artifacts. No Go atom check, full-suite,
  coverage or cross-platform claim without actually running applicable checks.

## Trade-offs and exclusions

Choose complete requested model dispatch plus honest failed-check status over
fail-fast defaults or a false-success exit. Keep strict opt-in for callers who
want the previous spend barrier. Keep the compatible-control diagnostics rather
than using their absence/failure to restore an implicit default review gate.

Change defaults in the shared forwarding chain, not just one parser call, to
avoid divergent CLI and programmatic review behavior. Retain compatibility and
explicit API choices instead of removing an already published flag/keyword.

No model-ID replacement, fixed six-call enforcement against explicit overrides,
automatic retries/fallback models, higher timeouts, disabled custom MCP defaults,
installation/refresh, persistent-setting edits or new Go enforcement policy.
No live model calls, commits, pushes, PR creation or merges are approved here.
One independently reviewable phase needs no artificial multi-phase plan.

## Gate

The developer selected "Approve this spec and implement" on 2026-11-30.
Approval authorizes only this bounded Python
implementation, focused tests and directly dependent documentation updates.
Completion and any independent review/publication remain separate gates.

## Implementation reconciliation

Implemented the ten contracts without a public-surface deviation. Typed control
setup failures use an explicit failed control setup gate in existing control
fields. The final candidate-source fingerprint check now covers newly continuing
selected-command failures even when no controls run; executable re-verification
stays outside the setup-error catch. Existing degraded wording remains exclusive
to passing compatible controls. JSON schema remains 3.

The directly affected suite passed 495 cases; verbatim output is in
[verification.md](verification.md). Red/green evidence is in [tdd-log.md](tdd-log.md).
This is deterministic Python boundary evidence, not a live availability, native
cross-platform, installed-package or Go atom check claim. Independent review,
installation, publication and completion approval remain separate.
