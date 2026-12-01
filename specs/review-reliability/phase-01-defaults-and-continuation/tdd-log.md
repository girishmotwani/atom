# TDD evidence

## Default update suppression: GREEN

RED is preserved in ..\regression-evidence.md. After changing the shared
keyword defaults and CLI default, ran from tools:

python -m pytest tests\test_cli_review.py -q --tb=short -k review_defaults_disable_updates

```text
============================= test session starts =============================
platform win32 -- Python 3.13.14, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\gimotwan\work\atom\tools
configfile: pyproject.toml
plugins: anyio-4.16.0, cov-7.1.0
collected 84 items / 83 deselected / 1 selected

tests\test_cli_review.py .                                               [100%]

====================== 1 passed, 83 deselected in 3.71s =======================
```

Exit code: 0.

## Ordinary Go failure continuation: GREEN

Independent RED failures are preserved in ..\regression-evidence.md.
Command from tools:

python -m pytest tests\test_cli_review.py -q --tb=short -k 'review_defaults_disable_updates or failed_go_checks_still_run_default_reviews'

```text
============================= test session starts =============================
platform win32 -- Python 3.13.14, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\gimotwan\work\atom\tools
configfile: pyproject.toml
plugins: anyio-4.16.0, cov-7.1.0
collected 84 items / 81 deselected / 3 selected

tests\test_cli_review.py ...                                             [100%]

====================== 3 passed, 81 deselected in 0.29s =======================
```

Exit code: 0.

## Diagnostic control gates: RED

Command from tools:

python -m pytest tests\test_review_continuation.py -q --tb=short -k 'control_gate_failure_keeps or skipped_control_gate_keeps'

```text
============================= test session starts =============================
platform win32 -- Python 3.13.14, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\gimotwan\work\atom\tools
configfile: pyproject.toml
plugins: anyio-4.16.0, cov-7.1.0
collected 67 items / 62 deselected / 5 selected

tests\test_review_continuation.py FFFFF                                  [100%]

================================== FAILURES ===================================
_ test_control_gate_failure_keeps_diagnostics_and_continues_models[CommandOutcome.COMPLETED-1] _
tests\test_review_continuation.py:845: in test_control_gate_failure_keeps_diagnostics_and_continues_models
    review_result = run_review(
atom\review.py:419: in run_review
    raise ToolchainGateFailed(
E   atom.review.ToolchainGateFailed: Required toolchain gates failed: build, control build

During handling of the above exception, another exception occurred:
tests\test_review_continuation.py:852: in test_control_gate_failure_keeps_diagnostics_and_continues_models
    pytest.fail(f"diagnostic control failure blocked model review: {error}")
E   Failed: diagnostic control failure blocked model review: Required toolchain gates failed: build, control build
_ test_control_gate_failure_keeps_diagnostics_and_continues_models[CommandOutcome.TIMED_OUT-None] _
tests\test_review_continuation.py:845: in test_control_gate_failure_keeps_diagnostics_and_continues_models
    review_result = run_review(
atom\review.py:419: in run_review
    raise ToolchainGateFailed(
E   atom.review.ToolchainGateFailed: Required toolchain gates failed: build, control build

During handling of the above exception, another exception occurred:
tests\test_review_continuation.py:852: in test_control_gate_failure_keeps_diagnostics_and_continues_models
    pytest.fail(f"diagnostic control failure blocked model review: {error}")
E   Failed: diagnostic control failure blocked model review: Required toolchain gates failed: build, control build
_ test_control_gate_failure_keeps_diagnostics_and_continues_models[CommandOutcome.TOOL_MISSING-None] _
tests\test_review_continuation.py:845: in test_control_gate_failure_keeps_diagnostics_and_continues_models
    review_result = run_review(
atom\review.py:419: in run_review
    raise ToolchainGateFailed(
E   atom.review.ToolchainGateFailed: Required toolchain gates failed: build, control build

During handling of the above exception, another exception occurred:
tests\test_review_continuation.py:852: in test_control_gate_failure_keeps_diagnostics_and_continues_models
    pytest.fail(f"diagnostic control failure blocked model review: {error}")
E   Failed: diagnostic control failure blocked model review: Required toolchain gates failed: build, control build
_ test_control_gate_failure_keeps_diagnostics_and_continues_models[CommandOutcome.RUNNER_ERROR-None] _
tests\test_review_continuation.py:845: in test_control_gate_failure_keeps_diagnostics_and_continues_models
    review_result = run_review(
atom\review.py:419: in run_review
    raise ToolchainGateFailed(
E   atom.review.ToolchainGateFailed: Required toolchain gates failed: build, control build

During handling of the above exception, another exception occurred:
tests\test_review_continuation.py:852: in test_control_gate_failure_keeps_diagnostics_and_continues_models
    pytest.fail(f"diagnostic control failure blocked model review: {error}")
E   Failed: diagnostic control failure blocked model review: Required toolchain gates failed: build, control build
______ test_skipped_control_gate_keeps_diagnostics_and_continues_models _______
tests\test_review_continuation.py:894: in test_skipped_control_gate_keeps_diagnostics_and_continues_models
    outcome = run_review(
atom\review.py:419: in run_review
    raise ToolchainGateFailed(
E   atom.review.ToolchainGateFailed: Required toolchain gates failed: build, control fmt

During handling of the above exception, another exception occurred:
tests\test_review_continuation.py:901: in test_skipped_control_gate_keeps_diagnostics_and_continues_models
    pytest.fail(f"diagnostic skipped control blocked model review: {error}")
E   Failed: diagnostic skipped control blocked model review: Required toolchain gates failed: build, control fmt
=========================== short test summary info ===========================
FAILED tests/test_review_continuation.py::test_control_gate_failure_keeps_diagnostics_and_continues_models[CommandOutcome.COMPLETED-1]
FAILED tests/test_review_continuation.py::test_control_gate_failure_keeps_diagnostics_and_continues_models[CommandOutcome.TIMED_OUT-None]
FAILED tests/test_review_continuation.py::test_control_gate_failure_keeps_diagnostics_and_continues_models[CommandOutcome.TOOL_MISSING-None]
FAILED tests/test_review_continuation.py::test_control_gate_failure_keeps_diagnostics_and_continues_models[CommandOutcome.RUNNER_ERROR-None]
FAILED tests/test_review_continuation.py::test_skipped_control_gate_keeps_diagnostics_and_continues_models
====================== 5 failed, 62 deselected in 0.61s =======================
```

