# Game Boy external bus

## Bus timings

<figure class="fig" markdown>
![Idle external bus: RD is low, WR, A15 and CS are high, A0-A14 is unknown and the data bus is high impedance](../assets/figures/appendix/idle.svg)
<figcaption>External bus idle machine cycle</figcaption>
</figure>

<figure class="fig" markdown>
<div class="cols" markdown>
<div markdown>
![Read from 0x0000-0x7FFF: A15 is low during the access](../assets/figures/appendix/cpu-read-a.svg)

a) `0x0000-0x7FFF`[^bootrom]
{ .sub }
</div>
<div markdown>
![Read from 0xA000-0xFDFF: CS is low during the access](../assets/figures/appendix/cpu-read-b.svg)

b) `0xA000-0xFDFF`
{ .sub }
</div>
</div>
![Read from 0xFE00-0xFFFF: A15 and CS stay high and the data bus is high impedance](../assets/figures/appendix/cpu-read-c.svg)

c) `0xFE00-0xFFFF`
{ .sub }

<figcaption>External bus CPU read machine cycles</figcaption>
</figure>

<figure class="fig" markdown>
<div class="cols" markdown>
<div markdown>
![Write to 0x0000-0x7FFF: A15 is low during the access, WR is pulsed low while data is driven](../assets/figures/appendix/cpu-write-a.svg)

a) `0x0000-0x7FFF`[^bootrom]
{ .sub }
</div>
<div markdown>
![Write to 0xA000-0xFDFF: CS is low during the access, WR is pulsed low while data is driven](../assets/figures/appendix/cpu-write-b.svg)

b) `0xA000-0xFDFF`
{ .sub }
</div>
</div>
![Write to 0xFE00-0xFFFF: WR, A15 and CS stay high and the data bus is high impedance](../assets/figures/appendix/cpu-write-c.svg)

c) `0xFE00-0xFFFF`
{ .sub }

<figcaption>External bus CPU write machine cycles</figcaption>
</figure>

<figure class="fig" markdown>
<div class="cols" markdown>
<div markdown>
![OAM DMA read from 0x0000-0x7FFF: A15 is low and data is valid for the whole machine cycle](../assets/figures/appendix/oam-dma-read-a.svg)

a) `0x0000-0x7FFF`[^bootrom]
{ .sub }
</div>
<div markdown>
![OAM DMA read from 0xA000-0xFFFF: CS is low and data is valid for the whole machine cycle](../assets/figures/appendix/oam-dma-read-b.svg)

b) `0xA000-0xFFFF`
{ .sub }
</div>
</div>
<figcaption>External bus timings for OAM DMA read machine cycles</figcaption>
</figure>

[^bootrom]: Does not apply to `0x0000-0x00FF` accesses while the boot ROM is enabled. Boot ROM accesses do not affect the external bus, so it is in the idle state.
