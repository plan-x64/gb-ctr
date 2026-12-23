"""Build the reference PDF from the Typst sources and export one PNG per page.

Writes qa/reference/gbctr.pdf, qa/reference/pNNN.png and qa/reference/pages.json
(chapter title -> first/last PDF page). Needs Font Awesome in qa/fonts.
"""
import json
import subprocess
import sys
from pathlib import Path

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parent.parent
REF = ROOT / "qa" / "reference"
TYPST = ["typst", "compile", "--ignore-system-fonts",
         "--font-path", str(ROOT / "figures" / "fonts"),
         "--font-path", str(ROOT / "qa" / "fonts"),
         "--input", "draft=false", "--input", "revision=reference"]


def main() -> int:
    REF.mkdir(parents=True, exist_ok=True)
    src = str(ROOT / "gbctr.typ")
    subprocess.run([*TYPST, src, str(REF / "gbctr.pdf")], check=True)
    subprocess.run([*TYPST, src, str(REF / "p{0p}.png")], check=True)

    reader = PdfReader(REF / "gbctr.pdf")
    total = len(reader.pages)
    chapters = []

    def walk(items, depth):
        for item in items:
            if isinstance(item, list):
                walk(item, depth + 1)
            else:
                page = reader.get_destination_page_number(item) + 1
                if depth <= 1:
                    chapters.append({"title": item.title, "depth": depth, "first": page})

    walk(reader.outline, 0)
    for cur, nxt in zip(chapters, chapters[1:] + [{"first": total + 1}]):
        cur["last"] = max(cur["first"], nxt["first"] - 1)
    (REF / "pages.json").write_text(json.dumps({"total": total, "chapters": chapters}, indent=1))
    print(f"{total} pages, {len(chapters)} outline entries")
    return 0


if __name__ == "__main__":
    sys.exit(main())
