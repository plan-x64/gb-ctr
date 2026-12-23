// px-per-pt: 1.8
// One page per diagram, from instructions.toml. Labels are Typst markup; "U" means unknown.
#import "/lib/figure.typ": *
#show: figure-page

#let simple-instruction-timing(mnemonic: str, timing_data: dictionary) = timing.diagram(w_scale: 0.9, ..{
  import timing: diagram, clock as c, data as d, either as e, high as h, low as l, unknown as u, undefined as x, high_impedance as z
  let duration = timing_data.duration
  (
    (label: "M-cycle", wave: (
      x(1),
      ..range(duration).map((idx) => {
        let m_cycle = idx + 1
        d(8, "M" + str(m_cycle))
      }),
      x(1),
    )),
    (label: "Mem R/W", wave: (
      x(1),
      ..timing_data.mem_rw.enumerate().map(((idx, label)) => {
        let m_cycle = idx + 2
        if label == "U" { timing.unknown(8) } else { timing.data(8, label) }
      }),
      x(1, opacity: 40%),
    )),
  )
})

#let instruction-timing(mnemonic: str, timing_data: dictionary) = timing.diagram(w_scale: 0.9, ..{
  import timing: diagram, clock as c, data as d, either as e, high as h, low as l, unknown as u, undefined as x, high_impedance as z
  let duration = timing_data.duration
  let map_cycle_labels(data) = data.enumerate().map(((idx, label)) => {
    let m_cycle = idx + 2
    if label == "U" {
      timing.unknown(8)
    } else {
      timing.data(8, label)
    }
  })
  (
    (label: "M-cycle", wave: (
      x(1),
      ..range(1 + duration).map((idx) => {
        let m_cycle = idx + 1
        if m_cycle == duration + 1 {
          d(8, "M" + str(m_cycle) + "/M1")
        } else {
          d(8, "M" + str(m_cycle))
        }
      }),
      x(1),
    )),
    (label: "Addr bus", wave: (
      x(1),
      timing.data(8, [Previous], opacity: 40%),
      ..map_cycle_labels(timing_data.addr),
      x(1, opacity: 40%),
    )),
    (label: "Data bus", wave: (
      x(1),
      timing.data(8, [IR ← mem], opacity: 40%),
      ..map_cycle_labels(timing_data.data),
      x(1, opacity: 40%),
    )),
    (label: "IDU op", wave: (
      x(1),
      timing.data(8, [Previous], opacity: 40%),
      ..map_cycle_labels(timing_data.idu_op),
      x(1, opacity: 40%),
    )),
    (label: "ALU op", wave: (
      x(1),
      timing.data(8, [Previous], opacity: 40%),
      ..map_cycle_labels(timing_data.alu_op),
      x(1, opacity: 40%),
    )),
    (label: "Misc op", wave: (
      x(1),
      timing.data(8, [Previous], opacity: 40%),
      ..map_cycle_labels(timing_data.misc_op),
      x(1, opacity: 40%),
    )),
  )
})

#let markup(label) = if label == "U" { label } else {
  eval(label, mode: "markup", scope: (hex: hex, bin: bin))
}
#let evaluated(data) = {
  let result = (duration: data.duration)
  for key in ("mem_rw", "addr", "data", "idu_op", "alu_op", "misc_op") {
    assert.eq(data.at(key).len(), data.duration, message: key + " length differs from duration")
    result.insert(key, data.at(key).map(markup))
  }
  result
}

#for (id, data) in toml("/instructions.toml") {
  let variants = if "cc_true" in data {
    (("-true", data.cc_true), ("-false", data.cc_false))
  } else {
    (("", data),)
  }
  for (suffix, timing_data) in variants {
    let timing_data = evaluated(timing_data)
    fig(id + "-simple" + suffix, simple-instruction-timing(mnemonic: id, timing_data: timing_data))
    fig(id + "-detailed" + suffix, instruction-timing(mnemonic: id, timing_data: timing_data))
  }
}