Exit code: 1.

## Diagnostic control gates: GREEN

Command from tools:

python -m pytest tests\test_review_continuation.py -q --tb=short -k 'control_gate_failure_keeps or skipped_control_gate_keeps or eligible_control_success'

```text
============================= test session starts =============================
platform win32 -- Python 3.13.14, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\gimotwan\work\atom\tools
configfile: pyproject.toml
plugins: anyio-4.16.0, cov-7.1.0
collected 67 items / 61 deselected / 6 selected

tests\test_review_continuation.py ......                                 [100%]

====================== 6 passed, 61 deselected in 0.35s =======================
```

Exit code: 0.

## Typed control setup failures: RED

Command from tools:

python -m pytest tests\test_review_continuation.py -q --tb=short -k unavailable_control_is_diagnostic

```text
============================= test session starts =============================
platform win32 -- Python 3.13.14, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\gimotwan\work\atom\tools
configfile: pyproject.toml
plugins: anyio-4.16.0, cov-7.1.0
collected 71 items / 67 deselected / 4 selected

tests\test_review_continuation.py FFFF                                   [100%]

================================== FAILURES ===================================
_ test_unavailable_control_is_diagnostic_and_preserves_snapshot_checks[stable-path] _
tests\test_review_continuation.py:950: in test_unavailable_control_is_diagnostic_and_preserves_snapshot_checks
    outcome = review()
              ^^^^^^^^
tests\test_review_continuation.py:937: in review
    return run_review(
atom\review.py:389: in run_review
    control_selection = _resolve_control_toolchain(
tests\test_review_continuation.py:932: in fail_control_setup
    raise failure
E   atom.review.ControlToolchainError: fixture control unavailable

During handling of the above exception, another exception occurred:
tests\test_review_continuation.py:952: in test_unavailable_control_is_diagnostic_and_preserves_snapshot_checks
    pytest.fail(f"diagnostic control setup failure aborted review: {error}")
E   Failed: diagnostic control setup failure aborted review: fixture control unavailable
_ test_unavailable_control_is_diagnostic_and_preserves_snapshot_checks[stable-selection] _
tests\test_review_continuation.py:950: in test_unavailable_control_is_diagnostic_and_preserves_snapshot_checks
    outcome = review()
              ^^^^^^^^
tests\test_review_continuation.py:937: in review
    return run_review(
atom\review.py:389: in run_review
    control_selection = _resolve_control_toolchain(
tests\test_review_continuation.py:932: in fail_control_setup
    raise failure
E   atom.go_selection.GoToolchainSelectionError: Go 1.27.3 selection not_installed: fixture control unavailable

During handling of the above exception, another exception occurred:
tests\test_review_continuation.py:952: in test_unavailable_control_is_diagnostic_and_preserves_snapshot_checks
    pytest.fail(f"diagnostic control setup failure aborted review: {error}")
E   Failed: diagnostic control setup failure aborted review: Go 1.27.3 selection not_installed: fixture control unavailable
_ test_unavailable_control_is_diagnostic_and_preserves_snapshot_checks[changed-path] _
tests\test_review_continuation.py:947: in test_unavailable_control_is_diagnostic_and_preserves_snapshot_checks
    review()
tests\test_review_continuation.py:937: in review
    return run_review(
atom\review.py:389: in run_review
    control_selection = _resolve_control_toolchain(
tests\test_review_continuation.py:932: in fail_control_setup
    raise failure
E   atom.review.ControlToolchainError: fixture control unavailable

During handling of the above exception, another exception occurred:
tests\test_review_continuation.py:952: in test_unavailable_control_is_diagnostic_and_preserves_snapshot_checks
    pytest.fail(f"diagnostic control setup failure aborted review: {error}")
E   Failed: diagnostic control setup failure aborted review: fixture control unavailable
_ test_unavailable_control_is_diagnostic_and_preserves_snapshot_checks[changed-selection] _
tests\test_review_continuation.py:947: in test_unavailable_control_is_diagnostic_and_preserves_snapshot_checks
    review()
tests\test_review_continuation.py:937: in review
    return run_review(
atom\review.py:389: in run_review
    control_selection = _resolve_control_toolchain(
tests\test_review_continuation.py:932: in fail_control_setup
    raise failure
E   atom.go_selection.GoToolchainSelectionError: Go 1.27.3 selection not_installed: fixture control unavailable

During handling of the above exception, another exception occurred:
tests\test_review_continuation.py:952: in test_unavailable_control_is_diagnostic_and_preserves_snapshot_checks
    pytest.fail(f"diagnostic control setup failure aborted review: {error}")
E   Failed: diagnostic control setup failure aborted review: Go 1.27.3 selection not_installed: fixture control unavailable
=========================== short test summary info ===========================
FAILED tests/test_review_continuation.py::test_unavailable_control_is_diagnostic_and_preserves_snapshot_checks[stable-path]
FAILED tests/test_review_continuation.py::test_unavailable_control_is_diagnostic_and_preserves_snapshot_checks[stable-selection]
FAILED tests/test_review_continuation.py::test_unavailable_control_is_diagnostic_and_preserves_snapshot_checks[changed-path]
FAILED tests/test_review_continuation.py::test_unavailable_control_is_diagnostic_and_preserves_snapshot_checks[changed-selection]
====================== 4 failed, 67 deselected in 0.51s =======================
```

