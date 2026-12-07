---
project: atom-website
phase: phase-01-first-public-front-door
author: Copilot
date: 2026-12-04
status: implementation-accepted-with-evidence-limits
poc_report: ../poc-report.md
---

# Design Spec: Atom's first public front door

## Purpose

Let Go developers understand Atom's proof-first workflow and reach a practical first trial through a static landing page and Go quickstart at https://girishmotwani.github.io/atom/. Deliver publication-ready files, validation and a manual deployment path, not an implicitly launched website.

This approved design follows the accepted [phase plan](../phase-plan.md). The developer accepted the plan in the previous session and selected drafting this spec on 2026-12-04. Approval of this spec authorizes implementation only; pushing, repository settings, deployment and human merge remain separate gates.

## Evidence base

### Established

- The accepted [project POC](../poc-report.md) made 11 successful local HTTP requests for two disposable pages and their resources under /atom/. Relative navigation and nested directory indexes worked. Reuse is limited to those assumptions; it is not production-site validation.
- The existing [quickstart](../../../docs/quickstart.md) defines an Ubuntu/Linux Bash trial, including WSL, isolated Python command tools, separate plugin installation, brief/report approval and three expense-summary outcomes.
- Its [accepted validation report](../../atom-v1-improvements/phase-09-onboarding-example/uninterrupted-quickstart-report.md) supports the observed experienced-user flow, not a clean machine, newcomer usability, timing or universal platform support.
- This repository's [CI](../../../.github/workflows/ci.yml) already runs Python tests and [Markdown link validation](../../../tools/check_links.py). There is no root Go module; do not claim root Go checks pass.
- The official [Pages custom-workflow documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages), re-read on 2026-12-04, documents configure-pages v5, upload-pages-artifact v4, deploy-pages v4, an environment and deployment permissions. This is documentary evidence, not an executed deployment.

### Still assumed or proposed

- Hand-authored static HTML/CSS is sufficient for this visitor journey. The POC supports its path convention, not the finished implementation or visual quality.
- The layout, content order and palette below are design proposals, not usability measurements. Browser and keyboard inspection remain required.
- A manually dispatched main-branch workflow can publish once the developer enables the intended Pages source and permits the environment. Previously observed has_pages=false is historical, not a fresh settings check.
- Search/share metadata can describe the site but cannot establish indexing, social-card rendering, rankings or traffic. No image-preview guarantee is made.

No new framework, routing layer, Go module, onboarding replay or paid model experiment is proposed.

## Public surface

| Entry | Contract |
|---|---|
| /atom/ | Landing page; primary Get started link reaches /atom/quickstart/. |
| /atom/quickstart/ | Complete guided first trial, accessible directly without visiting the landing page. |
| /atom/assets/site.css | Shared local presentation; both pages remain readable if styling fails. |
| /atom/assets/mark.svg | Small original text/geometric Atom mark; decorative uses have empty alt text. |
| /atom/sitemap.xml | Exactly the two canonical public content URLs; no private artifacts. |

Use document-relative navigation/resources, as proven by the POC: landing quickstart/ and assets/site.css; nested ../ and ../assets/site.css. Absolute public URLs are reserved for canonical/share/sitemap metadata and explicit GitHub links. Do not rely on the origin root /, client routing, a base element or a redirect from /quickstart without its trailing slash.

The repository adds no public Go/Python library API or Atom CLI command. The only new maintainer validation entry is:

```powershell
python tools\check_site.py
```

It locates this repository relative to its own file, reads the proposed site tree, prints all actionable validation failures with repository-relative file/target context, and exits 0 only for a valid site, 1 for invalid or unreadable site content. It does not write files, install anything, access the network, start a server or deploy. Helper names/signatures are private implementation choices; no duplicated API declarations are needed.

## Files and responsibilities

