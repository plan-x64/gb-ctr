"""Shared parts of the QA tools: serve site/, open pages in Chromium, list pages."""
import argparse
import functools
import json
import re
import threading
from contextlib import contextmanager
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
QA = ROOT / "qa"
SHOTS = QA / "shots"

CONFIGS = {
    "desktop-light": dict(viewport={"width": 1280, "height": 900}, color_scheme="light"),
    "desktop-dark": dict(viewport={"width": 1280, "height": 900}, color_scheme="dark"),
    "mobile": dict(viewport={"width": 390, "height": 844}, color_scheme="light",
                   device_scale_factor=2, is_mobile=True, has_touch=True),
}


def all_pages() -> list[str]:
    """URL paths of all built pages, e.g. "cartridges/mbc1/"; the home page is ""."""
    if not (SITE / "index.html").exists():
        raise SystemExit("site/ is missing: run `uv run mkdocs build --strict` first")
    return sorted(p.parent.relative_to(SITE).as_posix().replace(".", "", 1) + "/" if p.parent != SITE else ""
                  for p in SITE.rglob("index.html"))


def page_name(url: str) -> str:
    return url.strip("/").replace("/", "--") or "index"


def page_arguments(description: str) -> tuple[argparse.ArgumentParser, callable]:
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("pages", nargs="*", metavar="PAGE",
                        help="regular expressions matched against URL paths such as cartridges/mbc1/ (default: all)")

    def select(patterns: list[str]) -> list[str]:
        pages = [p for p in all_pages() if not patterns or any(re.search(x, p or "index") for x in patterns)]
        if not pages:
            raise SystemExit("no page matches")
        return pages
    return parser, select


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


@contextmanager
def serve():
    server = ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(QuietHandler, directory=str(SITE)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        yield f"http://127.0.0.1:{server.server_port}/"
    finally:
        server.shutdown()


@contextmanager
def chromium():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        try:
            yield browser
        finally:
            browser.close()


def open_page(page, url: str) -> None:
    page.goto(url, wait_until="networkidle")
    page.evaluate("document.fonts.ready")


def tab_states(page) -> int:
    """Largest number of tabs in any tab set of the page, at least 1."""
    return page.evaluate("Math.max(1, ...[...document.querySelectorAll('.tabbed-set')]"
                         ".map(s => s.querySelectorAll(':scope > input').length))")


def select_tab(page, index: int) -> None:
    page.evaluate("""index => document.querySelectorAll('.tabbed-set').forEach(set => {
        set.querySelectorAll(':scope > input')[index]?.click() })""", index)
    page.wait_for_timeout(400)  # the tab underline slides


def write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=1) + "\n")
