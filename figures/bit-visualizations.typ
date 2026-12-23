// px-per-pt: 1.6
#import "/lib/figure.typ": *
#show: figure-page

#let rotate-shift-visualization(dir-right: bool, register-label: content, carry: int, register: array) = [
  #let columns = (15pt, 10pt, ..(range(8).map(_ => 15pt)))
  #let header-cells = (
    grid.cell(stroke: none)[*Carry*],
    grid.cell(stroke: none)[],
    grid.cell(stroke: none, colspan: 8)[*#register-label*],
  )
  #let bit-cell(i) = if i == "C" {
    grid.cell(fill: aqua)[#i]
  } else if i == "0" or i == "1" {
    grid.cell(fill: lime)[#i]
  } else {
    grid.cell(fill: orange.lighten((7 - i) * 12.5%))[b#i]
  }
  #let separator-cell = grid.cell(stroke: none)[]
  #let bits-row(carry: content, bits: array) = if dir-right {
    (..(bits.map(bit-cell)), separator-cell, bit-cell(carry),)
  } else {
    (bit-cell(carry), separator-cell, ..(bits.map(bit-cell)),)
  }
  #grid(
    columns: 2,
    inset: (x: 0.2em, y: 0em),
    align: right + horizon,
    [],
    monotext(9pt)[
      #grid(
        columns: if dir-right { columns.rev() } else { columns },
        inset: 2pt,
        align: center + horizon,
        stroke: 1pt + black,
        grid.header(..(if dir-right { header-cells.rev() } else { header-cells })),
      )
    ],
    grid.cell(colspan: 2, v(2pt)),
    text(9pt)[Before],
    monotext(9pt)[
      #grid(
        columns: if dir-right { columns.rev() } else { columns },
        inset: 2pt,
        align: center + horizon,
        stroke: 1pt + black,
        ..bits-row(carry: "C", bits: range(8).rev())
      )
    ],
    grid.cell(colspan: 2, v(1em)),
    text(9pt)[After],
    monotext(9pt)[
      #grid(
        columns: if dir-right { columns.rev() } else { columns },
        inset: 2pt,
        align: center + horizon,
        stroke: 1pt + black,
        ..bits-row(carry: carry, bits: register),
      )
    ],
  )
]

#let swap-visualization(register-label: content) = [
  #let columns = range(8).map(_ => 15pt)
  #let bit-cell(i) = {
    grid.cell(fill: orange.lighten((7 - i) * 12.5%))[b#i]
  }
  #grid(
    columns: 2,
    inset: (x: 0.2em, y: 0em),
    align: right + horizon,
    [],
    monotext(9pt)[
      #grid(
        columns: columns,
        inset: 2pt,
        align: center + horizon,
        stroke: 1pt + black,
        grid.cell(stroke: none, colspan: 8)[*#register-label*],
      )
    ],
    grid.cell(colspan: 2, v(2pt)),
    text(9pt)[Before],
    monotext(9pt)[
      #grid(
        columns: columns,
        inset: 2pt,
        align: center + horizon,
        stroke: 1pt + black,
        ..(range(4, 8).rev().map(bit-cell)),
        ..(range(0, 4).rev().map(bit-cell)),
      )
    ],
    grid.cell(colspan: 2, v(1em)),
    text(9pt)[After],
    monotext(9pt)[
      #grid(
        columns: columns,
        inset: 2pt,
        align: center + horizon,
        stroke: 1pt + black,
        ..(range(0, 4).rev().map(bit-cell)),
        ..(range(4, 8).rev().map(bit-cell)),
      )
    ],
  )
]

// One #fig per call site, named after the instruction id.
#fig("RLCA", rotate-shift-visualization(dir-right: false, register-label: "A register", carry: 7, register: (6, 5, 4, 3, 2, 1, 0, 7)))
#fig("RRCA", rotate-shift-visualization(dir-right: true, register-label: "A register", carry: 0, register: (0, 7, 6, 5, 4, 3, 2, 1)))
#fig("RLA", rotate-shift-visualization(dir-right: false, register-label: "A register", carry: 7, register: (6, 5, 4, 3, 2, 1, 0, "C")))
#fig("RRA", rotate-shift-visualization(dir-right: true, register-label: "A register", carry: 0, register: ("C", 7, 6, 5, 4, 3, 2, 1)))
#fig("RLC_r", rotate-shift-visualization(dir-right: false, register-label: [Register `r`], carry: 7, register: (6, 5, 4, 3, 2, 1, 0, 7)))
#fig("RLC_hl", rotate-shift-visualization(dir-right: false, register-label: [Data at address HL], carry: 7, register: (6, 5, 4, 3, 2, 1, 0, 7)))
#fig("RRC_r", rotate-shift-visualization(dir-right: true, register-label: [Register `r`], carry: 0, register: (0, 7, 6, 5, 4, 3, 2, 1)))
#fig("RRC_hl", rotate-shift-visualization(dir-right: true, register-label: [Data at address HL], carry: 0, register: (0, 7, 6, 5, 4, 3, 2, 1)))
#fig("RL_r", rotate-shift-visualization(dir-right: false, register-label: [Register `r`], carry: 7, register: (6, 5, 4, 3, 2, 1, 0, "C")))
#fig("RL_hl", rotate-shift-visualization(dir-right: false, register-label: [Data at address HL], carry: 7, register: (6, 5, 4, 3, 2, 1, 0, "C")))
#fig("RR_r", rotate-shift-visualization(dir-right: true, register-label: [Register `r`], carry: 0, register: ("C", 7, 6, 5, 4, 3, 2, 1)))
#fig("RR_hl", rotate-shift-visualization(dir-right: true, register-label: [Data at address HL], carry: 0, register: ("C", 7, 6, 5, 4, 3, 2, 1)))
#fig("SLA_r", rotate-shift-visualization(dir-right: false, register-label: [Register `r`], carry: 7, register: (6, 5, 4, 3, 2, 1, 0, "0")))
#fig("SLA_hl", rotate-shift-visualization(dir-right: false, register-label: [Data at address HL], carry: 7, register: (6, 5, 4, 3, 2, 1, 0, "0")))
#fig("SRA_r", rotate-shift-visualization(dir-right: true, register-label: [Register `r`], carry: 0, register: (7, 7, 6, 5, 4, 3, 2, 1)))
#fig("SRA_hl", rotate-shift-visualization(dir-right: true, register-label: [Data at address HL], carry: 0, register: (7, 7, 6, 5, 4, 3, 2, 1)))
#fig("SWAP_r", swap-visualization(register-label: [Register `r`]))
#fig("SWAP_hl", swap-visualization(register-label: [Data at address HL]))
#fig("SRL_r", rotate-shift-visualization(dir-right: true, register-label: [Register `r`], carry: 0, register: ("0", 7, 6, 5, 4, 3, 2, 1)))
#fig("SRL_hl", rotate-shift-visualization(dir-right: true, register-label: [Data at address HL], carry: 0, register: ("0", 7, 6, 5, 4, 3, 2, 1)))
