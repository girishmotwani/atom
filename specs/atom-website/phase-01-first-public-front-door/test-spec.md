---
project: atom-website
phase: phase-01-first-public-front-door
date: 2026-12-04
status: draft
---

# Test obligations: first public front door

Contract: [design spec](design-spec.md). These are proposed obligations, not tests already implemented or passed. Behavior numbers refer to that spec; no new coded identifier scheme is introduced.

## Evidence and test shape

Use existing pytest and Python standard-library parsing, temporary paths and loopback HTTP. Keep the validator outside the atom package, consistent with tools/check_links.py. Website tests belong in tools/tests/test_website.py. No dependency installation, browser download, model inference, Go application or hosting experiment is authorized by this document.

Write one focused failing behavior test, observe its intended failure, implement the minimum and rerun. Missing files/APIs may be a starting failure, not the final behavioral proof. Add negative cases only for the validator's introduced responsibilities, not a generic web crawler or exhaustive browser-language parser. Do not copy the disposable spike into production.

## Deterministic obligations

| Design behaviors | Focused proof |
|---|---|
| 1-3 | Parse actual landing/quickstart HTML, resolve navigation/resources/fragments against /atom/, and check actual targets/IDs. Independently request both pages and all resources from an owned loopback server mounted at /atom/. Check response/final origin, prefix and status. |
| 3-5, 12 | Small valid temporary site, then independently introduce missing local target, missing fragment, duplicate ID, origin-root URL, prefix traversal, unsupported scheme/base/resource construct, remote resource and CSS dependency. Each relevant case must fail with source/target context; valid relative cross-page fragments succeed. |
| 6-7 | Check actual distinct page metadata/landmarks/skip target and exact public canonical/Open Graph/sitemap URL agreement. Mutate required metadata or sitemap in temporary copies and assert failure. Presence does not establish copy quality or accessibility. |
| 8-10 | Factual review of audience/workflow/claims; compare decoded HTML pre/code content against every source quickstart fenced block in order. A changed installation argument, shell quote or omitted block must fail comparison. Check visible links to the original guide and limitations. Review approval/stop/permission prose separately. |
| 12 and publication boundary | Missing/unreadable/invalid UTF-8 site input, malformed sitemap, unexpected file and available platform link fixtures produce explicit nonzero validation results. Verify a file hard-link fixture where supported; report unavailable fixture capability rather than a passing test. Do not alter existing ACLs or real repository files to manufacture permission failures. |
| 13-16 | Inspect workflow definitions for the approved validation commands, manual-only trigger, explicit main-ref rejection before publication, dependency ordering, artifact path, permissions/environment and serialized deployment. This is configuration evidence, not proof of GitHub-hosted execution. |

Use a temporary copied site for negative mutations; never corrupt the real site. A tiny valid fixture may isolate validator failures, but the positive integration checks must target the actual pages. Keep the five-file manifest and canonical public origin consistent across artifacts and tests. Do not assert CSS spelling, exact prose layout or private helper names unless the public contract demands it.

The validator is read-only/offline. Verify representative invalid-site CLI output and exit behavior without requiring network access; use actual parsing/filesystem collaborators for local checks. Do not hide unexpected exceptions with a generic success-shaped fallback.

## Content review

Review the complete HTML against docs/quickstart.md and its linked accepted validation report. Preserve Ubuntu/Linux Bash and WSL prerequisites, tool/plugin distinction, isolation and pinned revision, expected refund totals, invalid/missing-file failures, both human gates and the conditional continuation warning. Do not rerun or claim a clean-machine onboarding trial.

Check that the landing distinguishes the standalone trial from full onboarding and multi-model review. No five-minute guarantee, production-readiness guarantee, hidden enforcement, invented usage statistics or promised indexing/traffic. Confirm GitHub navigation targets explicitly; offline checks do not prove external availability.

## Browser and accessibility review

At 375px and 1280px widths, record actual browser/tool identity, page URL and result for both pages: no body horizontal overflow, readable hierarchy, code-only horizontal scrolling, usable navigation, visible keyboard focus and functioning skip link. Inspect at 200% zoom and measure text contrast against the stated AA thresholds. Verify the page remains understandable with styling unavailable. No JavaScript should be needed.

