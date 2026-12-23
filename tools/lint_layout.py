"""Check the layout of the built site in Chromium. Exits with 1 when anything fails.

  uv run --group qa python tools/lint_layout.py [PAGE...]

Every page is checked in desktop light, desktop dark and mobile, once per tab.
"""
import sys
from collections import Counter

from qa_site import CONFIGS, chromium, open_page, page_arguments, select_tab, serve, tab_states

# Figure text in px. Event labels in timing diagrams are half the size of the lane
# labels, so the range has to span a factor of two; see docs/CONVERSION.md.
TEXT_PX = (9.5, 20)
MIN_CONTRAST = 4.5
LINE_CHARS = (60, 100)  # characters per line of body text on desktop
PER_RULE = 5  # problems printed per rule and page

LAYOUT = r"""
async ({TEXT_PX, MIN_CONTRAST, LINE_CHARS, desktop}) => {
  const problems = [];
  const add = (rule, el, detail) => problems.push(`${rule}: ${describe(el)}${detail}`);
  const describe = el => {
    if (!el) return '';
    const holder = el.closest('figure, .admonition, .tabbed-set, table') || el;
    const text = (holder.querySelector('figcaption, .admonition-title') || el).textContent.trim().slice(0, 50);
    return `<${el.tagName.toLowerCase()}${el.className ? '.' + String(el.className).split(' ')[0] : ''}> "${text}": `;
  };
  const visible = el => el.getClientRects().length > 0;
  const all = s => [...document.querySelectorAll(s)].filter(visible);
  const content = document.querySelector('.md-content');

  const root = document.scrollingElement;
  if (root.scrollWidth > root.clientWidth)
    add('page scrolls sideways', null, `${root.scrollWidth} px in a ${root.clientWidth} px window`);

  // Content wider than its column must sit in a scroll container.
  const right = content.getBoundingClientRect().right;
  for (const el of content.querySelectorAll('table, img, figure, .admonition, p, dl, .highlight')) {
    if (!visible(el) || el.parentElement.closest('.scroll, p:has(> img), .highlight')) continue;
    if (el.getBoundingClientRect().right > right + 1) add('sticks out of the column', el, '');
  }

  // Images and figure text
  const scales = {};
  for (const img of all('.md-content img')) {
    if (!img.complete || !img.naturalWidth) { add('image not loaded', img, img.getAttribute('src')); continue; }
    if (!img.alt) add('image without alt text', img, img.getAttribute('src'));
    if (!img.src.includes('/assets/figures/')) continue;
    const svg = await (await fetch(img.src)).text();
    const shown = img.getBoundingClientRect().width / img.naturalWidth;
    const [, low, high] = (svg.match(/data-text-px="([\d.]+) ([\d.]+)"/) || []).map(Number);
    if (low * shown < TEXT_PX[0] || high * shown > TEXT_PX[1])
      add('figure text size', img, `${(low * shown).toFixed(1)}-${(high * shown).toFixed(1)} px`);
    const family = img.src.replace(/\/[^/]*$/, '').includes('instruction-timing') ? 'instruction-timing' : img.src;
    (scales[family] ??= new Set()).add((Number(svg.match(/data-px-per-pt="([\d.]+)"/)[1]) * shown).toFixed(2));
  }
  for (const [family, values] of Object.entries(scales))
    if (values.size > 1) add('sibling diagrams at different scales', null, `${family}: ${[...values]}`);

  // Table cells: nothing clipped, no word broken, register rows on one line
  const lines = range => new Set([...range.getClientRects()].filter(r => r.width).map(r => Math.round(r.top / 4))).size;
  for (const cell of all('.md-content :is(td, th)')) {
    const box = cell.getBoundingClientRect();
    const range = document.createRange();
    range.selectNodeContents(cell);
    const text = range.getBoundingClientRect();
    if (text.width && (text.left < box.left - 1 || text.right > box.right + 1)) add('cell content clipped', cell, cell.textContent);
    if (cell.closest('.reg') && lines(range) > 1) add('register cell wraps', cell, cell.textContent);
    const walker = document.createTreeWalker(cell, NodeFilter.SHOW_TEXT);
    for (let node; node = walker.nextNode();)
      for (const word of node.data.matchAll(/[^\s-]+/g)) {
        range.setStart(node, word.index); range.setEnd(node, word.index + word[0].length);
        if (lines(range) > 1) add('word broken in cell', cell, word[0]);
      }
  }
  for (const table of all('table.reg')) {
    const widths = [...table.rows[0].cells].map(c => c.getBoundingClientRect().width);
    if (widths.length !== 8 || Math.max(...widths) - Math.min(...widths) > 1) add('register columns', table, `widths ${widths}`);
    for (const row of table.rows)
      if ([...row.cells].reduce((n, c) => n + c.colSpan, 0) !== 8) add('register row does not span 8 bits', table, row.textContent);
  }

  // Fonts
  for (const family of ['Noto Sans', 'Anonymous Pro'])
    if (![...document.fonts].some(f => f.family.replace(/"/g, '') === family && f.status === 'loaded')
        && (family === 'Noto Sans' || all('.md-content code, .md-content .reg').length))
      add('font not loaded', null, family);

  // Contrast of text on filled backgrounds
  const canvas = document.createElement('canvas').getContext('2d', {willReadFrequently: true});
  const rgba = color => {
    canvas.clearRect(0, 0, 1, 1); canvas.fillStyle = color; canvas.fillRect(0, 0, 1, 1);
    const [r, g, b, a] = canvas.getImageData(0, 0, 1, 1).data; return [r, g, b, a / 255];
  };
  const over = (top, under) => [0, 1, 2].map(i => top[i] * top[3] + under[i] * (1 - top[3])).concat(1);
  const background = el => {
    const layers = [];
    for (let e = el; e; e = e.parentElement) {
      const color = rgba(getComputedStyle(e).backgroundColor);
      if (color[3]) layers.push(color);
      if (color[3] === 1) break;
    }
    return layers.reverse().reduce((under, top) => over(top, under), [255, 255, 255, 1]);
  };
  const luminance = c => [0.2126, 0.7152, 0.0722].reduce((sum, w, i) => {
    const v = c[i] / 255; return sum + w * (v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4) }, 0);
  const seen = new Set();
  for (const el of all('.md-banner__inner, .md-content :is(td, th, td *, th *, .admonition *, .legend *, p, li, dt, dd, a:not(.headerlink), small, code, code span)')) {
    if (![...el.childNodes].some(n => n.nodeType === 3 && n.data.trim())) continue;
    const under = background(el), text = over(rgba(getComputedStyle(el).color), under);
    const key = `${under}|${text}`;
    if (seen.has(key)) continue;
    seen.add(key);
    const [a, b] = [luminance(under), luminance(text)].sort((x, y) => y - x);
    const ratio = (a + 0.05) / (b + 0.05);
    if (ratio < MIN_CONTRAST - 0.005) add('low contrast', el, `${ratio.toFixed(2)} "${el.textContent.trim().slice(0, 30)}"`);
  }

  // Line length: median over the full lines of all body paragraphs
  if (desktop) {
    const lengths = [];
    for (const p of all('.md-content__inner > p')) {
      if (p.querySelector('img, br')) continue;
      const top = p.getBoundingClientRect().top, height = parseFloat(getComputedStyle(p).lineHeight);
      const perLine = [], spaces = [], range = document.createRange();
      const walker = document.createTreeWalker(p, NodeFilter.SHOW_TEXT);
      for (let node; node = walker.nextNode();)
        for (const word of node.data.matchAll(/\S+\s*/g)) {
          range.setStart(node, word.index); range.setEnd(node, word.index + word[0].trim().length);
          const r = range.getBoundingClientRect(), line = Math.floor((r.top + r.height / 2 - top) / height);
          // The space that ends a line is not visible, so it does not count
          perLine[line] = (perLine[line] || 0) + (spaces[line] || 0) + word[0].trim().length;
          spaces[line] = word[0].length - word[0].trim().length;
        }
      lengths.push(...perLine.slice(0, -1));
    }
    const median = lengths.sort((x, y) => x - y)[Math.floor(lengths.length / 2)];
    if (lengths.length > 5 && (median < LINE_CHARS[0] || median > LINE_CHARS[1])) add('line length', null, `median ${median} characters`);
  }
  return problems;
}
"""

