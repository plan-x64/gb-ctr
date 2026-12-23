# Conversion rules

How to turn the Typst chapters into the pages of this site. Every component has a working example in `_styleguide.md` or `_styleguide-wide.md`: copy its Markdown and change the content. This file is not part of the site.

**No content is added, corrected or dropped.** Carry over typos, `TODO` placeholders and empty stub chapters unchanged.

**Suspected bugs are marked, not fixed.** Put a `!!! suspect` box with a `{ #bug-N }` id next to the problem, mark code lines with `hl_lines` and table cells with the `suspect` class, and add a row to `appendix/suspected-bugs.md`. `mise run check` compares the two.

## Workflow

| Task | Command |
|---|---|
| Build | `mise run site` (or `uv run mkdocs build --strict`) |
| Live preview | `mise run serve` |
| Screenshots of some pages | `uv run --group qa python tools/shots.py cartridges/mbc1` |
| Layout lints of some pages | `uv run --group qa python tools/lint_layout.py cartridges/mbc1` |
| Side-by-side gallery | `uv run --group qa python tools/gallery.py`, then open `qa/gallery.html` |
| Count checks | `mise run check` (fails until all pages are converted) |

Screenshots and lints use the built `site/`, so build first. The gallery needs the PDF pages from `tools/qa_reference.py`.

A page is done when the strict build and its lints pass, and you have looked at its screenshots next to the PDF pages in all three configurations.

Remove the `<!-- stub -->` line and the sentence below it when you convert a page. Keep the front matter and the heading ids that are already there.

## Text

| Typst | Markdown |
|---|---|
| `#hex("FF04")` | `` `0xFF04` `` |
| `#bin("0101")` | `` `0b0101` `` |
| `#bit("1")`, `#bit[1]` | `` `1` `` |
| `#hex-range("A000", "BFFF")` | `` `0xA000-0xBFFF` `` |
| `*bold*`, `_italic_` | `**bold**`, `_italic_` |
| `$2^22$` | `2<sup>22</sup>` |
| `\<`, `\>` | plain `<`, `>` in Markdown; `&lt;`, `&gt;` in raw HTML |
| `\` at the end of a line | `<br>` |
| `#flag-update` | `★` |
| `@pandocs` | `[[Pan Docs]](../references.md#pandocs)` |
| `@undriven-bus` | `[Undriven bus values](../console/memory-buses.md#undriven-bus)` |
| `@example-clock-periods` | `[Example clock periods](#example-clock-periods)`, with the caption as link text |
| `@op:RLC_r[RLC r]`, `#link(<op:RLC_r>)[RLC r]` | `[RLC r](#op-RLC_r)`, with the page in front if it is another one |
| `#footnote[...] <bootrom>`, `#footnote(<bootrom>)` | one `[^bootrom]: ...` definition, `[^bootrom]` at each use |

- Type straight quotes; the build makes them curly, as Typst does.
- Raw HTML is not processed as Markdown: write `<code>0xFF04</code>`, `<strong>` and so on inside HTML tables. Markdown inside an HTML element needs the `markdown` attribute. For a caption use `<figcaption markdown="span">`.
- MkDocs does not check links in raw HTML, so put links in Markdown.

## Headings

- `== Chapter` becomes the page's only `#`, `===` becomes `##`, `====` becomes `###`. A Typst label becomes `{ #id }`.
- **Instruction set:** each `===` group is a page of its own, so the group title is the `#` and every instruction is a `##`: `## LD r, n: Load register (immediate) { #op-LD_r_n }`. `<op:X>` is written `#op-X`. The opcode tables link to these ids.
- Numbers such as "3.1" are dropped.

## Components

