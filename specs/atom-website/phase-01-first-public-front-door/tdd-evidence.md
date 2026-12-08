---
project: atom-website
phase: phase-01-first-public-front-door
date: 2026-12-04
status: implementation-accepted-with-evidence-limits
---

# Website implementation evidence

Contract: [design spec](design-spec.md) and [behavior-to-test mapping](test-spec.md). The developer approved test-first implementation only. No commit, push, settings change, workflow dispatch, deployment, independent paid review or merge occurred.

## Result and remaining gate

The landing page, complete Go quickstart, five-file public artifact, offline validator, validation-only CI extension, manual main-only Pages workflow and maintainer runbook are implemented. The quickstart's six blocks match the existing Markdown source over actual loopback HTTP. The focused suite reports 34 passed and one explicit symlink-fixture capability skip on Windows. The real hard-link case passed. The root has no Go module; no Go build/vet/race/coverage claim is made.

Installed Edge exercised both actual pages at 375px/1280px, resources, keyboard skip/content focus, visible focus, code scrolling, contrast and unstyled content. Screenshots were inspected. The first 200% CSS layout-zoom run failed, driving the header/CTA wrap fix; the rerun passed. True browser-UI 200% zoom was not exercised: Ctrl-plus left layout width/device ratio unchanged in headless mode. Do not equate CSS zoom with that missing check or claim complete accessibility conformance. The developer explicitly accepted this disclosed evidence boundary at the implementation gate, authorizing review only; the missing checks are not claimed to have passed. Live hosting remains separately gated.

## Test-first cycles

The following are complete captured outputs, not reconstructed summaries. Commands were run from the isolated website worktree's tools directory using Python 3.13.14 and the existing pytest environment. Selector-specific runs are named in their headings; the common command was python -m pytest tests\test_website.py -q --tb=short, with -rs added for explicit skip detail. The validator started as a minimal declaration so the missing-file behavior could reach a real assertion; no placeholder remains. The CRLF comparison-fixture and harmless :not() CSS corrections are recorded in decisions.md. Final GREEN output follows the RED records.

### RED: Landing navigation

```text
============================= test session starts =============================
platform win32 -- Python 3.13.14, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\gimotwan\.copilot\session-state\c803f743-2bbd-4bc0-a361-23c67a94a3fc\files\atom-website\tools
configfile: pyproject.toml
plugins: anyio-4.16.0, cov-7.1.0
collected 1 item

tests\test_website.py F                                                  [100%]

================================== FAILURES ===================================
__________ test_landing_routes_go_developers_to_trial_and_repository __________
tests\test_website.py:38: in test_landing_routes_go_developers_to_trial_and_repository
    assert path.is_file(), "The public landing page does not exist"
E   AssertionError: The public landing page does not exist
E   assert False
E    +  where False = is_file()
E    +    where is_file = WindowsPath('C:/Users/gimotwan/.copilot/session-state/c803f743-2bbd-4bc0-a361-23c67a94a3fc/files/atom-website/site/index.html').is_file
=========================== short test summary info ===========================
FAILED tests/test_website.py::test_landing_routes_go_developers_to_trial_and_repository
============================== 1 failed in 2.02s ==============================
```


### RED: Direct quickstart and source fidelity

```text
============================= test session starts =============================
platform win32 -- Python 3.13.14, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\gimotwan\.copilot\session-state\c803f743-2bbd-4bc0-a361-23c67a94a3fc\files\atom-website\tools
configfile: pyproject.toml
plugins: anyio-4.16.0, cov-7.1.0
collected 2 items

tests\test_website.py .F                                                 [100%]

================================== FAILURES ===================================
__________ test_quickstart_preserves_source_blocks_over_project_http __________
tests\test_website.py:68: in test_quickstart_preserves_source_blocks_over_project_http
    assert path.is_file(), "The direct Go quickstart does not exist"
E   AssertionError: The direct Go quickstart does not exist
E   assert False
E    +  where False = is_file()
E    +    where is_file = WindowsPath('C:/Users/gimotwan/.copilot/session-state/c803f743-2bbd-4bc0-a361-23c67a94a3fc/files/atom-website/site/quickstart/index.html').is_file
=========================== short test summary info ===========================
FAILED tests/test_website.py::test_quickstart_preserves_source_blocks_over_project_http
========================= 1 failed, 1 passed in 6.43s =========================
```


### RED: Discovery metadata and sitemap

