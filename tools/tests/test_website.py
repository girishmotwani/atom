"""Guard the public visitor journey without publishing or fetching external URLs."""

from __future__ import annotations

from html.parser import HTMLParser
from contextlib import contextmanager
from functools import partial
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import os
import re
import runpy
import shutil
import subprocess
import sys
from threading import Thread
from urllib.request import urlopen
from urllib.parse import urljoin, urlsplit
import xml.etree.ElementTree as ET

import pytest


REPOSITORY = Path(__file__).resolve().parents[2]


class Page(HTMLParser):
    def __init__(self, source: str) -> None:
        super().__init__(convert_charrefs=True)
        self.elements: list[tuple[str, dict[str, str | None]]] = []
        self.code_blocks: list[str] = []
        self._code: list[str] | None = None
        self.feed(source.replace("\r\n", "\n").replace("\r", "\n"))
        self.close()

    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))
        if tag == "pre":
            self._code = []

    def handle_endtag(self, tag):
        if tag == "pre" and self._code is not None:
            self.code_blocks.append("".join(self._code).strip("\n"))
            self._code = None

    def handle_data(self, data):
        if self._code is not None:
            self._code.append(data)


def test_landing_routes_go_developers_to_trial_and_repository():
    path = REPOSITORY / "site" / "index.html"
    assert path.is_file(), "The public landing page does not exist"
    page = Page(path.read_text(encoding="utf-8"))
    links = [attrs.get("href") for tag, attrs in page.elements if tag == "a"]
    assert "quickstart/" in links, "Get started must retain the /atom/ project prefix"
    assert "https://github.com/girishmotwani/atom" in links


@contextmanager
def serve_site(directory: Path):
    server = HTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=str(directory)))
    thread = Thread(target=server.serve_forever)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}/atom/"
    finally:
        server.shutdown()
        thread.join(timeout=5)
        server.server_close()
        assert not thread.is_alive(), "Owned HTTP server did not stop"


def test_quickstart_preserves_source_blocks_over_project_http(tmp_path):
    path = REPOSITORY / "site" / "quickstart" / "index.html"
    assert path.is_file(), "The direct Go quickstart does not exist"
    shutil.copytree(REPOSITORY / "site", tmp_path / "atom")
    with serve_site(tmp_path) as base:
        with urlopen(base + "quickstart/", timeout=5) as response:
            assert response.status == 200
            assert response.url == base + "quickstart/"
            page = Page(response.read().decode("utf-8"))
    source = (REPOSITORY / "docs" / "quickstart.md").read_text(encoding="utf-8")
    blocks = re.findall(r"^```[^\n]*\n(.*?)^```", source, re.M | re.S)
    assert page.code_blocks == [block.strip("\n") for block in blocks]
    links = [attrs.get("href") for tag, attrs in page.elements if tag == "a"]
    assert "../" in links
    assert "https://github.com/girishmotwani/atom/blob/main/docs/quickstart.md" in links


def test_actual_pages_have_distinct_canonical_discovery_metadata():
    descriptions = []
    titles = []
    for relative, canonical in [("index.html", "https://girishmotwani.github.io/atom/"),
                                ("quickstart/index.html", "https://girishmotwani.github.io/atom/quickstart/")]:
        source = (REPOSITORY / "site" / relative).read_text(encoding="utf-8")
        page = Page(source)
        metadata = {attrs.get("name", attrs.get("property")): attrs.get("content")
                    for tag, attrs in page.elements if tag == "meta"}
        assert metadata.get("description"), f"{relative}: missing search description"
        assert metadata.get("viewport") == "width=device-width, initial-scale=1"
        assert metadata.get("og:url") == canonical
        assert metadata.get("og:title") and metadata.get("og:description")
        assert metadata.get("og:type") == "website"
        assert [(tag, attrs.get("href")) for tag, attrs in page.elements
                if tag == "link" and attrs.get("rel") == "canonical"] == [("link", canonical)]
        assert sum(tag == "h1" for tag, _ in page.elements) == 1
        descriptions.append(metadata["description"])
        titles.append(re.search(r"<title>(.*?)</title>", source).group(1))
    assert len(set(descriptions)) == len(set(titles)) == 2
    sitemap = REPOSITORY / "site" / "sitemap.xml"
    assert sitemap.is_file(), "The canonical sitemap does not exist"
    document = ET.fromstring(sitemap.read_text(encoding="utf-8"))
    assert [element.text for element in document.findall("{*}url/{*}loc")] == [
        "https://girishmotwani.github.io/atom/", "https://girishmotwani.github.io/atom/quickstart/"]


