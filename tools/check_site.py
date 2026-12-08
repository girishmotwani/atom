"""Validate the bounded static Pages artifact without network access or writes."""

from pathlib import Path
from html.parser import HTMLParser
import os
import posixpath
import re
import stat
import sys
from urllib.parse import unquote, urljoin, urlsplit
import xml.etree.ElementTree as ET


_FILES = ("index.html", "quickstart/index.html", "assets/site.css", "assets/mark.svg", "sitemap.xml")
_PUBLIC = "https://girishmotwani.github.io/atom/"
_PAGES = {"index.html": _PUBLIC, "quickstart/index.html": _PUBLIC + "quickstart/"}
_TAGS = set("html head meta title link body a header nav main section p h1 br span div h2 ol li h3 article footer aside strong code pre".split())
_ATTRIBUTES = {"id", "class", "lang", "role", "tabindex"}
_TAG_ATTRIBUTES = {"a": {"href"}, "meta": {"name", "content", "charset", "property"}, "link": {"rel", "href", "type"}}


class _Page(HTMLParser):
    def __init__(self, source: str) -> None:
        super().__init__(convert_charrefs=True)
        self.elements: list[tuple[str, dict[str, str | None]]] = []
        self.ids: set[str] = set()
        self.duplicates: list[str] = []
        self.problems: list[str] = []
        self.stack: list[str] = []
        self.title_parts: list[str] = []
        self.feed(source)
        self.close()
        if self.stack:
            self.problems.append("unclosed HTML elements: " + ", ".join(self.stack))

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        self.elements.append((tag, attributes))
        if len(attributes) != len(attrs):
            self.problems.append(f"duplicate HTML attributes on {tag}")
        if tag not in ("meta", "link", "br", "img", "base"):
            self.stack.append(tag)
        identity = attributes.get("id")
        if identity:
            if identity in self.ids:
                self.duplicates.append(identity)
            self.ids.add(identity)

    def handle_endtag(self, tag):
        if not self.stack or self.stack[-1] != tag:
            self.problems.append(f"mismatched HTML closing tag {tag}")
        else:
            self.stack.pop()

    def handle_data(self, data):
        if self.stack and self.stack[-1] == "title":
            self.title_parts.append(data)


def _check_metadata(name: str, page: _Page, failures: list[str]) -> tuple[str, str]:
    for problem in page.problems:
        failures.append(f"site/{name}: {problem}")
    for tag in ("html", "head", "body", "title", "h1", "main", "footer"):
        if sum(element == tag for element, _ in page.elements) != 1:
            failures.append(f"site/{name}: expected exactly one HTML {tag}")
    if not any(tag == "html" and attrs.get("lang") == "en" for tag, attrs in page.elements):
        failures.append(f"site/{name}: missing English language metadata")
    if not any(tag == "meta" and (attrs.get("charset") or "").lower() == "utf-8" for tag, attrs in page.elements):
        failures.append(f"site/{name}: missing UTF-8 charset")
    canonical = [attrs.get("href") for tag, attrs in page.elements if tag == "link" and attrs.get("rel") == "canonical"]
    if canonical != [_PAGES[name]]:
        failures.append(f"site/{name}: canonical URL must be {_PAGES[name]}")
    metadata: dict[str, list[str]] = {}
    for tag, attrs in page.elements:
        if tag == "meta":
            key = attrs.get("name") or attrs.get("property")
            if key:
                metadata.setdefault(key, []).append((attrs.get("content") or "").strip())
    expected = {"viewport": "width=device-width, initial-scale=1", "og:url": _PAGES[name], "og:type": "website"}
    for key in ("description", "viewport", "og:url", "og:type", "og:title", "og:description"):
        values = metadata.get(key, [])
        if len(values) != 1 or not values[0] or (key in expected and values[0] != expected[key]):
            failures.append(f"site/{name}: missing, duplicate or invalid {key} metadata")
    if not any(tag == "a" and attrs.get("href") == "#main" and "skip-link" in (attrs.get("class") or "").split() for tag, attrs in page.elements):
        failures.append(f"site/{name}: missing keyboard skip link to main")
    if not any(tag == "main" and attrs.get("id") == "main" and attrs.get("tabindex") == "-1" for tag, attrs in page.elements):
        failures.append(f"site/{name}: missing focusable skip target")
    navigation = [attrs for tag, attrs in page.elements if tag == "nav"]
    if not navigation or any(not attrs.get("aria-label") for attrs in navigation):
        failures.append(f"site/{name}: missing named navigation")
    title = "".join(page.title_parts).strip()
    if not title:
        failures.append(f"site/{name}: empty page title")
    return title, " ".join(metadata.get("description", []))


def _check_sitemap(source: str, failures: list[str]) -> None:
    namespace = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    try:
        root = ET.fromstring(source)
    except ET.ParseError as error:
        failures.append(f"site/sitemap.xml: parsing sitemap: {error}")
        return
    locations = [element.text for element in root.findall(f"{namespace}url/{namespace}loc")]
    if root.tag != namespace + "urlset" or sorted(locations, key=str) != sorted(_PAGES.values()):
        failures.append("site/sitemap.xml: sitemap must contain exactly the two canonical URLs")
    if any(element.tag not in {namespace + tag for tag in ("urlset", "url", "loc")} or element.attrib for element in root.iter()):
        failures.append("site/sitemap.xml: unsupported sitemap metadata")