| Proposed file | Responsibility |
|---|---|
| site/index.html | First-visitor explanation and route into the trial. |
| site/quickstart/index.html | Faithful HTML presentation of the existing Go trial. |
| site/assets/site.css | Responsive, accessible presentation without external resources. |
| site/assets/mark.svg | Local visual identity without third-party imagery. |
| site/sitemap.xml | Enumeration of canonical content pages. |
| tools/check_site.py | Fail-closed validation of the publishable site boundary. |
| tools/tests/test_website.py | Focused website-validator, content and local HTTP regressions. |
| .github/workflows/ci.yml | Existing validation jobs extended for website checks, without deployment privileges. |
| .github/workflows/pages.yml | Manual, main-only publication of a validated site artifact. |
| docs/website.md | Maintainer validation and separately authorized publication runbook. |

Only site/ is an upload input. No repository root upload, generator output, specs, poc, tools, hidden runtime files, deck or private captures belong in the site artifact. The validator enforces the five-file publication manifest above, rejects filesystem links and unexpected files, and checks hard-link counts where the platform exposes them. Changes to the manifest require deliberate validator/test updates and review; no generic asset-crawling framework is needed.

## Visitor journey and visual direction

Landing order: header with Atom identity, Quickstart and GitHub navigation; hero using the approved message "Stop guessing. Prove before you build."; concise Go/Copilot CLI audience statement; primary Get started and secondary View on GitHub links; the speculative-code problem; PROVE -> DESCRIBE -> BUILD; proportionate evidence and developer-owned gates; a short explanation of reviewable artifacts; final quickstart link and repository footer.

Describe multi-model review as an available workflow, not a guarantee of correctness or a prerequisite for the standalone trial. Explain that gates are collaborative instructions, not a hidden monitor or guaranteed enforcement. Link existing workflow/reference documentation on GitHub instead of duplicating a documentation portal.

Proposed presentation: light paper background, high-contrast dark text, restrained green accent, clear phase labels, system sans-serif body and system monospace code. Use text/spacing/borders rather than a hero illustration or a fake terminal transcript. No web fonts, analytics, tracking, cookies, external images, animation, JavaScript or copy-to-clipboard controls. This keeps the interaction and resource surface within the accepted static evidence boundary.

Quickstart order preserves the existing source: prerequisites, full installation block, exact POC request, brief approval and conditional continuation, report review/stop, expected totals and explicit invalid/missing-file checks. Keep setup in its complete subshell, including unused-directory checks, isolated profile/venv, pinned tool source, separate plugin install and both help checks. Do not shorten it into a plugin-only claim or silently update its pinned revision. Link the original guide and limitations report. Any change to its executable instructions, example, setup isolation or support claims reopens the evidence/design decision.

The code blocks remain selectable and horizontally scrollable within their own container. Navigation needs no menu toggle. Use English language metadata, one h1 per page, named navigation, main/footer landmarks, logical headings, a visible-on-focus skip link and visible keyboard focus. Do not depend on color alone to communicate phase or link meaning.

## Behaviors and acceptance