```text
============================= test session starts =============================
platform win32 -- Python 3.13.14, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\gimotwan\.copilot\session-state\c803f743-2bbd-4bc0-a361-23c67a94a3fc\files\atom-website\tools
configfile: pyproject.toml
plugins: anyio-4.16.0, cov-7.1.0
collected 3 items

tests\test_website.py ..F                                                [100%]

================================== FAILURES ===================================
________ test_actual_pages_have_distinct_canonical_discovery_metadata _________
tests\test_website.py:93: in test_actual_pages_have_distinct_canonical_discovery_metadata
    assert metadata.get("description"), f"{relative}: missing search description"
E   AssertionError: index.html: missing search description
E   assert None
E    +  where None = <built-in method get of dict object at 0x000002B437C8D000>('description')
E    +    where <built-in method get of dict object at 0x000002B437C8D000> = {None: None}.get
=========================== short test summary info ===========================
FAILED tests/test_website.py::test_actual_pages_have_distinct_canonical_discovery_metadata
========================= 1 failed, 2 passed in 0.59s =========================
```


### RED: Shared local resources

```text
============================= test session starts =============================
platform win32 -- Python 3.13.14, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\gimotwan\.copilot\session-state\c803f743-2bbd-4bc0-a361-23c67a94a3fc\files\atom-website\tools
configfile: pyproject.toml
plugins: anyio-4.16.0, cov-7.1.0
collected 4 items

tests\test_website.py ...F                                               [100%]

================================== FAILURES ===================================
___ test_actual_pages_load_shared_local_presentation_beneath_project_prefix ___
tests\test_website.py:118: in test_actual_pages_load_shared_local_presentation_beneath_project_prefix
    assert any(tag == "link" and attrs.get("rel") == "stylesheet" for tag, attrs in page.elements)
E   assert False
E    +  where False = any(<generator object test_actual_pages_load_shared_local_presentation_beneath_project_prefix.<locals>.<genexpr> at 0x00000265EFBA34C0>)
---------------------------- Captured stderr call -----------------------------
127.0.0.1 - - [04/Dec/2026 20:50:13] "GET /atom/ HTTP/1.1" 200 -
=========================== short test summary info ===========================
FAILED tests/test_website.py::test_actual_pages_load_shared_local_presentation_beneath_project_prefix
========================= 1 failed, 3 passed in 1.19s =========================
```


### RED: Missing publication files (-k names_missing)

```text
============================= test session starts =============================
platform win32 -- Python 3.13.14, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\gimotwan\.copilot\session-state\c803f743-2bbd-4bc0-a361-23c67a94a3fc\files\atom-website\tools
configfile: pyproject.toml
plugins: anyio-4.16.0, cov-7.1.0
collected 5 items / 4 deselected / 1 selected

tests\test_website.py F                                                  [100%]

================================== FAILURES ===================================
_______________ test_validator_names_missing_publication_files ________________
tests\test_website.py:144: in test_validator_names_missing_publication_files
    assert any("site/index.html" in failure and "missing" in failure for failure in failures)
E   assert False
E    +  where False = any(<generator object test_validator_names_missing_publication_files.<locals>.<genexpr> at 0x000001D0D501C6C0>)
=========================== short test summary info ===========================
FAILED tests/test_website.py::test_validator_names_missing_publication_files
======================= 1 failed, 4 deselected in 0.35s =======================
```


### RED: Artifact boundary and hard links

```text
============================= test session starts =============================
platform win32 -- Python 3.13.14, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\gimotwan\.copilot\session-state\c803f743-2bbd-4bc0-a361-23c67a94a3fc\files\atom-website\tools
configfile: pyproject.toml
plugins: anyio-4.16.0, cov-7.1.0
collected 9 items

tests\test_website.py .....FFFs                                          [100%]

================================== FAILURES ===================================
____ test_validator_rejects_artifact_boundary_violations[unexpected-file] _____
tests\test_website.py:177: in test_validator_rejects_artifact_boundary_violations
    assert any(expected in failure for failure in failures), failures
E   AssertionError: []
E   assert False
E    +  where False = any(<generator object test_validator_rejects_artifact_boundary_violations.<locals>.<genexpr> at 0x0000024E0FA985F0>)
__ test_validator_rejects_artifact_boundary_violations[unexpected-directory] __
tests\test_website.py:177: in test_validator_rejects_artifact_boundary_violations
    assert any(expected in failure for failure in failures), failures
E   AssertionError: []
E   assert False
E    +  where False = any(<generator object test_validator_rejects_artifact_boundary_violations.<locals>.<genexpr> at 0x0000024E0FBF5630>)
_______ test_validator_rejects_artifact_boundary_violations[hard-link] ________
tests\test_website.py:177: in test_validator_rejects_artifact_boundary_violations
    assert any(expected in failure for failure in failures), failures
E   AssertionError: []
E   assert False
E    +  where False = any(<generator object test_validator_rejects_artifact_boundary_violations.<locals>.<genexpr> at 0x0000024E0FC35150>)
=========================== short test summary info ===========================
SKIPPED [1] tests\test_website.py:174: symlink fixture unavailable: [WinError 1314] A required privilege is not held by the client: 'C:\\Users\\gimotwan\\AppData\\Local\\Temp\\pytest-of-gimotwan\\pytest-798\\test_validator_rejects_artifac3\\original.css' -> 'C:\\Users\\gimotwan\\AppData\\Local\\Temp\\pytest-of-gimotwan\\pytest-798\\test_validator_rejects_artifac3\\site\\assets\\site.css'
=================== 3 failed, 5 passed, 1 skipped in 1.04s ====================
```


