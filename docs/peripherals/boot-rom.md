# Boot ROM

The Game Boy SoC includes a small embedded boot ROM, which can be mapped to the `0x0000-0x00FF` memory area. While mapped, all reads from this area are handled by the boot ROM instead of the external cartridge, and all writes to this area are ignored and cannot be seen by external hardware (e.g. the cartridge MBC).

The boot ROM is enabled by default, so when the system exits the reset state and the CPU starts execution from address `0x0000`, it executes the boot ROM instead of instructions from the cartridge ROM. The boot ROM is responsible for showing the initial logo and checking that a valid cartridge is inserted into the system. If the cartridge is valid, the boot ROM unmaps itself before execution of the cartridge ROM starts at `0x0100`. The cartridge ROM has no chance of executing any instructions before the boot ROM is unmapped, which prevents the boot ROM from being read byte by byte under normal conditions.

!!! warning

    Don't confuse the boot ROM with the additional SNES ROM in SGB/SGB2 that is executed by the SNES CPU.

## Boot ROM registers

The 1-bit BANK register controls memory mapping of the boot ROM. Once `0b1` has been written to it to unmap the boot ROM, it can only be mapped again by resetting the system.

<figure class="reg" markdown>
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
:   **Unimplemented**: Ignored during writes, reads return `1` ([Undriven bus values](../console/memory-buses.md#undriven-bus))

bit 0
:   **BOOT_OFF**: Boot ROM mapping bit<br>
    `0b1` = Boot ROM is unmapped and `0x0000-0x00FF` works normally.<br>
    `0b0` = Boot ROM is mapped and intercepts accesses to `0x0000-0x00FF`.

    BOOT_OFF can only transition from `0b0` to `0b1`, so once `0b1` has been written, the boot ROM is permanently unmapped until the next system reset. Writing `0b0` never has any effect: it neither unmaps the boot ROM nor prevents a later write of `0b1` from doing so.

## Boot ROM types

<figure class="tbl" markdown>
<div class="scroll">
<table class="ruled long">
<thead><tr><th>Type</th><th>CRC32</th><th>MD5</th><th>SHA1</th></tr></thead>
<tbody>
<tr><td>DMG</td><td><code>59c8598e</code></td><td><code>32fbbd84168d3482956eb3c5051637f5</code></td><td><code>4ed31ec6b0b175bb109c0eb5fd3d193da823339f</code></td></tr>
<tr><td>MGB</td><td><code>e6920754</code></td><td><code>71a378e71ff30b2d8a1f02bf5c7896aa</code></td><td><code>4e68f9da03c310e84c523654b9026e51f26ce7f0</code></td></tr>
<tr><td>SGB</td><td><code>ec8a83b9</code></td><td><code>d574d4f9c12f305074798f54c091a8b4</code></td><td><code>aa2f50a77dfb4823da96ba99309085a3c6278515</code></td></tr>
<tr><td>SGB2</td><td><code>53d0dd63</code></td><td><code>e0430bca9925fb9882148fd2dc2418c1</code></td><td><code>93407ea10d2f30ab96a314d8eca44fe160aea734</code></td></tr>
<tr><td>DMG0</td><td><code>c2f5cc97</code></td><td><code>a8f84a0ac44da5d3f0ee19f9cea80a8c</code></td><td><code>8bd501e31921e9601788316dbd3ce9833a97bcbc</code></td></tr>
</tbody>
</table>
</div>
<figcaption>Summary of boot ROM file hashes</figcaption>
</figure>

### DMG boot ROM

The most common boot ROM is the DMG boot ROM used in almost all original Game Boy units. If a valid cartridge is inserted, the boot ROM scrolls a logo to the center of the screen and plays a "di-ding" sound recognizable by most people who have used Game Boy consoles.

This boot ROM was originally dumped by neviksti in 2003 by decapping the Game Boy SoC and visually inspecting every single bit.

### MGB boot ROM

This boot ROM was originally dumped by BennVenn in 2014 by using a simple clock glitching method that only requires one wire.

### SGB boot ROM

This boot ROM was originally dumped by Costis Sideris in 2009 by using an FPGA-based clock glitching method [[Sideris, SGB]](../references.md#costis_sgb).

### SGB2 boot ROM

This boot ROM was originally dumped by gekkio in 2015 by using a Teensy 3.1-based clock glitching method [[gekkio, SGB2]](../references.md#gekkio_sgb2).

### Early DMG boot ROM ("DMG0")

Very early original Game Boy units released in Japan (often called "DMG0") included the launch-version "DMG-CPU" SoC chip, which used a different boot ROM than later units.

This boot ROM was originally dumped by gekkio in 2016 by using a clock glitching method invented by BennVenn.
