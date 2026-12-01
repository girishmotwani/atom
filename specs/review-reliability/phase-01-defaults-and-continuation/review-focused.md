# Code review

Reviewed unstaged working-tree changes: 659 changed lines across 18 files.

- `README.md`
- `docs/workflow.md`
- `skills/atom/references/standalone-review.md`
- `skills/review/SKILL.md`
- `tools/atom/assets/skills/atom/references/standalone-review.md`
- `tools/atom/assets/skills/review/SKILL.md`
- `tools/atom/cli.py`
- `tools/atom/invoke.py`
- `tools/atom/report.py`
- `tools/atom/review.py`
- `tools/atom/toolchain.py`
- `tools/tests/test_cli_pr_review.py`
- `tools/tests/test_cli_review.py`
- `tools/tests/test_invoke.py`
- `tools/tests/test_review_continuation.py`
- `tools/tests/test_review_formatting.py`
- `tools/tests/test_review_toolchain.py`
- `tools/tests/test_style.py`

| Model | Runs completed |
| --- | --- |
| `claude-sonnet-5.5` | 3/3 |
| `gemini-3.8-flash` | 3/3 |

Responses that could not be read:

- `gemini-3.8-flash` run 3 (see stderr for the reason)

> **This review is partial.** 1 of 6 runs did not answer, so the agreement fractions below are out of fewer runs than were asked for. Every one of them is named above.

## Toolchain evidence

Toolchain did not run: No go.mod found in C:\Users\gimotwan\work\atom
nothing was excluded from the review prompt.

## Review evidence

Execution: fixed-evidence; tool policy: source-exclusions-requested.
Scope: diff-plus-caller-context. Context quality: **unvalidated**.
Other repository/dependency material is not automatically included.
Logical prompt (before platform stdin normalization): 212009 UTF-8 bytes; SHA-256 `6dfa77c5f579d184e0e347b0cc8a2d717921acf865fd6208613f7e9c67bf662c`.

Document provenance: caller-supplied/unverified.

- context-1: 140248 UTF-8 bytes; SHA-256 `315f6328d6a43b814924f579f70ce4cacf4e7f1710ccc21ba7940fe055ea88ce`.

## Module rules

Status: fixed-evidence. Provenance: local-launch.
Automatic local rules were excluded; only shared Go rules apply.

## Findings

### `tools/atom/review.py`

#### tools/atom/review.py:387-390 - high

Severity is disputed: high, medium.

Reported at lines 387, 390; nearby lines are grouped, so this entry may cover more than one problem.

Reported by: `claude-sonnet-5.5` 2/3

- `claude-sonnet-5.5` run 3, line 387 (high): On the non-strict path where `continuation_candidate` is false (unpinned toolchain, new Go version, no `go.mod` minimum, or timeout), no source fingerprint is computed. Required-check failures then continue to models without any check that the changed files stayed stable during the checks. This weakens the snapshot-integrity guarantee.
- `claude-sonnet-5.5` run 2, line 390 (medium): Only `ControlToolchainError` and `GoToolchainSelectionError` raised during control resolution are caught, but an identity or verification failure raised inside `_resolve_control_toolchain` also becomes a diagnostic setup failure, which conflicts with the stated rule that executable-identity errors stay hard stops.

#### tools/atom/review.py:399 - medium

Reported by: `claude-sonnet-5.5` 1/3

- `claude-sonnet-5.5` run 3, line 399 (medium): The control setup failure is stored as `str(error)` with no operation context, such as which minimum version or which resolution step failed, so the reader sees only a bare message.

#### tools/atom/review.py:407 - medium

Reported by: `claude-sonnet-5.5` 1/3

- `claude-sonnet-5.5` run 2, line 407 (medium): `degraded` is set to `all(...)` over `control_results`, which would be true for an empty tuple; any future path yielding empty control results would be mislabelled as degraded with passing controls.

#### tools/atom/review.py:414-415 - medium

Reported at lines 414, 415; nearby lines are grouped, so this entry may cover more than one problem.

Reported by: `claude-sonnet-5.5` 2/3

