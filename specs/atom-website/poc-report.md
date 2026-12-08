---
project: atom-website
phase: n/a
poc_slug: github-pages-paths
verdict: Confirmed
date: 2026-12-03
spike_path: poc/github-pages-paths
---

# POC Report

## The Question

Can a disposable landing page and quickstart, served beneath /atom/, load every declared local link and asset using project-site-safe URLs?

## Verdict

**Confirmed**, within the approved local HTTP scope. All eight declared local references and direct quickstart navigation succeeded in 11 HTTP requests. Every requested and final URL stayed on the loopback origin beneath /atom/. Cleanup completed before the experiment reported its verdict.

This confirms the disposable relative-URL convention, not a working website or live GitHub Pages deployment.

## Evidence

Command, from the isolated website worktree:

```powershell
python poc\github-pages-paths\spike.py
```

Verbatim captured output:

```text
Question: Can a disposable landing page and quickstart, served beneath /atom/, load every declared local link and asset using project-site-safe URLs?
Run: 2026-12-03T11:58:23.004512+00:00
Environment: Python 3.13.14, Windows
GET /atom/ -> 200 /atom/
GET /atom/assets/site.css -> 200 /atom/assets/site.css
GET /atom/assets/mark.svg -> 200 /atom/assets/mark.svg
GET /atom/quickstart/ -> 200 /atom/quickstart/
GET /atom/ -> 200 /atom/
GET /atom/quickstart/ -> 200 /atom/quickstart/
GET /atom/assets/site.css -> 200 /atom/assets/site.css
GET /atom/assets/mark.svg -> 200 /atom/assets/mark.svg
GET /atom/ -> 200 /atom/
GET /atom/ -> 200 /atom/
GET /atom/quickstart -> 200 /atom/quickstart/
PASS: 8 declared local references and direct quickstart navigation; 11 successful HTTP requests
Cleanup: owned loopback server stopped and socket closed
Cleanup: temporary fixtures removed
Verdict: Confirmed (local project-prefix URL resolution only)
```

Exit code: 0. The captured output is also preserved in poc/github-pages-paths/output.txt.

Run context:

- Date/time and Python/platform identity are printed in the output above.
- Base commit: 4d81f00; branch: feat/atom-website; spike and website artifacts are uncommitted.
- One run, measuring URL behavior rather than timing or throughput.
- Four disposable fixtures: landing HTML, quickstart HTML, CSS and SVG.
- No installed dependencies, model calls, remote publishing or repository settings changes.
- Python execution in place of atom poc new/run and Go scaffolding was explicitly approved for this frontend-specific question.

## What The Spike Did

The spike at poc/github-pages-paths/spike.py created fixtures in a temporary directory, exposed them beneath /atom/ using Python's standard-library HTTP server on 127.0.0.1 and an operating-system-allocated port, and made real HTTP requests.

It parsed href and src attributes from both HTML pages, resolved each against the document URL, required the same origin and /atom/ prefix before fetching, and checked the final redirected URL and HTTP 200 response. It independently opened /atom/quickstart without a trailing slash and observed a final URL ending in /atom/quickstart/.

The fixture CSS has no imports or url() dependencies. The fixtures have no JavaScript, responsive image sources or external links. Fragment-bearing links prove only that their HTTP resource loads, not that browser anchor scrolling works.

The owned server was shut down, its thread joined, its socket closed, and its temporary directory removed. Failures raise rather than turning into a successful verdict.

## What We Learned

- Relative asset and navigation URLs can remain beneath /atom/ for both a root landing page and a nested quickstart directory.
- Direct navigation to the quickstart worked, including the local server's trailing-slash normalization. Production hosting must retain directory-index behavior or use an explicitly validated alternative.
- This experiment exposes no new blocker to planning a static first release. It does not settle the site implementation, visual treatment, deployment permissions or content accuracy.

## GitHub Pages Deployment Contract: Documentation Review

Reviewed GitHub's official documentation on 2026-12-03:

https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages

The current documented custom-workflow contract includes:

- Enable GitHub Actions as the repository's Pages publishing source.
- actions/configure-pages@v5 for Pages setup/metadata.
- actions/upload-pages-artifact@v4 for the static-site artifact; the archive must not contain symbolic or hard links.
- actions/deploy-pages@v4 for deployment.
- pages: write and id-token: write on the deployment job; repository checkout requires contents: read.
- A deployment environment, conventionally github-pages.
- When build/upload and deployment use separate jobs, an explicit needs dependency connecting deployment to the artifact-producing job.

These are reviewed requirements, not executed GitHub Actions evidence. No workflow or Pages setting was created or changed. Only the eventual public site directory should be uploaded, not the repository's specs, spikes or tooling.

## What This Changes

The local path assumption is supported for a static landing page and nested quickstart using relative links. Planning can now use that evidence without inventing a Go experiment. Implementation must test the actual finished site; disposable fixtures cannot substitute for production checks.

Publication still needs a distinct decision and live verification. Prior repository API evidence reported has_pages=false.

## Explicitly Not Covered

- GitHub Actions execution, repository permissions, environment protection, public Pages settings, actual deployment or a live URL.
- Browser rendering, mobile layout, accessibility, keyboard use, browser anchor behavior or redirects on GitHub's server.
- Search engine discovery/indexing, search rankings, social previews or increased traffic.
- Final production HTML, CSS, assets, metadata or content; no production site exists yet.
- Successful clean-machine installation, Go quickstart execution, or claims of production readiness.
- JavaScript routes, external links, CSS imports, srcset or arbitrary crawling rules.
- Go build, vet, tests, race or coverage. The earlier root atom check --no-race attempt exited 2 because this Python repository has no root go.mod; it is not a passing baseline.

## Recommendation

Proceed to a bounded phase plan for the approved landing page plus Go quickstart, only after the developer accepts this report. Reuse this evidence solely for the proven URL convention; validate the real site before completion. Preserve separate design-spec, implementation and publication gates.

Next artifact, after report approval: specs/atom-website/phase-plan.md.

## Completeness

- The question is copied verbatim from the approved brief.
- Real execution output and exit status are preserved.
- The approved Python adaptation and evidence limits are explicit.
- Cleanup completed, and no server was left running.
- No design, implementation, push, merge or publication is authorized by this report alone.
