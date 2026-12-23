# MBC1 mapper chip

The majority of games for the original Game Boy use the MBC1 chip. MBC1 supports ROM sizes up to 16 Mbit (128 banks of `0x4000` bytes) and RAM sizes up to 256 Kbit (4 banks of `0x2000` bytes). The information in this section is based on my MBC1 research, Tauwasser's research notes [[Tauwasser, MBC1]](../references.md#tauwasser_mbc1), and Pan Docs [[Pan Docs]](../references.md#pandocs).

## MBC1 registers

!!! caveat

    These registers don't have any standard names and are usually referred to using their address ranges or purposes instead. This document uses names to clarify which register is meant when referring to one.

The MBC1 chip includes four registers that affect the behaviour of the chip. Of the cartridge bus address signals, only A13-A15 are connected to the MBC, so lower address bits don't matter when the CPU is accessing the MBC and all registers are effectively mapped to address ranges instead of single addresses. All registers are smaller than 8 bits, and unused bits are simply ignored during writes. The registers are not directly readable.

<figure class="reg" markdown>
<figcaption markdown="span">`0x0000-0x1FFF` - RAMG - MBC1 RAM gate register</figcaption>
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

The RAMG register is used to enable access to the cartridge SRAM if one exists on the cartridge circuit board. RAM access is disabled by default but can be enabled by writing to the `0x0000-0x1FFF` address range a value with the bit pattern `0b1010` in the lower nibble. Upper bits don't matter, but any other bit pattern in the lower nibble disables access to RAM.

