// px-per-pt: 1.8
#import "/lib/figure.typ": *
#show: figure-page

// Same colours as .fx-* in docs/assets/extra.css
#let colors = (
  inc: rgb("#b3b3ff"),
  ldh: rgb("#fffcb3"),
  rst: rgb("#b3ffb3"),
  nop: rgb("#ffb3b3"),
)

#fig("fetch-execute-overlap", {
  import timing: diagram, clock as c, data as d, either as e, high as h, low as l, unknown as u, undefined as x, high_impedance as z
  diagram(
    w_scale: 0.6,
    (label: "CLK 4 MiHz", wave: (
      l(1),
      ..range(80).map(_ => c(1)),
      c(1),
    )),
    (label: "PHI 1 MiHz", wave: (
      l(1),
      ..range(10).map(_ => (c(4), c(4))).flatten(),
      c(1),
    )),
    (label: "Mem R/W", wave: (
      x(1),
      d(8, [R: opcode], fill: colors.inc),
      d(8, [R: opcode], fill: colors.ldh),
      d(8, [R: n], fill: colors.ldh),
      d(8, [W: A], fill: colors.ldh),
      d(8, [R: opcode], fill: colors.rst),
      x(8),
      d(8, [W: msb(PC)], fill: colors.rst),
      d(8, [W: lsb(PC)], fill: colors.rst),
      d(8, [R: opcode], fill: colors.nop),
      d(8, [R: opcode], opacity: 60%),
      x(1, opacity: 60%),
    )),
    (label: "Mem addr", wave: (
      x(1),
      d(8, hex("1000"), fill: colors.inc),
      d(8, hex("1001"), fill: colors.ldh),
      d(8, hex("1002"), fill: colors.ldh),
      d(8, monotext[#hex("FF00")+n], fill: colors.ldh),
      d(8, hex("1003"), fill: colors.rst),
      x(8),
      d(8, monotext[SP-1], fill: colors.rst),
      d(8, monotext[SP-2], fill: colors.rst),
      d(8, hex("0008"), fill: colors.nop),
      d(8, hex("0009"), opacity: 60%),
      x(1, opacity: 60%),
    )),
    (label: [Before #monotext[INC A]], wave: (
      d(9, [execute], opacity: 60% ),
      x(73),
    )),
    (label: monotext[INC A], wave: (
      x(1),
      d(8, [M1: fetch], fill: colors.inc),
      d(8, [M2: execute], fill: colors.inc),
      x(65),
    )),
    (label: monotext[LDH (n), A], wave: (
      x(9),
      d(8, [M1: fetch], fill: colors.ldh ),
      d(24, [M2-4: execute], fill: colors.ldh ),
      x(41),
    )),
    (label: monotext[RST #hex("08")], wave: (
      x(33),
      d(8, [M1: fetch], fill: colors.rst),
      d(32, [M2-5: execute], fill: colors.rst),
      x(9),
    )),
    (label: monotext[NOP], wave: (
      x(65),
      d(8, [M1: fetch], fill: colors.nop),
      d(8, [M2: execute], fill: colors.nop),
      x(1),
    )),
    (label: [After #monotext[NOP]], wave: (
      x(73),
      d(8, [M1: fetch], opacity: 60%),
      x(1, opacity: 60%),
    )),
  )})