ANCHOR = r"""
id => {
  const el = document.getElementById(id), top = el.getBoundingClientRect().top;
  const header = document.querySelector('.md-header').getBoundingClientRect().bottom;
  const atEnd = scrollY + innerHeight >= document.scrollingElement.scrollHeight - 2;
  return top < header - 1 ? `hidden under the header (${Math.round(top)} < ${Math.round(header)})`
    : top > header + 120 && !atEnd ? `lands ${Math.round(top - header)} px too low` : null;
}
"""


def lint_page(page, base: str, url: str, desktop: bool) -> list[str]:
    problems = []
    listeners = {
        "console": lambda m: m.type == "error" and problems.append(f"console error: {m.text}"),
        "pageerror": lambda e: problems.append(f"script error: {e}"),
        "response": lambda r: r.status >= 400 and problems.append(f"HTTP {r.status}: {r.url}"),
        "requestfailed": lambda r: problems.append(f"request failed: {r.url}"),
    }
    for event, handler in listeners.items():
        page.on(event, handler)
    open_page(page, base + url)
    for tab in range(tab_states(page)):
        select_tab(page, tab)
        problems += page.evaluate(LAYOUT, {"TEXT_PX": TEXT_PX, "MIN_CONTRAST": MIN_CONTRAST,
                                           "LINE_CHARS": LINE_CHARS, "desktop": desktop})
    for event, handler in listeners.items():
        page.remove_listener(event, handler)
    return list(dict.fromkeys(problems))


