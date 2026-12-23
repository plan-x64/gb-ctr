# Suspected bugs

The site keeps the content of the original document as it was, mistakes included. This page lists what looks wrong. It was added during the conversion to a website, and the original author has not confirmed any of it.

Each technical bug has a striped "Suspected bug" box on its page, and the affected code lines and table cells are marked. The numbers in the tables link to the boxes.

## Pseudocode and timing diagrams

<div class="scroll" markdown>

| Bug | Page | What looks wrong | Probably correct |
|---|---|---|---|
| [Bug 1](../cpu/instruction-set/rotate-shift-bit.md#bug-1) | [RRC r](../cpu/instruction-set/rotate-shift-bit.md#bug-1) | Neither listing rotates the register | Bit 0 moves to bit 7, and the others move right |
| [Bug 2](../cpu/instruction-set/rotate-shift-bit.md#bug-2) | [SLA (HL)](../cpu/instruction-set/rotate-shift-bit.md#bug-2) | "Simple" listing: no write to memory, and the zero flag is set from B | Write the result, and set the flag from it |
| [Bug 3](../cpu/instruction-set/rotate-shift-bit.md#bug-3) | [SRA (HL)](../cpu/instruction-set/rotate-shift-bit.md#bug-3) | Both listings clear bit 7; the "Simple" one also doesn't write to memory | Keep bit 7, and write the result |
| [Bug 4](../cpu/instruction-set/8-bit-arithmetic.md#bug-4) | [CP n](../cpu/instruction-set/8-bit-arithmetic.md#bug-4) | "Detailed" listing: the last fetch is missing | End with `fetch_cycle` |
| [Bug 5](../cpu/instruction-set/16-bit-loads.md#bug-5) | [LD (nn), SP](../cpu/instruction-set/16-bit-loads.md#bug-5) | "Simple" timing diagram: SPH is written before SPL | SPL in M4, SPH in M5 |
| [Bug 6](../cpu/instruction-set/control-flow.md#bug-6) | [RET cc](../cpu/instruction-set/control-flow.md#bug-6) | "Detailed" listing: a cycle is labelled `# M3` | `# M3/M1` |

</div>

## Hardware facts

<div class="scroll" markdown>

| Bug | Page | What looks wrong | Probably correct |
|---|---|---|---|
| [Bug 7](../console/clocks.md#bug-7) | [Clocks](../console/clocks.md#bug-7) | 2<sup>22</sup> MHz | 2<sup>22</sup> Hz |
| [Bug 8](../console/clocks.md#bug-8) | [Clocks](../console/clocks.md#bug-8) | SNES NTSC clock of 21.447 MHz | 21.477 MHz |
| [Bug 9](../cartridges/mbc5.md#bug-9) | [MBC5 mapper chip](../cartridges/mbc5.md#bug-9) | ROMB1 is bit 9 of the bank number | Bit 8 |
| [Bug 10](../cartridges/mbc2.md#bug-10) | [MBC2 mapper chip](../cartridges/mbc2.md#bug-10) | ROMB description skips bits 7-4 | Unimplemented, ignored during writes |
| [Bug 11](memory-map.md#bug-11) | [Memory map tables](memory-map.md#bug-11) | VBK has two bits | One bit |
| [Bug 12](memory-map.md#bug-12) | [Memory map tables](memory-map.md#bug-12) | Register `0xFF69` is called BPCD | BCPD |
| [Bug 13](memory-map.md#bug-13) | [Memory map tables](memory-map.md#bug-13) | SVBK has two bits | Three bits |

</div>

## How sure are these?

- **Bugs 1-6, 10 and 12** contradict something else in the document: the text, the other listing, a diagram or a neighbouring entry.
- **Bug 7** is arithmetic: 4.194304 MHz is 2<sup>22</sup> Hz.
- **Bug 8** was checked against the [SNESdev Wiki](https://snes.nesdev.org/wiki/Timing).
- **Bug 9** depends on whether bits are counted from 0 or 1. The rest of the document counts from 0.
- **Bugs 11 and 13** were checked against Pan Docs [[Pan Docs]](../references.md#pandocs), not against real hardware.

## Wording and notation

These don't change the meaning, so they have no box on their pages.

<div class="scroll" markdown>

| Page | As written | Probably meant |
|---|---|---|
| [Introduction to console architecture](../console/intro.md) | several millions units | several million units |
| [Introduction to console architecture](../console/intro.md) | distiction | distinction |
| [Sharp SM83 CPU core: History](../cpu/intro.md#history) | in much more detailed manner | in a much more detailed manner |
| [CPU core timing](../cpu/timing.md#fetchexecute-overlap) | a SM83 CPU core | an SM83 CPU core |
| [JR cc, e](../cpu/instruction-set/control-flow.md#op-JR_cc) | listings without an example comment | `# example: JR NZ, e` |
| [MBC1: ROM area](../cartridges/mbc1.md#rom-in-the-0x0000-0x7fff-area) | addess range | address range |
| [MBC1: ROM area](../cartridges/mbc1.md#rom-in-the-0x0000-0x7fff-area) | less ROM address pins | fewer ROM address pins |
| [MBC1: ROM area](../cartridges/mbc1.md#rom-in-the-0x0000-0x7fff-area) | BANK 1 and BANK 2 in the examples | BANK1 and BANK2 |
| [MBC1: Detecting multicarts](../cartridges/mbc1.md#detecting-multicarts) | a 8 Mbit cart | an 8 Mbit cart |
| [MBC30 mapper chip](../cartridges/mbc30.md) | between accessible and the physical amounts | between the accessible and physical amounts |
| [HuC-1 mapper chip](../cartridges/huc1.md) | a LED | an LED |
| [HuC-3 mapper chip](../cartridges/huc3.md) | real-time-clock | real-time clock |

</div>

Sections that say `TODO` are unfinished in the original, so they are not listed here.