- `claude-sonnet-5.5` run 3, line 414 (medium): `degraded` is set from `all(...)` over `control_results`. An empty tuple would make it vacuously true, so a future change that returns no control gates would report 'compatible control checks passed'.
- `claude-sonnet-5.5` run 1, line 415 (medium): When control setup fails, the `GateResult` is built with a positional boolean and float (`True, 0.0`) and no `command_outcome`, so the arguments are opaque and the diagnostic cannot be told apart from a real run.

#### tools/atom/review.py:418 - medium

Reported by: `claude-sonnet-5.5` 1/3

- `claude-sonnet-5.5` run 2, line 418 (medium): The final source-fingerprint recheck runs only when `source_fingerprint` is not None, so non-candidate runs (no pinned toolchain) continue to models after failed checks without any snapshot-change verification, and the check does not pass `verify_working_snapshot`.

#### tools/atom/review.py:425-427 - medium

Severity is disputed: medium, low.

Reported at lines 425, 427; nearby lines are grouped, so this entry may cover more than one problem.

Reported by: `claude-sonnet-5.5` 1/3

- `claude-sonnet-5.5` run 1, line 425 (medium): `control_runner.finish()` runs outside the try block, so an identity change during control checks raises `GoToolchainSelectionError`, which `cli.py` catches and reports as a generic error with no hint that the compiler was swapped.
- `claude-sonnet-5.5` run 1, line 427 (low): `degraded=all(...)` is true when `control_results` is empty, which would wrongly claim passing compatible controls.

#### tools/atom/review.py:293 - low

Reported by: `claude-sonnet-5.5` 1/3

- `claude-sonnet-5.5` run 3, line 293 (low): `no_auto_update` now defaults to True in `run_review` and each invoke function while the CLI flag also defaults to True. The default is duplicated across six signatures and the parser, so it can drift.

#### tools/atom/review.py:383 - low

Reported by: `claude-sonnet-5.5` 1/3

- `claude-sonnet-5.5` run 2, line 383 (low): Non-strict runs that are not continuation candidates now fall through silently with no explanatory comment for why a blocking failure no longer raises, which makes the removed guard easy to mistake for incidental.

### `tools/atom/cli.py`

#### tools/atom/cli.py:238 - medium

Reported by: `claude-sonnet-5.5` 3/3

- `claude-sonnet-5.5` run 1, line 238 (medium): `--no-auto-update` uses `store_true` with `default=True`, so the flag is a no-op and the CLI has no way to re-enable updates; the dead option is misleading.
- `claude-sonnet-5.5` run 2, line 238 (medium): `action="store_true", default=True` makes `--no-auto-update` a no-op and gives users no way to re-enable auto-updates from the CLI, which contradicts the "existing explicit False remains an override" intent only at the API level.
- `claude-sonnet-5.5` run 3, line 238 (medium): `--no-auto-update` uses `store_true` with `default=True`, so the option is always true and there is no CLI way to re-enable auto-updates, even though the help text and spec treat the flag as an idempotent compatibility spelling.

### `tools/atom/toolchain.py`

#### tools/atom/toolchain.py:112-113 - medium

Severity is disputed: medium, low.

Reported at lines 112, 113; nearby lines are grouped, so this entry may cover more than one problem.

Reported by: `claude-sonnet-5.5` 3/3

- `claude-sonnet-5.5` run 1, line 112 (low): Raw control `result.details` is appended to the model prompt with no length bound or isolation, which allows prompt bloat or injection from compiler output.
- `claude-sonnet-5.5` run 2, line 112 (low): Control gate `details` are inserted unbounded and unescaped into the model prompt, which can inject large or untrusted compiler output into the review prompt.
- `claude-sonnet-5.5` run 3, line 113 (medium): Raw control `result.details` is appended unbounded and unfenced into the model prompt, so a large compiler output inflates the prompt and the output can inject instructions. There is no framing as data.

### `tools/atom/invoke.py`

#### tools/atom/invoke.py:189 - low

Reported by: `claude-sonnet-5.5` 1/3

- `claude-sonnet-5.5` run 1, line 189 (low): Changing the `no_auto_update` default to True on five public signatures duplicates the policy in several places, so the defaults can drift apart.

### `tools/atom/report.py`

#### tools/atom/report.py:953-955 - low

Reported at lines 953, 955; nearby lines are grouped, so this entry may cover more than one problem.

Reported by: `claude-sonnet-5.5` 2/3

