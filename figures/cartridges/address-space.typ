// px-per-pt: 1.6
#import "/lib/figure.typ": *
#show: figure-page

#fig("cartridge-areas", addr-space(
  ticks: (0x0000, 0x8000, 0xA000, 0xC000, 0xFFFF),
  regions: (
    (start: 0x0000, end: 0x8000, color: rgb("#b3b3ff"), highlight: true,  label: [Cartridge lower \ 32 KiB range]),
    (start: 0x8000, end: 0xA000, color: rgb("#eee"),    highlight: false, label: []),
    (start: 0xA000, end: 0xC000, color: rgb("#b3b3ff"), highlight: true,  label: [Cartridge upper \ 8 KiB range]),
    (start: 0xC000, end: 0x10000, color: rgb("#eee"),   highlight: false, label: []),
  ),
))

#fig("cartridge-conventions", addr-space(
  ticks: (0x0000, 0x4000, 0x8000, 0xA000, 0xC000, 0xFFFF),
  regions: (
    (start: 0x0000, end: 0x4000, color: rgb("#b3ffff"), highlight: true,  label: [Fixed ROM bank \ 16 KiB]),
    (start: 0x4000, end: 0x8000, color: rgb("#b3ffff"), highlight: true,  label: [Switchable ROM bank \ 16 KiB]),
    (start: 0x8000, end: 0xA000, color: rgb("#eee"),    highlight: false, label: []),
    (start: 0xA000, end: 0xC000, color: rgb("#ffffb3"), highlight: true,  label: [RAM (if present) \ 8 KiB]),
    (start: 0xC000, end: 0x10000, color: rgb("#eee"),   highlight: false, label: []),
  ),
))