Exit code: 1.

## Typed control setup failures: GREEN

Command from tools:

python -m pytest tests\test_review_continuation.py -q --tb=short -k 'unavailable_control_is_diagnostic or control_gate_failure_keeps or skipped_control_gate_keeps or eligible_control_success or source_change_after_selected_checks'

```text
============================= test session starts =============================
platform win32 -- Python 3.13.14, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\gimotwan\work\atom\tools
configfile: pyproject.toml
plugins: anyio-4.16.0, cov-7.1.0
collected 71 items / 60 deselected / 11 selected

tests\test_review_continuation.py ...........                            [100%]

====================== 11 passed, 60 deselected in 0.34s ======================
```

Exit code: 0.

## Integration and intentional contract migrations

Command from tools:

python -m pytest tests\test_cli_review.py tests\test_cli_pr_review.py tests\test_invoke.py tests\test_review_toolchain.py tests\test_review_continuation.py tests\test_review_formatting.py -q --tb=short

```text
============================= test session starts =============================
platform win32 -- Python 3.13.14, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\gimotwan\work\atom\tools
configfile: pyproject.toml
plugins: anyio-4.16.0, cov-7.1.0
collected 366 items

tests\test_cli_review.py ..................F............................ [ 12%]
.....................................                                    [ 22%]
tests\test_cli_pr_review.py .................FF..........                [ 30%]
tests\test_invoke.py ................................................... [ 44%]
..................                                                       [ 49%]
tests\test_review_toolchain.py .....................................     [ 59%]
tests\test_review_continuation.py ...................................... [ 70%]
.................................                                        [ 79%]
tests\test_review_formatting.py ........................................ [ 90%]
....................................                                     [100%]

================================== FAILURES ===================================
_______________ test_control_go_version_reaches_review_pipeline _______________
C:\Users\gimotwan\work\atom\tools\tests\test_cli_review.py:367: in test_control_go_version_reaches_review_pipeline
    assert review(
C:\Users\gimotwan\work\atom\tools\tests\test_cli_review.py:115: in review
    return main(["review", *args])
           ^^^^^^^^^^^^^^^^^^^^^^^
C:\Users\gimotwan\work\atom\tools\atom\cli.py:106: in main
    return _run_review_command(arguments)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
C:\Users\gimotwan\work\atom\tools\atom\cli.py:793: in _run_review_command
    elif outcome.toolchain.blocking_failures:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   AttributeError: 'types.SimpleNamespace' object has no attribute 'blocking_failures'
---------------------------- Captured stdout call -----------------------------
{}
_________________ test_pr_required_checks_still_block[False] __________________
C:\Users\gimotwan\work\atom\tools\tests\test_cli_pr_review.py:246: in test_pr_required_checks_still_block
    assert "compiler failure evidence" in output.err
E   assert 'compiler failure evidence' in "atom review: required Go checks failed; model review continued; exit remains non-zero.\nProblems:\n  - gpt-5.4 run 1:...ash run 3: finding 1: file 'store/cache.go' is not in the reviewed diff (the model named something it was not shown)\n"
E    +  where "atom review: required Go checks failed; model review continued; exit remains non-zero.\nProblems:\n  - gpt-5.4 run 1:...ash run 3: finding 1: file 'store/cache.go' is not in the reviewed diff (the model named something it was not shown)\n" = CaptureResult(out='# Code review\n\nReviewed this branch against bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb: nothing to ...sh run 3: finding 1: file 'store/cache.go' is not in the reviewed diff (the model named something it was not shown)\n").err
__________________ test_pr_required_checks_still_block[True] __________________
C:\Users\gimotwan\work\atom\tools\tests\test_cli_pr_review.py:246: in test_pr_required_checks_still_block
    assert "compiler failure evidence" in output.err
E   assert 'compiler failure evidence' in "atom review: required Go checks failed; model review continued; exit remains non-zero.\nProblems:\n  - gpt-5.4 run 1:...ash run 3: finding 1: file 'store/cache.go' is not in the reviewed diff (the model named something it was not shown)\n"
E    +  where "atom review: required Go checks failed; model review continued; exit remains non-zero.\nProblems:\n  - gpt-5.4 run 1:...ash run 3: finding 1: file 'store/cache.go' is not in the reviewed diff (the model named something it was not shown)\n" = CaptureResult(out='# Code review\n\nReviewed this branch against bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb: nothing to ...sh run 3: finding 1: file 'store/cache.go' is not in the reviewed diff (the model named something it was not shown)\n").err
=========================== short test summary info ===========================
FAILED tests/test_cli_review.py::test_control_go_version_reaches_review_pipeline
FAILED tests/test_cli_pr_review.py::test_pr_required_checks_still_block[False]
FAILED tests/test_cli_pr_review.py::test_pr_required_checks_still_block[True]
================== 3 failed, 363 passed in 63.67s (0:01:03) ===================
```

