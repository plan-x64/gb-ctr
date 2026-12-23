"""Generate the figures and opcode tables used by the site.

  uv run python tools/gen.py            render what changed
  uv run python tools/gen.py --force    render everything
  uv run python tools/gen.py --check    count and completeness checks (exit 1 on failure)

MkDocs runs generate() before every build through hooks.py.

Figures: every #fig("id") in figures/<dir>/x.typ becomes
docs/assets/figures/<dir>/<id>.svg; files directly in figures/ use their own
name as the directory. The "// px-per-pt: N" line of a file sets the size the
SVG is displayed at: gen.py writes it into the SVG as pixel width and height.
"""
import argparse
import hashlib
import html
import json
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from collections import Counter
from functools import cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIGURES = ROOT / "figures"
DOCS = ROOT / "docs"
OUT = DOCS / "assets" / "figures"
GENERATED = DOCS / "_generated"
MANIFEST = GENERATED / "figures.json"

# Page that documents each kind of opcode, relative to docs/.
KIND_PAGES = {
    "load_8b": "cpu/instruction-set/8-bit-loads.md",
    "load_16b": "cpu/instruction-set/16-bit-loads.md",
    "alu_8b": "cpu/instruction-set/8-bit-arithmetic.md",
    "alu_16b": "cpu/instruction-set/16-bit-arithmetic.md",
    "rotate_shift_bit": "cpu/instruction-set/rotate-shift-bit.md",
    "control": "cpu/instruction-set/control-flow.md",
    "misc": "cpu/instruction-set/misc.md",
    "undefined": "cpu/instruction-set/index.md",
}


class GenError(Exception):
    pass


# --- figures ---------------------------------------------------------------

@cache
def typst() -> list[str]:
    if path := shutil.which("typst"):
        return [path]
    if shutil.which("mise"):
        return ["mise", "exec", "--", "typst"]
    raise GenError("typst not found: install mise and run `mise install`")


def run_typst(command: str, *args: str) -> str:
    result = subprocess.run(
        [*typst(), command, "--root", str(FIGURES), "--ignore-system-fonts",
         "--font-path", str(FIGURES / "fonts"), *args],
        cwd=ROOT, capture_output=True, text=True)
    if result.returncode:
        raise GenError(f"typst {command} failed\n{result.stderr}")
    return result.stdout


def figure_sources() -> list[Path]:
    return sorted(p for p in FIGURES.rglob("*.typ") if p.relative_to(FIGURES).parts[0] != "lib")


def input_hash(source: Path) -> str:
    inputs = [Path(__file__), source, *sorted((FIGURES / "lib").glob("*.typ"))]
    if "toml(" in source.read_text():
        inputs += sorted(FIGURES.glob("*.toml"))
    digest = hashlib.sha256()
    for path in inputs:
        digest.update(path.read_bytes())
    return digest.hexdigest()


def out_dir(source: Path) -> Path:
    rel = source.relative_to(FIGURES)
    return OUT / (rel.parent if len(rel.parts) > 1 else rel.stem)


def render(source: Path) -> list[str]:
    """Render one figure file and return its outputs, relative to OUT."""
    rel = source.relative_to(ROOT)
    match = re.match(r"// px-per-pt: ([\d.]+)\n", source.read_text())
    if not match:
        raise GenError(f"{rel}: the first line must be '// px-per-pt: <number>'")
    scale = float(match[1])
    info = json.loads(run_typst(
        "eval", "--in", str(source), "--input", "measure=true",
        "(ids: query(<fig>).map(m => m.value),"
        " sizes: query(<text-size>).map(m => (m.location().page(), m.value)))"))
    ids = info["ids"]
    if not ids:
        raise GenError(f"{rel}: contains no #fig(...)")
    # Compare case-insensitively: macOS and Windows would overwrite one file with the other.
    if twice := [i for i, n in Counter(i.lower() for i in ids).items() if n > 1]:
        raise GenError(f"{rel}: duplicate figure ids: {', '.join(twice)}")

    target = out_dir(source)
    target.mkdir(parents=True, exist_ok=True)
    outputs = []
    with tempfile.TemporaryDirectory() as tmp:
        run_typst("compile", str(source), f"{tmp}/{{0p}}.svg")
        pages = sorted(Path(tmp).glob("*.svg"), key=lambda p: int(p.stem))
        if len(pages) != len(ids):
            raise GenError(f"{rel}: {len(ids)} figure ids but {len(pages)} pages; "
                           "a figure spilled over or content sits outside #fig")
        for number, (figure_id, page) in enumerate(zip(ids, pages), 1):
            sizes = [pt for where, pt in info["sizes"] if where == number]
            path = target / f"{figure_id}.svg"
            path.write_text(display_size(page.read_text(), scale, sizes))
            outputs.append(str(path.relative_to(OUT)))
    return outputs


