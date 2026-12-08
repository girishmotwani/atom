---
project: atom-website
phase: n/a
date: 2026-12-03
---

# Decisions Log

## Developer approvals

- 2026-12-03: Approved first-release scope: landing page plus Go quickstart.
- 2026-12-03: Approved atom-write-artifact for this repository's website scope, evidence brief, findings and decisions. This is artifact-writing approval only.

## Decisions and pending choices

- 2026-12-03: Developer approved the bounded local /atom/ URL smoke test and then said "lets do it". Use the approved Python standard-library experiment instead of atom poc new/run and a Go module, because the question concerns static URL resolution. Approval covers this experiment only; design, implementation and publishing remain gated.
- Isolate website work in branch feat/atom-website in a separate session worktree, based on the original checkout's committed revision 4d81f00. Preserve the original checkout's uncommitted tests and review-budget-recovery artifacts. The initial local-main-based branch feat/github-pages-website is unused: local main diverges from the original checkout, and a fast-forward attempt failed without changes.
- Do not run Go-repository onboarding or register framework pipeline state in this self-hosting Python repository. No .atom files were created. Track this website work through its scoped artifacts; raise this workflow adaptation at the current gate.
- Use the deck as a messaging reference, not as evidence for five-minute onboarding or guaranteed production readiness. Reconcile command examples against the repository before publishing.

## Standing Waivers

None. Design, implementation and publication gates remain in place. Do not push without explicit instruction. Any eventual pull request remains for human review and merge.

## Skipped Steps

Go onboarding and pipeline-state registration are deferred as described above, pending visibility at the current gate. The required attempted atom check --no-race failed because no root go.mod exists; no passing baseline is claimed.


## Evidence result and boundary

- 2026-12-03: The approved experiment exited 0: eight declared local references, direct quickstart navigation and 11 successful HTTP requests. Report: specs/atom-website/poc-report.md. The Confirmed verdict applies only to disposable local fixtures; no deployment or production-site correctness is claimed.
- Reviewed the current official GitHub Pages custom-workflow documentation without modifying settings or workflows. Real deployment remains unproven and separately gated.
- No phase plan or design was written in the experiment turn. The developer subsequently accepted the POC report and authorized planning on 2026-12-03.

## Planning Proposal: Awaiting Approval

- 2026-12-03: Proposed one vertically sliced phase for the approved landing-page-plus-Go-quickstart scope. Alternative: several phases for content, presentation and deployment; rejected as a proposal because those horizontal slices do not deliver separate useful first-user journeys. The developer can reshape the plan at its gate.
- Proposed phase-level evidence reuse, not a blanket POC waiver: reuse the accepted project report for the same static /atom/ URL assumptions and run real-site boundary checks during implementation. Do not repeat disposable URL fixtures solely to populate another phase POC. New framework/routing dependencies, a changed tutorial contract or another material unknown require a new evidence decision. Developer acceptance is pending at the plan gate.
- Preserve the existing quickstart's Ubuntu/Linux Bash and WSL boundary; do not advertise its commands as universally validated or invent a new onboarding run.
- Distinguish publication-ready code from a verified live launch. Preparation may include reviewed deployment configuration, but activation, public settings changes, pushes and deployment need explicit instruction. Human review/merge remains separate.
- Do not use atom phase add/list to create Go pipeline state in this self-hosting Python repository. Track this proposed phase in scoped artifacts and its phase directory instead. This is a visible workflow adaptation, not claimed CLI enforcement; raise it with this plan.
- No code, workflow, design spec, tests or public deployment was added during planning. The next permitted step after plan/evidence-reuse approval is the phase design spec, not implementation.

## Recovered approval and website design draft

