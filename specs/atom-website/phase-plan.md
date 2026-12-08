---
project: atom-website
date: 2026-12-03
status: draft
phase_count: 1
---

# Phase Plan

## Goal

Give Go developers encountering Atom for the first time a clear public front door: understand its proof-first workflow, then follow a practical Go quickstart. Deliver one reviewable, publication-ready GitHub Pages release. Actual publication remains separately approved and must be verified live before calling the website launched.

## Developer Decisions So Far

- Approved scope: landing page plus practical Go quickstart, not a full documentation website.
- Approved the local Python URL experiment in place of an unrelated Go spike.
- Accepted the Confirmed POC report and authorized planning on 2026-12-03.
- No approval yet for this phase plan, design, implementation, pushing, merging or publication.

## What The POC Proved

Project-level report: [GitHub Pages path experiment](poc-report.md).

The approved experiment made 11 successful local HTTP requests, checking eight declared local references and direct quickstart navigation beneath /atom/. Relative navigation and asset paths worked for a landing page plus a nested quickstart directory. The server and temporary fixtures were cleaned up.

This supports a static, project-prefix-safe site. It does not prove production pages, browser rendering, accessibility, GitHub Actions, repository permissions, public deployment or discovery by search engines.

The report also records a review of GitHub's official custom Pages workflow requirements; that is documentary guidance, not an executed deployment.

## Phases

| Phase | Delivers | Risk | Evidence step | Depends on |
|---|---|---|---|---|
| 01: First public front door | A publication-ready landing page with a practical Go quickstart | Medium | Reuse the approved local URL evidence; validate the real site and deployment boundary | Accepted project POC; approval of this plan and evidence reuse |

One phase is deliberate: this is one small user journey. Splitting messaging, visual styling, quickstart and tests into separate phases would leave incomplete releases rather than independently useful slices.

## Phase 01: first-public-front-door

**Objective:** A new visitor can understand Atom and reach a concrete, evidence-backed first trial without reading the full repository first.

**Scope in:**

- A responsive landing page using the deck's message, "Stop guessing. Prove before you build."
- Clear audience and problem statement: Go developers using GitHub Copilot CLI; reduce speculative implementation by testing risky assumptions before design.
- PROVE -> DESCRIBE -> BUILD, proportionate evidence choices, developer approval gates, and auditable artifacts, without claims of hidden enforcement.
- Clear Get started and View on GitHub paths; links to existing workflow documentation rather than a documentation migration.
- A dedicated Go quickstart based on the existing expense-summary walkthrough, preserving its actual platform prerequisites, expected totals, invalid-input checks and brief/report approval steps.
- Installation and onboarding guidance checked against the current README and tools; distinguish the plugin from the Python command tools. Do not equate plugin installation alone with a fully working command-tool setup.
- Search/share fundamentals: meaningful page titles and descriptions, canonical public URLs, share metadata, and a sitemap. These aid interpretation and indexing; they do not promise rankings or traffic.
- Site validation and a Pages deployment workflow prepared for separately approved activation; no deployment from pull-request validation and no implicit public deployment during implementation.
- A concise publication/runbook checklist covering source selection, deployment permissions, artifact scope and live verification.

**Scope out:**

- Backend services, accounts, databases, analytics, custom domains or a JavaScript application framework.
- A full documentation portal, blog, extra tutorials, testimonials or invented usage statistics.
- New Atom CLI functionality, unrelated Python changes, or alteration of existing developer work.
- Claims of a universal five-minute setup, clean-machine guarantees, production readiness, enforced consent, search placement or increased traffic.
- New Go application code or a rewritten quickstart scenario.

### Evidence Choice: Proposed Reuse, Awaiting Plan Approval

Reuse specs/atom-website/poc-report.md only for its demonstrated relative-URL convention beneath /atom/, including nested quickstart navigation. The developer accepted that report in conversation. The phase will preserve the experiment's assumptions: static pages, ordinary directory indexes, no client-side router and no new asset-processing dependency.

Do not repeat the same disposable URL experiment just because the phase has a new name. Instead, test the actual finished HTML, internal navigation and assets beneath /atom/, including direct quickstart access. Any new CSS/resource references introduced by the site must be covered by actual-site validation; the original fixture did not exercise CSS imports, srcset or JavaScript.

For quickstart content, use factual review against docs/quickstart.md and its linked validation report, not a fabricated fresh onboarding success. Preserve its Ubuntu/Linux Bash and WSL boundary. If the quickstart's scenario, setup contract or claimed platform support materially changes, stop and propose the necessary evidence before proceeding.

GitHub-hosted deployment remains unproven. After explicit publication approval, the live integration question is: Does the reviewed Pages workflow deploy only the intended site artifact and serve the landing page, direct quickstart and referenced assets successfully under https://girishmotwani.github.io/atom/? A failure or inaccessible permission/settings boundary is a blocker, not a successful release. Do not represent local fixture output as an answer to this question.

