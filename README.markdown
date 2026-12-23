# GB: Complete Technical Reference

_An incomplete document trying to one day be a complete reference about Game Boy consoles_

<img src="docs/assets/images/gbctr.svg" width="500">

## Reading the document

The document is a website built with [MkDocs](https://www.mkdocs.org/) from the Markdown files in `docs/`. Install [mise](https://mise.jdx.dev/), then run:

```
mise install
mise run serve
```

and open <http://127.0.0.1:8000/>. `mise run site` writes the finished website to `site/`.

The earlier PDF edition, which is no longer built from this repository, is [here](https://gekkio.fi/files/gb-docs/gbctr.pdf).

## Editing

- Pages are in `docs/`. The rules for writing them are in [`docs/CONVERSION.md`](docs/CONVERSION.md).
- Diagrams are drawn with [Typst](https://typst.app/) in `figures/`, and the opcode tables come from `opcodes.toml`. Both are generated on every build.
- `mise run check` checks that the content is complete. `mise run lint` checks the layout of the built site, and needs a browser: `uv run --group qa playwright install --only-shell chromium`.

Game Boy is a trademark of Nintendo Co., Ltd. This document is not affiliated with or endorsed by Nintendo Co., Ltd. and is provided for educational purposes only.
