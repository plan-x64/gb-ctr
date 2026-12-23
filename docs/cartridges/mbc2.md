# MBC2 mapper chip

MBC2 supports ROM sizes up to 2 Mbit (16 banks of `0x4000` bytes) and includes an internal 512x4 bit RAM array, which is its unique feature. The information in this section is based on my MBC2 research, Tauwasser's research notes [[Tauwasser, MBC2]](../references.md#tauwasser_mbc2), and Pan Docs [[Pan Docs]](../references.md#pandocs).

!!! speculation

    MBC1 is strictly more powerful than MBC2 because it supports more ROM and RAM. This raises a very important question: why does MBC2 exist? It's possible that Nintendo tried to integrate a small amount of RAM on the MBC chip for cost reasons, but it seems that this didn't work out very well since all later MBCs revert this design decision and use separate RAM chips.

## MBC2 registers

!!! caveat

    These registers don't have any standard names and are usually referred to using one of their addresses or purposes instead. This document uses names to clarify which register is meant when referring to one.

The MBC2 chip includes two registers that affect the behaviour of the chip. The registers are mapped a bit differently compared to other MBCs. Both registers are accessible within `0x0000-0x3FFF`, and within that range, the register is chosen based on the A8 address signal. In practice, this means that the registers are mapped to memory in an alternating pattern. For example, `0x0000`, `0x2000` and `0x3000` are RAMG, and `0x0100`, `0x2100` and `0x3100` are ROMB. Both registers are smaller than 8 bits, and unused bits are simply ignored during writes. The registers are not directly readable.

<figure class="reg" markdown>
<figcaption markdown="span">`0x0000-0x3FFF` when A8=`0b0` - RAMG - MBC2 RAM gate register</figcaption>
<div class="scroll">
<table class="reg">
<tr><td>U</td><td>U</td><td>U</td><td>U</td><td>W-0</td><td>W-0</td><td>W-0</td><td>W-0</td></tr>
<tr><td class="unimpl"></td><td class="unimpl"></td><td class="unimpl"></td><td class="unimpl"></td><td colspan="4">RAMG&lt;3:0&gt;</td></tr>
<tr><td>bit 7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>bit 0</td></tr>
</table>
</div>
</figure>

bit 7-4
:   **Unimplemented**: Ignored during writes

bit 3-0
:   **RAMG<3:0>**: RAM gate register<br>
    `0b1010` = enable access to chip RAM<br>
    All other values disable access to chip RAM

The 4-bit MBC2 RAMG register works in a similar manner as MBC1 RAMG, so the upper bits don't matter and only the bit pattern `0b1010` enables access to RAM.