Exit code: 1.

## Preserving snapshot safety on newly continuing timeout path: RED

The old timeout path could not reach models, so the final fingerprint check
previously only guarded the control branch. Keep the approved hard-stop contract
on newly continuing paths too; control executable/formatter integrity remains hard.
Command from tools:

python -m pytest tests\test_review_continuation.py -q --tb=short -k 'selected_build_timeout or control_identity_change_during_checks'

```text
============================= test session starts =============================
platform win32 -- Python 3.13.14, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\gimotwan\work\atom\tools
configfile: pyproject.toml
plugins: anyio-4.16.0, cov-7.1.0
collected 74 items / 70 deselected / 4 selected

tests\test_review_continuation.py .F..                                   [100%]

================================== FAILURES ===================================
______ test_selected_build_timeout_does_not_resolve_or_run_control[True] ______
tests\test_review_continuation.py:388: in test_selected_build_timeout_does_not_resolve_or_run_control
    with pytest.raises(review_module.SourceFingerprintError, match="inputs changed"):
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   Failed: DID NOT RAISE SourceFingerprintError
=========================== short test summary info ===========================
FAILED tests/test_review_continuation.py::test_selected_build_timeout_does_not_resolve_or_run_control[True]
================= 1 failed, 3 passed, 70 deselected in 3.78s ==================
```

Exit code: 1.

## Snapshot guard and dependent fixture corrections: GREEN

Command from tools:

python -m pytest tests\test_cli_review.py tests\test_cli_pr_review.py tests\test_invoke.py tests\test_review_continuation.py -q --tb=short -k 'control_go_version_reaches or pr_failed_checks_follow or preserves_probe_and_review_deadlines or selected_build_timeout or control_identity_change_during_checks or unavailable_control_is_diagnostic or source_change_after_selected_checks'

```text
============================= test session starts =============================
platform win32 -- Python 3.13.14, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\gimotwan\work\atom\tools
configfile: pyproject.toml
plugins: anyio-4.16.0, cov-7.1.0
collected 259 items / 243 deselected / 16 selected

tests\test_cli_review.py .                                               [  6%]
tests\test_cli_pr_review.py ....                                         [ 31%]
tests\test_invoke.py ..                                                  [ 43%]
tests\test_review_continuation.py .........                              [100%]

===================== 16 passed, 243 deselected in 2.78s ======================
```

Exit code: 0.