### RED: Navigation graph, fragments and prefix safety

```text
============================= test session starts =============================
platform win32 -- Python 3.13.14, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\gimotwan\.copilot\session-state\c803f743-2bbd-4bc0-a361-23c67a94a3fc\files\atom-website\tools
configfile: pyproject.toml
plugins: anyio-4.16.0, cov-7.1.0
collected 18 items

tests\test_website.py ........sFFFFFFFF.                                 [100%]

================================== FAILURES ===================================
_ test_validator_rejects_broken_or_out_of_scope_navigation[<a href="missing/">missing</a>-missing/] _
tests\test_website.py:194: in test_validator_rejects_broken_or_out_of_scope_navigation
    assert any("site/index.html" in failure and detail in failure for failure in failures), failures
E   AssertionError: []
E   assert False
E    +  where False = any(<generator object test_validator_rejects_broken_or_out_of_scope_navigation.<locals>.<genexpr> at 0x00000231CD559F20>)
_ test_validator_rejects_broken_or_out_of_scope_navigation[<a href="quickstart/#missing">missing fragment</a>-#missing] _
tests\test_website.py:194: in test_validator_rejects_broken_or_out_of_scope_navigation
    assert any("site/index.html" in failure and detail in failure for failure in failures), failures
E   AssertionError: []
E   assert False
E    +  where False = any(<generator object test_validator_rejects_broken_or_out_of_scope_navigation.<locals>.<genexpr> at 0x00000231CD6DE5A0>)
_ test_validator_rejects_broken_or_out_of_scope_navigation[<p id="main">duplicate</p>-duplicate] _
tests\test_website.py:194: in test_validator_rejects_broken_or_out_of_scope_navigation
    assert any("site/index.html" in failure and detail in failure for failure in failures), failures
E   AssertionError: []
E   assert False
E    +  where False = any(<generator object test_validator_rejects_broken_or_out_of_scope_navigation.<locals>.<genexpr> at 0x00000231CD558BA0>)
_ test_validator_rejects_broken_or_out_of_scope_navigation[<a href="/quickstart/">origin root</a>-/quickstart/] _
tests\test_website.py:194: in test_validator_rejects_broken_or_out_of_scope_navigation
    assert any("site/index.html" in failure and detail in failure for failure in failures), failures
E   AssertionError: []
E   assert False
E    +  where False = any(<generator object test_validator_rejects_broken_or_out_of_scope_navigation.<locals>.<genexpr> at 0x00000231CD6DF100>)
_ test_validator_rejects_broken_or_out_of_scope_navigation[<a href="//example.com/">protocol relative</a>-//example.com/] _
tests\test_website.py:194: in test_validator_rejects_broken_or_out_of_scope_navigation
    assert any("site/index.html" in failure and detail in failure for failure in failures), failures
E   AssertionError: []
E   assert False
E    +  where False = any(<generator object test_validator_rejects_broken_or_out_of_scope_navigation.<locals>.<genexpr> at 0x00000231CD6DFE00>)
_ test_validator_rejects_broken_or_out_of_scope_navigation[<a href="javascript:alert(1)">script URL</a>-javascript:] _
tests\test_website.py:194: in test_validator_rejects_broken_or_out_of_scope_navigation
    assert any("site/index.html" in failure and detail in failure for failure in failures), failures
E   AssertionError: []
E   assert False
E    +  where False = any(<generator object test_validator_rejects_broken_or_out_of_scope_navigation.<locals>.<genexpr> at 0x00000231CD6DF850>)
_ test_validator_rejects_broken_or_out_of_scope_navigation[<a href="%2e%2e/private.txt">escape</a>-private.txt] _
tests\test_website.py:194: in test_validator_rejects_broken_or_out_of_scope_navigation
    assert any("site/index.html" in failure and detail in failure for failure in failures), failures
E   AssertionError: []
E   assert False
E    +  where False = any(<generator object test_validator_rejects_broken_or_out_of_scope_navigation.<locals>.<genexpr> at 0x00000231CD6F8BA0>)
_ test_validator_rejects_broken_or_out_of_scope_navigation[<base href="https://example.com/">-base] _
tests\test_website.py:194: in test_validator_rejects_broken_or_out_of_scope_navigation
    assert any("site/index.html" in failure and detail in failure for failure in failures), failures
E   AssertionError: []
E   assert False
E    +  where False = any(<generator object test_validator_rejects_broken_or_out_of_scope_navigation.<locals>.<genexpr> at 0x00000231CD6F9970>)
=========================== short test summary info ===========================
SKIPPED [1] tests\test_website.py:174: symlink fixture unavailable: [WinError 1314] A required privilege is not held by the client: 'C:\\Users\\gimotwan\\AppData\\Local\\Temp\\pytest-of-gimotwan\\pytest-800\\test_validator_rejects_artifac3\\original.css' -> 'C:\\Users\\gimotwan\\AppData\\Local\\Temp\\pytest-of-gimotwan\\pytest-800\\test_validator_rejects_artifac3\\site\\assets\\site.css'
=================== 8 failed, 9 passed, 1 skipped in 1.82s ====================
```