def display_size(svg: str, scale: float, sizes: list[float]) -> str:
    """Set the pixel size of an SVG, and record scale and text range for the layout lint."""
    def fix(match: re.Match) -> str:
        width, height = (float(v) * scale for v in match.groups())
        text = f' data-text-px="{min(sizes) * scale:.2f} {max(sizes) * scale:.2f}"' if sizes else ""
        return f'width="{width:.2f}" height="{height:.2f}" data-px-per-pt="{scale}"{text}'
    result, count = re.subn(r'width="([\d.]+)pt" height="([\d.]+)pt"', fix, svg, count=1)
    if count != 1:
        raise GenError("unexpected SVG root element; did the Typst version change?")
    return result


def generate_figures(force: bool = False) -> None:
    old = json.loads(MANIFEST.read_text()) if MANIFEST.exists() else {}
    new = {}
    for source in figure_sources():
        key = str(source.relative_to(FIGURES))
        digest = input_hash(source)
        entry = old.get(key)
        if force or not entry or entry["hash"] != digest \
                or not all((OUT / f).exists() for f in entry["outputs"]):
            entry = {"hash": digest, "outputs": render(source)}
            print(f"gen: {key}: {len(entry['outputs'])} figure(s)")
        new[key] = entry
    owners = Counter(f.lower() for e in new.values() for f in e["outputs"])
    if clash := [f for f, n in owners.items() if n > 1]:
        raise GenError(f"written by more than one figure file: {', '.join(clash)}")
    keep = {f for e in new.values() for f in e["outputs"]}
    for path in OUT.rglob("*.svg"):
        if str(path.relative_to(OUT)) not in keep:
            path.unlink()
    write(MANIFEST, json.dumps(new, indent=1) + "\n")


def write(path: Path, text: str) -> None:
    """Write only when the content changed, so `mkdocs serve` does not loop."""
    if not path.exists() or path.read_text() != text:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)


# --- opcode tables ---------------------------------------------------------

@cache
def opcodes() -> dict:
    return tomllib.loads((ROOT / "opcodes.toml").read_text())


def content_pages() -> list[Path]:
    """Markdown pages of the site, without the style guide and other helper files."""
    return sorted(p for p in DOCS.rglob("*.md")
                  if not any(part.startswith("_") for part in p.relative_to(DOCS).parts)
                  and p.name != "CONVERSION.md")


def heading_targets() -> tuple[dict[str, str], list[str]]:
    """Map op category -> "page.md#op-category", plus ids defined more than once."""
    targets, twice = {}, []
    for page in content_pages():
        for category in re.findall(r"^#{2,6} .*\{[^}]*#op-(\w+)[^}]*\}\s*$", page.read_text(), re.M):
            if category in targets:
                twice.append(category)
            targets[category] = f"{page.relative_to(DOCS)}#op-{category}"
    return targets, twice


def missing_targets() -> list[str]:
    targets, _ = heading_targets()
    return [c for c in opcodes()["categories"] if c not in targets]


def resolve_op(category: str, targets: dict[str, str]) -> str:
    """Link target of a category; falls back to its page while the heading is missing."""
    return targets.get(category) or KIND_PAGES[opcodes()["categories"][category]["kind"]]


def opcode_table(ops: list[dict], rows=range(16), cols=range(16), css="opcodes") -> str:
    """Links are written as href="op:CATEGORY"; hooks.py turns them into relative URLs."""
    categories = opcodes()["categories"]
    lines = ['<div class="scroll" data-search-exclude>', f'<table class="{css}">', "<thead>",
             "<tr><td></td>" + "".join(f'<th scope="col">x{x:x}</th>' for x in cols) + "</tr>",
             "</thead>", "<tbody>"]
    for y in rows:
        cells = []
        for x in cols:
            op = ops[y * 16 + x]
            kind = categories[op["category"]]["kind"]
            cells.append(f'<td class="op-{kind}"><a href="op:{op["category"]}">'
                         f'{html.escape(op["mnemonic"])}</a></td>')
        lines.append(f'<tr><th scope="row">{y:x}x</th>' + "".join(cells) + "</tr>")
    return "\n".join([*lines, "</tbody>", "</table>", "</div>", ""])


