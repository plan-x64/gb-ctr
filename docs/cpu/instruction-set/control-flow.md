# Control flow instructions

## JP nn: Jump { #op-JP }

Unconditional jump to the absolute address specified by the 16-bit immediate operand `nn`.

<div class="facts" markdown>

Opcode
:   `0b11000011`/`0xC3`

Duration
:   4 machine cycles

Length
:   3 bytes: opcode + LSB(`nn`) + MSB(`nn`)

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of JP nn](../../assets/figures/instruction-timing/JP-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xC3:
      nn_lsb = read_memory(addr=PC); PC = PC + 1
      nn_msb = read_memory(addr=PC); PC = PC + 1
      nn = unsigned_16(lsb=nn_lsb, msb=nn_msb)
      PC = nn
    ```

=== "Detailed"

    ![Detailed timing of JP nn](../../assets/figures/instruction-timing/JP-detailed.svg)

    ```python
    # M2
    if IR == 0xC3:
      Z = read_memory(addr=PC); PC = PC + 1
      # M3
      W = read_memory(addr=PC); PC = PC + 1
      # M4
      PC = WZ
      # M5/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## JP HL: Jump to HL { #op-JP_hl }

Unconditional jump to the absolute address specified by the 16-bit register HL.

<div class="facts" markdown>

Opcode
:   `0b11101001`/`0xE9`

Duration
:   1 machine cycle

Length
:   1 byte: opcode

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of JP HL](../../assets/figures/instruction-timing/JP_hl-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xE9:
      PC = HL
    ```

=== "Detailed"

    ![Detailed timing of JP HL](../../assets/figures/instruction-timing/JP_hl-detailed.svg)

    ```python
    # M2/M1
    if IR == 0xE9:
      IR, intr = fetch_cycle(addr=HL); PC = HL + 1
    ```

!!! warning

    In some documentation this instruction is written as `JP [HL]`. This is very misleading, since brackets are usually used to indicate a memory read, and this instruction simply copies the value of HL to PC.

## JP cc, nn: Jump (conditional) { #op-JP_cc }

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

    ![Simple timing of JP cc, nn when the condition is true](../../assets/figures/instruction-timing/JP_cc-simple-true.svg)

    _cc=false_
    { .cc }

    ![Simple timing of JP cc, nn when the condition is false](../../assets/figures/instruction-timing/JP_cc-simple-false.svg)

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

    ![Detailed timing of JP cc, nn when the condition is true](../../assets/figures/instruction-timing/JP_cc-detailed-true.svg)

    _cc=false_
    { .cc }

    ![Detailed timing of JP cc, nn when the condition is false](../../assets/figures/instruction-timing/JP_cc-detailed-false.svg)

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

## JR e: Relative jump { #op-JR }

Unconditional jump to the relative address specified by the signed 8-bit operand `e`.

<div class="facts" markdown>

Opcode
:   `0b00011000`/`0x18`

Duration
:   3 machine cycles

Length
:   2 bytes: opcode + `e`

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of JR e](../../assets/figures/instruction-timing/JR-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x18:
      e = signed_8(read_memory(addr=PC)); PC = PC + 1
      PC = PC + e
    ```

=== "Detailed"

    ![Detailed timing of JR e](../../assets/figures/instruction-timing/JR-detailed.svg)

    ```python
    # M2
    if IR == 0x18:
      Z = read_memory(addr=PC); PC = PC + 1
      # M3
      Z_sign = bit(7, Z)
      result, carry_per_bit = Z + lsb(PC)
      Z = result
      adj = 1 if carry_per_bit[7] and not Z_sign else
           -1 if not carry_per_bit[7] and Z_sign else
            0
      W = msb(PC) + adj
      # M4/M1
      IR, intr = fetch_cycle(addr=WZ); PC = WZ + 1
    ```

## JR cc, e: Relative jump (conditional) { #op-JR_cc }

Conditional jump to the relative address specified by the signed 8-bit operand `e`, depending on the condition `cc`.

Note that the operand (relative address offset) is read even when the condition is false!

<div class="facts" markdown>

Opcode
:   `0b001xx000`/various

Duration
:   3 machine cycles (cc=true)<br>
    2 machine cycles (cc=false)

Length
:   2 bytes: opcode + `e`

Flags
:   -

</div>

=== "Simple"

    _cc=true_
    { .cc }

    ![Simple timing of JR cc, e when the condition is true](../../assets/figures/instruction-timing/JR_cc-simple-true.svg)

    _cc=false_
    { .cc }

    ![Simple timing of JR cc, e when the condition is false](../../assets/figures/instruction-timing/JR_cc-simple-false.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x20:
      e = signed_8(read_memory(addr=PC)); PC = PC + 1
      if !flags.Z: # cc=true
        PC = PC + e
    ```

=== "Detailed"

    _cc=true_
    { .cc }

    ![Detailed timing of JR cc, e when the condition is true](../../assets/figures/instruction-timing/JR_cc-detailed-true.svg)

    _cc=false_
    { .cc }

    ![Detailed timing of JR cc, e when the condition is false](../../assets/figures/instruction-timing/JR_cc-detailed-false.svg)

    ```python
    # M2
    if IR == 0x20:
      Z = read_memory(addr=PC); PC = PC + 1
      if !flags.Z: # cc=true
        # M3
        Z_sign = bit(7, Z)
        result, carry_per_bit = Z + lsb(PC)
        Z = result
        adj = 1 if carry_per_bit[7] and not Z_sign else
             -1 if not carry_per_bit[7] and Z_sign else
              0
        W = msb(PC) + adj
        # M4/M1
        IR, intr = fetch_cycle(addr=WZ); PC = WZ + 1
      else: # cc=false
        # M3/M1
        IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## CALL nn: Call function { #op-CALL }

Unconditional function call to the absolute address specified by the 16-bit operand `nn`.

<div class="facts" markdown>

Opcode
:   `0b11001101`/`0xCD`

Duration
:   6 machine cycles

Length
:   3 bytes: opcode + LSB(`nn`) + MSB(`nn`)

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of CALL nn](../../assets/figures/instruction-timing/CALL-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xCD:
      nn_lsb = read_memory(addr=PC); PC = PC + 1
      nn_msb = read_memory(addr=PC); PC = PC + 1
      nn = unsigned_16(lsb=nn_lsb, msb=nn_msb)
      SP = SP - 1
      write_memory(addr=SP, data=msb(PC)); SP = SP - 1
      write_memory(addr=SP, data=lsb(PC))
      PC = nn
    ```

=== "Detailed"

    ![Detailed timing of CALL nn](../../assets/figures/instruction-timing/CALL-detailed.svg)

    ```python
    # M2
    if IR == 0xCD:
      Z = read_memory(addr=PC); PC = PC + 1
      # M3
      W = read_memory(addr=PC); PC = PC + 1
      # M4
      SP = SP - 1
      # M5
      write_memory(addr=SP, data=msb(PC)); SP = SP - 1
      # M6
      write_memory(addr=SP, data=lsb(PC)); PC = WZ
      # M7/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## CALL cc, nn: Call function (conditional) { #op-CALL_cc }

Conditional function call to the absolute address specified by the 16-bit operand `nn`, depending on the condition `cc`.

Note that the operand (absolute address) is read even when the condition is false!

<div class="facts" markdown>

Opcode
:   `0b110xx100`/various

Duration
:   6 machine cycles (cc=true)<br>
    3 machine cycles (cc=false)

Length
:   3 bytes: opcode + LSB(`nn`) + MSB(`nn`)

Flags
:   -

</div>

=== "Simple"

    _cc=true_
    { .cc }

    ![Simple timing of CALL cc, nn when the condition is true](../../assets/figures/instruction-timing/CALL_cc-simple-true.svg)

    _cc=false_
    { .cc }

    ![Simple timing of CALL cc, nn when the condition is false](../../assets/figures/instruction-timing/CALL_cc-simple-false.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xC4: # example: CALL NZ, nn
      nn_lsb = read_memory(addr=PC); PC = PC + 1
      nn_msb = read_memory(addr=PC); PC = PC + 1
      nn = unsigned_16(lsb=nn_lsb, msb=nn_msb)
      if !flags.Z: # cc=true
        SP = SP - 1
        write_memory(addr=SP, data=msb(PC)); SP = SP - 1
        write_memory(addr=SP, data=lsb(PC))
        PC = nn
    ```

=== "Detailed"

    _cc=true_
    { .cc }

    ![Detailed timing of CALL cc, nn when the condition is true](../../assets/figures/instruction-timing/CALL_cc-detailed-true.svg)

    _cc=false_
    { .cc }

    ![Detailed timing of CALL cc, nn when the condition is false](../../assets/figures/instruction-timing/CALL_cc-detailed-false.svg)

    ```python
    # M2
    if IR == 0xC4: # example: CALL NZ, nn
      Z = read_memory(addr=PC); PC = PC + 1
      # M3
      W = read_memory(addr=PC); PC = PC + 1
      if !flags.Z: # cc=true
        # M4
        SP = SP - 1
        # M5
        write_memory(addr=SP, data=msb(PC)); SP = SP - 1
        # M6
        write_memory(addr=SP, data=lsb(PC)); PC = WZ
        # M7/M1
        IR, intr = fetch_cycle(addr=PC); PC = PC + 1
      else: # cc=false
        # M4/M1
        IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## RET: Return from function { #op-RET }

Unconditional return from a function.

<div class="facts" markdown>

Opcode
:   `0b11001001`/`0xC9`

Duration
:   4 machine cycles

Length
:   1 byte: opcode

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of RET](../../assets/figures/instruction-timing/RET-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xC9:
      lsb = read_memory(addr=SP); SP = SP + 1
      msb = read_memory(addr=SP); SP = SP + 1
      PC = unsigned_16(lsb=lsb, msb=msb)
    ```

=== "Detailed"

    ![Detailed timing of RET](../../assets/figures/instruction-timing/RET-detailed.svg)

    ```python
    # M2
    if IR == 0xC9:
      Z = read_memory(addr=SP); SP = SP + 1
      # M3
      W = read_memory(addr=SP); SP = SP + 1
      # M4
      PC = WZ
      # M5/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## RET cc: Return from function (conditional) { #op-RET_cc }

Conditional return from a function, depending on the condition `cc`.

<div class="facts" markdown>

Opcode
:   `0b110xx000`/various

Duration
:   5 machine cycles (cc=true)<br>
    2 machine cycles (cc=false)

Length
:   1 byte: opcode

Flags
:   -

</div>

!!! suspect "Suspected bug 6 in the original document"

    **Wrong:** in the "Detailed" listing, the comment for the cc=false case says `# M3`.
    { #bug-6 }

    **Probably correct:** `# M3/M1`, because the next instruction is fetched in that cycle, as in [JR cc, e](#op-JR_cc).

    The original content is left unchanged. See [all suspected bugs](../../appendix/suspected-bugs.md).

=== "Simple"

    _cc=true_
    { .cc }

    ![Simple timing of RET cc when the condition is true](../../assets/figures/instruction-timing/RET_cc-simple-true.svg)

    _cc=false_
    { .cc }

    ![Simple timing of RET cc when the condition is false](../../assets/figures/instruction-timing/RET_cc-simple-false.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xC0: # example: RET NZ
      if !flags.Z: # cc=true
        lsb = read_memory(addr=SP); SP = SP + 1
        msb = read_memory(addr=SP); SP = SP + 1
        PC = unsigned_16(lsb=lsb, msb=msb)
    ```

=== "Detailed"

    _cc=true_
    { .cc }

    ![Detailed timing of RET cc when the condition is true](../../assets/figures/instruction-timing/RET_cc-detailed-true.svg)

    _cc=false_
    { .cc }

    ![Detailed timing of RET cc when the condition is false](../../assets/figures/instruction-timing/RET_cc-detailed-false.svg)

    ```python hl_lines="13"
    # M2
    if IR == 0xC0: # example: RET NZ
      if !flags.Z: # cc=true
        # M3
        Z = read_memory(addr=SP); SP = SP + 1
        # M4
        W = read_memory(addr=SP); SP = SP + 1
        # M5
        PC = WZ
        # M6/M1
        IR, intr = fetch_cycle(addr=PC); PC = PC + 1
      else: # cc=false
        # M3
        IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## RETI: Return from interrupt handler { #op-RETI }

Unconditional return from a function. Also enables interrupts by setting IME=1.

<div class="facts" markdown>

Opcode
:   `0b11011001`/`0xD9`

Duration
:   4 machine cycles

Length
:   1 byte: opcode

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of RETI](../../assets/figures/instruction-timing/RETI-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xD9:
      lsb = read_memory(addr=SP); SP = SP + 1
      msb = read_memory(addr=SP); SP = SP + 1
      PC = unsigned_16(lsb=lsb, msb=msb)
      IME = 1
    ```

=== "Detailed"

    ![Detailed timing of RETI](../../assets/figures/instruction-timing/RETI-detailed.svg)

    ```python
    # M2
    if IR == 0xD9:
      Z = read_memory(addr=SP); SP = SP + 1
      # M3
      W = read_memory(addr=SP); SP = SP + 1
      # M4
      PC = WZ; IME = 1
      # M5/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## RST n: Restart / Call function (implied) { #op-RST }

Unconditional function call to the absolute fixed address defined by the opcode.

<div class="facts" markdown>

Opcode
:   `0b11xxx111`/various

Duration
:   4 machine cycles

Length
:   1 byte: opcode

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of RST n](../../assets/figures/instruction-timing/RST-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xDF: # example: RST 0x18
      n = 0x18
      SP = SP - 1
      write_memory(addr=SP, data=msb(PC)); SP = SP - 1
      write_memory(addr=SP, data=lsb(PC))
      PC = unsigned_16(lsb=n, msb=0x00)
    ```

=== "Detailed"

    ![Detailed timing of RST n](../../assets/figures/instruction-timing/RST-detailed.svg)

    ```python
    # M2
    if IR == 0xDF: # example: RST 0x18
      SP = SP - 1
      # M3
      write_memory(addr=SP, data=msb(PC)); SP = SP - 1
      # M4
      write_memory(addr=SP, data=lsb(PC)); PC = 0x0018
      # M5/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```