### RED: Unsupported active/remote resources (-k unsupported_active)

```text
============================= test session starts =============================
platform win32 -- Python 3.13.14, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\gimotwan\.copilot\session-state\c803f743-2bbd-4bc0-a361-23c67a94a3fc\files\atom-website\tools
configfile: pyproject.toml
plugins: anyio-4.16.0, cov-7.1.0
collected 25 items / 18 deselected / 7 selected

tests\test_website.py FFFFFFF                                            [100%]

================================== FAILURES ===================================
_ test_validator_rejects_unsupported_active_or_remote_resources[index.html-<script>alert(1)</script>-script] _
tests\test_website.py:222: in test_validator_rejects_unsupported_active_or_remote_resources
    assert any(detail in failure for failure in validate_site(copied_site))
E   assert False
E    +  where False = any(<generator object test_validator_rejects_unsupported_active_or_remote_resources.<locals>.<genexpr> at 0x0000016DC2C49630>)
_ test_validator_rejects_unsupported_active_or_remote_resources[index.html-<img srcset="https://example.com/image.png 2x">-srcset] _
tests\test_website.py:222: in test_validator_rejects_unsupported_active_or_remote_resources
    assert any(detail in failure for failure in validate_site(copied_site))
E   assert False
E    +  where False = any(<generator object test_validator_rejects_unsupported_active_or_remote_resources.<locals>.<genexpr> at 0x0000016DC2DB5970>)
_ test_validator_rejects_unsupported_active_or_remote_resources[index.html-<p onclick="alert(1)">event</p>-onclick] _
tests\test_website.py:222: in test_validator_rejects_unsupported_active_or_remote_resources
    assert any(detail in failure for failure in validate_site(copied_site))
E   assert False
E    +  where False = any(<generator object test_validator_rejects_unsupported_active_or_remote_resources.<locals>.<genexpr> at 0x0000016DC2C4EA80>)
_ test_validator_rejects_unsupported_active_or_remote_resources[index.html-<form action="https://example.com/"></form>-form] _
tests\test_website.py:222: in test_validator_rejects_unsupported_active_or_remote_resources
    assert any(detail in failure for failure in validate_site(copied_site))
E   assert False
E    +  where False = any(<generator object test_validator_rejects_unsupported_active_or_remote_resources.<locals>.<genexpr> at 0x0000016DC2DB65A0>)
_ test_validator_rejects_unsupported_active_or_remote_resources[assets/site.css-@import "https://example.com/font.css";-CSS] _
tests\test_website.py:222: in test_validator_rejects_unsupported_active_or_remote_resources
    assert any(detail in failure for failure in validate_site(copied_site))
E   assert False
E    +  where False = any(<generator object test_validator_rejects_unsupported_active_or_remote_resources.<locals>.<genexpr> at 0x0000016DC2DB68E0>)
_ test_validator_rejects_unsupported_active_or_remote_resources[assets/site.css-p { background: url(https://example.com/x); }-CSS] _
tests\test_website.py:222: in test_validator_rejects_unsupported_active_or_remote_resources
    assert any(detail in failure for failure in validate_site(copied_site))
E   assert False
E    +  where False = any(<generator object test_validator_rejects_unsupported_active_or_remote_resources.<locals>.<genexpr> at 0x0000016DC2DB7920>)
_ test_validator_rejects_unsupported_active_or_remote_resources[assets/mark.svg-<svg xmlns="http://www.w3.org/2000/svg"><script/></svg>-SVG] _
tests\test_website.py:222: in test_validator_rejects_unsupported_active_or_remote_resources
    assert any(detail in failure for failure in validate_site(copied_site))
E   assert False
E    +  where False = any(<generator object test_validator_rejects_unsupported_active_or_remote_resources.<locals>.<genexpr> at 0x0000016DC2E10C70>)
=========================== short test summary info ===========================
FAILED tests/test_website.py::test_validator_rejects_unsupported_active_or_remote_resources[index.html-<script>alert(1)</script>-script]
FAILED tests/test_website.py::test_validator_rejects_unsupported_active_or_remote_resources[index.html-<img srcset="https://example.com/image.png 2x">-srcset]
FAILED tests/test_website.py::test_validator_rejects_unsupported_active_or_remote_resources[index.html-<p onclick="alert(1)">event</p>-onclick]
FAILED tests/test_website.py::test_validator_rejects_unsupported_active_or_remote_resources[index.html-<form action="https://example.com/"></form>-form]
FAILED tests/test_website.py::test_validator_rejects_unsupported_active_or_remote_resources[assets/site.css-@import "https://example.com/font.css";-CSS]
FAILED tests/test_website.py::test_validator_rejects_unsupported_active_or_remote_resources[assets/site.css-p { background: url(https://example.com/x); }-CSS]
FAILED tests/test_website.py::test_validator_rejects_unsupported_active_or_remote_resources[assets/mark.svg-<svg xmlns="http://www.w3.org/2000/svg"><script/></svg>-SVG]
====================== 7 failed, 18 deselected in 1.44s =======================
```


