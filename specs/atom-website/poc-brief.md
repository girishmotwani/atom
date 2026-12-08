---
project: atom-website
phase: n/a
date: 2026-12-03
---

# GitHub Pages website: evidence brief

## Approved outcome

Create a public front door for Atom: a landing page plus a practical Go quickstart. The developer selected this scope on 2026-12-03. Use the supplied Atom-Introduction deck for messaging and the repository for verified behavior and installation commands.

Audience: Go developers using GitHub Copilot CLI who have not encountered Atom before. Explain the problem, PROVE -> DESCRIBE -> BUILD, developer approval gates, and how to try Atom. Link to the repository and existing workflow documentation. Do not promise production readiness, a five-minute setup, search rankings, or automatic enforcement.

## Observed evidence

- README.md describes Atom as proof-first AI development for Go and links to docs/quickstart.md and docs/workflow.md.
- The deck supplies the headline: Stop guessing. Prove before you build.
- Prior discussion recommended a focused front door plus useful task-oriented tutorials; Pages hosting alone does not establish discoverability.
- GitHub repository API returned public visibility and has_pages=false on 2026-12-03. No live deployment is established.
- Existing GitHub Actions configuration is .github/workflows/ci.yml. No website exists in docs/.
- This repository implements Atom tooling in Python, not a root Go module.

## Evidence step: approved 2026-12-03

Run a bounded static-site path smoke test in Python, not an unrelated Go spike, before writing the website design. The material integration risk is project-site hosting beneath /atom/, including direct quickstart navigation and asset resolution.

Falsifiable question: Can a disposable landing page and quickstart, served beneath /atom/, load every declared local link and asset using project-site-safe URLs?

Planned command: python poc\github-pages-paths\spike.py

The spike will use Python's standard library, disposable HTML/CSS, and a loopback HTTP server on an allocated port. Fetch the landing page, quickstart and their local targets beneath /atom/. Report requested URLs and HTTP status codes. Shut down the owned server and remove temporary files on exit. Keep spike source and actual terminal output for review; do not promote its source to the website.

Confirmed: all declared local targets return successful HTTP responses beneath /atom/, including direct quickstart navigation.
Refuted: a local link or asset resolves outside the project prefix or fails to load.
Inconclusive: the local server cannot start or the harness cannot establish the URL behavior.

Also review the current official GitHub Pages Actions deployment contract before proposing deployment configuration. Do not change repository settings or run a public deployment as part of this evidence step.

Alternative: documentation review only, followed by implementation checks. This avoids a spike but supplies no executed evidence for project-prefix routing before design.

Cost: one local, standard-library Python experiment; no model reviewers, new dependencies, or public deployment.

## Evidence limits and non-goals

Local HTTP checks do not prove GitHub Actions permissions, repository Pages settings, live hosting, visual quality, accessibility, search indexing, traffic or successful onboarding on a clean machine. Live deployment requires separate explicit publication approval. Full documentation migration, a backend, analytics, a custom domain and guaranteed search placement are outside the approved first-release scope.

## Baseline

Untouched original checkout command:

```text
atom check --no-race
atom check: No go.mod found in C:\Users\gimotwan\work\atom
```

Exit code: 2. This is not a passing code check. The repository has no root Go module; do not initialize it as a Go application or interpret this result as proof of website correctness. The existing Python CI command is python -m pytest tests -v --cov=atom from tools; documentation links use python tools/check_links.py. Website-specific validation will be specified after the evidence gate.

## Next gate

The developer approved this Python path smoke test and its limits on 2026-12-03. After execution, present the report at its own gate. This approval authorizes the evidence step only, not website design, implementation, publication, pushing or merging.
