---
project: atom-website
phase: phase-01-first-public-front-door
date: 2026-12-05
status: triaged-permission-repair-verified
---

# Website phase review

## Outcome

Both independent reviewers identified the same publication-permission mismatch, with high/medium severity disagreement preserved below. The developer approved only its workflow/regression/runbook repair and explicitly deferred all three low-priority observations. The permission repair is now locally verified; hosted deployment is not tested. No second model review or publication was performed. Original reviewer messages and reviewed-snapshot provenance remain unchanged.

## Approved execution and provenance

Ran once from the isolated feat/atom-website worktree:

```text
atom review --staged --model claude-opus-5.5 --model gpt-6.1-terra --runs 1 --concurrency 1 --fixed-evidence --context-file <session-files>\website-review-context.md
```

The developer approved exactly ten staged implementation files, one run per named reviewer, serial execution, up to two availability probes plus two review submissions, the fixed context and report/audit writes. Both reviewers returned one usable response; author gpt-6.1-sol was not a reviewer. No retry, substitute, added run, installation, commit, push or deployment occurred. Child update suppression used only process-local COPILOT_AUTO_UPDATE=false.

Actual command exit: 0. Staged diff and all ten working-file fingerprints were unchanged after execution. Diff SHA-256: 2e4d8db77e28ea058d43addc15d3d4dd208a01370d8e67507a53e8012bc01fc3. Raw stderr has zero bytes. Exactly the approved ten files remain staged in this worktree; the original checkout/index is separate.

The context supplied full CI surroundings, source quickstart, approved design/test obligations, refreshed deterministic output and accepted browser/symlink limits. New staged files contain their entire source. Raw POC/TDD transcripts, audit logs and the independent Atom review-repair code were not included as source. The runtime reports caller context as unvalidated and tool policy as source-exclusions-requested; preserve those labels rather than claiming an independently proven delivery/tool-compliance guarantee. Prompt byte counts/hashes are provenance, not tokenizer or capacity evidence.

There is no root Go module or launch Go pin. Go checks did not run and exclude nothing; exit 0 does not verify a Go build. Refreshed Python/site evidence is attached separately below. Browser-UI zoom, real symlink creation on this host and hosted Actions/Pages retain their explicitly accepted/unexecuted boundaries.

## Validated triage

| Priority/location | Validation and consequence | Disposition |
|---|---|---|
| High: .github/workflows/pages.yml:14,45-46 | The build job inherits contents: read only, but configure-pages v5 obtains an authenticated Octokit client and calls repos.getPages. GitHub's published Pages permission matrix lists GET /repos/{owner}/{repo}/pages as Pages read. The job lacks that grant, so it does not satisfy the published API contract and can fail before artifact upload. Both reviewers independently identified this same missing permission; retain the high/medium disagreement, rather than treating proximity grouping alone as agreement. This is documentary/source validation, not a secretly executed deployment. | Approved and repaired after review: explicit build contents: read plus pages: read, with deploy-only write grants preserved. Added regression first, observed RED then GREEN, and clarified the runbook. See repair evidence below. Not live deployment verification. |
| Low: site/quickstart/index.html:37 | Normal styled navigation is already display:flex with a 1.5rem gap (site/assets/site.css:28), so the broad no-layout-gap claim is false. With styling disabled, the source contains no inter-anchor whitespace and parsed visible text is exactly 1. Install2. Ask3. Approve4. Check. This narrower degraded-presentation issue is real. | Explicitly deferred by developer as low priority. No whitespace edit; styled navigation is not called broken. |
| Low: .github/workflows/pages.yml:65 | The action reference is a mutable v4 tag, consistent with the accepted design and the repository's existing action-version convention. No retag/compromise or current functional failure was established. Immutable SHA pinning would be useful hardening, not proof this workflow is currently exploited or broken. | Explicitly deferred by developer as optional hardening, not a publication blocker. Preserve the finding; no action references were changed. |
| Low: tools/check_site.py:237 | The message hardcodes five files/two pages. Actual manifest counts are presently five/two, so output is correct today; future manifest extension could leave it stale. | Explicitly deferred by developer as future-maintenance risk; current output remains correct and unchanged. |

### Evidence used to validate the permission finding

Read-only inspection on 2026-12-05:

- [configure-pages v5 API client](https://github.com/actions/configure-pages/blob/v5/src/api-client.js), getPagesSite: creates the supplied-token Octokit client and invokes octokit.rest.repos.getPages; findOrCreatePagesSite propagates the lookup error when enablement is disabled.
- [Official Pages permissions matrix](https://docs.github.com/en/rest/authentication/permissions-required-for-fine-grained-personal-access-tokens#repository-permissions-for-pages): GET /repos/{owner}/{repo}/pages requires Pages read. This describes the endpoint permission, not an observed successful/failing repository dispatch.
- Local workflow source grants contents: read globally and reserves pages: write for deploy. Adding only pages: read at job level would remove inherited unspecified grants; the proposed build override must include contents: read too.

No Pages settings, environment protection, publication action or live deployment was changed or executed to validate the report. An initial overly broad public-action source retrieval included tests/config helpers; only the relevant already-retrieved API-client excerpt was used, without repeating that fetch.

## Actual runtime report (preserved verbatim)
# Code review

Reviewed staged changes: 992 changed lines across 10 files.

- `.github/workflows/ci.yml`
- `.github/workflows/pages.yml`
- `docs/website.md`
- `site/assets/mark.svg`
- `site/assets/site.css`
- `site/index.html`
- `site/quickstart/index.html`
- `site/sitemap.xml`
- `tools/check_site.py`
- `tools/tests/test_website.py`

| Model | Runs completed |
| --- | --- |
| `claude-opus-5.5` | 1/1 |
| `gpt-6.1-terra` | 1/1 |

## Toolchain evidence

Toolchain did not run: No go.mod found in C:\Users\gimotwan\.copilot\session-state\c803f743-2bbd-4bc0-a361-23c67a94a3fc\files\atom-website
nothing was excluded from the review prompt.

## Review evidence

Execution: fixed-evidence; tool policy: source-exclusions-requested.
Scope: diff-plus-caller-context. Context quality: **unvalidated**.
Other repository/dependency material is not automatically included.
Logical prompt (before platform stdin normalization): 103284 UTF-8 bytes; SHA-256 `0ddbdd2b4b9bcb177baf1d6ddfa44d78344362848d2fe23734d09c4acf135ebe`.

Document provenance: caller-supplied/unverified.

- context-1: 42282 UTF-8 bytes; SHA-256 `4f3b665ea35a0eac79356b04870f7efa04caed9610e71e2e1ad167800190beef`.

## Findings

### `.github/workflows/pages.yml`

#### .github/workflows/pages.yml:45-46 - high

Severity is disputed: high, medium.

Reported at lines 45, 46; nearby lines are grouped, so this entry may cover more than one problem.

Several models reported problems in this group, but on different lines, so this is not recorded as agreement.

Reported by: `claude-opus-5.5` 1/1, `gpt-6.1-terra` 1/1

- `gpt-6.1-terra` run 1, line 45 (high): The build job has no Pages permission, so configure-pages cannot read the repository's Pages configuration and publication fails.
- `claude-opus-5.5` run 1, line 46 (medium): actions/configure-pages runs in the build job, whose token has only `contents: read`, but it calls the Pages API to look up the site; without at least `pages: read` that lookup can fail with "Resource not accessible by integration", so the first real dispatch may fail before upload.

#### .github/workflows/pages.yml:65 - low

Reported by: `claude-opus-5.5` 1/1

- `claude-opus-5.5` run 1, line 65 (low): The deploy job runs actions/deploy-pages@v4 with `pages: write` and `id-token: write`, but the action is pinned to a mutable tag rather than a commit SHA, so a retagged action would run with publication privileges.

### `site/quickstart/index.html`

#### site/quickstart/index.html:37 - low

Reported by: `gpt-6.1-terra` 1/1

- `gpt-6.1-terra` run 1, line 37 (low): The adjacent navigation links have no whitespace or layout gap, so their labels run together.

### `tools/check_site.py`

#### tools/check_site.py:237 - low

Reported by: `claude-opus-5.5` 1/1

- `claude-opus-5.5` run 1, line 237 (low): The success message hardcodes "5 publication files and 2 pages" instead of using len(_FILES) and len(_PAGES), so it will misreport after the manifest changes, which the design says is how future pages are added.


## Refreshed deterministic prechecks

Commands: python tools\check_site.py; python tools\check_links.py; from tools, python -m pytest tests\test_website.py -q --tb=short -rs. Each exited 0; one capability skip is not a pass. Output captured before reviewer calls:

```text
Validated 5 publication files and 2 pages beneath /atom/.
checked 694 relative links across markdown files
all relative links resolve
============================= test session starts =============================
platform win32 -- Python 3.13.14, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\gimotwan\.copilot\session-state\c803f743-2bbd-4bc0-a361-23c67a94a3fc\files\atom-website\tools
configfile: pyproject.toml
plugins: anyio-4.16.0, cov-7.1.0
collected 35 items

tests\test_website.py ........s..........................                [100%]

=========================== short test summary info ===========================
SKIPPED [1] tests\test_website.py:176: symlink fixture unavailable: [WinError 1314] A required privilege is not held by the client: 'C:\\Users\\gimotwan\\AppData\\Local\\Temp\\pytest-of-gimotwan\\pytest-813\\test_validator_rejects_artifac3\\original.css' -> 'C:\\Users\\gimotwan\\AppData\\Local\\Temp\\pytest-of-gimotwan\\pytest-813\\test_validator_rejects_artifac3\\site\\assets\\site.css'
======================== 34 passed, 1 skipped in 5.88s ========================
```

## Review-only exit (historical; superseded by approved repair below)

Preserve the report and triage with the developer. Recommend the scoped permission repair before shipping; do not implement it under review-only approval. The optional unstyled-navigation/count refinements and broader action-pinning choice are separately visible. No public launch, clean Go gate, completed live hosting or guaranteed correctness is claimed.

## Separately approved permission repair

Developer choice: "Fix permission blocker only (workflow, regression, runbook); defer low-priority items". The review-only exit above records the prior gate; this explicit subsequent approval authorized the bounded repair.

The original triage locations and raw report describe the reviewed snapshot. After review, only .github/workflows/pages.yml, tools/tests/test_website.py and docs/website.md changed: explicit build contents/pages read, regression assertions, and runbook clarification. Design behavior 15 now names the required read grants. No deployment privilege, trigger, main-ref guard, uploaded tree or optional low-priority item changed. No second independent model review was run; do not apply the original diff hash to this repaired snapshot.

### Regression RED

Command from tools: python -m pytest tests\test_website.py -k publication_is_manual -q --tb=short. Exit 1 before the workflow repair, for the intended missing-permission assertion:

```text
============================= test session starts =============================
platform win32 -- Python 3.13.14, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\gimotwan\.copilot\session-state\c803f743-2bbd-4bc0-a361-23c67a94a3fc\files\atom-website\tools
configfile: pyproject.toml
plugins: anyio-4.16.0, cov-7.1.0
collected 35 items / 34 deselected / 1 selected

tests\test_website.py F                                                  [100%]

================================== FAILURES ===================================
_______ test_pages_publication_is_manual_main_only_and_separate_from_ci _______
tests\test_website.py:267: in test_pages_publication_is_manual_main_only_and_separate_from_ci
    assert permissions is not None, "Pages lookup requires explicit build-job read permissions"
E   AssertionError: Pages lookup requires explicit build-job read permissions
E   assert None is not None
=========================== short test summary info ===========================
FAILED tests/test_website.py::test_pages_publication_is_manual_main_only_and_separate_from_ci
====================== 1 failed, 34 deselected in 0.74s =======================
```

### Regression GREEN

Same command after the minimal repair, exit 0:

```text
============================= test session starts =============================
platform win32 -- Python 3.13.14, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\gimotwan\.copilot\session-state\c803f743-2bbd-4bc0-a361-23c67a94a3fc\files\atom-website\tools
configfile: pyproject.toml
plugins: anyio-4.16.0, cov-7.1.0
collected 35 items / 34 deselected / 1 selected

tests\test_website.py .                                                  [100%]

====================== 1 passed, 34 deselected in 0.10s =======================
```

### Refreshed website verification

Commands: python tools\check_site.py; python tools\check_links.py; from tools, python -m pytest tests\test_website.py -q --tb=short -rs. Each exited 0; the symlink capability skip is not a pass. Captured before this audit update:

```text
Validated 5 publication files and 2 pages beneath /atom/.
checked 695 relative links across markdown files
all relative links resolve
============================= test session starts =============================
platform win32 -- Python 3.13.14, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\gimotwan\.copilot\session-state\c803f743-2bbd-4bc0-a361-23c67a94a3fc\files\atom-website\tools
configfile: pyproject.toml
plugins: anyio-4.16.0, cov-7.1.0
collected 35 items

tests\test_website.py ........s..........................                [100%]

=========================== short test summary info ===========================
SKIPPED [1] tests\test_website.py:176: symlink fixture unavailable: [WinError 1314] A required privilege is not held by the client: 'C:\\Users\\gimotwan\\AppData\\Local\\Temp\\pytest-of-gimotwan\\pytest-814\\test_validator_rejects_artifac3\\original.css' -> 'C:\\Users\\gimotwan\\AppData\\Local\\Temp\\pytest-of-gimotwan\\pytest-814\\test_validator_rejects_artifac3\\site\\assets\\site.css'
======================== 34 passed, 1 skipped in 4.75s ========================
```

Session-local parsed-YAML inspection using already installed PyYAML (not a project dependency), exit 0:

```text
Parsed YAML: manual-only trigger; default contents read; build contents/pages read; deploy-only Pages/OIDC write; deploy needs build.
```

Git diff --check and git diff --cached --check exited 0. No Go gate is claimed passed; no root Go module exists. Browser checks were not repeated for this workflow-only behavior change. Existing browser-UI zoom, symlink and live-publication boundaries remain explicit. Shipping, settings, publication, push and merge remain gated; await acceptance of this repair result.

## Permission repair accepted

2026-12-05: After presentation of the repair report, regression RED/GREEN, 34-passed/one-skipped website suite, site checks, 696 resolving Markdown links and remaining evidence limits, the developer selected "Accept repair only; keep shipping/publication gated". This accepts the bounded permission repair and explicit deferral of all three low findings. No commit, push, PR, merge, settings change, workflow dispatch, second review or publication is authorized. End the review/repair beat here; hosted integration and the previously accepted browser-UI zoom/symlink evidence limits remain unexecuted, not passes.
