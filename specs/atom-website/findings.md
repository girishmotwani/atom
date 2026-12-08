---
project: atom-website
phase: n/a
date: 2026-12-03
---

# Findings Log

## Findings

| Finding | Severity | Where | Why not fixed now | Suggested action |
|---|---|---|---|---|
| GitHub Pages is not enabled; repository API reports has_pages=false. | Medium | GitHub repository Pages configuration | Publishing is a separate approval, and no deployment path has been validated. | Validate the deployment contract and seek publication approval before changing settings or publishing. |
| Root Go baseline cannot run because this is Atom's Python tooling repository, with no root go.mod. | Low | atom check --no-race in the original checkout | Adding a Go module would be unrelated and would misrepresent this project. | Use website-specific checks and the applicable existing Python/documentation checks; never call the Go baseline passed. |

## Ambiguities Resolved

The developer approved a landing page plus practical Go quickstart, rather than a landing page alone or a full documentation website.

## Learnings

Pages hosting is distinct from discovery: useful public content and indexable metadata can support discovery, but cannot guarantee visitors or search rankings.

## Approved Experiment Result

The approved local URL experiment completed successfully. No additional deferred defect was found in the disposable fixtures. Full command output is preserved in poc/github-pages-paths/output.txt and specs/atom-website/poc-report.md.

The existing Pages configuration finding remains open: local HTTP success and documentation review do not establish deployment permissions or public hosting. Directory-index URL behavior and all links/assets must be revalidated against the eventual production site.

## Planning Constraints

- docs/quickstart.md, Before you start, explicitly targets Ubuntu/Linux Bash, including Ubuntu on WSL; its installation block also installs Python command tools separately from the Copilot plugin. Treat these as published scope limits, not missing steps to silently remove. The website plan preserves them; additional platform onboarding evidence is deferred as outside the approved first release.
- Browser presentation/accessibility and real GitHub Pages deployment remain unverified. These are explicit acceptance obligations in the phase plan, not passes inferred from the local fixture run.

## Design boundaries: 2026-12-04

- The phase-plan and phase README retained proposal/pending language after plan acceptance. Recovered the actual conversation approval rather than treating artifact existence as consent. The README and decisions now identify the current design gate; phase-plan.md remains the originally accepted proposal, not implementation authorization.
- The quickstart's tools install is pinned to 5bb33cbe2c835382b5ccda840c5268321b24ac0b, while the plugin installation uses the marketplace. Preserve that existing recipe and its disclosed evidence boundary; do not silently repin or promise version-locked plugin/tool parity. Source: docs/quickstart.md installation block; tools/pyproject.toml keeps command tools separate from plugin content.
- The existing Markdown checker does not validate HTML resources, fragments, canonical metadata or publication contents. The design proposes a focused tools/check_site.py plus tools/tests/test_website.py; no implementation or passing result exists yet.
- GitHub's custom-workflow documentation includes an example uploading the current directory. That example is not appropriate for this repository: site/ alone is the proposed publication boundary, excluding specs, spikes and tools.
- Browser/keyboard/contrast checks, unsupported-resource rejection and actual deployment remain validation obligations. The approved URL fixture does not establish them. No current browser capability or current Pages settings check has been claimed.
- An /atom/robots.txt would not control the host-root crawler policy. Do not add a misleading project-level robots file or claim crawler control. A two-page canonical sitemap and descriptive metadata are the bounded discovery deliverables.

## Implementation verification: 2026-12-04