- `claude-sonnet-5.5` run 3, line 953 (low): The control details are rendered into the Markdown table without truncation, so multi-line compiler output can bloat the report. The per-line `<br>` replacement does not bound the size.
- `claude-sonnet-5.5` run 1, line 955 (low): Control failure details are spliced into a Markdown table cell without limiting their length, so long compiler output makes the report unreadable.

### `tools/tests/test_cli_pr_review.py`

#### tools/tests/test_cli_pr_review.py:148 - low

Reported by: `claude-sonnet-5.5` 1/3

- `claude-sonnet-5.5` run 3, line 148 (low): The `enabled=False` case no longer differs from `enabled=True`, since both assert exactly one flag. The parametrization is now redundant and does not exercise any explicit-false path.



## Execution evidence

```json
{
  "models": [
    "claude-sonnet-5.5",
    "gemini-3.8-flash"
  ],
  "runs_requested_per_model": 3,
  "exit_code": 1,
  "elapsed_seconds": 164.37983230000827,
  "runs_answered": {
    "claude-sonnet-5.5": 3,
    "gemini-3.8-flash": 2
  },
  "snapshot_before": "0f686a2389f512da767bf859187df20108b96e280c50fc572d286c9a6d5f4198",
  "snapshot_after": "0f686a2389f512da767bf859187df20108b96e280c50fc572d286c9a6d5f4198",
  "snapshot_unchanged": true,
  "packet": {
    "context_bytes": 140248,
    "context_sha256": "315f6328d6a43b814924f579f70ce4cacf4e7f1710ccc21ba7940fe055ea88ce",
    "logical_prompt_bytes": 212009,
    "logical_prompt_sha256": "6dfa77c5f579d184e0e347b0cc8a2d717921acf865fd6208613f7e9c67bf662c",
    "python_files_with_context": 12,
    "definition_count": 75,
    "token_fit": "unknown: offline rendering is not model admission",
    "source_snapshot": "0f686a2389f512da767bf859187df20108b96e280c50fc572d286c9a6d5f4198"
  },
  "runs_completed": {
    "claude-sonnet-5.5": 3,
    "gemini-3.8-flash": 3
  },
  "participation_correction": "Initial wrapper regex incorrectly counted every row as zero; actual CLI report has six completed calls and one unreadable Gemini reply."
}
```

Complete 18-file diff with focused module declarations, changed definitions, helpers and approved spec. Fixed evidence; named MCP exclusions; update suppression uses its new default. No root Go module; prior 495-test verification was supplied, not rerun.

Actual CLI stderr:

```text
Problems:
  - gemini-3.8-flash run 3: reply is not valid json: Expecting value: line 1 column 1 (char 0)
```

The wrapper participation summary was corrected from an erroneous zero-row regex match. The CLI report above is unchanged: both models completed 3/3 calls, but only Claude has 3/3 readable replies; Gemini has 2/3. The preapproved alternate therefore applies.


## Direct triage of focused findings

The grouping above is the unchanged CLI report, not a finding count or consensus verdict. Read each underlying message; Gemini's two readable runs supplied no findings. Claude's concerns are consolidated below. No source fixes or developer deferrals are assumed approved.

