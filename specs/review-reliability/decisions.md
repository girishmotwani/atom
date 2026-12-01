# Decisions

## Discovery scope on 2026-11-30

The developer requested reliable atom review defaults: three calls per each of
two distinct models, model reviews despite Go tool failures, and automatic
--no-auto-update forwarding without requiring the flag.

Verified PR #34 is merged and started feat/review-reliability-defaults from
origin/main on a clean worktree. No production code, tests, installed packages,
saved settings or previous phase artifacts have been changed for this request.
No commits, pushes, PR creation or paid model calls are authorized by discovery.

## Baseline adaptation

This repository's implementation is Python and has no root Go module. Run the
existing relevant pytest CLI/invocation/toolchain/continuation tests rather than
claiming a Go atom check baseline. Preserve actual output in baseline.md.

## Evidence recommendation not yet approved

The merged startup-control evidence and existing deterministic Go-gate seams
make focused failing Python regressions the recommended next proof boundary.
A new live-model spike would test availability, not deterministic defaults or
Go-failure dispatch. Evidence choice, design and implementation gates remain
open; earlier phase approvals and the draft-publication exception do not apply.

## Exit policy selected

The developer selected "Nonzero exit; still run models and produce the report".
Failed Go checks must remain visible and keep a nonzero final status even when
all model replies are usable. Producing the review does not certify passing Go
checks. This resolves report/exit intent, not the later evidence or design gates.

## Evidence choice approved

The developer selected "Approve focused regressions and reuse #34 evidence;
no live calls". Reuse the approved startup-control flag-forwarding evidence,
not its availability result as a guarantee. Add deterministic CLI regressions
for the two changed contracts: default update suppression and continued six-run
review after captured Go-gate failure, retaining a nonzero exit/report.
The existing Go-gate collector is already covered by baseline tests; the new
continuation regression injects a typed failed gate at that boundary, then uses
the real orchestration, invocation, extraction and Markdown/JSON report paths.
Production design and implementation approval remain separate gates.

## Regression proof and proposed design

Three new cases failed for the intended assertions against unchanged production:
default child commands lack --no-auto-update; failed Go evidence causes zero
rather than six reviews in both report modes. Complete output is in
regression-evidence.md. The proof does not claim end-to-end Go execution or live
availability. Drafted one phase spec using this approved evidence choice; no
artificial new Go spike or multi-phase plan is needed.

Propose retaining explicit --model/--runs overrides and --strict-toolchain, keeping
the published no-update flag/keyword compatible, and preserving invalid-input
and source/compiler identity hard stops. Compatible-control results must become
diagnostic too so they do not restore a hidden default Go gate. These choices
are visible in the draft spec and await its approval; no implementation yet.

## Design and implementation approved

The developer selected "Approve this spec and implement" on 2026-11-30 for
phase-01-defaults-and-continuation/design-spec.md. Implement only its bounded
runtime, test and directly dependent documentation changes. The proof tests are
currently intentionally red. No live calls, installation or publication.

## Intentional legacy expectation migrations

The approved policy replaces omitted/default-false startup expectations with
default update suppression; preserve explicit False byte-for-byte behavior.
Move old ordinary Go-gate stop assertions to explicit strict mode and add
non-strict continuation assertions. Replace control-failure stop assertions with
continued review plus retained failed/skipped evidence. This is the requested
public policy change, not weakening a test because it was inconvenient.

## Implementation choices and test audit

The existing parser switch is retained idempotently; omitted/default APIs now pass
True, while explicit Python False preserves update-enabled argv and deadlines.
No models, run counts, deadlines, retry policies or installations were changed.

Preserved strict-mode build/pinned/formatting stop assertions and added default
continuation assertions. Preserved actual failed gate diagnostics, statuses and
lifecycle fields. PR required-check cases now exercise both policies and verify
cleanup, with clean model replies so extraction noise cannot mask the exit rule.
A CLI-only forwarding double used an incomplete SimpleNamespace toolchain; replace
that field with the real typed ToolchainEvidence rather than adding production
getattr fallbacks. Aligned strict-signature invocation doubles with the new default.
The initially failing dependent assertions and corrections are visible in tdd-log.md.