Alternative: run another pre-design spike for a newly identified material uncertainty. No such additional uncertainty is established by the current bounded static-site scope. A live deployment rehearsal would itself publish content and needs separate explicit approval.

### Done When: Publication-Ready Implementation

- The phase design spec and test obligations have been presented and approved before implementation.
- The finished site provides the approved visitor journey and accurate installation/quickstart content, with platform limits visible.
- Focused tests are written before implementation for specified machine-checkable site behavior, including missing/broken internal targets and project-prefix safety. Test output captures the actual RED and GREEN results, not just fixture success.
- All real local navigation and asset targets resolve beneath /atom/; direct quickstart access works. Metadata uses the intended canonical public URLs rather than loopback addresses.
- Browser checks cover representative mobile and desktop widths, readable code blocks, keyboard focus/navigation and semantic page structure. If browser tooling is unavailable, surface that verification gap rather than claim visual or accessibility completion.
- The Pages workflow is reviewed for its current official deployment contract, least necessary permissions, intended artifact directory and separation of validation from publication.
- Existing documentation-link checks and the relevant website/Python tests pass. Do not claim Go gates passed in a repository with no root Go module.
- A focused review is complete, material findings are resolved or explicitly accepted, and findings/decisions reflect the actual work. Any paid/multi-model review workload is separately agreed before launch.
- The implementation is presented at its gate with the actual diff and command evidence. No push, merge, settings changes or public deploy is implied.

### Launch Acceptance: Only After Separate Publication Approval

- The developer explicitly authorizes the required push/publication work; a PR is left for human review and merge.
- The approved revision is deployed through the intended GitHub Pages source/workflow.
- Real public HTTP checks verify the landing page, direct quickstart and referenced assets at the project URL. Record the deployment/run identity, deployed revision and observed URL/status evidence.
- Report launch as incomplete if hosting or live verification is blocked. Search indexing and traffic remain outside the launch success criterion.

**Estimated size:** Small: two public content pages, shared presentation assets, minimal discovery metadata, one deployment workflow, focused validation and release documentation. Exact file choices belong in the next design spec.

**Primary artifacts:**

- Reused evidence: specs/atom-website/poc-report.md.
- Phase scope and evidence boundary: specs/atom-website/phase-01-first-public-front-door/README.md.
- Next, after plan approval: specs/atom-website/phase-01-first-public-front-door/design-spec.md and test-spec.md.
- Later review and verification evidence alongside those phase artifacts.

**Review focus:** Truthful claims and commands, a clear first-user path, /atom/ URL correctness, readable responsive presentation, useful discoverability metadata, and no accidental publication of internal artifacts or PR content.

## Sequencing Rationale

First agree to this single release boundary and bounded reuse of the approved URL evidence. Next write and gate one phase design spec; then implement against focused tests, validate the actual site, and review the result. Only after the implementation gate does publication become eligible for its own explicit approval and live checks.

This keeps deployment requirements visible before site build-out without claiming a public deployment was already proven. Any newly discovered integration or content uncertainty returns to an evidence decision rather than being hidden behind the accepted fixture result.

## Open Risks

| Risk | Evidence status | Mitigation |
|---|---|---|
| Pages is not enabled; Actions/environment permissions may block release | Previously observed has_pages=false; live deployment untested | Prepare activation instructions; obtain publication approval; verify a real deployment and public URLs before claiming launch |
| Actual styling, browser behavior or nested links may differ from disposable fixtures | Not proved by the project POC | Test finished site resources and direct navigation; inspect representative viewport and keyboard behavior |
| The long quickstart could be simplified into inaccurate or unsupported installation advice | Existing walkthrough is Ubuntu/Linux Bash-specific and explicitly limited | Preserve prerequisites, commands, approval steps, expected results and validation caveats; link detailed source material |
| Search metadata may be mistaken for guaranteed discovery | No indexing or traffic evidence | Supply accurate indexable content and metadata without promises; distribution and extra tutorials are later work |

## Deferred / Out Of Scope

| Item | Reason deferred |
|---|---|
| Full documentation migration, blog and additional tutorials | Not needed for the approved first user journey |
| Analytics, custom domain and promotional distribution | Separate product/privacy/publication decisions, not necessary to validate the website |
| Clean-machine onboarding across additional platforms | Would expand the existing quickstart's tested boundary and require separate evidence |
| Changes to Atom's CLI or unrelated review-budget work | Independent of the website; original checkout remains untouched |

## Tracking And Gate

This is Atom's Python framework repository, not a root Go application. Keep phase progress in these scoped artifacts; do not generate Go onboarding state just to satisfy an inapplicable CLI registration step. This adaptation is recorded in decisions.md and presented with the plan. It grants no gate waiver.

Approval of this plan accepts the single-phase cut and evidence reuse and authorizes writing the phase design spec only. It does not authorize implementation or public release. The phase directory is present; its design/test specs intentionally do not exist yet.