Browser tooling availability has not been established. If absent, disclose the exact gap at the implementation gate and ask for an evidence decision; do not install a browser or substitute a parser pass for visual/keyboard evidence without approval. Screenshots alone cannot prove keyboard operation or complete accessibility conformance.

## Planned commands during implementation

From the website worktree root:

```powershell
python tools\check_site.py
python tools\check_links.py
```

From its tools directory:

```powershell
python -m pytest tests\test_website.py -q --tb=short
```

Integrate the focused tests into the existing Python CI suite without changing unrelated checks. Broaden local Python testing only when integration changes or failures justify it. There is no root Go module; do not report an inapplicable atom check as passing. Capture actual commands, exit codes and RED/GREEN output in implementation evidence, not this future-tense plan.

## Publication checks: separately gated

No public request, settings change, workflow dispatch or push is part of design validation. After explicit publication approval, use the reviewed main revision and record the actual Pages run, artifact boundary, deployment revision and public URL checks. Fetch landing, direct quickstart and every referenced local asset; record status and final URLs. Inspect links/metadata against deployed content, not only local files. A blocked or failed deployment means launch is incomplete.

## Design gate

Approval of the design includes these test obligations. Implementation completion still needs its own evidence/review gate; publication needs explicit authorization. No code, tests, workflow or deployment has been executed by writing this document.

## Implemented mapping and redundancy audit

The developer accepted this test contract at the design gate; the original draft text above is historical. Implementation mapping:

| Behaviors | Evidence |
|---|---|
| 1 | test_landing_routes_go_developers_to_trial_and_repository; actual browser/HTTP navigation and factual content review. |
| 2 | test_actual_pages_load_shared_local_presentation_beneath_project_prefix; direct quickstart HTTP test; installed Edge resource checks. |
| 3-4 | Table-driven broken/prefix navigation tests plus actual-site/cross-page-fragment control; encoded-filename regression. |
| 5 | Table-driven unsupported active/remote HTML, CSS and SVG cases. |
| 6-7 | Actual-page metadata test plus invalid metadata/documents cases and validator structure checks. |
| 8 | Factual review of the landing against the accepted plan and repository workflow, not a brittle prose snapshot. |
| 9-10 | Exact six decoded quickstart blocks in source order over actual local HTTP; factual review of complete prerequisite/approval/stop prose. |
| 11 | Installed Edge at 375px/1280px, keyboard skip/content focus, contrast and screenshots; initial CSS-zoom overflow RED then corrected GREEN. CSS layout zoom passed at 200%; true browser-UI zoom remains an explicit gap. |
| 12 | Missing-file, publication-boundary and invalid-document cases; invalid-UTF-8 CLI result from an independent temporary repository path. |
| 13-16 | Manual-publication/CI configuration test; separate parsed-YAML inspection and actual Python guard execution for main/feature/tag. No hosted Actions run is claimed. |
| 17 | Runbook and explicit withheld-publication boundary. Live verification is deliberately not executed without publication approval. |

No impossible/compiler-refused tests were proposed or removed: Go-only nil strings, typed nils, goroutines and numeric overflow are not relevant to these static pages/Python checks. No language initialization/accessor/constant tests were added. The behavior tests address real parsing, URL/file boundaries, content drift, CLI errors and publication configuration that Python compilation cannot settle. No concurrent mutable production state or cancellation API was introduced; the tests own and close their HTTP server lifecycle. Symbolic-link creation is one capability skip on this host, not a passing execution; hard-link coverage ran.

## Reviewed permission regression: 2026-12-05

Under the developer's separately approved permission-only repair, strengthened the existing manual-publication test for behaviors 13-16 to require explicit build contents: read plus pages: read. Observed the intended missing-permission assertion failure before implementation, then GREEN after the workflow grant; no assertion was weakened. Existing assertions retain deploy-only write/OIDC and manual/main-only publication. The phase review preserves verbatim RED/GREEN, 34-passed/one-skipped full website verification and parsed-YAML exact permission mappings. These prove local configuration, not hosted token behavior or publication. All three low review observations remain explicitly deferred.