The timeout continuation regression exposed a directly coupled safety boundary:
the old final source check only ran after controls, because timeouts used to stop.
Moved that check before dispatch for every fingerprinted candidate; a clean RED
assertion then GREEN preserves approved source-identity behavior. Typed setup
errors alone become diagnostic; control/selected executable or formatter changes
remain hard errors. No public spec deviation or expanded recovery mechanism.

Validation uses the existing Python pytest runner and documentation link checker;
no configured Python lint/format runner exists in tools/pyproject.toml. No Go
compiler-language tests, race claims, coverage target or dependency installation
was invented. The redundancy audit is in the test spec.

Updated directly dependent README, workflow, canonical/packaged review guidance
and help to reflect the approved policy. The selected-Go README paragraph now
names the existing JSON schema 3 while updating its obsolete failure policy.
Historical phase artifacts and installed plugin/package remain untouched.

The directly affected 495-case suite passed; verbatim results are preserved in
phase-01-defaults-and-continuation/verification.md. This is implementation evidence,
not independent multi-model review or developer completion approval. No live calls,
commits, pushes, PR creation or merges were performed.

## Implementation accepted

After reviewing the completion gate, the developer selected "Accept implementation;
leave review, installation and publication pending" on 2026-11-30. The verified
implementation is accepted. This does not authorize independent model calls,
installation/refresh, commits, pushes, PR creation or merging.

## Independent review run approved on 2026-12-01

Developer selected "Approve two models, three reviews each" after the bounded proposal. The accepted phase implementation is the review target: 18 unstaged tracked files, full changed-file context, approved spec/test mapping and prior 495-test verification. Neither claude-sonnet-5.5 nor gemini-3.8-flash is the authoring GPT-6.1 Sol model. Budget: two availability probes and at most six review submissions, concurrency 2; no automatic retries or substitutions and no enforced monetary ceiling.

Use the checkout through child-only PYTHONPATH, not an installed-package refresh. The unsupported python -m atom package invocation failed during help discovery (no __main__); documented python -m atom.cli review --help succeeded. No model calls occurred in discovery. No root go.mod or configured Go pin; normal Go collection therefore records not-run evidence. Fixed evidence disables reviewer tools and automatic module rules; named azure-devops/azure-mcp exclusions match the successful isolated startup configuration. Auto-updates are suppressed by the new default, without the compatibility flag.

Context UTF-8 bytes: 481001. SHA-256: b417dfaa488f375ea48b0a90c559fe921a60e08c26f369122d87ffbb66aaf7f7.

Target snapshot SHA-256: 0f686a2389f512da767bf859187df20108b96e280c50fc572d286c9a6d5f4198.

Exact command (child PYTHONPATH points at this repository tools directory):

```text
C:\Users\gimotwan\AppData\Local\Microsoft\WindowsApps\PythonSoftwareFoundation.Python.3.13_qbz5n2kfra8p0\python.exe -m atom.cli review --working --model claude-sonnet-5.5 --model gemini-3.8-flash --runs 3 --concurrency 2 --fixed-evidence --disable-mcp-server azure-devops --disable-mcp-server azure-mcp --context-file C:\Users\gimotwan\.copilot\session-state\b45ab4e8-80db-4ce6-a436-451386856cf2\files\review-reliability-context.txt
```

Persist the actual phase review.md and update existing findings/decisions only. Review consent does not authorize fixes, installation, commits, pushes or publication.
## Independent review outcome on 2026-12-01

Executed the approved command exactly once through the checkout, without an
explicit --no-auto-update flag. Both availability probes succeeded and all six
review invocations were attempted. Gemini completed 3/3 with no findings; Claude
completed 0/3, each review call exiting 1 rather than timing out. Actual CLI exit
was 1, with a partial report. Exact duration, prompt/context hashes and matching
before/after target snapshot hashes are preserved in the phase review.md.

