---
hide:
  - toc
---

# Introduction to game cartridges

Unlike more modern consoles, Game Boys do not have dedicated internal memory meant for storing digital copies of games. Instead, games were sold as physical cartridges that could be inserted into the console. A physical cartridge is essentially a pluggable daughterboard with its own electronics.

## Cartridge address space areas

The Game Boy CPU has a 16-bit address bus, giving it a 64 KiB address space (= 65536 possible addresses). Two regions of this space are reserved for a connected cartridge:

- a 32 KiB range in lower address space at `0x0000-0x7FFF`
- an 8 KiB range in upper address space at `0xA000-0xBFFF`

<figure class="fig" markdown>
![Address space from 0x0000 to 0xFFFF with the cartridge lower 32 KiB range 0x0000-0x7FFF and the cartridge upper 8 KiB range 0xA000-0xBFFF highlighted](../assets/figures/cartridges/cartridge-areas.svg)
<figcaption>Cartridge address space areas</figcaption>
</figure>

The SoC makes no assumption about the practical purpose of these areas, and simply permits the cartridge to react to reads and writes from the CPU core when the target address is in these areas. If no cartridge is connected, reads from these areas return the undriven external bus value ([Undriven bus values](../console/memory-buses.md#undriven-bus)) and writes have no effect. The same thing applies if a cartridge _is_ connected but it simply doesn't react to the read or write (for example, when attempting to read RAM on a RAM-less cartridge).

## Standard cartridge address space conventions

All genuine cartridges follow these conventions with only minor differences between them:

- The lower range `0x0000-0x7FFF` is typically divided into two 16 KiB banks: a fixed bank at `0x0000-0x3FFF` and a switchable bank at `0x4000-0x7FFF`. Simple cartridges with at most 32 KiB of ROM need no bank switching at all.

- The upper range `0xA000-0xBFFF` is typically mapped to RAM or cartridge hardware registers. This 8 KiB range could be the entire RAM, or a switchable bank if the total RAM size is larger than it.

<figure class="fig" markdown>
![Address space from 0x0000 to 0xFFFF with the 16 KiB fixed ROM bank at 0x0000-0x3FFF, the 16 KiB switchable ROM bank at 0x4000-0x7FFF and 8 KiB of RAM, if present, at 0xA000-0xBFFF](../assets/figures/cartridges/cartridge-conventions.svg)
<figcaption>Standard cartridge address space conventions</figcaption>
</figure>

Remember that these are just conventions. _A custom cartridge could do anything with the reads and writes it sees targeting these areas_: for example, it could use `0x0000-0x7FFF` for RAM, split ROM into tiny switchable 1 KiB banks, or map custom registers to any address. The only requirement is that the cartridge follows the simple parallel bus "protocol" of reacting to accesses in the cartridge areas and never responding to others.