When RAM access is disabled, all writes to the external RAM area `0xA000-0xBFFF` are ignored, and reads return the undriven external bus value ([Undriven bus values](../console/memory-buses.md#undriven-bus)). Pan Docs recommends disabling RAM when it's not being accessed to protect the contents [[Pan Docs]](../references.md#pandocs).

!!! speculation

    We don't know the physical implementation of RAMG, but it's certainly possible that the `0b1010` bit pattern check is done at write time and the register actually consists of just a single bit.

<figure class="reg" markdown>
<figcaption markdown="span">`0x0000-0x3FFF` when A8=`0b1` - ROMB - MBC2 ROM bank register</figcaption>
<div class="scroll">
<table class="reg">
<tr><td>U</td><td>U</td><td>U</td><td>U</td><td>W-0</td><td>W-0</td><td>W-0</td><td>W-1</td></tr>
<tr><td class="unimpl"></td><td class="unimpl"></td><td class="unimpl"></td><td class="unimpl"></td><td colspan="4">ROMB&lt;3:0&gt;</td></tr>
<tr><td>bit 7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>bit 0</td></tr>
</table>
</div>
</figure>

!!! suspect "Suspected bug 10 in the original document"

    **Wrong:** the description below skips bits 7-4, although the table above shows them.
    { #bug-10 }

    **Probably correct:** an entry "bit 7-4: **Unimplemented**: Ignored during writes", as for the RAMG register.

    The original content is left unchanged. See [all suspected bugs](../appendix/suspected-bugs.md).

bit 3-0
:   **ROMB<3:0>**: ROM bank register<br>
    Never contains the value `0b0000`.<br>
    If `0b0000` is written, the resulting value will be `0b0001` instead.

The 4-bit ROMB register is used as the ROM bank number when the CPU accesses the `0x4000-0x7FFF` memory area.

Like MBC1 BANK1, the MBC2 ROMB register doesn't allow zero (bit pattern `0b0000`) in the register, so any attempt to write `0b0000` writes `0b0001` instead.

## ROM in the `0x0000-0x7FFF` area

In MBC2 cartridges, the A0-A13 cartridge bus signals are connected directly to the corresponding ROM pins, and the remaining ROM pins (A14-A17) are controlled by the MBC2. These remaining pins form the ROM bank number.

When the `0x0000-0x3FFF` address range is accessed, the effective bank number is always 0.

When the `0x4000-0x7FFF` address range is accessed, the effective bank number is the current ROMB register value.

<figure class="tbl" markdown>
<div class="scroll">
<table class="addrmap">
<tr><td></td><td colspan="2">ROM address bits</td></tr>
<tr><td>Accessed address</td><td>Bank number</td><td>Address within bank</td></tr>
<tr><td></td><td>17-14</td><td>13-0</td></tr>
<tr><td><code>0x0000-0x3FFF</code></td><td><code>0b0000</code></td><td>A&lt;13:0&gt;</td></tr>
<tr><td><code>0x4000-0x7FFF</code></td><td>ROMB</td><td>A&lt;13:0&gt;</td></tr>
</table>
</div>
<figcaption>Mapping of physical ROM address bits in MBC2 carts</figcaption>
</figure>

## RAM in the `0xA000-0xBFFF` area

All MBC2 carts include SRAM, because it is located directly inside the MBC2 chip. These cartridges never use a separate RAM chip, but battery backup circuitry and a battery are optional. If RAM is not enabled with the RAMG register, all reads return the undriven external bus value ([Undriven bus values](../console/memory-buses.md#undriven-bus)) and writes have no effect.

MBC2 RAM is only 4-bit RAM, so the upper 4 bits of data do not physically exist in the chip. When writing to it, the upper 4 bits are ignored. When reading from it, the upper 4 data signals are not driven by the chip, so they return the undriven external bus value ([Undriven bus values](../console/memory-buses.md#undriven-bus)), which is usually `1` but should not be relied on.

MBC2 RAM consists of 512 addresses, so only A0-A8 matter when accessing the RAM region. There is no banking, and the `0xA000-0xBFFF` area is larger than the RAM, so the addresses wrap around. For example, accessing `0xA000` is the same as accessing `0xA200`, so it is possible to write to the former address and later read the written data using the latter address.

<figure class="tbl" markdown>
<div class="scroll">
<table class="addrmap">
<tr><td></td><td>RAM address bits</td></tr>
<tr><td>Accessed address</td><td></td></tr>
<tr><td></td><td>8-0</td></tr>
<tr><td><code>0xA000-0xBFFF</code></td><td>A&lt;8:0&gt;</td></tr>
</table>
</div>
<figcaption>Mapping of physical RAM address bits in MBC2 carts</figcaption>
</figure>

## Dumping MBC2 carts

MBC2 cartridges are very simple to dump. The total number of banks is read from the header, and each bank is read one byte at a time. ROMB zero adjustment must be considered in the ROM dumping code, but this only means that bank 0 should be read from `0x0000-0x3FFF` and not from `0x4000-0x7FFF` like other banks.

<figure class="listing" markdown>

```python
--8<-- "code-snippets/mbc2_rom_dump.py"
```

<figcaption>Python <span class="nobr">pseudo-code</span> for MBC2 ROM dumping</figcaption>
</figure>