No critical/high or other code findings were available to triage, defer or reject.
Partial participation is not a clean independent review; that gate stays unmet.
The report intentionally suppresses private child diagnostic streams, so no
underlying Claude failure cause is asserted. Do not automatically retry, shrink
or change the evidence, change models, increase deadlines or repair source under
this completed spend approval. Further diagnostics/review need a new decision.

Persisted the actual report and updated findings/decisions. No source, tests,
settings, installed package, commits or publication were changed. The generated
session context file is temporary and is removed after this run; its exact
hash/size and approved material scope remain in the audit.


## Claude exit investigation on 2026-12-01

Developer requested analysis and evidence from existing logs. Correlated the eight
child process logs to the recorded 12:26:24.488616Z-12:29:38.661666Z review window,
then retained only safe error/model/budget evidence. All three failed Claude calls
explicitly reject 251127/251127/251123 tokens against a 200000 budget. Their small
probe succeeded. The full-file context I assembled was overlarge; no update,
authentication or timeout root cause is asserted against that direct evidence.

Wrote phase-01-defaults-and-continuation/claude-exit-investigation.md, preserving
exact log basenames/line numbers and error text without raw account/session logs.
The generic exit-1 report is explained by the intentional raw-stream privacy guard,
not missing native launch. No private chain-of-thought or credential data is copied.

Measured a smaller caller-context proposal offline only: complete diff plus changed
Python definitions/imports/test helpers/spec, not entire source/doc/test files and
old verbose verification. Draft context 107610 bytes; draft logical render 177722
bytes. Byte counts are not token limits and no model acceptance is claimed. No
new model calls, candidate files, source edits, installs, commits or publication.
Any validation call, evidence reduction or production diagnostic fix requires its
own bounded approval; a recommendation is not that approval.

## Focused review and fallback approved on 2026-12-01

Developer selected "Approve reduced context and bounded fallback". The durable repair is tracked in #14, comment 7311769584; automatic recovery is not implemented here. Correct the caller-prepared packet now while retaining the complete 18-file working diff. Module declarations/imports, complete changed definitions, relevant test helpers and direct same-module private helpers replace full-file copies; keep the spec and one prior verification output line. Do not claim equivalent whole-file context or a model-validated token fit.

Run Claude Sonnet 5.5 and Gemini 3.8 Flash three times each, concurrency 2. If exactly one cannot complete, the preapproved alternate is GPT-5.4 for one probe plus three reviews. Hard envelope: at most three availability probes plus nine review invocations; no additional retries. All identities differ from author GPT-6.1 Sol. Preserve all failed attempts and original review.md. Save review-focused.md, and review-focused-fallback.md only if needed. No fixes, installation, commits or publication.

Offline exact logical render (mocked invocation only, zero model calls):

```json
{
  "context_bytes": 140248,
  "context_sha256": "315f6328d6a43b814924f579f70ce4cacf4e7f1710ccc21ba7940fe055ea88ce",
  "logical_prompt_bytes": 212009,
  "logical_prompt_sha256": "6dfa77c5f579d184e0e347b0cc8a2d717921acf865fd6208613f7e9c67bf662c",
  "python_files_with_context": 12,
  "definition_count": 75,
  "token_fit": "unknown: offline rendering is not model admission",
  "source_snapshot": "0f686a2389f512da767bf859187df20108b96e280c50fc572d286c9a6d5f4198"
}
```

Primary exact command, with child-only PYTHONPATH=repository tools:

```text
C:\Users\gimotwan\AppData\Local\Microsoft\WindowsApps\PythonSoftwareFoundation.Python.3.13_qbz5n2kfra8p0\python.exe -m atom.cli review --working --runs 3 --concurrency 2 --fixed-evidence --disable-mcp-server azure-devops --disable-mcp-server azure-mcp --context-file C:\Users\gimotwan\.copilot\session-state\b45ab4e8-80db-4ce6-a436-451386856cf2\files\review-focused-context.txt --model claude-sonnet-5.5 --model gemini-3.8-flash
```

Conditional approved alternate command:

```text
C:\Users\gimotwan\AppData\Local\Microsoft\WindowsApps\PythonSoftwareFoundation.Python.3.13_qbz5n2kfra8p0\python.exe -m atom.cli review --working --runs 3 --concurrency 2 --fixed-evidence --disable-mcp-server azure-devops --disable-mcp-server azure-mcp --context-file C:\Users\gimotwan\.copilot\session-state\b45ab4e8-80db-4ce6-a436-451386856cf2\files\review-focused-context.txt --model gpt-5.4
```

## Focused primary participation correction and approved alternate

Both primary models completed all three calls. Claude produced three readable reviews; Gemini produced two, with run 3 rejected as invalid JSON. The primary wrapper incorrectly matched no Markdown participation rows and recorded zero counts, so it did not launch the approved alternate. Corrected the wrapper metadata using the unchanged actual report and its explicit unreadable-run list. This is not a new primary retry or source change. Exactly one primary lacks three usable reviews, so execute the already approved GPT-5.4 fallback once (one probe, three reviews); no additional approval envelope or retries. Source snapshot still matches. Primary findings are retained for subsequent triage.


## Focused review outcome and stop

The focused packet admitted all three Claude reviews: 3/3 readable, with findings retained. Gemini completed three calls, but run 3 failed JSON extraction; only 2/3 opinions are usable. The separately approved GPT-5.4 alternate failed its availability probe (exit 1), so no alternate review submissions occurred. Actual new-run budget consumed: three availability probes and six review calls, within the approved maximum of three plus nine. No further retries or substitutions are authorized. Primary and alternate reports both returned exit 1.

The complete 18-file target snapshot stayed 0f686a2389f512da767bf859187df20108b96e280c50fc572d286c9a6d5f4198 before and after both runs. Context was 140248 bytes, logical prompt 212009 bytes; exact hashes and definitions manifest remain in phase reports/session metadata. The caller-packet adjustment succeeded at Claude admission, not at completing the whole review. The original partial report remains unchanged.

Read all Claude findings against surrounding code and the approved spec. Consolidated duplicates with proposed dispositions and evidence in review-focused.md. No current path returns empty control gates; the compatibility flag intentionally remains idempotent; setup failure is diagnostic while selected/in-use identity rechecks remain hard; the PR parametrization tests omitted versus explicit flag inputs. Those claims were rejected with reasons. Ordinary non-candidate source mutation detection and unbounded tool diagnostic framing/report size remain substantive boundary/hardening concerns. High-severity triage is not approved by the agent: developer fix/defer/reject decision remains open. No source changes.

Existing #14 now tracks the requested automatic prompt-budget recovery. This session only applied the approved immediate context correction and manually preapproved alternate; it did not implement runtime recovery. Review is blocked on participation and high-severity triage. Installation, commits, pushes and publication remain pending. Generated focused context is temporary and will be removed; safe size/hash/range manifest and actual reports remain.


## Review artifact validation

No production/test files changed after the existing 495-test verification. Ran python tools\check_links.py after recording focused results:

```text
checked 670 relative links across markdown files
all relative links resolve
```

Tracked git diff --check exited 0. An initial git diff --no-index whitespace command incorrectly compared NUL to a directory. A broader replacement byte check then identified missing final newlines in the unchanged original review.md and claude-exit-investigation.md. Left those historical files untouched and scoped the final UTF-8 byte/line check to this step's four changed artifacts (findings, decisions, focused primary and alternate):

```text
Artifact whitespace: 4 changed Markdown files checked; no issues.
Target snapshot unchanged: True
```

Checks covered LF-only content, final newline and trailing spaces/tabs. The target diff/files fingerprint still matches the reviewed snapshot. No tests were rerun for artifact-only updates.


## Developer risk acceptance and issue #14 update

On 2026-12-01 the developer said: "i think it is fine if the tool were to modify the files by generating changes, we can ignore. lets update 14 to address the unbounded compiler diagnostics". Recorded the source-integrity finding as an explicitly accepted limitation, not a blocker or a separate repair request. Leave existing snapshot/identity protections intact; do not broaden them.