### RED: Metadata and malformed documents (-k invalid_metadata)

```text
============================= test session starts =============================
platform win32 -- Python 3.13.14, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\gimotwan\.copilot\session-state\c803f743-2bbd-4bc0-a361-23c67a94a3fc\files\atom-website\tools
configfile: pyproject.toml
plugins: anyio-4.16.0, cov-7.1.0
collected 32 items / 25 deselected / 7 selected

tests\test_website.py FFFFFFF                                            [100%]

================================== FAILURES ===================================
_ test_validator_rejects_invalid_metadata_and_documents[index.html-name="description"-name="removed"-description] _
tests\test_website.py:240: in test_validator_rejects_invalid_metadata_and_documents
    assert any(detail in failure for failure in validate_site(copied_site))
E   assert False
E    +  where False = any(<generator object test_validator_rejects_invalid_metadata_and_documents.<locals>.<genexpr> at 0x000001B532087E00>)
_ test_validator_rejects_invalid_metadata_and_documents[index.html-rel="canonical" href="https://girishmotwani.github.io/atom/"-rel="canonical" href="https://example.com/"-canonical] _
tests\test_website.py:240: in test_validator_rejects_invalid_metadata_and_documents
    assert any(detail in failure for failure in validate_site(copied_site))
E   assert False
E    +  where False = any(<generator object test_validator_rejects_invalid_metadata_and_documents.<locals>.<genexpr> at 0x000001B5321D9CB0>)
_ test_validator_rejects_invalid_metadata_and_documents[index.html-property="og:url"-property="removed"-og:url] _
tests\test_website.py:240: in test_validator_rejects_invalid_metadata_and_documents
    assert any(detail in failure for failure in validate_site(copied_site))
E   assert False
E    +  where False = any(<generator object test_validator_rejects_invalid_metadata_and_documents.<locals>.<genexpr> at 0x000001B5321D9E50>)
_ test_validator_rejects_invalid_metadata_and_documents[index.html-href="#main"-href="#hero-title"-skip] _
tests\test_website.py:240: in test_validator_rejects_invalid_metadata_and_documents
    assert any(detail in failure for failure in validate_site(copied_site))
E   assert False
E    +  where False = any(<generator object test_validator_rejects_invalid_metadata_and_documents.<locals>.<genexpr> at 0x000001B5321DA8E0>)
_ test_validator_rejects_invalid_metadata_and_documents[index.html-</main>--HTML] _
tests\test_website.py:240: in test_validator_rejects_invalid_metadata_and_documents
    assert any(detail in failure for failure in validate_site(copied_site))
E   assert False
E    +  where False = any(<generator object test_validator_rejects_invalid_metadata_and_documents.<locals>.<genexpr> at 0x000001B5321DACF0>)
_ test_validator_rejects_invalid_metadata_and_documents[sitemap.xml-</urlset>--sitemap] _
tests\test_website.py:240: in test_validator_rejects_invalid_metadata_and_documents
    assert any(detail in failure for failure in validate_site(copied_site))
E   assert False
E    +  where False = any(<generator object test_validator_rejects_invalid_metadata_and_documents.<locals>.<genexpr> at 0x000001B5321DB780>)
_ test_validator_rejects_invalid_metadata_and_documents[sitemap.xml-https://girishmotwani.github.io/atom/quickstart/-https://example.com/-sitemap] _
tests\test_website.py:240: in test_validator_rejects_invalid_metadata_and_documents
    assert any(detail in failure for failure in validate_site(copied_site))
E   assert False
E    +  where False = any(<generator object test_validator_rejects_invalid_metadata_and_documents.<locals>.<genexpr> at 0x000001B5321F0110>)
=========================== short test summary info ===========================
FAILED tests/test_website.py::test_validator_rejects_invalid_metadata_and_documents[index.html-name="description"-name="removed"-description]
FAILED tests/test_website.py::test_validator_rejects_invalid_metadata_and_documents[index.html-rel="canonical" href="https://girishmotwani.github.io/atom/"-rel="canonical" href="https://example.com/"-canonical]
FAILED tests/test_website.py::test_validator_rejects_invalid_metadata_and_documents[index.html-property="og:url"-property="removed"-og:url]
FAILED tests/test_website.py::test_validator_rejects_invalid_metadata_and_documents[index.html-href="#main"-href="#hero-title"-skip]
FAILED tests/test_website.py::test_validator_rejects_invalid_metadata_and_documents[index.html-</main>--HTML]
FAILED tests/test_website.py::test_validator_rejects_invalid_metadata_and_documents[sitemap.xml-</urlset>--sitemap]
FAILED tests/test_website.py::test_validator_rejects_invalid_metadata_and_documents[sitemap.xml-https://girishmotwani.github.io/atom/quickstart/-https://example.com/-sitemap]
====================== 7 failed, 25 deselected in 1.59s =======================
```


