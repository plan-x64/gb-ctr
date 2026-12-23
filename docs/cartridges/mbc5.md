# MBC5 mapper chip

The majority of games for Game Boy Color use the MBC5 chip. MBC5 supports ROM sizes up to 64 Mbit (512 banks of `0x4000` bytes), and RAM sizes up to 1 Mbit (16 banks of `0x2000` bytes). The information in this section is based on my MBC5 research, and The Cycle-Accurate Game Boy Docs [[TCAGBD]](../references.md#tcagbd).

## MBC5 registers

<figure class="reg" markdown>
<figcaption markdown="span">`0x0000-0x1FFF` - RAMG - MBC5 RAM gate register</figcaption>
<div class="scroll">
<table class="reg">
<tr><td>W-0</td><td>W-0</td><td>W-0</td><td>W-0</td><td>W-0</td><td>W-0</td><td>W-0</td><td>W-0</td></tr>
<tr><td colspan="8">RAMG&lt;7:0&gt;</td></tr>
<tr><td>bit 7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>bit 0</td></tr>
</table>
</div>
</figure>

bit 7-0
:   **RAMG<7:0>**: RAM gate register<br>
    `0b00001010` = enable access to cartridge RAM<br>
    All other values disable access to cartridge RAM

The 8-bit MBC5 RAMG register works in a similar manner as MBC1 RAMG, but it is a full 8-bit register so upper bits matter when writing to it. Only `0b00001010` enables RAM access, and all other values (including `0b10001010` for example) disable access to RAM.

When RAM access is disabled, all writes to the external RAM area `0xA000-0xBFFF` are ignored, and reads return the undriven external bus value ([Undriven bus values](../console/memory-buses.md#undriven-bus)). Pan Docs recommends disabling RAM when it's not being accessed to protect the contents [[Pan Docs]](../references.md#pandocs).

!!! speculation

    We don't know the physical implementation of RAMG, but it's certainly possible that the `0b00001010` bit pattern check is done at write time and the register actually consists of just a single bit.

<figure class="reg" markdown>
<figcaption markdown="span">`0x2000-0x2FFF` - ROMB0 - MBC5 lower ROM bank register</figcaption>
<div class="scroll">
<table class="reg">
<tr><td>W-0</td><td>W-0</td><td>W-0</td><td>W-0</td><td>W-0</td><td>W-0</td><td>W-0</td><td>W-1</td></tr>
<tr><td colspan="8">ROMB0&lt;7:0&gt;</td></tr>
<tr><td>bit 7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>bit 0</td></tr>
</table>
</div>
</figure>

bit 7-0
:   **ROMB0<7:0>**: Lower ROM bank register

The 8-bit ROMB0 register is used as the lower 8 bits of the ROM bank number when the CPU accesses the `0x4000-0x7FFF` memory area.

<figure class="reg" markdown>
<figcaption markdown="span">`0x3000-0x3FFF` - ROMB1 - MBC5 upper ROM bank register</figcaption>
<div class="scroll">
<table class="reg">
<tr><td>U</td><td>U</td><td>U</td><td>U</td><td>U</td><td>U</td><td>U</td><td>W-0</td></tr>
<tr><td class="unimpl"></td><td class="unimpl"></td><td class="unimpl"></td><td class="unimpl"></td><td class="unimpl"></td><td class="unimpl"></td><td class="unimpl"></td><td>ROMB1</td></tr>
<tr><td>bit 7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>bit 0</td></tr>
</table>
</div>
</figure>

bit 7-1
:   **Unimplemented**: Ignored during writes

bit 0
:   **ROMB1**: Upper ROM bank register

!!! suspect "Suspected bug 9 in the original document"

    **Wrong:** the next paragraph calls the most significant bit of the ROM bank number "bit 9".
    { #bug-9 }

    **Probably correct:** bit 8. The bank number has 9 bits, and this document counts bits from 0. It is the ninth bit if you count from 1.

    The original content is left unchanged. See [all suspected bugs](../appendix/suspected-bugs.md).

The 1-bit ROMB1 register is used as the most significant bit (bit 9) of the ROM bank number when the CPU accesses the `0x4000-0x7FFF` memory area.

<figure class="reg" markdown>
<figcaption markdown="span">`0x4000-0x5FFF` - RAMB - MBC5 RAM bank register</figcaption>
<div class="scroll">
<table class="reg">
<tr><td>U</td><td>U</td><td>U</td><td>U</td><td>W-0</td><td>W-0</td><td>W-0</td><td>W-0</td></tr>
<tr><td class="unimpl"></td><td class="unimpl"></td><td class="unimpl"></td><td class="unimpl"></td><td colspan="4">RAMB&lt;3:0&gt;</td></tr>
<tr><td>bit 7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>bit 0</td></tr>
</table>
</div>
</figure>

bit 7-4
:   **Unimplemented**: Ignored during writes

bit 3-0
:   **RAMB<3:0>**: RAM bank register

The 4-bit RAMB register is used as the RAM bank number when the CPU accesses the `0xA000-0xBFFF` memory area.