- 2026-12-04: Recovered the previous session's final user "lets continue" and assistant acknowledgement that the phase plan was approved. This accepts the single-phase cut and bounded evidence reuse; it does not approve an unwritten design. Earlier plan-pending text above and in phase-plan.md records the original proposal, superseded by this scoped approval event.
- On resumption the developer selected "GitHub Pages - draft the design spec". Continue only that beat in the isolated feat/atom-website worktree. The review repair stays untouched in the original checkout and is being resumed separately; a handoff prompt identifies its pending design gate.
- Adapt the Go design template to static public URLs, file responsibilities and a Python maintainer validator rather than inventing exported Go types, goroutines or root Go gates. No diagram is needed for two linked static pages. Companion test-spec.md maps runtime checks to pytest/HTTP, documentation to factual review and presentation to browser evidence.
- Propose hand-authored HTML/CSS, local assets, no JavaScript/dependencies/analytics, a light high-contrast technical presentation and a complete source-faithful quickstart. These are reviewable design choices, not usability claims proven by the URL POC or a new interpretation of the supplied deck.
- Propose an explicit five-file site/ upload boundary and fail-closed validator; no unsupported CSS/resource constructs are silently ignored. Keep test APIs private and do not add an Atom CLI command.
- Propose workflow_dispatch-only main-branch publishing, main-ref failure before publication actions, read-only validation and narrowly privileged deployment. Reject automatic deployment on PR/push/merge; manual dispatch still requires explicit publication approval and does not invent enforcement of conversational gates.
- Re-read the official Pages custom-workflow documentation on 2026-12-04. It still documents configure-pages v5, upload-pages-artifact v4 and deploy-pages v4 plus deployment needs/environment/permissions. No remote settings or workflow execution was performed.
- Preserve the existing quickstart's full executable blocks and pinned tool revision. Changing that recipe or claiming new onboarding/platform evidence requires a separate decision. Browser tooling and GitHub-hosted integration remain unproven; surface missing evidence rather than install tools or claim a pass.
- Design and test obligations are drafts pending presentation/approval. The developer's "lets continue" while artifact drafting was in progress authorizes finishing this draft, not implementing an unpresented spec. No production/test/workflow edit, installation, model call, push, merge or deployment occurred.

## Design-draft validation

The first Markdown check caught four wrong relative-link depths in the new design spec. Corrected those links through atom-write-artifact, then reran the checker successfully. This was an authored documentation defect, not a change to the accepted website evidence or scope.

Actual output from python tools\check_links.py, exit 0:

```text
checked 688 relative links across markdown files
all relative links resolve
```

A read-only local artifact-format/numbering check exited 0:

```text
Verified 8 UTF-8/LF Markdown artifacts; final newlines and no trailing whitespace.
Verified 17 consecutive design behaviors; implementation and publication remain gated.
```

Git diff --check exited 0; it does not inspect untracked artifacts, so the separate explicit artifact check above supplies that coverage. Git status shows only the existing untracked poc/github-pages-paths/ and specs/atom-website/ trees in this isolated worktree. No tracked production file, test or workflow changed. No runtime tests were run for this documentation-only step, and no new browser, Go or hosting result is claimed.

Present the design/test artifacts for explicit approval. Do not start implementation in the drafting turn.

## Design gate accepted

2026-12-04: The developer explicitly selected "Approve design and test-first implementation only" after presentation of phase-01-first-public-front-door/design-spec.md and test-spec.md. This accepts the presented 17 behaviors, test obligations and design choices for implementation. Their draft text is the artifact accepted at this event; it is not evidence that implementation has already occurred. Implementation completion remains separately gated. No publication, push, settings change, live deployment, merge, model spend or tool installation is authorized by this approval. Record the approval and end the design beat before starting TDD.

## Approved implementation work

2026-12-04: The developer said "lets do it" after the recorded design approval. Implement only the approved website phase in its isolated worktree; preserve the independent Atom review checkout. No push, merge, settings change or publication is authorized.

Used the existing Python/pytest environment without installing dependencies. Kept all production automation in Python and retained the existing CI matrix. PyYAML was already installed and used only for session-local workflow verification; it is not imported by the validator/tests or added as a dependency.

