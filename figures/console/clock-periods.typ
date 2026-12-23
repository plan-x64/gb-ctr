// px-per-pt: 1.0
#import "/lib/figure.typ": *
#show: figure-page

#fig("clock-periods", {
  import timing: diagram, clock as c, data as d, either as e, high as h, low as l, unknown as u, undefined as x, high_impedance as z
  set text(20pt)
  diagram(
    w_scale: 2.0,
    y_scale: 2.0,
    (label: "CLK 4 MiHz", wave: (
      l(1),
      ..range(5).map((_) => c(1)),
    )),
    (label: "Inverted 4 MiHz", wave: (
      h(1),
      ..range(5).map((_) => c(1)),
    )),
    fg: () => {
      let rising_color = olive
      let falling_color = blue
      import cetz.draw
      let label(content) = align(center, text(10pt, content))
      draw.on-layer(-1, {
        draw.line((2, 7), (2, 8), stroke: (dash: "dashed"))
        draw.line((6, 7), (6, 8), stroke: (dash: "dashed"))
        draw.line((10, 7), (10, 8), stroke: (dash: "dashed"))
        draw.content((4, 7.5), label[period])
        draw.content((8, 7.5), label[period])

        draw.line((4, -1), (4, -3), stroke: (dash: "dashed"))
        draw.line((8, -1), (8, -3), stroke: (dash: "dashed"))
        draw.line((12, -1), (12, -3), stroke: (dash: "dashed"))
        draw.content((6, -2), label[also\ a period])
        draw.content((10, -2), label[also\ a period])
      })
    }
  )})

#fig("clock-edges", {
  import timing: diagram, clock as c, data as d, either as e, high as h, low as l, unknown as u, undefined as x, high_impedance as z
  set text(20pt)
  diagram(
    w_scale: 2.0,
    y_scale: 2.0,
    (label: "CLK 4 MiHz", wave: (
      l(1),
      c(1, label: "T1"),
      c(1, label: "T1"),
      c(1, label: "T2"),
      c(1, label: "T2"),
      c(1, label: "T3"),
      c(1, label: "T3"),
      c(1, label: "T4"),
      c(1, label: "T4"),
      c(1),
    )),
    (label: "PHI 1 MiHz", wave: (
      l(1),
      c(4),
      c(4),
      c(1),
    )),
    fg: () => {
      let rising_color = olive
      let falling_color = blue
      import cetz.draw
      draw.on-layer(-1, {
        for x in range(1, 9, step: 2) {
          draw.set-style(stroke: (paint: rising_color.transparentize(50%), thickness: 0.1em))
          draw.line((x * 2, -1), (x * 2, 7))
        }
        for x in range(2, 9, step: 2) {
          draw.set-style(stroke: (paint: falling_color.transparentize(50%), thickness: 0.1em))
          draw.line((x * 2, -1), (x * 2, 7))
        }
      })
      let rising(content) = text(10pt, fill: rising_color, weight: "bold", content)
      let falling(content) = text(10pt, fill: falling_color, weight: "bold", content)
      let y = 8
      draw.content((1 * 2, y), rising[T1R])
      draw.content((2 * 2, y), falling[T1F])
      draw.content((3 * 2, y), rising[T2R])
      draw.content((4 * 2, y), falling[T2F])
      draw.content((5 * 2, y), rising[T3R])
      draw.content((6 * 2, y), falling[T3F])
      draw.content((7 * 2, y), rising[T4R])
      draw.content((8 * 2, y), falling[T4F])
    }
  )})
