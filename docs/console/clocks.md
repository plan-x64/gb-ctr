# Clocks

## System clock

The system oscillator is the primary clock source in a Game Boy system, and it generates the **system clock**. Almost all other clocks are derived from the system clock using prescalers / clock dividers, but there are some exceptions:

- If a Game Boy is set up to do a serial transfer in secondary mode, the serial data register is directly clocked using the serial clock signal coming from the link port. Two Game Boys connected with a link cable never have precisely the same clock phase and frequency relative to each other, so the serial clock of the primary side has no direct relation to the system clock of the secondary side.

- The inserted game cartridge may use other clock(s) internally. A typical example in some official games is the Real Time Clock (RTC), which is based on a 32.768 kHz oscillator and a clock-domain crossing circuit so that RTC data can be read using the cartridge bus while the RTC circuit is ticking independently using its own clock.

The Game Boy SoC uses two pins for the system oscillator: XI and XO. These pins along with some external components can be used to form a Pierce oscillator circuit. Alternatively, the XI pin can be driven directly with a clock signal originating from somewhere else, and the XO pin can be left unconnected.

### System clock frequency

!!! suspect "Suspected bug 7 in the original document"

    **Wrong:** "2<sup>22</sup> MHz" in the next paragraph has the wrong unit.
    { #bug-7 }

    **Probably correct:** 2<sup>22</sup> Hz, which is 4.194304 MHz.

    The original content is left unchanged. See [all suspected bugs](../appendix/suspected-bugs.md).

In DMG and MGB consoles the system oscillator circuit uses an external quartz crystal with a nominal frequency of **4.194304 MHz** (= 2<sup>22</sup> MHz = 4 MiHz) to form a Pierce oscillator circuit. This frequency is considered to be the standard frequency of a Game Boy.

!!! suspect "Suspected bug 8 in the original document"

    **Wrong:** the NTSC frequency of 21.447 MHz in the next paragraph, which looks like two swapped digits.
    { #bug-8 }

    **Probably correct:** 21.477 MHz. The [SNESdev Wiki](https://snes.nesdev.org/wiki/Timing) gives 945/44 MHz, or about 21.4773 MHz.

    The original content is left unchanged. See [all suspected bugs](../appendix/suspected-bugs.md).

In SGB the system oscillator input is directly driven by the ICD2 chip on the SGB cartridge. The clock is derived via /5 division of the main SNES / SFC clock, which has a different frequency depending on the console region (21.447 MHz NTSC, 21.281 MHz PAL). The SNES / SFC clock does not divide into 4.194304 MHz with integer division, so the clock seen by the SGB SoC is not the same as in DMG and MGB consoles. The frequency is higher, so everything is sped up by a small amount and audio has a slightly higher pitch.

In SGB2, just like SGB, the system oscillator input is driven by the ICD2 chip, but instead of using the SNES / SFC clock, the ICD2 chip is driven by a Pierce oscillator circuit with a 20.971520 MHz crystal. ICD2 then divides this frequency by /5 to obtain the final frequency seen by the SGB2 SoC, which is 4.194304 MHz that matches the standard DMG / MGB frequency.

## Clock periods, T-cycles, and M-cycles

In digital logic, a clock switches between low and high states and every transition happens on a _clock edge_, which might be a rising edge (low → high transition) or a falling edge (high → low transition). A single _clock period_ is measured between two edges of the same type, so that the clock goes through two opposing edges and returns to its original state after the clock period. The typical convention is that a clock period consists of a rising edge and a falling edge.

In addition to the system clock and other clocks derived from it, Game Boy systems also use _inverted clocks_ in some peripherals, which means the rising edge of an inverted clock may happen at the same time as a falling edge of the original clock. [Example clock periods](#example-clock-periods) shows two clock periods of the system clock and an inverted clock derived from it, and how they are out of phase due to clock inversion.

<figure class="fig" id="example-clock-periods" markdown>
![The system clock and its inverted copy, with two periods marked on each signal](../assets/figures/console/clock-periods.svg)
<figcaption>Example clock periods</figcaption>
</figure>

<figure class="fig" id="reference-m-cycle" markdown>
![One machine cycle of the 4 MiHz system clock and the 1 MiHz PHI clock: T-cycles T1 to T4, each with a rising edge (T1R to T4R) and a falling edge (T1F to T4F)](../assets/figures/console/clock-edges.svg)
<figcaption>Clock edges in a machine cycle</figcaption>
</figure>
