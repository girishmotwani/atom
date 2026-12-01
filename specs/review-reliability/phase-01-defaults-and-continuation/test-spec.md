# Test specification

Approved design: design-spec.md. Approval: "Approve this spec and implement".

| Behavior | Executable cases / validation |
| --- | --- |
| 1: workload | test_review_defaults_disable_updates_for_two_models_three_runs exercises two probes and six submissions; existing invocation tests protect repeats, partial/no-model results, stdin and deadlines. |
| 2: updates | Same default CLI case; existing test_no_auto_update_preserves_other_command_arguments retains explicit False and true/default argument checks; named-MCP/fixed-evidence CLI matrix and PR case. |
| 3: Go continuation | test_failed_go_checks_still_run_default_reviews_and_report_failure for Markdown/JSON, plus real gate collection with FakeRunner and failed/missing/timed-out required commands in test_review_toolchain.py. Existing formatting cases protect failed/scoped formatting. |
| 4: honest exit | The CLI failure/report cases require six usable clean replies, full report and nonzero status. Existing partial/unusable/complete exit tests remain applicable. |
| 5: evidence scope | Failed-Go CLI prompt assertion excludes no unproved categories; test_toolchain.py and review/report tests verify failed/skipped results and only-passed exclusions. |
| 6: controls | Migrate control failure/skipped cases in test_review_continuation.py to diagnostic continuation, add typed unavailable-control setup; existing success and integrity cases preserve meaning. Verify report/prompt control status without false compatible-pass text. |
| 7: strict/skip | Keep old failed-gate rejection assertions under explicit strict mode; existing strict, skip and conflict tests. |
| 8: hard stops | Existing invalid-policy, input, source-fingerprint and selected-toolchain identity tests remain; no blanket catches. |
| 9: sources | Default/workload CLI tests, existing MCP/source matrix and test_cli_pr_review.py forwarding/cleanup. Existing report/privacy and structured-response tests remain. |
| 10: guidance | Parser help test, existing guidance/asset checks, factual README/review-guidance review, relative links and whitespace checks including new artifacts. |

## Sequence

Existing proof has independent RED assertions for update defaults and Go-failure
dispatch. Implement/default-test update suppression first. Then implement ordinary
Go-failure dispatch with its own still-red CLI cases. Add control diagnostic
regressions and observe the intended failures before changing that path. Finish
with dependent contract migrations, targeted integration and documentation checks.

## Redundancy audit and limits

No boolean getter, constant-only, language-initialization or impossible Go tests.
These are Python behavior tests; no Go race/atom check claim applies. Do not
invent extra cancellation/concurrency implementations; existing runner/executor
coverage remains. Silent drops, false-success status and false passing evidence
are the relevant failure properties. Record test expectation migrations rather
than deleting assertions. No live model calls or installed Atom refresh.

## Executed coverage

All ten rows above are exercised by the 495-case command in verification.md.
Actual unpinned collection uses test_run_review_go_gate_failure_uses_strict_policy
for nonzero, timeout, missing-tool and runner-error build outcomes in normal and
fixed-evidence mode. test_non_format_required_gate_commands_and_failures_remain_unchanged
covers build/vet/test/race and test_formatter_failures_keep_path_and_original_diagnostic
covers formatter failures, both under default and strict policies.

PR failed-check cleanup/default workload is exercised by
test_pr_failed_checks_follow_strict_policy_and_cleanup. Typed control-setup errors
and source mutations are exercised by
test_unavailable_control_is_diagnostic_and_preserves_snapshot_checks. The selected
timeout case protects the no-control fingerprint path; control and selected
executable/formatter mutation cases remain hard stops. Control failures retain
summary/details/lifecycle data in prompt, Markdown and JSON without claiming a pass.

Existing input/privacy/availability/extraction/deadline/concurrency coverage stayed
green. No new impossible-language or trivial constant tests were added. Boundary
integration cases added after the independent policy regressions protect already
implemented contracts; they are not described as additional RED proof. No Go race
or coverage percentage is claimed.
