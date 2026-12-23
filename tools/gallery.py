"""Build qa/gallery.html: PDF pages next to site screenshots, then every element.

  uv run --group qa python tools/gallery.py

Uses what qa_reference.py and shots.py have written; open the result in a browser.
"""
import html
import json
import re
import sys

from qa_site import CONFIGS, QA, SHOTS, SITE, all_pages, page_name

INSTRUCTION_SET = "cpu/instruction-set/"
# PDF pages of site pages that are not a whole PDF chapter.
PARTS = {
    "": [1],
    "how-to-read/": [3, 4],
    "_styleguide/": [3, 4, 12, 14, 18, 20, 23, 72, 116, 137, 138, 140, 141, 150, 151, 153, 176, 178],
    "_styleguide-wide/": [146, 169, 170, 172, 174],
}
GROUPS = {  # first PDF heading of each instruction set page, in order
    "8-bit-loads": "8-bit load instructions", "16-bit-loads": "16-bit load instructions",
    "8-bit-arithmetic": "8-bit arithmetic and logical instructions",
    "16-bit-arithmetic": "16-bit arithmetic instructions",
    "rotate-shift-bit": "Rotate, shift, and bit operation instructions",
    "control-flow": "Control flow instructions", "misc": "Miscellaneous instructions",
}


def key(title: str) -> str:
    """Title without its number ("3", "7.2", "IV", "A") and punctuation."""
    return re.sub(r"\W+", "", re.sub(r"^([\d.]+|[IVX]+|[A-D]) +", "", title)).lower()


def group_pages() -> dict[str, list[int]]:
    from pypdf import PdfReader
    reader = PdfReader(QA / "reference" / "gbctr.pdf")
    starts = {}

    def walk(items):
        for item in items:
            if isinstance(item, list):
                walk(item)
            else:
                for name, title in GROUPS.items():
                    if key(item.title) == key(title):
                        starts[name] = reader.get_destination_page_number(item) + 1
    walk(reader.outline)
    missing = GROUPS.keys() - starts.keys()
    if missing:
        raise SystemExit(f"PDF outline has no heading for: {', '.join(missing)}")
    order = [starts[n] for n in GROUPS]
    end = next(c["last"] for c in chapters() if key(c["title"]) == key("Sharp SM83 instruction set"))
    # The next group starts on the page after a page break, so ranges do not overlap.
    return {n: list(range(s, max(s, e - 1) + 1)) for n, s, e in zip(GROUPS, order, order[1:] + [end + 1])}


def chapters() -> list[dict]:
    return json.loads((QA / "reference" / "pages.json").read_text())["chapters"]


def reference_pages(url: str, groups: dict[str, list[int]]) -> list[int]:
    if url in PARTS:
        return sorted(set(PARTS[url]))
    if url.startswith(INSTRUCTION_SET):
        name = url.removeprefix(INSTRUCTION_SET).strip("/")
        return groups[name] if name else list(range(min(p[0] for p in groups.values()) - 1, min(p[0] for p in groups.values())))
    title = re.search(r"<h1[^>]*>(.*?)(?:<a class=\"headerlink|</h1>)", (SITE / url / "index.html").read_text(), re.S)
    wanted = key(html.unescape(re.sub(r"<[^>]+>", "", title[1])))
    for chapter in chapters():
        if key(chapter["title"]) == wanted:
            return list(range(chapter["first"], chapter["last"] + 1))
    return []


def img(path: str, caption: str) -> str:
    return (f'<figure><a href="{path}"><img loading="lazy" src="{path}" alt=""></a>'
            f"<figcaption>{html.escape(caption)}</figcaption></figure>")


def section(url: str, groups) -> str:
    name = page_name(url)
    pdf = "".join(img(f"reference/p{n:03}.png", f"PDF page {n}") for n in reference_pages(url, groups))
    site = "".join(
        f'<div class="{config}">' + "".join(
            img(p.relative_to(QA).as_posix(), f"{config}{' ' + p.stem.split('@')[1] if '@' in p.stem else ''}")
            for p in [SHOTS / config / f"{name}.png", *sorted((SHOTS / config).glob(f"{name}@tab*.png"))] if p.exists())
        + "</div>" for config in CONFIGS)
    elements = "".join(img(p.relative_to(QA).as_posix(), p.stem)
                       for p in sorted((SHOTS / "elements" / name).glob("*.png")))
    return (f'<section id="{name}"><h2>/{url}</h2>'
            f'<div class="pair"><div class="pdf">{pdf or "<p>No PDF counterpart</p>"}</div>'
            f'<div class="site">{site}</div></div>'
            f"<details><summary>Every element ({elements.count('<figure>')})</summary>"
            f'<div class="elements">{elements}</div></details></section>')


STYLE = """
body { font: 15px/1.5 system-ui, sans-serif; margin: 0; background: #e9ebee; color: #222; }
nav { position: sticky; top: 0; background: #22384d; padding: .5rem 1rem; display: flex; flex-wrap: wrap; gap: .1rem .9rem; z-index: 1; }
nav a { color: #cfe3f5; font-size: 13px; }
section { padding: 1rem; scroll-margin-top: 6rem; }
.pair { display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; }
.pair > div { height: 85vh; overflow: auto; background: #fff; border: 1px solid #aaa; padding: .5rem; }
.site { display: flex; gap: .8rem; } .site > div { flex: 0 0 100%; } .site > .mobile { flex-basis: 390px; }
figure { margin: 0 0 1rem; } img { max-width: 100%; border: 1px solid #ccc; } figcaption { font-size: 12px; color: #555; }
.elements { display: grid; grid-template-columns: repeat(auto-fill, minmax(420px, 1fr)); gap: 1rem; align-items: start; }
summary { cursor: pointer; margin: 1rem 0; font-weight: 600; }
"""


def main() -> int:
    groups = group_pages()
    pages = [p for p in all_pages() if any((SHOTS / c / f"{page_name(p)}.png").exists() for c in CONFIGS)]
    if not pages:
        raise SystemExit("no screenshots: run tools/shots.py first")
    links = "".join(f'<a href="#{page_name(p)}">/{p}</a>' for p in pages)
    (QA / "gallery.html").write_text(
        f'<!doctype html><html lang="en"><meta charset="utf-8"><title>gb-ctr review gallery</title>'
        f"<style>{STYLE}</style><nav>{links}</nav>{''.join(section(p, groups) for p in pages)}</html>\n")
    unmatched = [p for p in pages if not reference_pages(p, groups)]
    print(f"{QA / 'gallery.html'}: {len(pages)} pages" + (f"; without PDF pages: {unmatched}" if unmatched else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
