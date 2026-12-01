

## Execution evidence

```json
{
  "models": [
    "gpt-5.4"
  ],
  "runs_requested_per_model": 3,
  "exit_code": 1,
  "elapsed_seconds": 6.719971499987878,
  "runs_completed": {},
  "runs_answered": {},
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
  }
}
```

Actual CLI stderr:

```text
atom review: No review model could be called: gpt-5.4 (exited with code 1)
atom review: no model returned a usable response; this is not a clean review.
```

This is the single preapproved alternate-model run, not automatic production recovery. The focused evidence packet and 18-file source snapshot are unchanged from the primary run.