When RAM access is disabled, all writes to the external RAM area `0xA000-0xBFFF` are ignored, and reads return the undriven external bus value ([Undriven bus values](../console/memory-buses.md#undriven-bus)). Pan Docs recommends disabling RAM when it's not being accessed to protect the contents [[Pan Docs]](../references.md#pandocs).

!!! speculation

    We don't know the physical implementation of RAMG, but it's certainly possible that the `0b1010` bit pattern check is done at write time and the register actually consists of just a single bit.

<figure class="reg" markdown>
<figcaption markdown="span">`0x2000-0x3FFF` - BANK1 - MBC1 bank register 1</figcaption>
<div class="scroll">
<table class="reg">
<tr><td>U</td><td>U</td><td>U</td><td>W-0</td><td>W-0</td><td>W-0</td><td>W-0</td><td>W-1</td></tr>
<tr><td class="unimpl"></td><td class="unimpl"></td><td class="unimpl"></td><td colspan="5">BANK1&lt;4:0&gt;</td></tr>
<tr><td>bit 7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>bit 0</td></tr>
</table>
</div>
</figure>

bit 7-5
:   **Unimplemented**: Ignored during writes

bit 4-0
:   **BANK1<4:0>**: Bank register 1<br>
    Never contains the value `0b00000`.<br>
    If `0b00000` is written, the resulting value will be `0b00001` instead.

The 5-bit BANK1 register is used as the lower 5 bits of the ROM bank number when the CPU accesses the `0x4000-0x7FFF` memory area.

MBC1 doesn't allow the BANK1 register to contain zero (bit pattern `0b00000`), so the initial value at reset is `0b00001` and attempting to write `0b00000` will write `0b00001` instead. This makes it impossible to read banks `0x00`, `0x20`, `0x40` and `0x60` from the `0x4000-0x7FFF` memory area, because those bank numbers have `0b00000` in the lower bits. Due to the zero value adjustment, requesting any of these banks actually requests the next bank (e.g. `0x21` instead of `0x20`).

<figure class="reg" markdown>
<figcaption markdown="span">`0x4000-0x5FFF` - BANK2 - MBC1 bank register 2</figcaption>
<div class="scroll">
<table class="reg">
<tr><td>U</td><td>U</td><td>U</td><td>U</td><td>U</td><td>U</td><td>W-0</td><td>W-0</td></tr>
<tr><td class="unimpl"></td><td class="unimpl"></td><td class="unimpl"></td><td class="unimpl"></td><td class="unimpl"></td><td class="unimpl"></td><td colspan="2">BANK2&lt;1:0&gt;</td></tr>
<tr><td>bit 7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>bit 0</td></tr>
</table>
</div>
</figure>

bit 7-2
:   **Unimplemented**: Ignored during writes

bit 1-0
:   **BANK2<1:0>**: Bank register 2

The 2-bit BANK2 register can be used as the upper bits of the ROM bank number, or as the 2-bit RAM bank number. Unlike BANK1, BANK2 doesn't disallow zero, so all 2-bit values are possible.

<figure class="reg" markdown>
<figcaption markdown="span">`0x6000-0x7FFF` - MODE - MBC1 mode register</figcaption>
<div class="scroll">
<table class="reg">
<tr><td>U</td><td>U</td><td>U</td><td>U</td><td>U</td><td>U</td><td>U</td><td>W-0</td></tr>
<tr><td class="unimpl"></td><td class="unimpl"></td><td class="unimpl"></td><td class="unimpl"></td><td class="unimpl"></td><td class="unimpl"></td><td class="unimpl"></td><td>MODE</td></tr>
<tr><td>bit 7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>bit 0</td></tr>
</table>
</div>
</figure>

bit 7-1
:   **Unimplemented**: Ignored during writes

bit 0
:   **MODE**: Mode register<br>
    `0b1` = BANK2 affects accesses to `0x0000-0x3FFF`, `0x4000-0x7FFF`, `0xA000-0xBFFF`<br>
    `0b0` = BANK2 affects only accesses to `0x4000-0x7FFF`

The MODE register determines how the BANK2 register value is used during memory accesses.

!!! warning

    Most documentation, including Pan Docs [[Pan Docs]](../references.md#pandocs), calls value `0b0` ROM banking mode, and value `0b1` RAM banking mode. This terminology reflects the common use cases, but "RAM banking" is slightly misleading because value `0b1` also affects ROM reads in multicart cartridges and cartridges that have a 8 or 16 Mbit ROM chip.

## ROM in the `0x0000-0x7FFF` area

In MBC1 cartridges, the A0-A13 cartridge bus signals are connected directly to the corresponding ROM pins, and the remaining ROM pins (A14-A20) are controlled by the MBC1. These remaining pins form the ROM bank number.

When the `0x0000-0x3FFF` address range is accessed, the effective bank number depends on the MODE register. In MODE `0b0` the bank number is always 0, but in MODE `0b1` it's formed by shifting the BANK2 register value left by 5 bits.

When the `0x4000-0x7FFF` addess range is accessed, the effective bank number is always a combination of BANK1 and BANK2 register values.

If the cartridge ROM is smaller than 16 Mbit, there are less ROM address pins to connect to and therefore some bank number bits are ignored. For example, 4 Mbit ROMs only need a 5-bit bank number, so the BANK2 register value is always ignored because those bits are simply not connected to the ROM.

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

### ROM banking example 1

Let's assume we have previously written `0x12` to the BANK1 register and `0b01` to the BANK2 register. The effective bank number during ROM reads depends on which address range we read and on the value of the MODE register:

<div class="scroll left">
<table class="bits">
<tr><th>Value of the BANK 1 register</th><td>0b<span class="bank1">10010</span></td><td></td></tr>
<tr><th>Value of the BANK 2 register</th><td>0b<span class="bank2">01</span></td><td></td></tr>
<tr><th>Effective ROM bank number<br>(reading <code>0x4000-0x7FFF</code>)</th><td>0b<span class="bank2">01</span><span class="bank1">10010</span></td><td>(= 50 = <code>0x32</code>)</td></tr>
<tr><th>Effective ROM bank number<br>(reading <code>0x0000-0x3FFF</code>, MODE = <code>0b0</code>)</th><td>0b<span class="pass">00</span><span class="pass">00000</span></td><td>(= 0 = <code>0x00</code>)</td></tr>
<tr><th>Effective ROM bank number<br>(reading <code>0x0000-0x3FFF</code>, MODE = <code>0b1</code>)</th><td>0b<span class="bank2">01</span><span class="pass">00000</span></td><td>(= 32 = <code>0x20</code>)</td></tr>
</table>
</div>

### ROM banking example 2

Let's assume we have previously requested ROM bank number 68, MBC1 mode is `0b0`, and we are now reading a byte from `0x72A7`. The actual physical ROM address that will be read is going to be `0x1132A7` and is constructed in the following way:

<div class="scroll left">
<table class="bits">
<tr><th>Value of the BANK 1 register</th><td>0b<span class="bank1">00100</span></td><td></td></tr>
<tr><th>Value of the BANK 2 register</th><td>0b<span class="bank2">10</span></td><td></td></tr>
<tr><th>ROM bank number</th><td>0b<span class="bank2">10</span><span class="bank1">00100</span></td><td>(= 68 = <code>0x44</code>)</td></tr>
<tr><th>Address being read</th><td>0b<span class="pass">01</span><span class="addr">11 0010 1010 0111</span></td><td>(= <code>0x72A7</code>)</td></tr>
<tr><th>Actual physical ROM address</th><td>0b<span class="bank2">1 0</span><span class="bank1">001 00</span><span class="addr">11 0010 1010 0111</span></td><td>(= <code>0x1132A7</code>)</td></tr>
</table>
</div>

## RAM in the `0xA000-0xBFFF` area

Some MBC1 carts include SRAM, which is mapped to the `0xA000-0xBFFF` area. If no RAM is present, or RAM is not enabled with the RAMG register, all reads return the undriven external bus value ([Undriven bus values](../console/memory-buses.md#undriven-bus)) and writes have no effect.

On boards that have RAM, the A0-A12 cartridge bus signals are connected directly to the corresponding RAM pins, and pins A13-A14 are controlled by the MBC1. Most of the time the RAM size is 64 Kbit, which corresponds to a single bank of `0x2000` bytes. With larger RAM sizes the BANK2 register value can be used for RAM banking to provide the two high address bits.

In MODE `0b0` the BANK2 register value is not used, so the first RAM bank is always mapped to the `0xA000-0xBFFF` area. In MODE `0b1` the BANK2 register value is used as the bank number.

<figure class="tbl" markdown>
<div class="scroll">
<table class="addrmap">
<tr><td></td><td colspan="2">RAM address bits</td></tr>
<tr><td>Accessed address</td><td>Bank number</td><td>Address within bank</td></tr>
<tr><td></td><td>14-13</td><td>12-0</td></tr>
<tr><td><code>0xA000-0xBFFF</code>, MODE = <code>0b0</code></td><td><code>0b00</code></td><td>A&lt;12:0&gt;</td></tr>
<tr><td><code>0xA000-0xBFFF</code>, MODE = <code>0b1</code></td><td>BANK2</td><td>A&lt;12:0&gt;</td></tr>
</table>
</div>
<figcaption>Mapping of physical RAM address bits in MBC1 carts</figcaption>
</figure>

### RAM banking example 1

Let's assume we have previously written `0b10` to the BANK2 register, MODE is `0b1`, RAMG is `0b1010` and we are now reading a byte from `0xB123`. The actual physical RAM address that will be read is going to be `0x5123` and is constructed in the following way:

<div class="scroll left">
<table class="bits">
<tr><th>Value of the BANK 2 register</th><td>0b<span class="bank2">10</span></td><td></td></tr>
<tr><th>Address being read</th><td>0b<span class="pass">101</span><span class="addr">1 0001 0010 0011</span></td><td>(= <code>0xB123</code>)</td></tr>
<tr><th>Actual physical RAM address</th><td>0b<span class="bank2">10</span><span class="addr">1 0001 0010 0011</span></td><td>(= <code>0x5123</code>)</td></tr>
</table>
</div>

## MBC1 multicarts ("MBC1M")

MBC1 is also used in a couple of "multicart" cartridges, which include more than one game on the same cartridge. These cartridges use the same regular MBC1 chip, but the circuit board is wired a bit differently. This alternative wiring is sometimes called "MBC1M", but technically the mapper chip is the same. All known MBC1 multicarts use 8 Mbit ROMs, so there's no definitive wiring for other ROM sizes.

In MBC1 multicarts bit 4 of the BANK1 register is not physically connected to anything, so it's skipped. This means that the bank number is actually a 6-bit number. In all known MBC1 multicarts the games reserve 16 banks each, so BANK2 can actually be considered "game number", while BANK1 is the internal bank number within the selected game. At reset BANK2 is `0b00`, and the "game" in this slot is actually a game selection menu. The menu code selects MODE `0b1` and writes the game number to BANK2 once the user selects a game.

From a ROM banking point of view, multicarts simply skip bit 4 of the BANK1 register, but otherwise the behaviour is the same. MODE `0b1` guarantees that all ROM accesses, including accesses to `0x0000-0x3FFF`, use the BANK2 register value.

<figure class="tbl" markdown>
<div class="scroll">
<table class="addrmap">
<tr><td></td><td colspan="3">ROM address bits</td></tr>
<tr><td>Accessed address</td><td colspan="2">Bank number</td><td>Address within bank</td></tr>
<tr><td></td><td>19-18</td><td>17-14</td><td>13-0</td></tr>
<tr><td><code>0x0000-0x3FFF</code>, MODE = <code>0b0</code></td><td><code>0b00</code></td><td><code>0b0000</code></td><td>A&lt;13:0&gt;</td></tr>
<tr><td><code>0x0000-0x3FFF</code>, MODE = <code>0b1</code></td><td>BANK2</td><td><code>0b0000</code></td><td>A&lt;13:0&gt;</td></tr>
<tr><td><code>0x4000-0x7FFF</code></td><td>BANK2</td><td>BANK1&lt;3:0&gt;</td><td>A&lt;13:0&gt;</td></tr>
</table>
</div>
<figcaption>Mapping of physical ROM address bits in MBC1 multicarts</figcaption>
</figure>

### ROM banking example 1

Let's assume we have previously requested "game number" 3 (= `0b11`) and ROM bank number 29 (= `0x1D`), MBC1 mode is `0b1`, and we are now reading a byte from `0x6C15`. The actual physical ROM address that will be read is going to be `0xF6C15` and is constructed in the following way:

<div class="scroll left">
<table class="bits">
<tr><th>Value of the BANK 1 register</th><td>0b<span class="pass">1</span><span class="bank1">1101</span></td><td></td></tr>
<tr><th>Value of the BANK 2 register</th><td>0b<span class="bank2">11</span></td><td></td></tr>
<tr><th>ROM bank number</th><td>0b<span class="bank2">11</span><span class="bank1">1101</span></td><td>(= 61 = <code>0x3D</code>)</td></tr>
<tr><th>Address being read</th><td>0b<span class="pass">01</span><span class="addr">10 1100 0001 0101</span></td><td>(= <code>0x6C15</code>)</td></tr>
<tr><th>Actual physical ROM address</th><td>0b<span class="bank2">11</span><span class="bank1">11 01</span><span class="addr">10 1100 0001 0101</span></td><td>(= <code>0xF6C15</code>)</td></tr>
</table>
</div>

### Detecting multicarts

MBC1 multicarts are not detectable by simply looking at the ROM header, because the ROM type value is just one of the normal MBC1 values. However, detection is possible by going through BANK2 values and looking at "bank 0" of each multicart game and doing some heuristics based on the header data. All the included games, including the game selection menu, have proper header data. One example of a good heuristic is logo data verification.

So, if you have a 8 Mbit cart with MBC1, first assume that it's a multicart and bank numbers are 6-bit values. Set BANK1 to zero and loop through the four possible BANK2 values while checking the data at `0x0104-0x0133`. In other words, check logo data starting from physical ROM locations `0x00104`, `0x40104`, `0x80104`, and `0xC0104`. If proper logo data exists with most of the BANK2 values, the cart is most likely a multicart. Note that multicarts can just have two actual games, so one of the locations might not have the header data in place.

## Dumping MBC1 carts

MBC1 cartridge dumping is fairly straightforward with the right hardware. The total number of banks is read from the header, and each bank is read one byte at a time. However, BANK1 register zero-adjustment and multicart cartridges need to be considered in ROM dumping code.

Banks `0x20`, `0x40` and `0x60` can only be read from the `0x0000-0x3FFF` memory area and only when MODE register value is `0b1`. Using MODE `0b1` has no undesirable effects when doing ROM dumping, so using it at all times is recommended for simplicity.

Multicarts should be detected using the logo check described earlier, and if a multicart is detected, BANK1 should be considered a 4-bit register in the dumping code.

<figure class="listing" markdown>

```python
--8<-- "code-snippets/mbc1_rom_dump.py"
```

<figcaption>Python <span class="nobr">pseudo-code</span> for MBC1 ROM dumping</figcaption>
</figure>
