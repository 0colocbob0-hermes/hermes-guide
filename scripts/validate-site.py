"""Contrôles rapides du site statique généré par MkDocs."""

from __future__ import annotations

import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse


ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
BASE_PATH = "/hermes-guide/"
EXPECTED_PAGES = ["index.html", *[f"{number:02d}-" for number in range(1, 22)]]


class LinkCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for name, value in attrs:
            if name in {"href", "src"} and value:
                self.links.append(value)


def resolve_local_link(page: Path, value: str) -> Path | None:
    parsed = urlparse(value)
    if parsed.scheme or parsed.netloc or value.startswith("//"):
        return None
    path = unquote(parsed.path)
    if parsed.fragment and not path:
        return None
    if path.startswith(BASE_PATH):
        path = path[len(BASE_PATH) :]
    if not path:
        return (SITE / "index.html").resolve()
    candidate = SITE / path.lstrip("/") if path.startswith("/") else page.parent / path
    if candidate.is_dir() or not candidate.suffix:
        candidate /= "index.html"
    return candidate.resolve()


def main() -> int:
    if not SITE.is_dir():
        print("ERROR: site/ n'existe pas; lancer mkdocs build auparavant.")
        return 1

    missing_pages = []
    for prefix in EXPECTED_PAGES[1:]:
        if not any(path.name == "index.html" and path.parent.name.startswith(prefix) for path in SITE.rglob("index.html")):
            missing_pages.append(prefix)
    if not (SITE / "index.html").is_file():
        missing_pages.insert(0, "index.html")

    broken: list[tuple[Path, str]] = []
    for page in SITE.rglob("*.html"):
        parser = LinkCollector()
        parser.feed(page.read_text(encoding="utf-8"))
        for link in parser.links:
            target = resolve_local_link(page, link)
            if target is not None and not target.is_file():
                broken.append((page.relative_to(SITE), link))

    if missing_pages or broken:
        for item in missing_pages:
            print(f"MISSING PAGE: {item}")
        for page, link in broken:
            print(f"BROKEN LINK: {page} -> {link}")
        return 1

    print(f"OK: {len(list(SITE.rglob('*.html')))} HTML files; no broken local links.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