def test_actual_pages_load_shared_local_presentation_beneath_project_prefix(tmp_path):
    shutil.copytree(REPOSITORY / "site", tmp_path / "atom")
    with serve_site(tmp_path) as base:
        for relative in ("", "quickstart/"):
            with urlopen(base + relative, timeout=5) as response:
                page = Page(response.read().decode("utf-8"))
            assert any(tag == "link" and attrs.get("rel") == "stylesheet" for tag, attrs in page.elements)
            assert any(tag == "link" and attrs.get("rel") == "icon" for tag, attrs in page.elements)
            for tag, attrs in page.elements:
                for attribute in ("href", "src"):
                    reference = attrs.get(attribute)
                    if reference is None or urlsplit(reference).scheme:
                        continue
                    target = urljoin(base + relative, reference)
                    assert target.startswith(base)
                    with urlopen(target, timeout=5) as resource:
                        assert resource.status == 200
                        assert resource.url.startswith(base)


@pytest.fixture
def validate_site():
    script = REPOSITORY / "tools" / "check_site.py"
    assert script.is_file(), "The offline publication validator does not exist"
    return runpy.run_path(str(script))["_validate_site"]


def test_validator_names_missing_publication_files(validate_site, tmp_path):
    failures = validate_site(tmp_path / "site")
    assert any("site/index.html" in failure and "missing" in failure for failure in failures)
    assert any("site/sitemap.xml" in failure and "missing" in failure for failure in failures)


@pytest.fixture
def copied_site(tmp_path):
    site = tmp_path / "site"
    shutil.copytree(REPOSITORY / "site", site)
    return site


@pytest.mark.parametrize("kind", ["unexpected-file", "unexpected-directory", "hard-link", "symlink"])
def test_validator_rejects_artifact_boundary_violations(validate_site, copied_site, tmp_path, kind):
    if kind == "unexpected-file":
        (copied_site / ".private.txt").write_text("not public", encoding="utf-8")
        expected = ".private.txt"
    elif kind == "unexpected-directory":
        (copied_site / "specs").mkdir()
        expected = "specs"
    else:
        path = copied_site / "assets" / "site.css"
        original = tmp_path / "original.css"
        path.replace(original)
        try:
            if kind == "hard-link":
                os.link(original, path)
            else:
                path.symlink_to(original)
        except OSError as error:
            pytest.skip(f"{kind} fixture unavailable: {error}")
        expected = "link"
    failures = validate_site(copied_site)
    assert any(expected in failure for failure in failures), failures


@pytest.mark.parametrize("markup, detail", [
    ('<a href="missing/">missing</a>', "missing/"),
    ('<a href="quickstart/#missing">missing fragment</a>', "#missing"),
    ('<p id="main">duplicate</p>', "duplicate"),
    ('<a href="/quickstart/">origin root</a>', "/quickstart/"),
    ('<a href="//example.com/">protocol relative</a>', "//example.com/"),
    ('<a href="javascript:alert(1)">script URL</a>', "javascript:"),
    ('<a href="%2e%2e/private.txt">escape</a>', "private.txt"),
    ('<a href="%23main">encoded filename, not fragment</a>', "%23main"),
    ('<base href="https://example.com/">', "base"),
])
def test_validator_rejects_broken_or_out_of_scope_navigation(validate_site, copied_site, markup, detail):
    landing = copied_site / "index.html"
    landing.write_text(landing.read_text(encoding="utf-8").replace("</body>", markup + "</body>"), encoding="utf-8")
    failures = validate_site(copied_site)
    assert any("site/index.html" in failure and detail in failure for failure in failures), failures


def test_validator_accepts_actual_site_and_valid_cross_page_fragments(validate_site, copied_site):
    landing = copied_site / "index.html"
    landing.write_text(landing.read_text(encoding="utf-8").replace("</body>", '<a href="quickstart/#request">Try it</a></body>'), encoding="utf-8")
    assert validate_site(copied_site) == []


