# Maintaining the Atom website

The public site is two static pages under `site/`. No build, JavaScript, runtime
dependency or external asset service is needed. The intended address is
https://girishmotwani.github.io/atom/. Local checks are not proof of publication.

## Validate changes

From the repository root:

```powershell
python tools\check_site.py
python tools\check_links.py
```

From `tools` in an environment with the existing development dependencies:

```powershell
python -m pytest tests\test_website.py -q --tb=short
```

The offline validator resolves paths/fragments, checks descriptive metadata and
rejects unsupported resources, filesystem links and extra files. Its publication
manifest is deliberately only `index.html`, `quickstart/index.html`,
`assets/site.css`, `assets/mark.svg` and `sitemap.xml`. Never upload the checkout,
`specs`, `poc`, `tools`, the reference deck or private captures. Treat the validator
as a bounded checker for these authored pages, not an arbitrary HTML sanitizer.

Keep the quickstart's code blocks in sync with [the source guide](quickstart.md).
The tests compare decoded blocks in order, preserving commands, quoting and the
pinned command-tool revision. Do not silently simplify the isolation recipe,
update the pin or advertise another platform. Its [accepted validation
report](../specs/atom-v1-improvements/phase-09-onboarding-example/uninterrupted-quickstart-report.md)
states the actual evidence and limitations. Plugin and command tools are distinct.

For a browser check, serve a temporary parent directory with the actual `site/`
copied as `atom/`, then open `/atom/` and `/atom/quickstart/`. Test direct entry,
375px and 1280px widths, 200% zoom, keyboard skip/navigation/focus, code scrolling,
contrast and unstyled reading order. Stop the owned server afterward. A parser
pass does not prove browser behavior or complete accessibility conformance.

## Publication is a separate action

The Pages workflow is **manual only**, on `main`. PRs and pushes validate but
do not deploy. A dispatch from another ref fails before Pages setup/upload.
This guards the publication source; it does not enforce conversational consent.
Obtain explicit publication approval before changing settings or dispatching.
PR merge remains a human-only gate.

1. Review the intended revision, get implementation/release approval, and have a
   human merge the reviewed PR. Verify the resulting `main` commit and green CI.
2. With explicit settings/publication approval, inspect repository **Settings >
   Pages** and choose **GitHub Actions** as the publishing source if needed.
   Check Actions permissions and the `github-pages` deployment environment's
   allowed branch/protection rules. Do not enable automatic Pages creation or
   weaken environment protection to work around an error.
3. In **Actions > Publish Atom website > Run workflow**, select `main`. Confirm
   its run commit is the approved revision. The build job validates the site,
   focused tests and Markdown links, then configures Pages and uploads `site/`
   alone. The build job explicitly receives `contents: read` for checkout and
   `pages: read` for the Pages configuration lookup. The dependent deploy job
   receives only `pages: write` and `id-token: write`; publication writes remain
   deploy-only. Deployment runs are serialized without canceling a running
   publication.
4. Record the workflow/run URL, commit, deployment URL and actual result. Fetch
   the public landing page, direct quickstart and both referenced assets; require
   HTTP 200 and final URLs under the intended `/atom/` prefix. Also fetch the
   sitemap and inspect canonical/share metadata in the deployed HTML. Inspect
   navigation and rendering at the public address rather than inferring them
   from local files.
5. If settings, permissions, workflow or live checks fail, record that failure
   and stop. The site is **not launched** until the reviewed revision is served
   and verified publicly. Do not silently change a domain, deploy a different
   revision or broaden the uploaded artifact.

Do not dispatch as a rehearsal: dispatch really publishes. Selecting a branch
and approving tool permissions are not substitutes for release approval.
Indexing, search rankings, traffic and social-image previews are not launch
acceptance claims. A project-level `robots.txt` cannot control the host-root
crawler policy, so this site does not include one.
