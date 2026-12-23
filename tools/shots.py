"""Screenshot the built site into qa/shots/.

  uv run --group qa python tools/shots.py [PAGE...]

qa/shots/<config>/<page>.png            full pages; "@tab2" shows the second tab of every tab set
qa/shots/elements/<page>/NN-<kind>-<config>.png   every figure, table, admonition, list and tab set
"""
import shutil
import sys

from qa_site import CONFIGS, SHOTS, chromium, open_page, page_arguments, page_name, select_tab, serve, tab_states

ELEMENTS = {
    "register": "figure.reg",
    "table": "figure.tbl, .md-content table:not(figure table)",
    "figure": "figure.fig:not(figure figure)",
    "listing": "figure.listing",
    "admonition": ".admonition",
    "tabs": ".tabbed-set",
    "terms": ".md-content dl:not(.admonition dl)",
}


def shoot(browser, base: str, pages: list[str]) -> int:
    count = 0
    for config, options in CONFIGS.items():
        context = browser.new_context(**options)
        page = context.new_page()
        for url in pages:
            name = page_name(url)
            open_page(page, base + url)
            for tab in range(tab_states(page)):
                select_tab(page, tab)
                path = SHOTS / config / f"{name}{f'@tab{tab + 1}' if tab else ''}.png"
                path.parent.mkdir(parents=True, exist_ok=True)
                page.screenshot(path=path, full_page=True)
                count += 1
            count += shoot_elements(page, name, config)
        context.close()
    return count


def shoot_elements(page, name: str, config: str) -> int:
    # Number elements in document order, the same way in every configuration.
    kinds = page.evaluate("""selectors => {
        const kind = el => Object.entries(selectors).find(([, s]) => el.matches(s))?.[0];
        return [...document.querySelectorAll(Object.values(selectors).join(','))].map((el, i) => {
            el.dataset.shot = i; return kind(el) })
    }""", ELEMENTS)
    folder = SHOTS / "elements" / name
    folder.mkdir(parents=True, exist_ok=True)
    count = 0
    for index, kind in enumerate(kinds):
        element = page.locator(f'[data-shot="{index}"]')
        if not element.is_visible():
            continue
        for tab in range(element.locator(":scope > input").count() if kind == "tabs" else 1):
            if kind == "tabs":
                select_tab(page, tab)
            suffix = f"@tab{tab + 1}" if tab else ""
            element.screenshot(path=folder / f"{index + 1:03}-{kind}{suffix}-{config}.png")
            count += 1
    return count


def main() -> int:
    parser, select = page_arguments("Screenshot the built site")
    pages = select(parser.parse_args().pages)
    for url in pages:
        shutil.rmtree(SHOTS / "elements" / page_name(url), ignore_errors=True)
        for config in CONFIGS:
            for old in [SHOTS / config / f"{page_name(url)}.png", *(SHOTS / config).glob(f"{page_name(url)}@tab*.png")]:
                old.unlink(missing_ok=True)
    with serve() as base, chromium() as browser:
        count = shoot(browser, base, pages)
    print(f"{count} screenshots of {len(pages)} pages in {SHOTS}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
