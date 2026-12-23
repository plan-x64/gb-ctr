// Page setup for every figure file:
//
//   // px-per-pt: 1.8
//   #import "/lib/figure.typ": *
//   #show: figure-page
//   #fig("my-id", { ...drawing... })
//
// Each #fig becomes one tightly cropped SVG named <id>.svg.
#import "common.typ": *
#import "timing.typ"

// tools/gen.py passes measure=true when it asks for the text sizes in use.
#let measuring = sys.inputs.at("measure", default: "false") == "true"

#let figure-page(body) = {
  set page(width: auto, height: auto, margin: 4pt, fill: none)
  set text(font: "Noto Sans", size: 11pt)
  show raw: set text(1.25em, font: "Anonymous Pro", fallback: false)
  show text: it => if measuring {
    context [#metadata(text.size.pt())<text-size>]
    it
  } else { it }
  body
}

#let fig(id, body) = {
  [#metadata(id)<fig>]
  block(body)
  pagebreak(weak: true)
}