- Local website tests pass with one explicit capability skip: this Windows account cannot create symbolic links (WinError 1314). The real hard-link rejection case passes. The symlink case remains runnable on capable CI hosts; no ACL, elevation or developer-mode change was attempted. This is not cross-platform or symlink-execution evidence.
- Actual installed Edge 158.0.4370.61 checks on both pages at 375px/1280px passed resource loading, keyboard skip/content focus, visible focus, code-only horizontal scrolling and measured text contrast (minimum 5.981783681654214). Screenshots were inspected in the session workspace, not added to the public site.
- The first real-browser 200% CSS layout-zoom check found horizontal overflow (403px versus a 375px viewport). Fixed the header to wrap and bounded/wrapped CTA labels; the rerun passed both pages at both widths. No overflow was hidden with an overflow-x body rule.
- True browser-UI 200% zoom remains unverified. In isolated headless Edge, Ctrl-plus input left innerWidth and devicePixelRatio unchanged. CSS layout zoom at 200% passed, but is not claimed to be browser-UI zoom or complete accessibility conformance. Surface this evidence gap at the implementation gate rather than silently weaken the requirement.
- Parsed Pages YAML and executed its exact Python branch guard locally: main exited 0; feature and tag refs exited 1 before any configure/upload/deploy action. Actual GitHub-hosted execution, environment permissions, current Pages settings and public deployment remain unverified and separately gated.
- During self-check, an encoded filename (%23main) was initially mistaken for a fragment. A new focused regression failed first; URL components are now split before decoding, retaining prefix traversal checks. The regression and actual cross-page fragment control pass.

## Accepted evidence boundary

2026-12-04: The developer explicitly accepted implementation with the documented browser-UI zoom and symlink-fixture limits and authorized proceeding to review only. These remain unexecuted checks, not defects claimed fixed or checks relabelled as passing. Publication/hosted integration remain separate approvals. No newly noticed production issue remains unrecorded.

## Independent website review: 2026-12-05

The [phase review](phase-01-first-public-front-door/review.md) contains both actual model responses, severity disagreement, evidence and proposed triage. claude-opus-5.5 and gpt-6.1-terra each completed one usable review; neither was author gpt-6.1-sol. No extra review runs or source edits occurred.

- Confirmed high-priority published-contract mismatch, awaiting developer triage: .github/workflows/pages.yml:14,45-46 gives the build job only contents: read while configure-pages v5 calls the authenticated Pages lookup API. The official permission matrix requires Pages read. Propose explicit build contents: read plus pages: read, retain deploy-only write grants, and add the missing permission regression/runbook clarification. Not a live deployment reproduction; no action/settings changes were made.
- Low, narrowed after validation: site/quickstart/index.html:37 has no inter-anchor whitespace, affecting the unstyled fallback only. Normal nav already has a flex gap in site/assets/site.css:28. Propose optional whitespace repair, not a claimed styled-layout defect.
- Mutable deploy action tag: preserve as optional hardening, with no established current exploit/functional failure. Recommend a separately scoped pinning policy, not an invented mandatory project standard.
- Hardcoded validator success counts: actual five-file/two-page values are correct now. Preserve as a low future-maintenance risk; recommend optional len-based wording when changes are approved.

No blocker is marked fixed or silently deferred. Await the developer's decision before repairing source; shipping/publication remain outside review approval.

## Review triage and bounded repair: 2026-12-05

The developer selected "Fix permission blocker only (workflow, regression, runbook); defer low-priority items". This supersedes the pending triage statements above; it does not erase the original report/history.

- Fixed locally: the Pages build job now explicitly grants contents: read and pages: read. The new assertion failed before this change and passes afterward; the full website suite reports 34 passed and one unchanged Windows symlink-fixture skip. Parsed YAML confirms exact build/deploy grants; publication writes remain deploy-only. Verbatim evidence is in the phase review. This is not a successful live dispatch or proof that Pages is enabled.
- Deferred by explicit choice: unstyled quickstart navigation has concatenated labels because adjacent anchors lack whitespace. Styled navigation already has a flex gap. Low impact is limited to the unstyled fallback; no repair was made.
- Deferred by explicit choice: mutable deployment-action tag hardening. Current tags match the accepted/repository convention, and no present compromise or functional failure was established. A broader immutable-pinning policy needs its own scope.
- Deferred by explicit choice: hardcoded validator counts. Five files/two pages are correct today; future manifest changes can make the wording drift. No current false count was established or changed.

The confirmed permission blocker is no longer an outstanding local configuration defect. Live Actions/Pages integration, publication approval and public HTTP evidence remain outstanding. Browser-UI zoom and unavailable symbolic-link fixture remain disclosed evidence gaps, not passing checks. No new model run, remote setting change, deployment, commit, push or merge occurred.