def generate_tables() -> None:
    data = opcodes()
    write(GENERATED / "opcode-table.html", opcode_table(data["opcodes"]))
    write(GENERATED / "cb-opcode-table.html", opcode_table(data["cb_opcodes"]))
    write(GENERATED / "opcode-table-excerpt.html",  # style guide only
          opcode_table(data["opcodes"], rows=(0, 1, 2, 3, 12, 13), cols=range(8), css="opcodes excerpt"))


def generate(force: bool = False) -> None:
    opcodes.cache_clear()
    generate_figures(force)
    generate_tables()
    if missing := missing_targets():
        # Printed, not logged: a logged warning would fail `mkdocs build --strict`.
        print(f"gen: WARNING: {len(missing)} of {len(opcodes()['categories'])} opcode categories have "
              "no { #op-<category> } heading yet; their table cells link to the page only "
              "(tools/gen.py --check fails on this)", file=sys.stderr)


# --- checks ----------------------------------------------------------------

LEFTOVERS = re.compile(r"#(?:hex|bin|bit|hex-range|figure|table|grid|instruction|caveat|warning|speculation)\b[(\[]"
                       r"|table\.cell|@op:|#v\(|#link\(")


def plain(text: str) -> str:
    """Caption text without markup, for comparing Markdown and HTML with the PDF."""
    text = re.sub(r"\[+([^\[\]]+)\]+\([^)]*\)", "", text)  # citation or link
    text = html.unescape(re.sub(r"<[^>]+>", "", text))
    return re.sub(r"\s+", " ", re.sub(r"[`*_]", "", text)).strip()


def check() -> int:
    failures = 0

    def report(name: str, ok: bool, detail: str) -> None:
        nonlocal failures
        failures += not ok
        print(f"{'ok  ' if ok else 'FAIL'} {name}: {detail}")

    pages = {str(p.relative_to(DOCS)): p.read_text() for p in content_pages()}
    text = "\n".join(pages.values())

    stubs = [name for name, body in pages.items() if "<!-- stub -->" in body]
    report("unconverted pages", not stubs, f"{len(stubs)} left {stubs[:4] if stubs else ''}")

    targets, twice = heading_targets()
    # 101 instructions plus CB, undefined, HALT and STOP, which are bare headings in the PDF.
    report("op- headings", len(targets) == 105 and not twice, f"{len(targets)} of 105, duplicates: {twice or 'none'}")
    missing = missing_targets()
    report("opcode table targets", not missing, f"{len(missing)} categories without a heading {missing[:5] or ''}")
    cells = sum((GENERATED / f).read_text().count('href="op:') for f in ("opcode-table.html", "cb-opcode-table.html"))
    report("opcode table cells", cells == 512, f"{cells} of 512")

    timing = len(list((OUT / "instruction-timing").glob("*.svg")))
    report("instruction timing SVGs", timing == 210, f"{timing} of 210")
    unused = [str(p.relative_to(OUT)) for p in OUT.rglob("*.svg")
              if f"assets/figures/{p.relative_to(OUT)}" not in text]
    report("figures used", not unused, f"{len(unused)} not embedded in any page {unused[:3] or ''}")
    registers = len(re.findall(r'<table class="reg"', text))
    report("register tables", registers == 22, f"{registers} of 22")
    admonitions = len(re.findall(r"^ *!!! (?:caveat|speculation|warning)\b", text, re.M))
    report("admonitions", admonitions == 20, f"{admonitions} of 20")

    marked = sorted(re.findall(r"\{ #bug-(\d+) \}", text), key=int)
    listed = re.findall(r"^\| \[Bug (\d+)\]", text, re.M)
    report("suspected bugs", marked == listed, f"{len(marked)} marked on pages, {len(listed)} in the appendix")

    expected = Counter(plain(c["caption"]) for c in json.loads((ROOT / "tools" / "captions.json").read_text()))
    found = Counter(plain(c) for c in re.findall(r"<figcaption[^>]*>(.*?)</figcaption>", text, re.S))
    lost = list((expected - found).elements())
    report("captions", not lost, f"{len(lost)} of {expected.total()} PDF captions missing {lost[:3] or ''}")

    leftovers = [f"{name}: {m[0]}" for name, body in pages.items() for m in LEFTOVERS.finditer(body)]
    report("leftover Typst syntax", not leftovers, f"{len(leftovers)} {leftovers[:5] or ''}")
    return failures


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate figures and opcode tables")
    parser.add_argument("--force", action="store_true", help="render every figure again")
    parser.add_argument("--check", action="store_true", help="run the count checks")
    args = parser.parse_args()
    try:
        generate(args.force)
    except GenError as error:
        print(f"gen: {error}", file=sys.stderr)
        return 1
    return 1 if args.check and check() else 0


if __name__ == "__main__":
    sys.exit(main())