### RED: CLI invalid-content exit (-k cli_reports)

```text
============================= test session starts =============================
platform win32 -- Python 3.13.14, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\gimotwan\.copilot\session-state\c803f743-2bbd-4bc0-a361-23c67a94a3fc\files\atom-website\tools
configfile: pyproject.toml
plugins: anyio-4.16.0, cov-7.1.0
collected 33 items / 32 deselected / 1 selected

tests\test_website.py F                                                  [100%]

================================== FAILURES ===================================
_______ test_validator_cli_reports_invalid_utf8_from_its_own_repository _______
tests\test_website.py:252: in test_validator_cli_reports_invalid_utf8_from_its_own_repository
    assert result.returncode == 1, result
E   AssertionError: CompletedProcess(args=['C:\\Users\\gimotwan\\AppData\\Local\\Microsoft\\WindowsApps\\PythonSoftwareFoundation.Python.3...t-of-gimotwan\\pytest-807\\test_validator_cli_reports_inv0\\tools\\check_site.py'], returncode=0, stdout='', stderr='')
E   assert 0 == 1
E    +  where 0 = CompletedProcess(args=['C:\\Users\\gimotwan\\AppData\\Local\\Microsoft\\WindowsApps\\PythonSoftwareFoundation.Python.3...t-of-gimotwan\\pytest-807\\test_validator_cli_reports_inv0\\tools\\check_site.py'], returncode=0, stdout='', stderr='').returncode
=========================== short test summary info ===========================
FAILED tests/test_website.py::test_validator_cli_reports_invalid_utf8_from_its_own_repository
====================== 1 failed, 32 deselected in 0.94s =======================
```


### RED: Manual-only publication (-k publication_is_manual)

```text
============================= test session starts =============================
platform win32 -- Python 3.13.14, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\gimotwan\.copilot\session-state\c803f743-2bbd-4bc0-a361-23c67a94a3fc\files\atom-website\tools
configfile: pyproject.toml
plugins: anyio-4.16.0, cov-7.1.0
collected 34 items / 33 deselected / 1 selected

tests\test_website.py F                                                  [100%]

================================== FAILURES ===================================
_______ test_pages_publication_is_manual_main_only_and_separate_from_ci _______
tests\test_website.py:260: in test_pages_publication_is_manual_main_only_and_separate_from_ci
    assert path.is_file(), "The separately dispatched Pages workflow does not exist"
E   AssertionError: The separately dispatched Pages workflow does not exist
E   assert False
E    +  where False = is_file()
E    +    where is_file = WindowsPath('C:/Users/gimotwan/.copilot/session-state/c803f743-2bbd-4bc0-a361-23c67a94a3fc/files/atom-website/.github/workflows/pages.yml').is_file
=========================== short test summary info ===========================
FAILED tests/test_website.py::test_pages_publication_is_manual_main_only_and_separate_from_ci
====================== 1 failed, 33 deselected in 0.52s =======================
```