Built the visitor pages, metadata, offline validator and manual Pages workflow through separate failing-test cycles. The initial validator declaration was a temporary empty stub only to reach the intended missing-file assertion; no success-shaped stub remains. The standalone Go quality gate is inapplicable to this root Python/static-site change, as already accepted in the design; do not claim Go build/vet/race/coverage passed.

Test-fixture correction: initial quickstart comparison exposed CRLF bytes from Windows HTTP serving. The approved contract explicitly requires newline normalization, so the test Page helper now normalizes CRLF/CR before exact decoded-block comparison. No shell argument, quoting, prompt, output expectation or production instruction was changed to obtain green.

The supported-CSS checker initially rejected the actual harmless :not() selector. Inspected the actual CSS function set and explicitly admitted that selector; resource URL functions/imports and unknown constructs remain rejected. This is a validator implementation correction, not a relaxation of the no-remote-resource design.

Used an isolated temporary Edge profile and a session-only Python standard-library DevTools client against the installed browser, without downloads, saved-user-profile changes, external pages, a new runtime dependency or a persistent preview server. Owned browser/server processes and temporary copies/profile were cleaned after the checks, including the failing layout run. Browser-UI zoom could not be exercised through headless keyboard input; record that remaining gap and ask at the implementation gate. CSS layout zoom is supporting evidence, not silently relabelled UI evidence.

The actual browser failure drove the narrowly coupled header/CTA overflow fix. The encoded-filename regression drove URL-component decoding correction. Both preserve the approved design; no new application surface or third-party integration was added.

## Implementation evidence and pending acceptance

The [phase evidence](phase-01-first-public-front-door/tdd-evidence.md) preserves complete RED outputs, final focused test/check output, the real-browser layout failure and corrected rerun, plus local workflow-guard output. No unsupported success claim is substituted for the skipped symlink fixture, Python-minimum runtime, browser-UI zoom or hosted deployment.

No approved behavior was materially changed. Reconciled the design's historical status and added observed implementation limits; public URLs, five-file boundary, CLI entry and 17 behaviors remain unchanged. The test map distinguishes deterministic checks, factual content review and real-browser/live obligations. Kept validation scope at the new website suite and existing documentation check because core Atom code/dependencies are unchanged; CI still runs the original full Python matrix.

Do not mark the phase complete until the developer decides the browser-UI zoom evidence gap and accepts implementation at its gate. Any later push/publication needs explicit instruction; never merge. Session-only raw browser profile/site copies and owned listeners were removed. The reference screenshots/evidence remain session artifacts, not site uploads.

## Implementation accepted with disclosed evidence limits

2026-12-04: After presentation of the actual diff scope, tdd-evidence.md, 34-passed/one-skipped result, browser checks and remaining uncertainty, the developer explicitly selected "Accept implementation with documented zoom/symlink limits; proceed to review only".

This accepts the implementation for the next review step with the disclosed true browser-UI zoom gap and Windows symlink-fixture limitation. It is not a claim that those checks ran or passed. CSS layout zoom, observed browser results and hard-link rejection remain the evidence actually obtained. Live hosting, a push, repository settings, publication and human merge are not authorized. The next review must first agree its exact scope/models/budget under the review skill; this choice does not silently launch an unbounded or paid batch. End the TDD beat at this recorded gate.

## Website phase review scope approved

2026-12-05: The developer selected "Approve the proposed two-model review and scoped staging" after the exact target, models, probe/submission budget, context, side effects and output paths were presented. Approves staging only the ten implementation files in this isolated worktree, then one atom review --staged command using claude-opus-5.5 and gpt-6.1-terra, --runs 1 --concurrency 1 --fixed-evidence and one explicit session-local context file. Neither selector is the author gpt-6.1-sol. At most two availability probes and two review submissions are requested; no retries/substitutions or monetary/token guarantee. Keep the ten files staged; no commit or root-checkout/index change.