1. Landing navigation reaches the direct quickstart and the correct repository; quickstart navigation returns to the landing page under /atom/.
2. Each page/resource can be fetched beneath a real local /atom/ mount with HTTP 200; no local reference or final redirect escapes that origin/prefix. Direct /atom/quickstart/ works independently.
3. The validator resolves every HTML href/src, including fragments on both pages, against the document URL; every local target and referenced ID exists, IDs are unique per document, and traversal outside the publish tree is rejected.
4. Local navigation/assets use relative paths. Root-relative, protocol-relative, file/data/javascript URLs and an HTML base element are validation failures. External navigation uses explicit HTTPS GitHub/documentation URLs; unsupported schemes fail. External URLs are not fetched by local validation.
5. The supported page format is plain HTML/CSS/SVG without script, iframe, form, srcset, inline event handlers, remote resources, CSS imports or CSS url() dependencies. Unsupported resource-bearing constructs fail validation rather than silently bypassing resource checks. Keep CSS ordinary and inspect its contents; this checker is not a general-purpose HTML sanitizer.
6. Both pages have distinct nonempty titles/descriptions, one h1, English language metadata, charset, viewport, semantic landmarks and a keyboard skip target. Human inspection verifies wording, reading order and meaningful links, not just element presence.
7. Canonical and Open Graph URL metadata exactly match the appropriate HTTPS trailing-slash public URL. Each page has descriptive Open Graph title/description/type. Sitemap locations match exactly those two canonicals, with no fabricated freshness dates, preview origins or internal paths.
8. The landing explains the Go/Copilot audience, proof-before-design, evidence alternatives, developer approvals and inspectable artifacts without claims of hidden enforcement, measured speed, universal setup, guaranteed review quality or guaranteed discovery.
9. Quickstart prerequisite/platform limits, every executable/request/output fenced block and their order match the existing Markdown source after HTML entity decoding and newline normalization. Preserve literal shell quoting and visible errors. Test the served HTML, not a detached duplicate fixture.
10. The guided text retains actual brief approval, only-if-stopped continuation, tool-permission separation, writer-refusal stop, report approval and final task stop. The three outcomes remain food 20.00 and travel 3.75 at exit 0, plus visible failures/nonzero exits/no success totals for invalid amount and missing file.
11. At 375px and 1280px viewports, body content fits the viewport without page-level horizontal overflow; only code blocks may scroll horizontally. Keyboard users can reach skip/navigation/content links and see focus. Text/background contrast meets WCAG AA thresholds (4.5:1 normal text; 3:1 large text); zoom to 200% does not hide content or actions. Record actual browser/measurement evidence and gaps; static checks do not prove accessibility conformance.
12. The validator reports missing files, bad targets, invalid metadata, unsupported resources and publication-boundary violations as failures; malformed/unreadable content cannot become an empty successful scan. Collect independent content failures where possible; filesystem errors include the operation and relative path.
13. CI checks the actual site, focused website tests and existing Markdown links on PR/main validation without uploading or deploying a Pages artifact. Existing Python/tooling checks are not weakened or disabled.
14. Publication is workflow_dispatch only, restricted to refs/heads/main, with no push, PR or pull_request_target deployment trigger. Validation must succeed before upload and deployment. Dispatch on any other ref must fail explicitly before configure/upload/deploy, not appear to publish successfully.
15. The Pages workflow uploads only the validated five-file site/ tree, uses the documented Pages actions, and sets deployment needs on the successful artifact job. Default permission is contents: read; the build job explicitly grants contents: read and pages: read for checkout and the Pages configuration lookup. pages: write and id-token: write are granted only to the deploy job, using the github-pages environment and deployment URL output.
16. Workflow execution is serialized for Pages without canceling an in-progress deployment. The runbook tells the operator to choose/verify the intended main revision, obtain publication approval, inspect permissions/environment/source, dispatch and record run/revision/live URLs. Workflow configuration is not claimed to enforce conversational approval or human merge.
17. A live launch is not claimed until explicit publication approval and actual HTTP evidence for landing, direct quickstart and all referenced local assets at the public project URL. A settings, Actions or HTTP failure is a publication blocker; local success never substitutes for it.

## Error handling

| Condition | Observable result |
|---|---|
| Site file missing, unreadable, invalid UTF-8 or malformed required XML | Validator exit 1 with file/operation; do not skip it. |
| Broken link/fragment, prefix escape, duplicate ID or invalid discovery metadata | Validator exit 1 with source and offending target/field. |
| Unexpected file, symlink/junction or detected hard link in site/ | Validator exit 1 before upload; never broaden upload to compensate. |
| Quickstart differs from approved source | Focused test fails; reconcile against the source/evidence, not by accepting drift. |
| Actions validation fails or dispatch targets a non-main ref | Explicit failing job; no Pages setup/upload/deploy. |
| Browser tool unavailable or required browser check fails | Report incomplete verification at the implementation gate; no inferred visual/accessibility pass. |
| Hosting/settings permissions unavailable or live request fails | Stop publication and record the actual failure; do not change domains/settings silently. |

There is no application server, custom client error handler or catch-all route. Hosting's native missing-resource behavior applies; prevent broken references through validation. External link availability is a separate manual/live check, not hidden behind local validator success.

## Concurrency and lifecycle

Site requests are immutable static reads. The validator is synchronous/read-only and owns no worker, subprocess, listener or background task. Concurrent validator runs are safe against an unchanged tree; concurrent edits are not a supported snapshot guarantee, so deployment checks a fresh immutable checkout.