### RED: Encoded filename regression (-k navigation and 23main)

```text
============================= test session starts =============================
platform win32 -- Python 3.13.14, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\gimotwan\.copilot\session-state\c803f743-2bbd-4bc0-a361-23c67a94a3fc\files\atom-website\tools
configfile: pyproject.toml
plugins: anyio-4.16.0, cov-7.1.0
collected 35 items / 34 deselected / 1 selected

tests\test_website.py F                                                  [100%]

================================== FAILURES ===================================
_ test_validator_rejects_broken_or_out_of_scope_navigation[<a href="%23main">encoded filename, not fragment</a>-%23main] _
tests\test_website.py:197: in test_validator_rejects_broken_or_out_of_scope_navigation
    assert any("site/index.html" in failure and detail in failure for failure in failures), failures
E   AssertionError: []
E   assert False
E    +  where False = any(<generator object test_validator_rejects_broken_or_out_of_scope_navigation.<locals>.<genexpr> at 0x00000236B1387ED0>)
=========================== short test summary info ===========================
FAILED tests/test_website.py::test_validator_rejects_broken_or_out_of_scope_navigation[<a href="%23main">encoded filename, not fragment</a>-%23main]
====================== 1 failed, 34 deselected in 0.49s =======================
```

## Final focused suite

Command: python -m pytest tests\test_website.py -q --tb=short -rs. Exit 0; the skip is not called a pass.

```text
============================= test session starts =============================
platform win32 -- Python 3.13.14, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\Users\gimotwan\.copilot\session-state\c803f743-2bbd-4bc0-a361-23c67a94a3fc\files\atom-website\tools
configfile: pyproject.toml
plugins: anyio-4.16.0, cov-7.1.0
collected 35 items

tests\test_website.py ........s..........................                [100%]

=========================== short test summary info ===========================
SKIPPED [1] tests\test_website.py:176: symlink fixture unavailable: [WinError 1314] A required privilege is not held by the client: 'C:\\Users\\gimotwan\\AppData\\Local\\Temp\\pytest-of-gimotwan\\pytest-812\\test_validator_rejects_artifac3\\original.css' -> 'C:\\Users\\gimotwan\\AppData\\Local\\Temp\\pytest-of-gimotwan\\pytest-812\\test_validator_rejects_artifac3\\site\\assets\\site.css'
======================== 34 passed, 1 skipped in 4.50s ========================
```

## Website, documentation and source checks

Commands: python tools\check_site.py; python tools\check_links.py; a read-only UTF-8/whitespace and Python-3.10-syntax check. Each exited 0. Git diff --check also exited 0; the explicit file check covers untracked files that Git diff does not.

```text
Validated 5 publication files and 2 pages beneath /atom/.
checked 690 relative links across markdown files
all relative links resolve
Verified 18 UTF-8 files with final newlines and no trailing whitespace.
Both changed Python files parse with Python 3.10 syntax; not a Python 3.10 runtime claim.
```

## Browser RED: actual layout overflow

Installed Edge, isolated temporary profile and copied actual site, standard-library Python DevTools client. Exit 1; owned processes and exact temporary paths were cleaned in finally/context-manager paths.

```text
Browser: Edg/158.0.4370.61
127.0.0.1 - - [04/Dec/2026 21:00:30] "GET /atom/ HTTP/1.1" 200 -
127.0.0.1 - - [04/Dec/2026 21:00:30] "GET /atom/assets/site.css HTTP/1.1" 200 -
127.0.0.1 - - [04/Dec/2026 21:00:30] "GET /atom/assets/mark.svg HTTP/1.1" 200 -
PASS landing 375px: {"title": "Atom - Proof-first AI development for Go", "width": 375, "scrollWidth": 360, "styleSheets": 1, "codeBlocks": 0, "scrollableCode": 0, "minimumContrast": 5.981783681654214, "contrastFailures": [], "externalResources": []}
PASS landing 375px: keyboard skip, content-link navigation and visible focus
Traceback (most recent call last):
  File "C:\Users\gimotwan\.copilot\session-state\46213dd0-a389-4148-856f-f2b6bfb81f29\files\website_browser_check.py", line 228, in <module>
    main()
    ~~~~^^
  File "C:\Users\gimotwan\.copilot\session-state\46213dd0-a389-4148-856f-f2b6bfb81f29\files\website_browser_check.py", line 198, in main
    assert zoom["zoom"] == "2" and zoom["scrollWidth"] <= zoom["width"], zoom
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: {'width': 375, 'scrollWidth': 403, 'zoom': '2'}
```