@pytest.mark.parametrize("filename, addition, detail", [
    ("index.html", '<script>alert(1)</script>', "script"),
    ("index.html", '<img srcset="https://example.com/image.png 2x">', "srcset"),
    ("index.html", '<p onclick="alert(1)">event</p>', "onclick"),
    ("index.html", '<form action="https://example.com/"></form>', "form"),
    ("assets/site.css", '@import "https://example.com/font.css";', "CSS"),
    ("assets/site.css", 'p { background: url(https://example.com/x); }', "CSS"),
    ("assets/mark.svg", '<svg xmlns="http://www.w3.org/2000/svg"><script/></svg>', "SVG"),
])
def test_validator_rejects_unsupported_active_or_remote_resources(validate_site, copied_site, filename, addition, detail):
    path = copied_site / filename
    source = path.read_text(encoding="utf-8")
    if filename.endswith("html"):
        source = source.replace("</body>", addition + "</body>")
    elif filename.endswith("svg"):
        source = addition
    else:
        source += addition
    path.write_text(source, encoding="utf-8")
    assert any(detail in failure for failure in validate_site(copied_site))


@pytest.mark.parametrize("filename, before, after, detail", [
    ("index.html", 'name="description"', 'name="removed"', "description"),
    ("index.html", 'rel="canonical" href="https://girishmotwani.github.io/atom/"', 'rel="canonical" href="https://example.com/"', "canonical"),
    ("index.html", 'property="og:url"', 'property="removed"', "og:url"),
    ("index.html", 'href="#main"', 'href="#hero-title"', "skip"),
    ("index.html", "</main>", "", "HTML"),
    ("sitemap.xml", "</urlset>", "", "sitemap"),
    ("sitemap.xml", "https://girishmotwani.github.io/atom/quickstart/", "https://example.com/", "sitemap"),
])
def test_validator_rejects_invalid_metadata_and_documents(validate_site, copied_site, filename, before, after, detail):
    path = copied_site / filename
    original = path.read_text(encoding="utf-8")
    modified = original.replace(before, after)
    assert modified != original, "The mutation fixture must exercise the intended contract"
    path.write_text(modified, encoding="utf-8")
    assert any(detail in failure for failure in validate_site(copied_site))


def test_validator_cli_reports_invalid_utf8_from_its_own_repository(copied_site, tmp_path):
    script = tmp_path / "tools" / "check_site.py"
    script.parent.mkdir()
    shutil.copyfile(REPOSITORY / "tools" / "check_site.py", script)
    (copied_site / "index.html").write_bytes(b"\xff")
    result = subprocess.run([sys.executable, str(script)], cwd=tmp_path.parent,
                            capture_output=True, text=True, timeout=10)
    assert result.returncode == 1, result
    assert "site/index.html" in result.stderr and "UTF-8" in result.stderr
    assert "Traceback" not in result.stderr
    assert not result.stdout


def test_pages_publication_is_manual_main_only_and_separate_from_ci():
    path = REPOSITORY / ".github" / "workflows" / "pages.yml"
    assert path.is_file(), "The separately dispatched Pages workflow does not exist"
    source = path.read_text(encoding="utf-8")
    trigger = re.search(r"^on:\n(.*?)(?=^\S)", source, re.M | re.S).group(1)
    assert trigger.strip() == "workflow_dispatch:"
    build, deploy = source.split("\n  deploy:\n")
    permissions = re.search(r"^    permissions:\n((?:      [^\n]+\n)+)", build, re.M)
    assert permissions is not None, "Pages lookup requires explicit build-job read permissions"
    assert "      contents: read\n" in permissions.group(1)
    assert "      pages: read\n" in permissions.group(1)
    assert 'os.environ["GITHUB_REF"] != "refs/heads/main"' in build
    assert 'raise SystemExit(' in build
    assert build.index('os.environ["GITHUB_REF"]') < build.index("actions/configure-pages@v5")
    assert build.index("python tools/check_site.py") < build.index("actions/upload-pages-artifact@v4")
    assert "python -m pytest tests/test_website.py" in build
    assert "path: site" in build
    assert "pages: write" not in build and "id-token: write" not in build
    assert "needs: build" in deploy
    assert "pages: write" in deploy and "id-token: write" in deploy
    assert "name: github-pages" in deploy and "actions/deploy-pages@v4" in deploy
    assert "cancel-in-progress: false" in source and "group: pages" in source
    ci = (path.parent / "ci.yml").read_text(encoding="utf-8")
    assert "python tools/check_site.py" in ci
    assert "python tools/check_links.py" in ci and "python -m pytest tests" in ci
    assert "deploy-pages" not in ci and "upload-pages-artifact" not in ci