def _check_navigation(name: str, page: _Page, pages: dict[str, _Page], failures: list[str]) -> None:
    for identity in page.duplicates:
        failures.append(f"site/{name}: duplicate id {identity!r}")
    for tag, attrs in page.elements:
        if tag not in _TAGS:
            failures.append(f"site/{name}: unsupported {tag} element")
        for attribute in attrs:
            if attribute not in _ATTRIBUTES | _TAG_ATTRIBUTES.get(tag, set()) and not attribute.startswith("aria-"):
                failures.append(f"site/{name}: unsupported {tag} attribute {attribute}")
        for attribute in ("href", "src"):
            if attribute not in attrs or (tag == "link" and attrs.get("rel") == "canonical"):
                continue
            reference = attrs[attribute] or ""
            label = f"site/{name}: {attribute}={reference!r}"
            try:
                parsed = urlsplit(reference)
                if parsed.scheme:
                    if not (tag == "a" and parsed.scheme == "https" and parsed.netloc in ("github.com", "docs.github.com")):
                        failures.append(f"{label}: unsupported external URL/resource")
                    continue
                if not reference or reference.startswith("/") or "\\" in unquote(reference) or reference != reference.strip():
                    failures.append(f"{label}: expected a document-relative URL")
                    continue
                target = urlsplit(urljoin(_PAGES[name], reference))
                # Decode components after splitting: %23 is a filename character, not an anchor.
                decoded_path = unquote(target.path)
                normalized = posixpath.normpath(decoded_path)
                if decoded_path.endswith("/"):
                    normalized += "/"
                if target.netloc != "girishmotwani.github.io" or not normalized.startswith("/atom/"):
                    failures.append(f"{label}: escapes /atom/ publication prefix")
                    continue
                path = normalized[len("/atom/"):]
                if path.endswith("/") or not path:
                    path += "index.html"
                if path not in _FILES:
                    failures.append(f"{label}: missing publication target")
                elif target.fragment and (path not in pages or unquote(target.fragment) not in pages[path].ids):
                    failures.append(f"{label}: missing fragment target")
            except ValueError as error:
                failures.append(f"{label}: parsing URL: {error}")


def _check_assets(contents: dict[str, str], failures: list[str]) -> None:
    # This intentionally supports only this site's small CSS vocabulary, not arbitrary CSS.
    css = re.sub(r"/\*.*?\*/", "", contents["assets/site.css"], flags=re.S)
    functions = {name.lower() for name in re.findall(r"([\w-]+)\s*\(", css)}
    supported = {"var", "min", "clamp", "calc", "repeat", "minmax", "translatey", "media", "not"}
    directives = set(re.findall(r"@([\w-]+)", css))
    if "\\" in css or functions - supported or directives - {"media"}:
        failures.append("site/assets/site.css: unsupported CSS resource/function/directive")
    try:
        root = ET.fromstring(contents["assets/mark.svg"])
    except ET.ParseError as error:
        failures.append(f"site/assets/mark.svg: parsing SVG: {error}")
        return
    allowed = {"svg": {"viewBox"}, "rect": {"width", "height", "rx", "fill"}, "path": {"d", "fill"}}
    for element in root.iter():
        tag = element.tag.removeprefix("{http://www.w3.org/2000/svg}")
        if tag not in allowed or set(element.attrib) - allowed.get(tag, set()):
            failures.append(f"site/assets/mark.svg: unsupported SVG element/attribute {element.tag!r}")
        if "fill" in element.attrib and not re.fullmatch(r"#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?", element.attrib["fill"]):
            failures.append("site/assets/mark.svg: unsupported SVG fill")


def _validate_site(site: Path) -> list[str]:
    failures: list[str] = []
    found: set[str] = set()

    def inspect(path: Path) -> None:
        relative = path.relative_to(site).as_posix()
        label = "site" if relative == "." else f"site/{relative}"
        try:
            details = path.lstat()
            # Junctions are reparse points too; never descend through one on Python 3.10.
            if stat.S_ISLNK(details.st_mode) or getattr(details, "st_file_attributes", 0) & 0x400:
                failures.append(f"{label}: filesystem link is not publishable")
            elif stat.S_ISDIR(details.st_mode):
                if relative not in (".", "assets", "quickstart"):
                    failures.append(f"{label}: unexpected publication directory")
                    return
                with os.scandir(path) as entries:
                    children = sorted((Path(entry.path) for entry in entries))
                for child in children:
                    inspect(child)
            elif stat.S_ISREG(details.st_mode):
                found.add(relative)
                if relative not in _FILES:
                    failures.append(f"{label}: unexpected publication file")
                if details.st_nlink > 1:
                    failures.append(f"{label}: hard link is not publishable")
            else:
                failures.append(f"{label}: not a regular publication file/directory")
        except OSError as error:
            failures.append(f"{label}: inspecting publication path: {error}")

    inspect(site)
    failures.extend(f"site/{name}: missing publication file" for name in _FILES if name not in found)
    if failures:
        return failures
    contents: dict[str, str] = {}
    for name in _FILES:
        try:
            contents[name] = (site / name).read_text(encoding="utf-8")
        except (OSError, UnicodeError) as error:
            failures.append(f"site/{name}: reading UTF-8 publication file: {error}")
    if failures:
        return failures
    pages = {name: _Page(contents[name]) for name in _PAGES}
    metadata = []
    for name, page in pages.items():
        _check_navigation(name, page, pages, failures)
        metadata.append(_check_metadata(name, page, failures))
    for index, label in ((0, "title"), (1, "description")):
        if len({values[index] for values in metadata}) != len(_PAGES):
            failures.append(f"site: content pages require distinct {label} metadata")
    _check_sitemap(contents["sitemap.xml"], failures)
    _check_assets(contents, failures)
    return failures


def _main() -> int:
    failures = _validate_site(Path(__file__).resolve().parents[1] / "site")
    if failures:
        print("\n".join(failures), file=sys.stderr)
        return 1
    print("Validated 5 publication files and 2 pages beneath /atom/.")
    return 0


if __name__ == "__main__":
    raise SystemExit(_main())