## Browser rerun and zoom capability limit

Same bounded validation after the CSS correction. Exit 0 means the stated checks completed, not that unchanged browser-UI zoom passed. Raw output explicitly distinguishes that gap. Screenshots and the session-only helper are not published or uploaded.

```text
Browser: Edg/158.0.4370.61
127.0.0.1 - - [04/Dec/2026 21:02:40] "GET /atom/ HTTP/1.1" 200 -
127.0.0.1 - - [04/Dec/2026 21:02:40] "GET /atom/assets/site.css HTTP/1.1" 200 -
127.0.0.1 - - [04/Dec/2026 21:02:40] "GET /atom/assets/mark.svg HTTP/1.1" 200 -
PASS landing 375px: {"title": "Atom - Proof-first AI development for Go", "width": 375, "scrollWidth": 360, "styleSheets": 1, "codeBlocks": 0, "scrollableCode": 0, "minimumContrast": 5.981783681654214, "contrastFailures": [], "externalResources": []}
PASS landing 375px: keyboard skip, content-link navigation and visible focus
PASS landing 375px: 200% CSS layout zoom; no horizontal body overflow
Browser-UI zoom capability landing 375px: {"before": {"width": 375, "ratio": 1}, "after": {"width": 375, "ratio": 1}}
PASS landing 1280px: {"title": "Atom - Proof-first AI development for Go", "width": 1280, "scrollWidth": 1265, "styleSheets": 1, "codeBlocks": 0, "scrollableCode": 0, "minimumContrast": 5.981783681654214, "contrastFailures": [], "externalResources": []}
PASS landing 1280px: keyboard skip, content-link navigation and visible focus
PASS landing 1280px: 200% CSS layout zoom; no horizontal body overflow
Browser-UI zoom capability landing 1280px: {"before": {"width": 1280, "ratio": 1}, "after": {"width": 1280, "ratio": 1}}
PASS landing: unstyled heading and main links remain visible
127.0.0.1 - - [04/Dec/2026 21:02:41] "GET /atom/quickstart/ HTTP/1.1" 200 -
PASS quickstart 375px: {"title": "Try Atom - A practical Go expense-summary quickstart", "width": 375, "scrollWidth": 360, "styleSheets": 1, "codeBlocks": 6, "scrollableCode": 4, "minimumContrast": 5.981783681654214, "contrastFailures": [], "externalResources": []}
PASS quickstart 375px: keyboard skip, content-link navigation and visible focus
PASS quickstart 375px: 200% CSS layout zoom; no horizontal body overflow
Browser-UI zoom capability quickstart 375px: {"before": {"width": 375, "ratio": 1}, "after": {"width": 375, "ratio": 1}}
PASS quickstart 1280px: {"title": "Try Atom - A practical Go expense-summary quickstart", "width": 1280, "scrollWidth": 1265, "styleSheets": 1, "codeBlocks": 6, "scrollableCode": 2, "minimumContrast": 5.981783681654214, "contrastFailures": [], "externalResources": []}
PASS quickstart 1280px: keyboard skip, content-link navigation and visible focus
PASS quickstart 1280px: 200% CSS layout zoom; no horizontal body overflow
Browser-UI zoom capability quickstart 1280px: {"before": {"width": 1280, "ratio": 1}, "after": {"width": 1280, "ratio": 1}}
PASS quickstart: unstyled heading and main links remain visible
Cleanup: owned Edge exited; loopback server stopped and socket closed.
Cleanup: exact temporary site copy and isolated browser profile removed.
Limit: CSS layout zoom, not browser-UI zoom; no complete accessibility-conformance claim.
```

## Local workflow verification

Parsed the actual Pages YAML with an already installed session-only PyYAML parser, not a new project dependency. Confirmed the manual trigger, contents-read default, deploy-only write grants, needs dependency and site-only upload. Executed only the exact first-step Python guard under three supplied refs, never any publication action. Actual output:

```text
Publication guard refs/heads/main: exit 0
Publication guard refs/heads/feature: exit 1
Pages publication requires refs/heads/main; nothing was uploaded or deployed.
Publication guard refs/tags/main: exit 1
Pages publication requires refs/heads/main; nothing was uploaded or deployed.
No configure/upload/deploy action executed.
```

This is not GitHub-hosted execution evidence. Actions source/permissions/environment and real public URLs still require separate approval and live checks. No full unrelated Python suite, fresh Go onboarding trial, Python 3.10 runtime test or cross-platform execution is claimed. Existing Python CI was preserved; the new focused tests are included by its existing full-suite command.