| PDF | On the site |
|---|---|
| `#caveat[...]`, `#speculation[...]`, `#warning[...]` | `!!! caveat`, `!!! speculation`, `!!! warning`, an empty line, then the text indented by four spaces |
| `#reg-figure` + `#reg-table` | `<figure class="reg">` with the caption **first**, then `<table class="reg">`. `unimpl-bit()` is `<td class="unimpl"></td>` |
| `#grid(columns: 2, ...)` with bold terms (bit lists, subsystems, legends) | definition list: term, then `:   text`. It becomes two aligned columns. Terms are bold already, so do not add `**` |
| `#figure(<drawing>)` | `<figure class="fig">` with an image and `<figcaption>` |
| `#figure(table(...))` | `<figure class="tbl">`, with the table in `<div class="scroll">` |
| `#figure(raw(read(...)))` | `<figure class="listing">` with a snippet include inside a `python` fence |
| Table without merged or filled cells | Markdown table |
| Table with merged cells | `<table class="ruled">` |
| MBC address bit mapping | `<table class="addrmap">` |
| Banking examples with coloured bits | `<table class="bits">` in `<div class="scroll left">`; spans `bank1`, `bank2`, `addr`, `pass`; one `<th>` and two `<td>` per row |
| Fetch/execute instruction list | `<table class="plain">` with cells `fx-inc`, `fx-ldh`, `fx-rst`, `fx-nop` |
| Boot ROM hashes | `<table class="ruled long">` |
| Memory map | `<table class="memmap">` with `<thead>` and `<tfoot>`; cells `gbc`, `unmapped`; `#detail[...]` is `<small>` |
| Opcode tables | `--8<-- "docs/_generated/opcode-table.html"` and `cb-opcode-table.html` |
| `#columns(2)` | `<div class="cols" markdown>` with one child element per column |
| Font Awesome joypad arrows | `↓ start`, `↑ select`, `← B`, `→ A` |

- Captions are numbered automatically per page and kind ("Figure 1", "Table 1", "Register 1", "Listing 1"). Do not type numbers.
- Give a figure an `id` when the text refers to it.
- Every image needs alt text that says what the figure shows, not only its caption.
- Pages with full-width tables (opcode tables, memory map) hide `navigation` and `toc` in their front matter; the page with the address space bars hides `toc`. Text keeps its normal line length there.

## Instruction entries

In this order: heading, prose, bit visualization if there is one, `<div class="facts" markdown>` with Opcode, Duration, Length and Flags, then the tabs "Simple" and "Detailed" with diagram and pseudocode. Conditional instructions show the `cc=true` diagram above the `cc=false` one in both tabs, each under a `{ .cc }` line. Use exactly these two tab names: tabs with the same name switch together.

Diagrams in entries have alt text but no caption, as in the PDF, and start at the left edge so that they line up with each other.

## Figures

Figures are still drawn by Typst. `tools/gen.py` renders them before every build; the SVGs are not committed.

```typst
// px-per-pt: 1.8
#import "/lib/figure.typ": *
#show: figure-page

#fig("oam-dma-timing", { ... the drawing from the chapter ... })
```

- `figures/peripherals/dma.typ` with `#fig("oam-dma-timing", ...)` becomes `assets/figures/peripherals/oam-dma-timing.svg`. Files directly in `figures/` get a directory of their own: `assets/figures/instruction-timing/LD_r_n-simple.svg`.
- A file may hold any number of `#fig`. Ids must differ in more than upper and lower case.
- Copy drawings unchanged from the chapter. `common.typ` and `timing.typ` are already imported.
- Instruction diagrams come from `figures/instructions.toml`. Labels are Typst markup and `"U"` is the unknown marker. Conditional instructions have `cc_true` and `cc_false` sub-tables and give `<id>-simple-true.svg`, `<id>-simple-false.svg` and the same for `detailed`.

### Scale

An SVG is displayed at exactly the size given by its file's `px-per-pt`, never stretched or shrunk. If it is wider than the column it scrolls. Do not set a width on these images.

| Family | Text in the PDF | px per pt | Text on the site |
|---|---|---|---|
| Instruction timing, fetch/execute overlap, OAM DMA | 5.5 and 11 pt | 1.8 | 9.9 and 19.8 px |
| Clock diagrams | 10 and 20 pt | 1.0 | 10 and 20 px |
| External bus | 6.5 and 13 pt | 1.5 | 9.75 and 19.5 px |
| SM83 block diagram | 7.5 and 8.5 pt | 1.6 | 12 and 13.6 px |
| Bit visualizations | 9 pt | 1.6 | 14.4 px |
| Address space bars | 6 pt | 1.6 | 9.6 px |

The layout lint accepts 9.5 to 20 px. The range has to span a factor of two because the event labels in timing diagrams are half the size of the lane labels, and the drawings must stay identical to the PDF. Each family uses the scale that brings its smallest text to about 10 px without its largest passing 20 px. Diagrams of the same family always share one scale.

At 1.8, instruction diagrams with up to five M-cycle cells fit the 688 px text column at a window width of 1280 px. Longer ones scroll.

- Write "pseudo-code" in captions as `<span class="nobr">pseudo-code</span>`, so that it does not break at the hyphen on phones.
