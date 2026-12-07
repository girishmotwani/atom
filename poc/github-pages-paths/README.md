# GitHub Pages project-prefix experiment

Question: Can a disposable landing page and quickstart, served beneath /atom/, load every declared local link and asset using project-site-safe URLs?

Run from the repository root:

```powershell
python poc\github-pages-paths\spike.py
```

Requires only Python's standard library. The experiment creates disposable fixtures beneath a temporary /atom/ directory, starts a loopback server on an allocated port, and fetches the two pages and all declared href/src targets. It checks same-origin, project-prefix and final HTTP status, then stops the owned server and removes temporary fixtures.

This is not website implementation. It does not validate real GitHub Pages hosting, browser rendering, the finished website or Go onboarding. Do not copy these fixtures into production.

See the captured run in output.txt and the full report in specs/atom-website/poc-report.md.
