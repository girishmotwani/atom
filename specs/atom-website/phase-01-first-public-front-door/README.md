# Phase 01: First public front door

Status: two-model review triaged; the permission-only repair is locally verified and explicitly accepted. Nothing is published.

The approved [design](design-spec.md) and [test obligations](test-spec.md) are implemented. The [TDD/browser evidence](tdd-evidence.md) preserves browser checks and the accepted true browser-UI zoom/symlink-fixture limits. CSS layout zoom passed but does not silently substitute for browser-UI zoom.

The [review](review.md) preserves one usable response each from claude-opus-5.5 and gpt-6.1-terra, neither the author. Both identified the same missing build Pages read grant, with severity disagreement retained. The developer approved only its workflow/regression/runbook repair and deferred unstyled-navigation whitespace, mutable action-tag hardening and future hardcoded-count drift. The regression failed first and passed after the minimal grant. Refreshed website verification reports 34 passed and one unchanged symlink capability skip; site/docs checks and exact parsed permission mappings passed. No second model review was run.

Production files are in site/, tools/check_site.py, tools/tests/test_website.py, .github/workflows/pages.yml and docs/website.md; existing CI adds offline site validation. The quickstart retains the source guide's six exact code blocks and Ubuntu/Linux Bash boundary. Build now has explicit contents/pages read; publication writes remain deploy-only.

The [phase plan](../phase-plan.md), accepted [POC](../poc-report.md), [findings](../findings.md) and [decisions](../decisions.md) retain scope, limitations and approval history. Hosted Actions/Pages remain untested. No commit, push, merge, repository settings change, workflow dispatch or deployment occurred. The developer accepted the repair only; shipping and publication remain gated.

On 2026-12-07 the developer authorized committing this phase, pushing only feat/atom-website and opening a PR into main, including scoped specs/POC artifacts. Fresh focused verification is preserved in decisions.md: 34 passed, one symlink capability skip, site validation and 696 resolving Markdown links. The fresh root atom check remains inapplicable (exit 2, no go.mod), not green. This supersedes prior shipping-withheld language for that bounded PR operation only. Merge, settings changes and publication remain unapproved.