Local HTTP tests own a loopback-only server on an OS-assigned port and a temporary /atom/ fixture copied from the actual site. Always shut down/join/close and remove only owned temporary files, including on assertion failure. Do not leave a preview server running. CI deployment concurrency has one fixed Pages group and cancel-in-progress false; environment protection is separately configured by the developer.

## Extension points and trade-offs

| Choice | Reason and rejected alternative |
|---|---|
| Static two-page HTML, shared local CSS | Fits accepted path evidence; reject a generator/JS router and new runtime dependencies for this release. |
| Preserve source quickstart verbatim in code blocks | Avoid unproven setup changes; reject a shorter plugin-only recipe. Human prose review complements executable-block comparison. |
| Small allowlisted publication tree | Makes artifact scope inspectable; reject uploading the checkout or a broad generated directory. |
| Manual main-only deployment | Avoid publication on PR/merge/push; reject automatic release until separately requested. A manual dispatch is still a real publication action requiring approval. |
| Local metadata, no analytics or preview image service | Supplies honest descriptive metadata without tracking or external assets; defer measured discoverability and social preview guarantees. |
| Python standard-library validation and existing pytest | Matches repository automation; reject shell/PowerShell scripts, Node dependencies and fabricated Go gates. |

Future pages can use ordinary static links and extend the explicit sitemap/validation manifest. A generator, third-party resource, new tutorial, tracking, alternate domain or new deployment trigger is a material change requiring its own evidence/scope decision. No new framework abstraction is designed for hypothetical needs.

## Validation and gate

The companion [test obligations](test-spec.md) map behaviors to deterministic tests, factual review and browser/live checks. During implementation, write focused tests before the corresponding behavior, capture real RED/GREEN evidence and run existing relevant checks. The design-only step changed no runtime code, tests, workflow or public settings. Implementation was subsequently authorized at the recorded gate; no new Go check is claimed.

Before implementation approval: verify metadata/path consistency, fact-check source commands and document links, preserve evidence limits and disclose all outstanding checks. Implementation completion and public launch are different gates.

## Out of scope

A full docs portal, extra tutorials, backend/accounts, analytics, custom domains, ranking/traffic claims, fresh onboarding experiments, Atom CLI features, review-budget recovery, paid multi-model review, repository settings changes, pushes and publication without explicit approval. Human merge is never delegated to the agent.

## Completeness

- Established evidence and proposals/assumptions are separate; the accepted POC and source limitations are linked.
- Public URLs and the single maintainer CLI entry are defined once; there is no exported library API or Go signature to duplicate.
- Behaviors, error handling, concurrency, extension points and rejected alternatives are specified.
- findings.md and decisions.md carry remaining uncertainty and the workflow adaptation.
- Design approval is recorded in decisions.md. Implementation was accepted with the evidence limits recorded below and in decisions.md; publication remains withheld.


## Implementation reconciliation: 2026-12-04

The approved public URL/file/CLI surface and 17 behaviors were implemented without a new dependency or application API. Production files follow the proposed five-file site manifest. The quickstart's six fenced blocks match the source after the specified decoding/newline normalization. Python automation and static contracts replace inapplicable Go declarations/gates, as approved.

A real-browser failure at 200% CSS layout zoom drove header/CTA wrapping changes; the passing rerun retains all content/actions without hiding body overflow. The local URL validator splits components before decoding so encoded filenames cannot masquerade as fragments. Neither change alters the approved public contract.

At the implementation gate, the following limits were disclosed and explicitly accepted: CSS layout zoom was exercised in installed Edge, but browser-UI zoom was not controllable through the headless keyboard route. One symbolic-link test is skipped on this host because fixture creation needs unavailable privileges; the actual hard-link case passed. The findings and implementation evidence retain these limits. Actual hosted Actions/Pages and live public HTTP checks remain behind separate publication approval. No spec behavior was silently waived to claim completion.


## Review repair reconciliation: 2026-12-05

The developer separately approved the confirmed permission repair only. Behavior 15 now explicitly includes build contents: read plus pages: read, which configure-pages needs for its authenticated site lookup. This is the approved bounded correction, not a new publication trigger or broader write grant. The existing workflow regression failed for missing permissions before the minimal repair and passed afterward; the phase review preserves actual evidence. All other public contracts and accepted evidence limits remain unchanged. Live hosting is still separately gated.