| Concern | Evidence and proposed disposition |
| --- | --- |
| High: no fingerprint on ordinary/non-candidate failure continuation; repeated at medium severity | Confirmed boundary: review.py:354-374 only fingerprints eligible older selected compilers, as in HEAD. Ordinary failed checks now continue without that protection. The captured diff itself is frozen, but gate-induced working-file changes outside that candidate path are not detected. Propose a separate hardening repair rather than claiming universal snapshot verification; developer high-severity triage remains pending. The timeout claim is too broad: an eligible candidate with a timed-out build is fingerprinted and rechecked at review.py:430-437. |
| Medium: control resolution identity errors become diagnostic | Initial control resolution can fail verification, but no control gates run and no control compiler is trusted in that case. This is the approved diagnostic-setup behavior, not bypass of an in-use compiler check. Selected runner finish remains outside the catch at review.py:380; control runner finish is outside at :418. Reject as a contradiction of the approved distinction. |
| Medium: control setup text has no operation context | The synthetic summary is explicitly Control toolchain setup failed; real Go selection errors include requested version, reason and probe context (go_selection.py:24-44); PATH errors include operation/path (review.py:732-763). Reject the blanket claim; some missing-PATH errors do not name a minimum, which is not an observed correctness failure. |
| Medium/low: empty controls would pass all() | _run_control_gates always evaluates four named gates (review.py:604-616); setup failure creates one failed result. No production path returns an empty tuple. Reject as hypothetical future behavior, not a current defect. |
| Medium: synthetic setup result has positional arguments and no command outcome | GateResult explicitly permits command_outcome=None (gates.py:24-34). A setup failure is not an executed command: name and summary distinguish it. Reject the claimed ambiguity/correctness defect; keyword arguments would be a readability preference. |
| Medium: control finish errors are generic/no swapped-compiler hint | _SelectedGoRunner.finish raises selection verification_failed with selected executable identity changed after gates and before/after hashes (go_selection.py:131-158). It remains a hard stop, intentionally outside the setup catch. Reject: existing error includes the requested hint. |
| Medium: no CLI update-enable option | Approved spec Public surface explicitly requires an idempotent compatibility spelling and no new enable switch; explicit False is programmatic only. Reject as an intentional approved contract, not drift. |
| Medium/low: raw control diagnostics are unbounded and unfenced in prompt | Confirmed at toolchain.py:112-113. Failed control output is newly included as required diagnostic evidence. Large or instruction-like tool output can increase prompt size or confuse evidence/instruction boundaries. Fixed-evidence review's later data-not-instructions text is not general isolation. Propose separate bounded/data-framed diagnostics work coordinated with #14; no silent truncation or source repair here. |
| Low: repeated update defaults can drift | Default propagation is intentional across public call boundaries and parser, protected by invocation/CLI tests; no present mismatch. Reject a speculative refactor requirement. |
| Low: non-strict fallthrough needs a comment | run_review docstring explicitly describes continue-by-default and strict stopping (review.py:299-304). Reject as a comment preference, not broken behavior. |
| Low: long control details can bloat Markdown | Confirmed report presentation limit at report.py:953-955. Table escapes pipes/newlines; there is no size cap. Preserve full evidence now; propose later readable bounded summary plus retained full diagnostics, not silent data loss. |
| Low: PR flag test parametrization is redundant | False here means omit compatibility flag; True means supply it. Both must produce exactly one child flag under the new default (test_cli_pr_review.py:148-164). Reject: they exercise distinct argv inputs and guard idempotence, not the explicit Python False API. |

These are evidence-backed proposed dispositions. The high-severity source-integrity boundary needs the developer's fix/defer/reject decision before the phase review gate can close. The run is also partial: Claude 3 readable replies, Gemini 2, and the approved alternate unavailable.


## Developer triage decision on 2026-12-01

The developer accepts tool-generated working-file changes and chose to ignore the source-integrity finding as a blocker. Do not expand fingerprinting or remove existing candidate/identity checks. This supersedes the pending-high-severity-triage status above.

The unbounded compiler-diagnostics and related report-size concerns are accepted as follow-up work on #14. Its body now explicitly requires diagnostic/aggregate bounds, untrusted-data framing, visible reduction with privacy-safe retained full evidence, final-request budget reassessment and edge-case tests. Verified the published issue body matches the submitted update: https://github.com/girishmotwani/atom/issues/14. No production implementation is included here.

Participation remains partial (Claude 3/3 readable, Gemini 2/3 readable; alternate unavailable). No additional calls, source changes or publication were performed for this triage.

## Final aggregate review disposition

The developer-approved supplementary Gemini attempt succeeded on its first try, with no findings; the remaining two allowed tries were not used. See [the actual supplementary report](review-gemini-retry.md). Combined focused review participation is Claude Sonnet 5.5: three readable replies, Gemini 3.8 Flash: three readable replies (two original plus one supplementary). Original failed/unreadable/alternate attempts remain unchanged above/in the linked reports. Context scope is the same focused 75-definition/helper/module/spec scope, but the reconstructed packet presentation/hash differs; full target source/diff remains unchanged.

The developer explicitly accepted the source-integrity finding as a limitation, so no high-priority issue remains unresolved. Bounded/framed compiler diagnostics and related report-size handling are follow-up requirements on #14. No source was changed in response to review. Conditional PR publication is authorized after fresh verification; merging is not.
