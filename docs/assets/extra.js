// Mark boxes that scroll sideways, so extra.css shades only their edges.
const mark = box => box.classList.toggle("scrolls", box.scrollWidth > box.clientWidth + 1);
const resized = new ResizeObserver(entries => entries.forEach(entry => mark(entry.target)));

document
  .querySelectorAll('.md-typeset .scroll, .md-typeset pre > code, .md-typeset p:has(> img[src*="assets/figures/"])')
  .forEach(box => {
    resized.observe(box);
    // A late image changes the scroll width without resizing the box
    box.querySelectorAll("img").forEach(img => img.addEventListener("load", () => mark(box)));
  });
