"""Keep approved screenshots and compare later runs with them.

  uv run --group qa python tools/baseline.py approve PAGE...   copy current screenshots to qa/approved/
  uv run --group qa python tools/baseline.py diff [PAGE...]    list pages that changed (exit 1 if any)

PAGE is a regular expression matched against URL paths. Changed areas are marked in qa/diff/.
"""
import argparse
import re
import shutil
import sys

from PIL import Image, ImageChops

from qa_site import CONFIGS, QA, SHOTS, all_pages, page_name

APPROVED = QA / "approved"
DIFF = QA / "diff"
TOLERANCE = 8  # per colour channel, for antialiasing noise
BANNER = {"desktop-light": 33, "desktop-dark": 33, "mobile": 66}  # rows with the revision number
FOOTER = {"desktop-light": 70, "desktop-dark": 70, "mobile": 250}


def shots(root, pages):
    for config in CONFIGS:
        for url in pages:
            name = page_name(url)
            yield from ((config, p) for p in sorted((root / config).glob("*.png")) if p.stem.split("@")[0] == name)


def compare(config, old_path, new_path):
    """Return a description of the change, or None. The revision in banner and footer is ignored."""
    old, new = (Image.open(p).convert("RGB") for p in (old_path, new_path))
    if old.size != new.size:
        return f"size {old.width}x{old.height} -> {new.width}x{new.height}"
    area = (0, BANNER[config], new.width, new.height - FOOTER[config])
    mask = ImageChops.difference(old.crop(area), new.crop(area)).convert("L").point(lambda v: 255 * (v > TOLERANCE))
    if not (box := mask.getbbox()):
        return None
    marked = new.copy()
    marked.paste((255, 0, 200), (0, area[1]), mask)
    target = DIFF / config / new_path.name
    target.parent.mkdir(parents=True, exist_ok=True)
    marked.save(target)
    return f"differs between y={box[1] + area[1]} and y={box[3] + area[1]}"


def main() -> int:
    parser = argparse.ArgumentParser(description="Approve screenshots or compare with approved ones")
    parser.add_argument("action", choices=["approve", "diff"])
    parser.add_argument("pages", nargs="*")
    args = parser.parse_args()
    if args.action == "approve" and not args.pages:
        parser.error("name the pages to approve")
    pages = [p for p in all_pages() if not args.pages or any(re.search(x, p or "index") for x in args.pages)]

    if args.action == "approve":
        count = 0
        for config, path in shots(SHOTS, pages):
            target = APPROVED / config / path.name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, target)
            count += 1
        print(f"approved {count} screenshots")
        return 0 if count else 1

    shutil.rmtree(DIFF, ignore_errors=True)
    changed = checked = 0
    for config, old in shots(APPROVED, pages):
        new = SHOTS / config / old.name
        checked += 1
        problem = compare(config, old, new) if new.exists() else "no current screenshot"
        if problem:
            changed += 1
            print(f"{config}/{old.name}: {problem}")
    print(f"{changed} of {checked} approved screenshots changed")
    return 1 if changed else 0


if __name__ == "__main__":
    sys.exit(main())
