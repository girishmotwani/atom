# Claude exit-1 investigation

Date: 2026-12-01. Scope: existing local logs only; no new model calls, code changes,
installation or settings changes. Developer requested log review, analysis and evidence.

## Finding: oversized review context, not a timeout

All three failed Claude review invocations emit the same explicit prompt-budget
rejection. The request counted 251127, 251127 and 251123 tokens against a stated
limit of 200000 after output reservation. These are the CLI's reported budget
counts, not a locally inferred byte-to-token estimate.

| Local Copilot log and line | Reported tokens | Limit |
| --- | --- | --- |
| `process-1796127998418-36392.log:19987` | 251127 | 200000 |
| `process-1796127998426-61864.log:19987` | 251127 | 200000 |
| `process-1796128004675-39852.log:19997` | 251123 | 200000 |

## Verbatim error evidence

Only the relevant error and model confirmation are copied. Complete logs contain
private account/session/source data and are intentionally not committed.

`process-1796127998418-36392.log:19987`

```text
2026-12-01T12:26:42.794Z [DEBUG] session.error event received: errorType=query, message=Execution failed: Request exceeds the model's prompt budget after reserving output (251127 tokens; limit 200000). Reduce context or compact before continuing.
```

Model confirmation at line 24089: `"model": "claude-sonnet-5.5",`.

`process-1796127998426-61864.log:19987`

```text
2026-12-01T12:26:42.455Z [DEBUG] session.error event received: errorType=query, message=Execution failed: Request exceeds the model's prompt budget after reserving output (251127 tokens; limit 200000). Reduce context or compact before continuing.
```

Model confirmation at line 24095: `"model": "claude-sonnet-5.5",`.

`process-1796128004675-39852.log:19997`

```text
2026-12-01T12:26:49.539Z [DEBUG] session.error event received: errorType=query, message=Execution failed: Request exceeds the model's prompt budget after reserving output (251123 tokens; limit 200000). Reduce context or compact before continuing.
```

Model confirmation at line 24085: `"model": "claude-sonnet-5.5",`.

## Successful small-probe control

The Claude probe completed before the reviews. Its telemetry records one request,
four input tokens and 29 output tokens:

```text
process-1796127990861-69640.log:24713: "model_claude-sonnet-5.5_request_count": "1",
process-1796127990861-69640.log:24716: "model_claude-sonnet-5.5_tbb_input_tokens": "4",
process-1796127990861-69640.log:24719: "model_claude-sonnet-5.5_tbb_output_tokens": "29",
```

The actual phase review records Gemini 3/3, Claude 0/3, exit 1. Review errors were
logged at 12:26:42.455Z, 12:26:42.794Z and 12:26:49.539Z, seconds after those child
processes started, not after either the 60-second probe or 600-second review limit.
The eight contemporaneous child logs also contain startup credential/discovery
warnings, including the successful probes and Gemini reviews; those common warnings
do not explain the Claude-specific failure. No private auth output is reproduced.

## Why this happened

I prepared an overlarge caller context: full text of all 18 tracked changed files,
plus the phase spec, test mapping and prior verification, packaged as JSON and then
embedded in the runtime's JSON evidence block. The approved context was 481001
UTF-8 bytes; the actual logical prompt was 575272 UTF-8 bytes, recorded with hashes
in [review.md](review.md). Full-file duplication and JSON escaping add avoidable
payload; bytes are not tokens, and successful Gemini token usage is not directly
comparable to Claude's budget count after output reservation.

The four-character ping demonstrated availability, not capacity for that packet.
Repeating the same over-budget review three times cannot make it fit. The normal
concurrency, deadlines and auto-update default are not the cause shown here. This
failure does not establish a regression in the new Go-failure continuation policy.

## Why Atom only showed exit 1

In tools/atom/invoke.py:425-462, structured/fixed-evidence failures deliberately use
_explain(..., include_output=False), which returns the exit code rather than raw
stdout/stderr. That protects source/account-bearing streams, but leaves no useful
safe category for this known failure. tools/atom/context.py:40-88 checks text and
metadata validity, not per-model token fit. There is no existing runtime token-budget
preflight; a larger timeout or generic stderr dump is not the appropriate repair.

## Recommended bounded repair

First correct the caller-prepared packet: retain the complete 18-file diff, but
supply complete changed Python definitions, imports, relevant test helpers and the
approved spec instead of entire files, duplicated packaged guidance and old verbose
verification output. Keep documentation changes in the full diff. This changes
context coverage deliberately; do not claim identical full-file evidence.

Offline inspection only selected 51 definitions across 12 Python files. The draft
context measured 107610 UTF-8 bytes; a draft logical render measured 177722 bytes.
These are byte-size measurements of an unsubmitted proposal, not token guarantees
or a successful Claude validation. No candidate file or model call was created.

A separately approved one-probe/one-review Claude validation should establish fit
before spending on another six-review batch. No silent truncation, removal of changed
diff files, automatic model substitution, retry or deadline increase is proposed.

Separately, a durable Atom improvement can classify this recognized failure into a
fixed privacy-safe prompt-budget diagnostic, tested with failing regressions while
preserving raw-stream non-disclosure. Model-aware preflight requires trustworthy
budget/token evidence; do not invent a universal byte threshold. Those production
changes need their own approved evidence/spec gate and are not implemented here.

## Disposition

Cause established from all three error logs. Existing independent review remains
partial and its gate unmet. No source was changed and no new inference was run.