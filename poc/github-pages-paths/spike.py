"""Disposable experiment for GitHub Pages project-prefix URL resolution."""

from datetime import datetime, timezone
from functools import partial
from html.parser import HTMLParser
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
from urllib.parse import urljoin, urlsplit
from urllib.request import urlopen
import platform


class References(HTMLParser):
    def __init__(self):
        super().__init__()
        self.targets = []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in ("href", "src") and value:
                self.targets.append(value)


class Handler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def main():
    print("Question: Can a disposable landing page and quickstart, served beneath /atom/, "
          "load every declared local link and asset using project-site-safe URLs?")
    print(f"Run: {datetime.now(timezone.utc).isoformat()}")
    print(f"Environment: Python {platform.python_version()}, {platform.system()}")
    requests = 0
    references = 0

    with TemporaryDirectory(prefix="atom-pages-paths-") as temporary:
        root = Path(temporary)
        project = root / "atom"
        (project / "quickstart").mkdir(parents=True)
        (project / "assets").mkdir()
        (project / "index.html").write_text(
            '<!doctype html><html lang="en"><head><title>Disposable landing page</title>'
            '<link rel="stylesheet" href="./assets/site.css"></head><body>'
            '<img src="./assets/mark.svg" alt="Disposable mark">'
            '<a href="./quickstart/">Quickstart</a>'
            '<a href="#workflow">Workflow</a><section id="workflow">'
            'PROVE, DESCRIBE, BUILD</section></body></html>', encoding="utf-8"
        )
        (project / "quickstart" / "index.html").write_text(
            '<!doctype html><html lang="en"><head><title>Disposable quickstart</title>'
            '<link rel="stylesheet" href="../assets/site.css"></head><body>'
            '<img src="../assets/mark.svg" alt="Disposable mark">'
            '<a href="../">Home</a><a href="../#workflow">Workflow</a>'
            '</body></html>', encoding="utf-8"
        )
        (project / "assets" / "site.css").write_text(
            "body { font-family: sans-serif; }\n", encoding="utf-8"
        )
        (project / "assets" / "mark.svg").write_text(
            '<svg xmlns="http://www.w3.org/2000/svg" width="8" height="8">'
            '<circle cx="4" cy="4" r="3"/></svg>', encoding="utf-8"
        )

        with HTTPServer(("127.0.0.1", 0), partial(Handler, directory=str(root))) as server:
            origin = f"http://127.0.0.1:{server.server_port}"
            server_thread = Thread(target=server.serve_forever)
            server_thread.start()
            try:
                def fetch(url):
                    nonlocal requests
                    requested = urlsplit(url)
                    assert f"{requested.scheme}://{requested.netloc}" == origin, url
                    assert requested.path.startswith("/atom/"), url
                    with urlopen(url, timeout=5) as response:
                        final = urlsplit(response.url)
                        assert f"{final.scheme}://{final.netloc}" == origin, response.url
                        assert final.path.startswith("/atom/"), response.url
                        assert response.status == 200, (url, response.status)
                        body = response.read().decode("utf-8")
                        print(f"GET {requested.path} -> {response.status} {final.path}")
                        requests += 1
                        return body, response.url

                for path in ("/atom/", "/atom/quickstart/"):
                    body, page_url = fetch(origin + path)
                    parser = References()
                    parser.feed(body)
                    assert parser.targets, path
                    for reference in parser.targets:
                        fetch(urljoin(page_url, reference))
                        references += 1

                fetch(origin + "/atom/quickstart")
                print(f"PASS: {references} declared local references and direct quickstart "
                      f"navigation; {requests} successful HTTP requests")
            finally:
                server.shutdown()
                server_thread.join(timeout=5)
                assert not server_thread.is_alive(), "Owned server thread did not stop"
        print("Cleanup: owned loopback server stopped and socket closed")
    assert not root.exists(), "Temporary fixture directory remains"
    print("Cleanup: temporary fixtures removed")
    print("Verdict: Confirmed (local project-prefix URL resolution only)")


if __name__ == "__main__":
    main()