def lint_anchors(page, base: str, url: str) -> list[str]:
    """Follow every heading and figure link within the page, and load a few of them directly."""
    problems = []
    ids = page.evaluate("[...document.querySelectorAll('.md-content :is(h2, h3, h4, figure)[id]')].map(e => e.id)")
    for anchor in ids:
        page.evaluate("id => { location.hash = ''; location.hash = id }", anchor)
        page.wait_for_timeout(30)
        if problem := page.evaluate(ANCHOR, anchor):
            problems.append(f"anchor #{anchor}: {problem}")
    for anchor in ids[len(ids) // 2::max(1, len(ids) // 3)]:
        page.goto("about:blank")
        open_page(page, f"{base}{url}#{anchor}")
        if problem := page.evaluate(ANCHOR, anchor):
            problems.append(f"direct link to #{anchor}: {problem}")
    return problems


def main() -> int:
    parser, select = page_arguments("Check the layout of the built site")
    pages = select(parser.parse_args().pages)
    total = 0
    with serve() as base, chromium() as browser:
        for config, options in CONFIGS.items():
            context = browser.new_context(**options)
            page = context.new_page()
            for url in pages:
                problems = lint_page(page, base, url, desktop=config.startswith("desktop"))
                if config != "desktop-dark":
                    problems += lint_anchors(page, base, url)
                shown = Counter()
                for problem in problems:
                    rule = problem.split(":")[0]
                    shown[rule] += 1
                    if shown[rule] <= PER_RULE:
                        print(f"{config} /{url}: {problem}")
                for rule, n in shown.items():
                    if n > PER_RULE:
                        print(f"{config} /{url}: {rule}: {n - PER_RULE} more")
                total += len(problems)
            context.close()
    print(f"{'FAIL' if total else 'ok'}: {total} problems on {len(pages)} pages in {len(CONFIGS)} configurations")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
