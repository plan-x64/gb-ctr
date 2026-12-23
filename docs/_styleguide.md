---
title: Style guide
search:
  exclude: true
---

# Style guide

One real example of every component, taken from the PDF. Copy the Markdown of the example you need. The full-width tables are on a [separate page](_styleguide-wide.md), and the conversion rules are in `docs/CONVERSION.md`.

## Text, numbers and references

This is a second-level heading, used for sections. Its example text comes from *Clocks* and *MBC1 mapper chip*.

In DMG and MGB consoles the system oscillator circuit uses an external quartz crystal with a nominal frequency of **4.194304 MHz** (= 2<sup>22</sup> MHz = 4 MiHz) to form a Pierce oscillator circuit. A single _clock period_ is measured between two edges of the same type. [Example clock periods](#example-clock-periods) shows two clock periods of the system clock and an inverted clock derived from it.

When RAM access is disabled, all writes to the external RAM area `0xA000-0xBFFF` are ignored, and reads return the undriven external bus value ([Undriven bus values](console/memory-buses.md#undriven-bus)). Pan Docs recommends disabling RAM when it's not being accessed to protect the contents [[Pan Docs]](references.md#pandocs).

The lower range `0x0000-0x7FFF` does not apply to boot ROM accesses.[^bootrom] A single bit looks like this: `0`, `1`. Binary numbers look like this: `0b0101101`, `0b11011`.

[^bootrom]: Does not apply to `0x0000-0x00FF` accesses while the boot ROM is enabled. Boot ROM accesses do not affect the external bus, so it is in the idle state.

### ROM in the `0x0000-0x7FFF` area

This is a third-level heading. GBA-based consoles and chips are only mentioned for their backwards compatibility with GB/GBC architectures.

- GB: the original Game Boy architecture with a Sharp SM83 CPU core and 4-level grayscale graphics
- GBC: a mostly backwards compatible extension to the GB architecture that adds color graphics and small improvements

#### System clock frequency

This is a fourth-level heading, the deepest one in use.

## Admonitions

!!! speculation

    We don't know the physical implementation of RAMG, but it's certainly possible that the `0b1010` bit pattern check is done at write time and the register actually consists of just a single bit.

!!! caveat

    This document refers to different console models usually by their unique codename to prevent confusion. For example, using the abbreviation GBP could refer to either Game Boy Pocket or Game Boy Player, but there's no confusion when MGB and GBS are used instead.

    In this document GBC refers to the technical architecture, while CGB refers to Game Boy Color consoles specifically. Likewise, GBA refers to the architecture and AGB to exactly one console model.

!!! warning

    Sharp SM831x is a family of single-chip SoCs from Sharp that use the SM83 CPU core, and their datasheet [[SM831x]](references.md#sm831x) includes a description of fetch/execute overlap. However, the description is not completely correct and can in fact be misleading.

## Register definitions

<figure class="reg" id="reg-bank" markdown>
<figcaption markdown="span">`0xFF50` - BANK - Boot ROM mapping register</figcaption>
<div class="scroll">
<table class="reg">
<tr><td>U-1</td><td>U-1</td><td>U-1</td><td>U-1</td><td>U-1</td><td>U-1</td><td>U-1</td><td>R/W-0</td></tr>
<tr><td class="unimpl"></td><td class="unimpl"></td><td class="unimpl"></td><td class="unimpl"></td><td class="unimpl"></td><td class="unimpl"></td><td class="unimpl"></td><td>BOOT_OFF</td></tr>
<tr><td>bit 7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>bit 0</td></tr>
</table>
</div>
</figure>

bit 7-1
:   **Unimplemented**: Ignored during writes, reads return `1` ([Undriven bus values](console/memory-buses.md#undriven-bus))

bit 0
:   **BOOT_OFF**: Boot ROM mapping bit<br>
    `0b1` = Boot ROM is unmapped and `0x0000-0x00FF` works normally.<br>
    `0b0` = Boot ROM is mapped and intercepts accesses to `0x0000-0x00FF`.

    BOOT_OFF can only transition from `0b0` to `0b1`, so once `0b1` has been written, the boot ROM is permanently unmapped until the next system reset. Writing `0b0` never has any effect: it neither unmaps the boot ROM nor prevents a later write of `0b1` from doing so.

A register with fields that span several bits:

<figure class="reg" markdown>
<figcaption markdown="span">`0xFF41` - STAT - PPU status register</figcaption>
<div class="scroll">
<table class="reg">
<tr><td>U-1</td><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td><td>R-0</td><td>R-0</td><td>R-0</td></tr>
<tr><td class="unimpl"></td><td>INTR_LYC</td><td>INTR_M2</td><td>INTR_M1</td><td>INTR_M0</td><td>LYC_STAT</td><td colspan="2">LCD_MODE&lt;1:0&gt;</td></tr>
<tr><td>bit 7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>bit 0</td></tr>
</table>
</div>
</figure>

## Tables

### Plain table

<figure class="tbl" markdown>
<div class="scroll" markdown>

| DMA register value | Used bus      | Asserted chip select signal |
|--------------------|---------------|-----------------------------|
| `0x00-0x7F`        | external bus  | external ROM (A15)          |
| `0x80-0x9F`        | video RAM bus | video RAM (MCS)             |
| `0xA0-0xFF`        | external bus  | external RAM (CS)           |

</div>
<figcaption>OAM DMA address decoding scheme</figcaption>
</figure>

### Table with spanned cells

<figure class="tbl" id="console-summary" markdown>
<div class="scroll">
<table class="ruled">
<thead>
<tr><th>Console name</th><th>Codename</th><th>SoC type</th><th>GB</th><th>GBC</th><th>GBA</th></tr>
</thead>
<tbody>
<tr><td colspan="6"><em>Handhelds</em></td></tr>
<tr><td>Game Boy</td><td>DMG</td><td>DMG-CPU</td><td>✓</td><td></td><td></td></tr>
<tr><td>Game Boy Pocket</td><td>MGB</td><td>CPU MGB</td><td>✓</td><td></td><td></td></tr>
<tr><td>Game Boy Color</td><td>CGB</td><td>CPU CGB</td><td>✓</td><td>✓</td><td></td></tr>
<tr><td>Game Boy Micro</td><td>OXY</td><td>CPU AGB</td><td></td><td></td><td>✓</td></tr>
<tr><td colspan="6"><em>Accessories</em></td></tr>
<tr><td>Super Game Boy</td><td>SGB</td><td>SGB-CPU</td><td>✓</td><td></td><td></td></tr>
<tr><td>Game Boy Player</td><td>GBS</td><td>CPU AGB</td><td>✓</td><td>✓</td><td>✓</td></tr>
</tbody>
</table>
</div>
<figcaption>Summary of Game Boy consoles</figcaption>
</figure>

### Address mapping table

<figure class="tbl" markdown>
<div class="scroll">
<table class="addrmap">
<tr><td></td><td colspan="3">ROM address bits</td></tr>
<tr><td>Accessed address</td><td colspan="2">Bank number</td><td>Address within bank</td></tr>
<tr><td></td><td>20-19</td><td>18-14</td><td>13-0</td></tr>
<tr><td><code>0x0000-0x3FFF</code>, MODE = <code>0b0</code></td><td><code>0b00</code></td><td><code>0b00000</code></td><td>A&lt;13:0&gt;</td></tr>
<tr><td><code>0x0000-0x3FFF</code>, MODE = <code>0b1</code></td><td>BANK2</td><td><code>0b00000</code></td><td>A&lt;13:0&gt;</td></tr>
<tr><td><code>0x4000-0x7FFF</code></td><td>BANK2</td><td>BANK1</td><td>A&lt;13:0&gt;</td></tr>
</table>
</div>
<figcaption>Mapping of physical ROM address bits in MBC1 carts</figcaption>
</figure>

### Coloured bit groups

<div class="scroll left">
<table class="bits">
<tr><th>Value of the BANK 1 register</th><td>0b<span class="bank1">00100</span></td><td></td></tr>
<tr><th>Value of the BANK 2 register</th><td>0b<span class="bank2">10</span></td><td></td></tr>
<tr><th>ROM bank number</th><td>0b<span class="bank2">10</span><span class="bank1">00100</span></td><td>(= 68 = <code>0x44</code>)</td></tr>
<tr><th>Address being read</th><td>0b<span class="pass">01</span><span class="addr">11 0010 1010 0111</span></td><td>(= <code>0x72A7</code>)</td></tr>
<tr><th>Actual physical ROM address</th><td>0b<span class="bank2">1 0</span><span class="bank1">001 00</span><span class="addr">11 0010 1010 0111</span></td><td>(= <code>0x1132A7</code>)</td></tr>
</table>
</div>

### Coloured cells

<div class="scroll left">
<table class="plain">
<tr><td><code>0x1000</code></td><td class="fx-inc">INC A</td></tr>
<tr><td><code>0x1001</code></td><td class="fx-ldh">LDH (n), A</td></tr>
<tr><td><code>0x1003</code></td><td class="fx-rst">RST 0x08</td></tr>
<tr><td><code>0x0008</code></td><td class="fx-nop">NOP</td></tr>
</table>
</div>

### Table with long values

<figure class="tbl" markdown>
<div class="scroll">
<table class="ruled long">
<thead><tr><th>Type</th><th>CRC32</th><th>MD5</th><th>SHA1</th></tr></thead>
<tbody>
<tr><td>DMG</td><td><code>59c8598e</code></td><td><code>32fbbd84168d3482956eb3c5051637f5</code></td><td><code>4ed31ec6b0b175bb109c0eb5fd3d193da823339f</code></td></tr>
<tr><td>MGB</td><td><code>e6920754</code></td><td><code>71a378e71ff30b2d8a1f02bf5c7896aa</code></td><td><code>4e68f9da03c310e84c523654b9026e51f26ce7f0</code></td></tr>
</tbody>
</table>
</div>
<figcaption>Summary of boot ROM file hashes</figcaption>
</figure>

### Opcode table

The generated tables are included with one snippet line. This excerpt fits the text column; the [full tables](_styleguide-wide.md#opcode-tables) need a wide page.

<figure class="tbl" markdown>
--8<-- "docs/_generated/opcode-table-excerpt.html"
<figcaption>Sharp SM83 instruction set (excerpt)</figcaption>
</figure>

## Figures

### Timing diagram

<figure class="fig" id="example-clock-periods" markdown>
![The system clock and its inverted copy, with two periods marked on each signal](assets/figures/console/clock-periods.svg)
<figcaption>Example clock periods</figcaption>
</figure>

### Diagram wider than the text column

<figure class="fig" markdown>
![Memory operations and the fetch and execute stages of INC A, LDH (n), A, RST 0x08 and NOP over ten machine cycles](assets/figures/cpu/fetch-execute-overlap.svg)
<figcaption>Fetch/execute overlap example</figcaption>
</figure>

### Block diagram

<figure class="fig" id="sm83-simple" markdown>
![SM83 CPU core: control unit, register file, ALU and IDU, connected to the SoC by interrupt signals, data bus and address bus](assets/figures/cpu/sm83-simple.svg)
<figcaption>Simple model of the SM83 CPU core</figcaption>
</figure>

Control unit
:   The control unit decodes the executed instructions and generates control signals for the rest of the CPU core. It is also responsible for checking and dispatching interrupts.

ALU
:   An 8-bit Arithmetic Logic Unit (ALU) has two 8-bit input ports and is capable of performing various calculations. The ALU outputs its result either to the register file or the CPU data bus.

### Diagrams side by side

<figure class="fig" markdown>
<div class="cols" markdown>
<div markdown>
![Read from 0x0000-0x7FFF: A15 is low during the access](assets/figures/appendix/cpu-read-a.svg)

a) `0x0000-0x7FFF`[^bootrom]
{ .sub }
</div>
<div markdown>
![Read from 0xA000-0xFDFF: CS is low during the access](assets/figures/appendix/cpu-read-b.svg)

b) `0xA000-0xFDFF`
{ .sub }
</div>
</div>
<figcaption>External bus CPU read machine cycles</figcaption>
</figure>

### Pinout pair

<div class="cols" markdown>
<figure class="fig" markdown>
![Pinout of the DMG and SGB CPU, 80 pins](assets/images/DMG-CPU-pinout.svg){ width="100%" }
<figcaption>DMG/SGB CPU (Sharp QFP080-P-1420)</figcaption>
</figure>
<figure class="fig" markdown>
![Pinout of the MBC1 mapper, 24 pins](assets/images/MBC1-pinout.svg){ width="50%" }
<figcaption markdown="span">MBC1 (Sharp SOP24-P-450) [[Tauwasser, MBC1]](references.md#tauwasser_mbc1)</figcaption>
</figure>
</div>

## Code listing

<figure class="listing" markdown>

```python
--8<-- "code-snippets/mbc1_rom_dump.py"
```

<figcaption>Python <span class="nobr">pseudo-code</span> for MBC1 ROM dumping</figcaption>
</figure>

## Instruction entries

### LD r, n: Load register (immediate) { #op-LD_r_n }

Load to the 8-bit register `r`, the immediate data `n`.

<div class="facts" markdown>

Opcode
:   `0b00xxx110`/various

Duration
:   2 machine cycles

Length
:   2 bytes: opcode + `n`

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of LD r, n](assets/figures/instruction-timing/LD_r_n-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x06: # example: LD B, n
      B = read_memory(addr=PC); PC = PC + 1
    ```

=== "Detailed"

    ![Detailed timing of LD r, n](assets/figures/instruction-timing/LD_r_n-detailed.svg)

    ```python
    # M2
    if IR == 0x06: # example: LD B, n
      Z = read_memory(addr=PC); PC = PC + 1
      # M3/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1; B = Z
    ```

### RLCA: Rotate left circular (accumulator) { #op-RLCA }

Rotates the 8-bit A register value left in a circular manner (carry flag is updated but not used).

Every bit is shifted to the left (e.g. bit 1 value is copied from bit 0). Bit 7 is copied both to bit 0 and the carry flag. Note that unlike the related RLC r instruction, RLCA always sets the zero flag to 0 without looking at the resulting value of the calculation.

![Bits of the A register and the carry flag before and after RLCA](assets/figures/bit-visualizations/RLCA.svg)

<div class="facts" markdown>

Opcode
:   `0b00000111`/`0x07`

Duration
:   1 machine cycle

Length
:   1 byte: opcode

Flags
:   Z = 0, N = 0, H = 0, C = ★

</div>

=== "Simple"

    ![Simple timing of RLCA](assets/figures/instruction-timing/RLCA-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x07:
      b7 = A[7]
      A = from_bits(7..1=A[6..0], 0=b7)
      flags.Z = 0
      flags.N = 0
      flags.H = 0
      flags.C = 1 if b7 else 0
    ```

=== "Detailed"

    ![Detailed timing of RLCA](assets/figures/instruction-timing/RLCA-detailed.svg)

    ```python
    # M2/M1
    if IR == 0x07:
      b7 = A[7]
      result = from_bits(7..1=A[6..0], 0=b7)
      A = result
      flags.Z = 0
      flags.N = 0
      flags.H = 0
      flags.C = 1 if b7 else 0
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

### JP cc, nn: Jump (conditional) { #op-JP_cc }

Conditional jump to the absolute address specified by the 16-bit operand `nn`, depending on the condition `cc`.

Note that the operand (absolute address) is read even when the condition is false!

<div class="facts" markdown>

Opcode
:   `0b110xx010`/various

Duration
:   4 machine cycles (cc=true)<br>
    3 machine cycles (cc=false)

Length
:   3 bytes: opcode + LSB(`nn`) + MSB(`nn`)

Flags
:   -

</div>

=== "Simple"

    _cc=true_
    { .cc }

    ![Simple timing of JP cc, nn when the condition is true](assets/figures/instruction-timing/JP_cc-simple-true.svg)

    _cc=false_
    { .cc }

    ![Simple timing of JP cc, nn when the condition is false](assets/figures/instruction-timing/JP_cc-simple-false.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xC2: # example: JP NZ, nn
      nn_lsb = read_memory(addr=PC); PC = PC + 1
      nn_msb = read_memory(addr=PC); PC = PC + 1
      nn = unsigned_16(lsb=nn_lsb, msb=nn_msb)
      if !flags.Z: # cc=true
        PC = nn
    ```

=== "Detailed"

    _cc=true_
    { .cc }

    ![Detailed timing of JP cc, nn when the condition is true](assets/figures/instruction-timing/JP_cc-detailed-true.svg)

    _cc=false_
    { .cc }

    ![Detailed timing of JP cc, nn when the condition is false](assets/figures/instruction-timing/JP_cc-detailed-false.svg)

    ```python
    # M2
    if IR == 0xC2: # example: JP NZ, nn
      Z = read_memory(addr=PC); PC = PC + 1
      # M3
      W = read_memory(addr=PC); PC = PC + 1
      if !flags.Z: # cc=true
        # M4
        PC = WZ
        # M5/M1
        IR, intr = fetch_cycle(addr=PC); PC = PC + 1
      else: # cc=false
        # M4/M1
        IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```