Refreshed site validation and 694 Markdown links passed; the focused suite reports 34 passed and one explicit Windows symlink-fixture skip. No installation occurred. No root Go module/configured Go pin exists, so normal Go evidence is skipped, never passed. The supported installed CLI help lacks some newer repository-documented flags; execute only the successfully inspected supported command, not guessed --base/--models/strict flags. Child auto-updates are disabled through the documented process-local COPILOT_AUTO_UPDATE=false setting.

The report goes to phase-01-first-public-front-door/review.md; existing findings/decisions remain the project audit locations. Reviewers receive the staged ten-file source diff plus full CI surroundings, source quickstart, approved design/test obligations, actual prechecks and accepted evidence limits. Raw POC/TDD transcripts and audit logs are not claimed as reviewed source. The staged diff/context and working files are fingerprinted session-locally. No fixes, added models, hidden retries, setup, publication, push or merge is approved.

## Website review result and triage gate

Executed the one approved command with one usable response each from claude-opus-5.5 and gpt-6.1-terra. Exit 0; no runtime stderr, no automatic retry/substitute, and staged/working implementation fingerprints stayed unchanged. Retain the ten-file staged snapshot. The raw report calls caller context unvalidated and tool policy source-exclusions-requested; do not upgrade those provenance statements into independent backend guarantees. Go tooling skipped for missing root module; refreshed site/docs checks and 34-passed/one-skipped Python evidence are retained separately.

Both models reported the same missing build-job Pages read grant with high/medium severity disagreement. Independently checked the public configure-pages v5 API-client source and official Pages endpoint permission matrix before recommending a fix. No live dispatch or repository settings were used. Manual semantic deduplication identifies the common permission defect, while preserving the runtime's different-line/no-automatic-agreement label and all original messages.

The low navigation claim was narrowed: normal styled nav has a real flex gap, but unstyled anchors do concatenate. The mutable-tag observation is hardening, not evidence of a current compromise; hardcoded counts are correct today but can drift after future extension. Retain all three with reasons and proposed dispositions. No source fix is authorized by the review result itself.

Recommend one bounded regression-first repair to the documented permission contract (plus matching test/runbook), with optional small navigation/count fixes only if selected by the developer. This is an understood configuration defect, not evidence for a new experiment or a silent design change. No new model run, install, toolchain switch, commit, push, publication or merge is proposed as automatic recovery. Await triage.

## Permission repair approved and verified: 2026-12-05

After the two-model review, the developer explicitly selected "Fix permission blocker only (workflow, regression, runbook); defer low-priority items". This authorizes only the understood permission correction and matching regression/runbook, not optional navigation/count changes, action repinning, a second review, installation, commit, push, merge, settings changes or publication.

Evidence choice: use a failing regression for this understood configuration defect, not a new Go spike. Both reviewers and the inspected configure-pages v5 API client/official permission matrix identify the missing Pages read contract. The existing approved design and this specific repair approval govern implementation. Live hosted integration remains unproven; a local configuration regression does not reproduce an authenticated GitHub Actions run.

Added the permission assertions to the existing manual-publication workflow test first. Observed the intended assertion failure (1 failed, 34 deselected), then granted the build job explicit contents: read plus pages: read. Both grants are necessary because a job-level override resets unspecified permissions. Kept deployment writes/OIDC deploy-only, manual trigger/main-ref guard, artifact scope and dependency ordering unchanged. Clarified the runbook and reconciled design behavior 15. No correct assertion was weakened.

The targeted rerun passed (1 passed, 34 deselected); refreshed website verification reports 34 passed, 1 skipped, plus successful site/Markdown checks. Parsed YAML independently confirmed exact permission mappings. The phase review contains verbatim RED/GREEN/check output. Existing browser-UI zoom and Windows symlink-fixture limits remain accepted gaps; hosted Pages is not claimed tested. No Go check is claimed passed in this root-Python repository.

