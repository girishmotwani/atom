# Requested review behavior: regression proof

Source implementation unchanged from merged PR #34. Only focused tests added.
No live reviewer calls. The failed-Go cases inject typed gate evidence at the
existing collection boundary; command dispatch and report paths are real.

Command from tools:

python -m pytest tests\test_cli_review.py -q --tb=short -k 'review_defaults_disable_updates or failed_go_checks_still_run_default_reviews'

```text
============================= test session starts =============================
platform win32 -- Python 3.13.14, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\gimotwan\work\atom\tools
configfile: pyproject.toml
plugins: anyio-4.16.0, cov-7.1.0
collected 84 items / 81 deselected / 3 selected

tests\test_cli_review.py FFF                                             [100%]

================================== FAILURES ===================================
_______ test_review_defaults_disable_updates_for_two_models_three_runs ________
C:\Users\gimotwan\work\atom\tools\tests\test_cli_review.py:131: in test_review_defaults_disable_updates_for_two_models_three_runs
    assert all(command.count("--no-auto-update") == 1 for command in calls)
E   assert False
E    +  where False = all(<generator object test_review_defaults_disable_updates_for_two_models_three_runs.<locals>.<genexpr> at 0x000001DA4272D8A0>)
---------------------------- Captured stdout call -----------------------------
# Code review

Reviewed unstaged working-tree changes: 3 changed lines across 1 file.

- `store/cache.go`

| Model | Runs completed |
| --- | --- |
| `gpt-5.4` | 3/3 |
| `gemini-3.8-flash` | 3/3 |

## Toolchain evidence

Toolchain did not run: No go.mod found in C:\Users\gimotwan\AppData\Local\Temp\pytest-of-gimotwan\pytest-775\test_review_defaults_disable_u0
nothing was excluded from the review prompt.

## Module rules

Status: not-found. Provenance: local-launch.
Neither optional local source was found; only shared Go rules apply.

## Findings

### `store/cache.go`

#### store/cache.go:41 - high

Reported by: `gemini-3.8-flash` 3/3, `gpt-5.4` 3/3

- `gemini-3.8-flash` run 1, line 41 (high): Export reads without the lock.
- `gemini-3.8-flash` run 2, line 41 (high): Export reads without the lock.
- `gemini-3.8-flash` run 3, line 41 (high): Export reads without the lock.
- `gpt-5.4` run 1, line 41 (high): Export reads without the lock.
- `gpt-5.4` run 2, line 41 (high): Export reads without the lock.
- `gpt-5.4` run 3, line 41 (high): Export reads without the lock.

__ test_failed_go_checks_still_run_default_reviews_and_report_failure[False] __
C:\Users\gimotwan\work\atom\tools\tests\test_cli_review.py:150: in test_failed_go_checks_still_run_default_reviews_and_report_failure
    assert len(calls) == 6
E   assert 0 == 6
E    +  where 0 = len([])
---------------------------- Captured stderr call -----------------------------
atom review: required Go toolchain gates failed; review was not run.
atom review: build: synthetic Go build failed
  compile failed
__ test_failed_go_checks_still_run_default_reviews_and_report_failure[True] ___
C:\Users\gimotwan\work\atom\tools\tests\test_cli_review.py:150: in test_failed_go_checks_still_run_default_reviews_and_report_failure
    assert len(calls) == 6
E   assert 0 == 6
E    +  where 0 = len([])
---------------------------- Captured stderr call -----------------------------
atom review: required Go toolchain gates failed; review was not run.
atom review: build: synthetic Go build failed
  compile failed
=========================== short test summary info ===========================
FAILED tests/test_cli_review.py::test_review_defaults_disable_updates_for_two_models_three_runs
FAILED tests/test_cli_review.py::test_failed_go_checks_still_run_default_reviews_and_report_failure[False]
FAILED tests/test_cli_review.py::test_failed_go_checks_still_run_default_reviews_and_report_failure[True]
====================== 3 failed, 81 deselected in 3.01s =======================
```

Exit code: 1. Expected red: missing child update-suppression flags,
and zero model submissions after a failed Go gate rather than six.