Updated the existing issue #14 body, preserving its original requirements and runtime-recovery comment. Added Compiler diagnostic bounds and framing: evidence at toolchain.py:112-113/report.py:953-955; per-diagnostic/aggregate bounds; untrusted-data framing; preservation of failed/skipped semantics; disclosed reductions with privacy-safe retained evidence; readable Markdown; final-request reassessment and deterministic boundary/privacy tests. No arbitrary cap, tokenizer guarantee or production design was invented. The update explicitly distinguishes this potential diagnostic-growth path from the earlier observed caller-context budget failure.

Published update verified by re-reading #14 and comparing its complete normalized body to the submitted body. URL: https://github.com/girishmotwani/atom/issues/14. This is the requested issue publication, not source publication or a new model-call approval. No code/tests, installation, commits, pushes or PRs changed. Participation remains blocked at Claude 3/3 and Gemini 2/3 readable replies. Generated focused context is removed now that the approved run and its triage are finished; reports and safe manifests remain.


## Supplementary Gemini attempts and conditional PR publication approved

On 2026-12-01 the developer explicitly requested up to three more Gemini attempts,
stopping after the first successful review, then shipping a PR if no high-priority
issues remain. Use gemini-3.8-flash, one run/concurrency one per sequential attempt;
normal CLI availability probes mean at most three probes plus three reviews.
No alternate model, six-call batch or automatic source fix is authorized.

The previous temporary context was already removed. Reconstruct the same evidence
scope from its retained 75-definition/range manifest, module declarations/imports,
approved design spec and compact prior verification. Presentation/hash may differ;
the full 18-file diff and source snapshot must stay unchanged. Fixed evidence,
azure-devops/azure-mcp exclusions, default update suppression, checkout execution
and no-root-Go not-run evidence remain. Save actual attempts and combined outcome
in phase-01-defaults-and-continuation/review-gemini-retry.md. Runtime recovery is
still tracked on #14, not implemented. Stop the loop after the first exit-0,
fully readable one-run result, even if it reports findings; triage those before
any publication. Exhaustion or new unresolved high-priority issues block shipping.

Conditional shipping approval covers fresh affected Python verification, diff
inspection, one local phase commit, push and opening a PR. Never merge. No package
refresh, unrelated source edits or implementation of #14 is authorized.

Reconstructed packet metadata:

```json
{
  "context_bytes": 141035,
  "context_sha256": "90cfcf5de443a61e5cee6f4bc69fdf1fc990365632c351d1ab5baca765310d0f",
  "definition_count": 75,
  "source_snapshot": "0f686a2389f512da767bf859187df20108b96e280c50fc572d286c9a6d5f4198",
  "reconstructed_from": "review-focused-context-manifest.json",
  "token_fit": "unknown; byte size is not model-specific token admission"
}
```


## Supplementary success and conditional shipping gate satisfied

Gemini supplementary attempt 1 returned a fully readable empty finding list, CLI exit 0, in 27.09035169996787 seconds. Stopped immediately: one probe and one review, no attempts 2/3. Combined focused participation is three usable Claude reviews and three usable Gemini reviews; all earlier attempts are retained honestly. Reconstructed context was 141035 bytes; logical prompt 212525 bytes. Same complete 18-file diff and 75-definition/module/helper/spec scope; the packet's presentation/hash differs from the removed original temporary file. Source snapshot remained unchanged. No source edits or extra fallback calls.

The high-priority source-integrity finding was already expressly accepted by the developer. Compiler-diagnostic bounds/framing/report readability are tracked on #14. No new findings from the supplementary reviewer, so the developer's conditional instruction to ship now applies.

Read the complete production, tests and guidance diff plus phase evidence for publication scope/debris; no private process logs or raw model reasoning are included. Fresh affected Python verification passed 495 cases in 73.11s (0:01:13); verbatim output appended to verification.md. Go atom check is inapplicable without a root Go module, as recorded throughout this Python-tooling phase. Use native git/gh for the existing feature branch PR, not unrelated project lifecycle initialization. Commit the reviewed source, directly dependent tests/guidance and this phase's audit evidence together. Push/open PR only; no merge or installed-package refresh.
