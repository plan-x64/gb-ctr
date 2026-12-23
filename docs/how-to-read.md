# How to read this document

!!! speculation

    This is something that hasn't been verified, but would make a lot of sense.

!!! caveat

    This explains some caveat about this documentation that you should know.

!!! warning

    This is a warning about something.

## Formatting of numbers

When a single bit is discussed in isolation, the value looks like this: `0`, `1`.

Binary numbers are prefixed with `0b` like this: `0b0101101`, `0b11011`, `0b00000000`. Values are prefixed with zeroes when necessary, so the total number of digits always matches the number of digits in the value.

Hexadecimal numbers are prefixed with `0x` like this: `0x1234`, `0xDEADBEEF`, `0xFF04`. Values are prefixed with zeroes when necessary, so the total number of characters always matches the number of nibbles in the value.

Examples:

<div class="scroll left">
<table class="plain">
<tr><td></td><td>4-bit</td><td>8-bit</td><td>16-bit</td></tr>
<tr><td>Binary</td><td><code>0b0101</code></td><td><code>0b10100101</code></td><td><code>0b0000101010100101</code></td></tr>
<tr><td>Hexadecimal</td><td><code>0x5</code></td><td><code>0xA5</code></td><td><code>0x0AA5</code></td></tr>
</table>
</div>

## Register definitions

<figure class="reg" markdown>
<figcaption markdown="span">`0x1234` - This is a hardware register definition</figcaption>
<div class="scroll">
<table class="reg">
<tr><td>R/W-0</td><td>R/W-1</td><td>U-1</td><td>R-0</td><td>R-1</td><td>R-x</td><td>W-1</td><td>U-0</td></tr>
<tr><td colspan="2">VALUE&lt;1:0&gt;</td><td class="unimpl"></td><td colspan="3">BIGVAL&lt;7:5&gt;</td><td>FLAG</td><td class="unimpl"></td></tr>
<tr><td>bit 7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>bit 0</td></tr>
</table>
</div>
</figure>

**Top row legend:**

R
:   Bit can be read.

W
:   Bit can be written. If the bit cannot be read, reading returns a constant value defined in the bit list of the register in question.

U
:   Unimplemented bit. Writing has no effect, and the bit is not driven during reads, so reads return the undriven bus value ([Undriven bus values](console/memory-buses.md#undriven-bus)). If this value is predictable in an unmodified system, it is given by the **-n** suffix and described in the bit list of the register in question. Without a suffix, no read value is documented.

-n
:   For readable and writable bits, the value after system reset: `0`, `1`, or x. For unimplemented bits, the value returned by reads.

`1`
:   Bit is set.

`0`
:   Bit is cleared.

x
:   Bit is unknown (e.g. depends on external things such as user input)

**Middle row legend:**

<div class="scroll left">
<table class="ruled center">
<tr><td><code>VALUE&lt;1:0&gt;</code></td><td>Bits 1 and 0 of VALUE</td></tr>
<tr><td class="unimpl"></td><td>Unimplemented bit</td></tr>
<tr><td><code>BIGVAL&lt;7:5&gt;</code></td><td>Bits 7, 6, 5 of BIGVAL</td></tr>
<tr><td><code>FLAG</code></td><td>Single-bit value FLAG</td></tr>
</table>
</div>

**In this example:**

- After system reset, VALUE is `0b01`, BIGVAL is either `0b010` or `0b011`, FLAG is `0b1`.
- Bits 5 and 0 are unimplemented. Bit 5 reads as `1`, and bit 0 reads as `0`.
- Both bits of VALUE can be read and written. When this register is written, bit 7 of the written value goes to bit 1 of VALUE.
- FLAG can only be written to, so reads return a value that is defined elsewhere.
- BIGVAL cannot be written to. Only bits 5-7 of BIGVAL are defined here, so look elsewhere for the low bits 0-4.