All three low observations are explicitly deferred by the developer: unstyled quickstart navigation whitespace, mutable action-tag hardening, and future hardcoded-count drift. Preserve current behavior and avoid unrelated scope. The original reviewer messages/snapshot remain historical; the repaired three-file delta has local verification, not a second independent model review. Keep exactly the ten approved implementation paths staged. Present the repair result for acceptance; shipping/publication remain gated.

## Permission repair accepted

2026-12-05: After presentation of the repair report, regression RED/GREEN, 34-passed/one-skipped website suite, site checks, 696 resolving Markdown links and remaining evidence limits, the developer selected "Accept repair only; keep shipping/publication gated". This accepts the bounded permission repair and explicit deferral of all three low findings. No commit, push, PR, merge, settings change, workflow dispatch, second review or publication is authorized. End the review/repair beat here; hosted integration and the previously accepted browser-UI zoom/symlink evidence limits remain unexecuted, not passes.

## Commit and pull-request authorization: 2026-12-07

The developer requested "lets commit and create PR", then explicitly selected "Approve website branch push and PR only" after the exact head/base, artifact inclusion and no-merge/no-publication boundaries were presented. Authorizes one website-phase commit, push of feat/atom-website to origin, and a PR into main. Include the scoped specs/atom-website and poc/github-pages-paths evidence with the ten implementation files. Preserve the independent Atom review-repair checkout/index. No force push, merge, repository settings change, Pages dispatch/deployment or new model spend is authorized.

Read all implementation changes and scoped artifacts before committing; no unrelated source, runtime state, screenshots or session helper files belong in the commit. The branch and freshly fetched origin/main both point to 4d81f00; no dependency PR or history rewrite is needed. Use gh pr create with explicit main/feat/atom-website and a factual evidence body rather than a shipping helper with broader automatic effects. Existing CI remains responsible for the complete OS/Python matrix; locally rerun the accepted focused website and documentation checks, not an unrelated full tool suite.

The ship skill's Go gate was rerun and exited 2 for missing root go.mod, exactly the previously accepted self-hosting-Python adaptation. It is not a green Go gate. No Go module, missing dependency installation or success claim was fabricated. Website suite, validator and documentation checks below are fresh local evidence for the actual change. Existing browser-UI zoom/symlink-fixture limitations and three explicitly deferred low review observations remain; live Actions/Pages and public HTTP evidence are not established. Verified historical TDD code fences directly on disk; left already-correct captured evidence unchanged.

### Fresh shipping verification

atom-check (exit 2):

```text
atom check: No go.mod found in C:\Users\gimotwan\.copilot\session-state\c803f743-2bbd-4bc0-a361-23c67a94a3fc\files\atom-website
```

site (exit 0):

```text
Validated 5 publication files and 2 pages beneath /atom/.
```

links (exit 0):

```text
checked 696 relative links across markdown files
all relative links resolve
```

tests (exit 0):

```text
============================= test session starts =============================
platform win32 -- Python 3.13.14, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\gimotwan\.copilot\session-state\c803f743-2bbd-4bc0-a361-23c67a94a3fc\files\atom-website\tools
configfile: pyproject.toml
plugins: anyio-4.16.0, cov-7.1.0
collected 35 items

tests\test_website.py ........s..........................                [100%]

=========================== short test summary info ===========================
SKIPPED [1] tests\test_website.py:176: symlink fixture unavailable: [WinError 1314] A required privilege is not held by the client: 'C:\\Users\\gimotwan\\AppData\\Local\\Temp\\pytest-of-gimotwan\\pytest-816\\test_validator_rejects_artifac3\\original.css' -> 'C:\\Users\\gimotwan\\AppData\\Local\\Temp\\pytest-of-gimotwan\\pytest-816\\test_validator_rejects_artifac3\\site\\assets\\site.css'
======================== 34 passed, 1 skipped in 4.82s ========================
```

The first staged whitespace check caught extra empty EOF lines in poc-brief.md and tdd-evidence.md, previously untracked. Normalized only their trailing empty lines through the artifact writer; no captured evidence text changed. The rechecked staged tree must pass git diff --cached --check before commit.
