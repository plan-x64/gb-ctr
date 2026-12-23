# Rotate, shift, and bit operation instructions

## RLCA: Rotate left circular (accumulator) { #op-RLCA }

Rotates the 8-bit A register value left in a circular manner (carry flag is updated but not used).

Every bit is shifted to the left (e.g. bit 1 value is copied from bit 0). Bit 7 is copied both to bit 0 and the carry flag. Note that unlike the related [RLC r](#op-RLC_r) instruction, RLCA always sets the zero flag to 0 without looking at the resulting value of the calculation.

![Bits of the A register and the carry flag before and after RLCA](../../assets/figures/bit-visualizations/RLCA.svg)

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

    ![Simple timing of RLCA](../../assets/figures/instruction-timing/RLCA-simple.svg)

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

    ![Detailed timing of RLCA](../../assets/figures/instruction-timing/RLCA-detailed.svg)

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

## RRCA: Rotate right circular (accumulator) { #op-RRCA }

Rotates the 8-bit A register value right in a circular manner (carry flag is updated but not used).

Every bit is shifted to the right (e.g. bit 1 value is copied to bit 0). Bit 0 is copied both to bit 7 and the carry flag. Note that unlike the related [RRC r](#op-RRC_r) instruction, RRCA always sets the zero flag to 0 without looking at the resulting value of the calculation.

![Bits of the A register and the carry flag before and after RRCA](../../assets/figures/bit-visualizations/RRCA.svg)

<div class="facts" markdown>

Opcode
:   `0b00001111`/`0x0F`

Duration
:   1 machine cycle

Length
:   1 byte: opcode

Flags
:   Z = 0, N = 0, H = 0, C = ★

</div>

=== "Simple"

    ![Simple timing of RRCA](../../assets/figures/instruction-timing/RRCA-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x0F:
      b0 = A[0]
      A = from_bits(7=b0, 6..0=A[7..1])
      flags.Z = 0
      flags.N = 0
      flags.H = 0
      flags.C = 1 if b0 else 0
    ```

=== "Detailed"

    ![Detailed timing of RRCA](../../assets/figures/instruction-timing/RRCA-detailed.svg)

    ```python
    # M2/M1
    if IR == 0x0F:
      b0 = A[0]
      result = from_bits(7=b0, 6..0=A[7..1])
      A = result
      flags.Z = 0
      flags.N = 0
      flags.H = 0
      flags.C = 1 if b0 else 0
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## RLA: Rotate left (accumulator) { #op-RLA }

Rotates the 8-bit A register value left through the carry flag.

Every bit is shifted to the left (e.g. bit 1 value is copied from bit 0). The carry flag is copied to bit 0, and bit 7 is copied to the carry flag. Note that unlike the related [RL r](#op-RL_r) instruction, RLA always sets the zero flag to 0 without looking at the resulting value of the calculation.

![Bits of the A register and the carry flag before and after RLA](../../assets/figures/bit-visualizations/RLA.svg)

<div class="facts" markdown>

Opcode
:   `0b00010111`/`0x17`

Duration
:   1 machine cycle

Length
:   1 byte: opcode

Flags
:   Z = 0, N = 0, H = 0, C = ★

</div>

=== "Simple"

    ![Simple timing of RLA](../../assets/figures/instruction-timing/RLA-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x17:
      b7 = A[7]
      A = from_bits(7..1=A[6..0], 0=flags.C)
      flags.Z = 0
      flags.N = 0
      flags.H = 0
      flags.C = 1 if b7 else 0
    ```

=== "Detailed"

    ![Detailed timing of RLA](../../assets/figures/instruction-timing/RLA-detailed.svg)

    ```python
    # M2/M1
    if IR == 0x17:
      b7 = A[7]
      result = from_bits(7..1=A[6..0], 0=flags.C)
      A = result
      flags.Z = 0
      flags.N = 0
      flags.H = 0
      flags.C = 1 if b7 else 0
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## RRA: Rotate right (accumulator) { #op-RRA }

Rotates the 8-bit A register value right through the carry flag.

Every bit is shifted to the right (e.g. bit 1 value is copied to bit 0). The carry flag is copied to bit 7, and bit 0 is copied to the carry flag. Note that unlike the related [RR r](#op-RR_r) instruction, RRA always sets the zero flag to 0 without looking at the resulting value of the calculation.

![Bits of the A register and the carry flag before and after RRA](../../assets/figures/bit-visualizations/RRA.svg)

<div class="facts" markdown>

Opcode
:   `0b00011111`/`0x1F`

Duration
:   1 machine cycle

Length
:   1 byte: opcode

Flags
:   Z = 0, N = 0, H = 0, C = ★

</div>

=== "Simple"

    ![Simple timing of RRA](../../assets/figures/instruction-timing/RRA-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x1F:
      b0 = A[0]
      A = from_bits(7=flags.C, 6..0=A[7..1])
      flags.Z = 0
      flags.N = 0
      flags.H = 0
      flags.C = 1 if b0 else 0
    ```

=== "Detailed"

    ![Detailed timing of RRA](../../assets/figures/instruction-timing/RRA-detailed.svg)

    ```python
    # M2/M1
    if IR == 0x1F:
      b0 = A[0]
      result = from_bits(7=flags.C, 6..0=A[7..1])
      A = result
      flags.Z = 0
      flags.N = 0
      flags.H = 0
      flags.C = 1 if b0 else 0
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## RLC r: Rotate left circular (register) { #op-RLC_r }

Rotates the 8-bit register `r` value left in a circular manner (carry flag is updated but not used).

Every bit is shifted to the left (e.g. bit 1 value is copied from bit 0). Bit 7 is copied both to bit 0 and the carry flag.

![Bits of register r and the carry flag before and after RLC r](../../assets/figures/bit-visualizations/RLC_r.svg)

<div class="facts" markdown>

Opcode
:   `0b00000xxx`/various

Duration
:   2 machine cycles

Length
:   2 bytes: CB prefix + opcode

Flags
:   Z = ★, N = 0, H = 0, C = ★

</div>

=== "Simple"

    ![Simple timing of RLC r](../../assets/figures/instruction-timing/RLC_r-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xCB: # CB prefix
      opcode = read_memory(addr=PC); PC = PC + 1
      if opcode == 0x00: # example: RLC B
        b7 = B[7]
        B = from_bits(7..1=B[6..0], 0=b7)
        flags.Z = 1 if B == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 1 if b7 else 0
    ```

=== "Detailed"

    ![Detailed timing of RLC r](../../assets/figures/instruction-timing/RLC_r-detailed.svg)

    ```python
    # M2
    if IR == 0xCB:
      cb_mode = 1
      IR = fetch_cycle(addr=PC); PC = PC + 1
      # M3/M1
      if cb_mode and IR == 0x00: # example: RLC B
        b7 = B[7]
        result = from_bits(7..1=B[6..0], 0=b7)
        B = result
        flags.Z = 1 if result == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 1 if b7 else 0
        IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## RLC (HL): Rotate left circular (indirect HL) { #op-RLC_hl }

Rotates, the 8-bit data at the absolute address specified by the 16-bit register HL, left in a circular manner (carry flag is updated but not used).

Every bit is shifted to the left (e.g. bit 1 value is copied from bit 0). Bit 7 is copied both to bit 0 and the carry flag.

![Bits of the data at address HL and the carry flag before and after RLC (HL)](../../assets/figures/bit-visualizations/RLC_hl.svg)

<div class="facts" markdown>

Opcode
:   `0x06`

Duration
:   4 machine cycles

Length
:   2 bytes: CB prefix + opcode

Flags
:   Z = ★, N = 0, H = 0, C = ★

</div>

=== "Simple"

    ![Simple timing of RLC (HL)](../../assets/figures/instruction-timing/RLC_hl-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xCB: # CB prefix
      opcode = read_memory(addr=PC); PC = PC + 1
      if opcode == 0x06:
        data = read_memory(addr=HL)
        b7 = data[7]
        result = from_bits(7..1=data[6..0], 0=b7)
        flags.Z = 1 if result == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 1 if b7 else 0
        write_memory(addr=HL, data=result)
    ```

=== "Detailed"

    ![Detailed timing of RLC (HL)](../../assets/figures/instruction-timing/RLC_hl-detailed.svg)

    ```python
    # M2
    if IR == 0xCB:
      cb_mode = 1
      IR = fetch_cycle(addr=PC); PC = PC + 1
      # M3
      if cb_mode and IR == 0x06:
        Z = read_memory(addr=HL)
        # M4
        b7 = Z[7]
        result = from_bits(7..1=Z[6..0], 0=b7)
        flags.Z = 1 if result == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 1 if b7 else 0
        write_memory(addr=HL, data=result)
        # M5/M1
        IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## RRC r: Rotate right circular (register) { #op-RRC_r }

Rotates the 8-bit register `r` value right in a circular manner (carry flag is updated but not used).

Every bit is shifted to the right (e.g. bit 1 value is copied to bit 0). Bit 0 is copied both to bit 7 and the carry flag.

![Bits of register r and the carry flag before and after RRC r](../../assets/figures/bit-visualizations/RRC_r.svg)

<div class="facts" markdown>

Opcode
:   `0b00001xxx`/various

Duration
:   2 machine cycles

Length
:   2 bytes: CB prefix + opcode

Flags
:   Z = ★, N = 0, H = 0, C = ★

</div>

!!! suspect "Suspected bug 1 in the original document"

    **Wrong:** neither listing rotates anything. `from_bits(7..1=B[7..1], 0=b0)` puts every bit back where it was, so the register never changes.
    { #bug-1 }

    **Probably correct:** `from_bits(7=b0, 6..0=B[7..1])`, as in [RRC (HL)](#op-RRC_hl) and [RRCA](#op-RRCA).

    The original content is left unchanged. See [all suspected bugs](../../appendix/suspected-bugs.md).

=== "Simple"

    ![Simple timing of RRC r](../../assets/figures/instruction-timing/RRC_r-simple.svg)

    ```python hl_lines="6"
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xCB: # CB prefix
      opcode = read_memory(addr=PC); PC = PC + 1
      if opcode == 0x08: # example: RRC B
        b0 = B[0]
        B = from_bits(7..1=B[7..1], 0=b0)
        flags.Z = 1 if B == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 1 if b0 else 0
    ```

=== "Detailed"

    ![Detailed timing of RRC r](../../assets/figures/instruction-timing/RRC_r-detailed.svg)

    ```python hl_lines="8"
    # M2
    if IR == 0xCB:
      cb_mode = 1
      IR = fetch_cycle(addr=PC); PC = PC + 1
      # M3/M1
      if cb_mode and IR == 0x08: # example: RRC B
        b0 = B[0]
        result = from_bits(7..1=B[7..1], 0=b0)
        B = result
        flags.Z = 1 if result == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 1 if b0 else 0
        IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## RRC (HL): Rotate right circular (indirect HL) { #op-RRC_hl }

Rotates, the 8-bit data at the absolute address specified by the 16-bit register HL, right in a circular manner (carry flag is updated but not used).

Every bit is shifted to the right (e.g. bit 1 value is copied to bit 0). Bit 0 is copied both to bit 7 and the carry flag.

![Bits of the data at address HL and the carry flag before and after RRC (HL)](../../assets/figures/bit-visualizations/RRC_hl.svg)

<div class="facts" markdown>

Opcode
:   `0x0E`

Duration
:   4 machine cycles

Length
:   2 bytes: CB prefix + opcode

Flags
:   Z = ★, N = 0, H = 0, C = ★

</div>

=== "Simple"

    ![Simple timing of RRC (HL)](../../assets/figures/instruction-timing/RRC_hl-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xCB: # CB prefix
      opcode = read_memory(addr=PC); PC = PC + 1
      if opcode == 0x0E:
        data = read_memory(addr=HL)
        b0 = data[0]
        result = from_bits(7=b0, 6..0=data[7..1])
        flags.Z = 1 if result == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 1 if b0 else 0
        write_memory(addr=HL, data=result)
    ```

=== "Detailed"

    ![Detailed timing of RRC (HL)](../../assets/figures/instruction-timing/RRC_hl-detailed.svg)

    ```python
    # M2
    if IR == 0xCB:
      cb_mode = 1
      IR = fetch_cycle(addr=PC); PC = PC + 1
      # M3
      if cb_mode and IR == 0x0E:
        Z = read_memory(addr=HL)
        # M4
        b0 = Z[0]
        result = from_bits(7=b0, 6..0=Z[7..1])
        flags.Z = 1 if result == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 1 if b0 else 0
        write_memory(addr=HL, data=result)
        # M5/M1
        IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## RL r: Rotate left (register) { #op-RL_r }

Rotates the 8-bit register `r` value left through the carry flag.

Every bit is shifted to the left (e.g. bit 1 value is copied from bit 0). The carry flag is copied to bit 0, and bit 7 is copied to the carry flag.

![Bits of register r and the carry flag before and after RL r](../../assets/figures/bit-visualizations/RL_r.svg)

<div class="facts" markdown>

Opcode
:   `0b00010xxx`/various

Duration
:   2 machine cycles

Length
:   2 bytes: CB prefix + opcode

Flags
:   Z = ★, N = 0, H = 0, C = ★

</div>

=== "Simple"

    ![Simple timing of RL r](../../assets/figures/instruction-timing/RL_r-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xCB: # CB prefix
      opcode = read_memory(addr=PC); PC = PC + 1
      if opcode == 0x10: # example: RL B
        b7 = B[7]
        B = from_bits(7..1=B[6..0], 0=flags.C)
        flags.Z = 1 if B == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 1 if b7 else 0
    ```

=== "Detailed"

    ![Detailed timing of RL r](../../assets/figures/instruction-timing/RL_r-detailed.svg)

    ```python
    # M2
    if IR == 0xCB:
      cb_mode = 1
      IR = fetch_cycle(addr=PC); PC = PC + 1
      # M3/M1
      if cb_mode and IR == 0x10: # example: RL B
        b7 = B[7]
        result = from_bits(7..1=B[6..0], 0=flags.C)
        B = result
        flags.Z = 1 if result == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 1 if b7 else 0
        IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## RL (HL): Rotate left (indirect HL) { #op-RL_hl }

Rotates, the 8-bit data at the absolute address specified by the 16-bit register HL, left through the carry flag.

Every bit is shifted to the left (e.g. bit 1 value is copied from bit 0). The carry flag is copied to bit 0, and bit 7 is copied to the carry flag.

![Bits of the data at address HL and the carry flag before and after RL (HL)](../../assets/figures/bit-visualizations/RL_hl.svg)

<div class="facts" markdown>

Opcode
:   `0x16`

Duration
:   4 machine cycles

Length
:   2 bytes: CB prefix + opcode

Flags
:   Z = ★, N = 0, H = 0, C = ★

</div>

=== "Simple"

    ![Simple timing of RL (HL)](../../assets/figures/instruction-timing/RL_hl-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xCB: # CB prefix
      opcode = read_memory(addr=PC); PC = PC + 1
      if opcode == 0x16:
        data = read_memory(addr=HL)
        b7 = data[7]
        result = from_bits(7..1=data[6..0], 0=flags.C)
        flags.Z = 1 if result == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 1 if b7 else 0
        write_memory(addr=HL, data=result)
    ```

=== "Detailed"

    ![Detailed timing of RL (HL)](../../assets/figures/instruction-timing/RL_hl-detailed.svg)

    ```python
    # M2
    if IR == 0xCB:
      cb_mode = 1
      IR = fetch_cycle(addr=PC); PC = PC + 1
      # M3
      if cb_mode and IR == 0x16:
        Z = read_memory(addr=HL)
        # M4
        b7 = Z[7]
        result = from_bits(7..1=Z[6..0], 0=flags.C)
        flags.Z = 1 if result == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 1 if b7 else 0
        write_memory(addr=HL, data=result)
        # M5/M1
        IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## RR r: Rotate right (register) { #op-RR_r }

Rotates the 8-bit register `r` value right through the carry flag.

Every bit is shifted to the right (e.g. bit 1 value is copied to bit 0). The carry flag is copied to bit 7, and bit 0 is copied to the carry flag.

![Bits of register r and the carry flag before and after RR r](../../assets/figures/bit-visualizations/RR_r.svg)

<div class="facts" markdown>

Opcode
:   `0b00011xxx`/various

Duration
:   2 machine cycles

Length
:   2 bytes: CB prefix + opcode

Flags
:   Z = ★, N = 0, H = 0, C = ★

</div>

=== "Simple"

    ![Simple timing of RR r](../../assets/figures/instruction-timing/RR_r-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xCB: # CB prefix
      opcode = read_memory(addr=PC); PC = PC + 1
      if opcode == 0x18: # example: RR B
        b0 = B[0]
        B = from_bits(7=flags.C, 6..0=B[7..1])
        flags.Z = 1 if B == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 1 if b0 else 0
    ```

=== "Detailed"

    ![Detailed timing of RR r](../../assets/figures/instruction-timing/RR_r-detailed.svg)

    ```python
    # M2
    if IR == 0xCB:
      cb_mode = 1
      IR = fetch_cycle(addr=PC); PC = PC + 1
      # M3/M1
      if cb_mode and IR == 0x18: # example: RR B
        b0 = B[0]
        result = from_bits(7=flags.C, 6..0=B[7..1])
        B = result
        flags.Z = 1 if result == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 1 if b0 else 0
        IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## RR (HL): Rotate right (indirect HL) { #op-RR_hl }

Rotates, the 8-bit data at the absolute address specified by the 16-bit register HL, right through the carry flag.

Every bit is shifted to the right (e.g. bit 1 value is copied to bit 0). The carry flag is copied to bit 7, and bit 0 is copied to the carry flag.

![Bits of the data at address HL and the carry flag before and after RR (HL)](../../assets/figures/bit-visualizations/RR_hl.svg)

<div class="facts" markdown>

Opcode
:   `0x1E`

Duration
:   4 machine cycles

Length
:   2 bytes: CB prefix + opcode

Flags
:   Z = ★, N = 0, H = 0, C = ★

</div>

=== "Simple"

    ![Simple timing of RR (HL)](../../assets/figures/instruction-timing/RR_hl-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xCB: # CB prefix
      opcode = read_memory(addr=PC); PC = PC + 1
      if opcode == 0x1E:
        data = read_memory(addr=HL)
        b0 = data[0]
        result = from_bits(7=flags.C, 6..0=data[7..1])
        flags.Z = 1 if result == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 1 if b0 else 0
        write_memory(addr=HL, data=result)
    ```

=== "Detailed"

    ![Detailed timing of RR (HL)](../../assets/figures/instruction-timing/RR_hl-detailed.svg)

    ```python
    # M2
    if IR == 0xCB:
      cb_mode = 1
      IR = fetch_cycle(addr=PC); PC = PC + 1
      # M3
      if cb_mode and IR == 0x1E:
        Z = read_memory(addr=HL)
        # M4
        b0 = Z[0]
        result = from_bits(7=flags.C, 6..0=Z[7..1])
        flags.Z = 1 if result == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 1 if b0 else 0
        write_memory(addr=HL, data=result)
        # M5/M1
        IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## SLA r: Shift left arithmetic (register) { #op-SLA_r }

Shifts the 8-bit register `r` value left by one bit using an arithmetic shift.

Bit 7 is shifted to the carry flag, and bit 0 is set to a fixed value of 0.

![Bits of register r and the carry flag before and after SLA r](../../assets/figures/bit-visualizations/SLA_r.svg)

<div class="facts" markdown>

Opcode
:   `0b00100xxx`/various

Duration
:   2 machine cycles

Length
:   2 bytes: CB prefix + opcode

Flags
:   Z = ★, N = 0, H = 0, C = ★

</div>

=== "Simple"

    ![Simple timing of SLA r](../../assets/figures/instruction-timing/SLA_r-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xCB: # CB prefix
      opcode = read_memory(addr=PC); PC = PC + 1
      if opcode == 0x20: # example: SLA B
        b7 = B[7]
        B = from_bits(7..1=B[6..0], 0=0)
        flags.Z = 1 if B == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 1 if b7 else 0
    ```

=== "Detailed"

    ![Detailed timing of SLA r](../../assets/figures/instruction-timing/SLA_r-detailed.svg)

    ```python
    # M2
    if IR == 0xCB:
      cb_mode = 1
      IR = fetch_cycle(addr=PC); PC = PC + 1
      # M3/M1
      if cb_mode and IR == 0x20: # example: SLA B
        b7 = B[7]
        result = from_bits(7..1=B[6..0], 0=0)
        B = result
        flags.Z = 1 if result == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 1 if b7 else 0
        IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## SLA (HL): Shift left arithmetic (indirect HL) { #op-SLA_hl }

Shifts, the 8-bit value at the address specified by the HL register, left by one bit using an arithmetic shift.

Bit 7 is shifted to the carry flag, and bit 0 is set to a fixed value of 0.

![Bits of the data at address HL and the carry flag before and after SLA (HL)](../../assets/figures/bit-visualizations/SLA_hl.svg)

<div class="facts" markdown>

Opcode
:   `0x26`

Duration
:   4 machine cycles

Length
:   2 bytes: CB prefix + opcode

Flags
:   Z = ★, N = 0, H = 0, C = ★

</div>

!!! suspect "Suspected bug 2 in the original document"

    **Wrong:** the "Simple" listing never writes the result back to memory, and it sets the zero flag from the B register instead of the result.
    { #bug-2 }

    **Probably correct:** `write_memory(addr=HL, data=result)` instead of `data = result`, and `flags.Z = 1 if result == 0 else 0`, as in the "Detailed" listing.

    The original content is left unchanged. See [all suspected bugs](../../appendix/suspected-bugs.md).

=== "Simple"

    ![Simple timing of SLA (HL)](../../assets/figures/instruction-timing/SLA_hl-simple.svg)

    ```python hl_lines="8 9"
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xCB: # CB prefix
      opcode = read_memory(addr=PC); PC = PC + 1
      if opcode == 0x26:
        data = read_memory(addr=HL)
        b7 = data[7]
        result = from_bits(7..1=data[6..0], 0=0)
        data = result
        flags.Z = 1 if B == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 1 if b7 else 0
    ```

=== "Detailed"

    ![Detailed timing of SLA (HL)](../../assets/figures/instruction-timing/SLA_hl-detailed.svg)

    ```python
    # M2
    if IR == 0xCB:
      cb_mode = 1
      IR = fetch_cycle(addr=PC); PC = PC + 1
      # M3
      if cb_mode and IR == 0x26:
        Z = read_memory(addr=HL)
        # M4
        b7 = Z[7]
        result = from_bits(7..1=Z[6..0], 0=0)
        flags.Z = 1 if result == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 1 if b7 else 0
        write_memory(addr=HL, data=result)
        # M5/M1
        IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## SRA r: Shift right arithmetic (register) { #op-SRA_r }

Shifts the 8-bit register `r` value right by one bit using an arithmetic shift.

Bit 7 retains its value, and bit 0 is shifted to the carry flag.

![Bits of register r and the carry flag before and after SRA r](../../assets/figures/bit-visualizations/SRA_r.svg)

<div class="facts" markdown>

Opcode
:   `0b00101xxx`/various

Duration
:   2 machine cycles

Length
:   2 bytes: CB prefix + opcode

Flags
:   Z = ★, N = 0, H = 0, C = ★

</div>

=== "Simple"

    ![Simple timing of SRA r](../../assets/figures/instruction-timing/SRA_r-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xCB: # CB prefix
      opcode = read_memory(addr=PC); PC = PC + 1
      if opcode == 0x28: # example: SRA B
        b0 = B[0]
        B = from_bits(7=B[7], 6..0=B[7..1])
        flags.Z = 1 if B == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 1 if b0 else 0
    ```

=== "Detailed"

    ![Detailed timing of SRA r](../../assets/figures/instruction-timing/SRA_r-detailed.svg)

    ```python
    # M2
    if IR == 0xCB:
      cb_mode = 1
      IR = fetch_cycle(addr=PC); PC = PC + 1
      # M3/M1
      if cb_mode and IR == 0x28: # example: SRA B
        b0 = B[0]
        result = from_bits(7=B[7], 6..0=B[7..1])
        B = result
        flags.Z = 1 if result == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 1 if b0 else 0
        IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## SRA (HL): Shift right arithmetic (indirect HL) { #op-SRA_hl }

Shifts, the 8-bit value at the address specified by the HL register, right by one bit using an arithmetic shift.

Bit 7 retains its value, and bit 0 is shifted to the carry flag.

![Bits of the data at address HL and the carry flag before and after SRA (HL)](../../assets/figures/bit-visualizations/SRA_hl.svg)

<div class="facts" markdown>

Opcode
:   `0x2E`

Duration
:   4 machine cycles

Length
:   2 bytes: CB prefix + opcode

Flags
:   Z = ★, N = 0, H = 0, C = ★

</div>

!!! suspect "Suspected bug 3 in the original document"

    **Wrong:** both listings set bit 7 to 0, although the text says that bit 7 retains its value. The "Simple" listing also never writes the result back to memory.
    { #bug-3 }

    **Probably correct:** `from_bits(7=data[7], 6..0=data[7..1])` in "Simple" and `from_bits(7=Z[7], 6..0=Z[7..1])` in "Detailed", as in [SRA r](#op-SRA_r). In "Simple", `write_memory(addr=HL, data=result)` instead of `data = result`.

    The original content is left unchanged. See [all suspected bugs](../../appendix/suspected-bugs.md).

=== "Simple"

    ![Simple timing of SRA (HL)](../../assets/figures/instruction-timing/SRA_hl-simple.svg)

    ```python hl_lines="7 8"
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xCB: # CB prefix
      opcode = read_memory(addr=PC); PC = PC + 1
      if opcode == 0x2E:
        data = read_memory(addr=HL)
        b0 = data[0]
        result = from_bits(7=0, 6..0=data[7..1])
        data = result
        flags.Z = 1 if result == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 1 if b0 else 0
    ```

=== "Detailed"

    ![Detailed timing of SRA (HL)](../../assets/figures/instruction-timing/SRA_hl-detailed.svg)

    ```python hl_lines="10"
    # M2
    if IR == 0xCB:
      cb_mode = 1
      IR = fetch_cycle(addr=PC); PC = PC + 1
      # M3
      if cb_mode and IR == 0x2E:
        Z = read_memory(addr=HL)
        # M4
        b0 = Z[0]
        result = from_bits(7=0, 6..0=Z[7..1])
        flags.Z = 1 if result == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 1 if b0 else 0
        write_memory(addr=HL, data=result)
        # M5/M1
        IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## SWAP r: Swap nibbles (register) { #op-SWAP_r }

Swaps the high and low 4-bit nibbles of the 8-bit register `r`.

![Bits of register r before and after SWAP r](../../assets/figures/bit-visualizations/SWAP_r.svg)

<div class="facts" markdown>

Opcode
:   `0b00110xxx`/various

Duration
:   2 machine cycles

Length
:   2 bytes: CB prefix + opcode

Flags
:   Z = ★, N = 0, H = 0, C = 0

</div>

=== "Simple"

    ![Simple timing of SWAP r](../../assets/figures/instruction-timing/SWAP_r-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xCB: # CB prefix
      opcode = read_memory(addr=PC); PC = PC + 1
      if opcode == 0x30: # example: SWAP B
        B = from_bits(7..4=B[3..0], 3..0=B[7..4])
        flags.Z = 1 if B == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 0
    ```

=== "Detailed"

    ![Detailed timing of SWAP r](../../assets/figures/instruction-timing/SWAP_r-detailed.svg)

    ```python
    # M2
    if IR == 0xCB:
      cb_mode = 1
      IR = fetch_cycle(addr=PC); PC = PC + 1
      # M3/M1
      if cb_mode and IR == 0x30: # example: SWAP B
        result = from_bits(7..4=B[3..0], 3..0=B[7..4])
        B = result
        flags.Z = 1 if result == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 0
        IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## SWAP (HL): Swap nibbles (indirect HL) { #op-SWAP_hl }

Swaps the high and low 4-bit nibbles of the 8-bit data at the absolute address specified by the 16-bit register HL.

![Bits of the data at address HL before and after SWAP (HL)](../../assets/figures/bit-visualizations/SWAP_hl.svg)

<div class="facts" markdown>

Opcode
:   `0x36`

Duration
:   4 machine cycles

Length
:   2 bytes: CB prefix + opcode

Flags
:   Z = ★, N = 0, H = 0, C = 0

</div>

=== "Simple"

    ![Simple timing of SWAP (HL)](../../assets/figures/instruction-timing/SWAP_hl-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xCB: # CB prefix
      opcode = read_memory(addr=PC); PC = PC + 1
      if opcode == 0x36:
        data = read_memory(addr=HL)
        result = from_bits(7..4=data[3..0], 3..0=data[7..4])
        flags.Z = 1 if result == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 0
        write_memory(addr=HL, data=result)
    ```

=== "Detailed"

    ![Detailed timing of SWAP (HL)](../../assets/figures/instruction-timing/SWAP_hl-detailed.svg)

    ```python
    # M2
    if IR == 0xCB:
      cb_mode = 1
      IR = fetch_cycle(addr=PC); PC = PC + 1
      # M3
      if cb_mode and IR == 0x36:
        Z = read_memory(addr=HL)
        # M4
        result = from_bits(7..4=Z[3..0], 3..0=Z[7..4])
        flags.Z = 1 if result == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 0
        write_memory(addr=HL, data=result)
        # M5/M1
        IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## SRL r: Shift right logical (register) { #op-SRL_r }

Shifts the 8-bit register `r` value right by one bit using a logical shift.

Bit 7 is set to a fixed value of 0, and bit 0 is shifted to the carry flag.

![Bits of register r and the carry flag before and after SRL r](../../assets/figures/bit-visualizations/SRL_r.svg)

<div class="facts" markdown>

Opcode
:   `0b00111xxx`/various

Duration
:   2 machine cycles

Length
:   2 bytes: CB prefix + opcode

Flags
:   Z = ★, N = 0, H = 0, C = ★

</div>

=== "Simple"

    ![Simple timing of SRL r](../../assets/figures/instruction-timing/SRL_r-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xCB: # CB prefix
      opcode = read_memory(addr=PC); PC = PC + 1
      if opcode == 0x38: # example: SRL B
        b0 = B[0]
        B = from_bits(7=0, 6..0=B[7..1])
        flags.Z = 1 if B == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 1 if b0 else 0
    ```

=== "Detailed"

    ![Detailed timing of SRL r](../../assets/figures/instruction-timing/SRL_r-detailed.svg)

    ```python
    # M2
    if IR == 0xCB:
      cb_mode = 1
      IR = fetch_cycle(addr=PC); PC = PC + 1
      # M3/M1
      if cb_mode and IR == 0x38: # example: SRL B
        b0 = B[0]
        result = from_bits(7=0, 6..0=B[7..1])
        B = result
        flags.Z = 1 if result == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 1 if b0 else 0
        IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## SRL (HL): Shift right logical (indirect HL) { #op-SRL_hl }

Shifts, the 8-bit value at the address specified by the HL register, right by one bit using a logical shift.

Bit 7 is set to a fixed value of 0, and bit 0 is shifted to the carry flag.

![Bits of the data at address HL and the carry flag before and after SRL (HL)](../../assets/figures/bit-visualizations/SRL_hl.svg)

<div class="facts" markdown>

Opcode
:   `0x3E`

Duration
:   4 machine cycles

Length
:   2 bytes: CB prefix + opcode

Flags
:   Z = ★, N = 0, H = 0, C = ★

</div>

=== "Simple"

    ![Simple timing of SRL (HL)](../../assets/figures/instruction-timing/SRL_hl-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xCB: # CB prefix
      opcode = read_memory(addr=PC); PC = PC + 1
      if opcode == 0x3E:
        data = read_memory(addr=HL)
        b0 = data[0]
        result = from_bits(7=0, 6..0=data[7..1])
        flags.Z = 1 if result == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 1 if b0 else 0
        write_memory(addr=HL, data=result)
    ```

=== "Detailed"

    ![Detailed timing of SRL (HL)](../../assets/figures/instruction-timing/SRL_hl-detailed.svg)

    ```python
    # M2
    if IR == 0xCB:
      cb_mode = 1
      IR = fetch_cycle(addr=PC); PC = PC + 1
      # M3
      if cb_mode and IR == 0x3E:
        Z = read_memory(addr=HL)
        # M4
        b0 = Z[0]
        result = from_bits(7=0, 6..0=Z[7..1])
        flags.Z = 1 if result == 0 else 0
        flags.N = 0
        flags.H = 0
        flags.C = 1 if b0 else 0
        write_memory(addr=HL, data=result)
        # M5/M1
        IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## BIT b, r: Test bit (register) { #op-BIT_b_r }

Tests the bit `b` of the 8-bit register `r`.

The zero flag is set to 1 if the chosen bit is 0, and 0 otherwise.

<div class="facts" markdown>

Opcode
:   `0b01xxxxxx`/various

Duration
:   2 machine cycles

Length
:   2 bytes: CB prefix + opcode

Flags
:   Z = ★, N = 0, H = 1

</div>

=== "Simple"

    ![Simple timing of BIT b, r](../../assets/figures/instruction-timing/BIT_b_r-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xCB: # CB prefix
      opcode = read_memory(addr=PC); PC = PC + 1
      if opcode == 0x40: # example: BIT 0, B
        flags.Z = 1 if B[0] == 0 else 0
        flags.N = 0
        flags.H = 1
    ```

=== "Detailed"

    ![Detailed timing of BIT b, r](../../assets/figures/instruction-timing/BIT_b_r-detailed.svg)

    ```python
    # M2
    if IR == 0xCB:
      cb_mode = 1
      IR = fetch_cycle(addr=PC); PC = PC + 1
      # M3/M1
      if cb_mode and IR == 0x40: # example: BIT 0, B
        flags.Z = 1 if B[0] == 0 else 0
        flags.N = 0
        flags.H = 1
        IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## BIT b, (HL): Test bit (indirect HL) { #op-BIT_b_hl }

Tests the bit `b` of the 8-bit data at the absolute address specified by the 16-bit register HL.

The zero flag is set to 1 if the chosen bit is 0, and 0 otherwise.

<div class="facts" markdown>

Opcode
:   `0b01xxx110`/various

Duration
:   3 machine cycles

Length
:   2 bytes: CB prefix + opcode

Flags
:   Z = ★, N = 0, H = 1

</div>

=== "Simple"

    ![Simple timing of BIT b, (HL)](../../assets/figures/instruction-timing/BIT_b_hl-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xCB: # CB prefix
      opcode = read_memory(addr=PC); PC = PC + 1
      if opcode == 0x46: # example: BIT 0, (HL)
        data = read_memory(addr=HL)
        flags.Z = 1 if data[0] == 0 else 0
        flags.N = 0
        flags.H = 1
    ```

=== "Detailed"

    ![Detailed timing of BIT b, (HL)](../../assets/figures/instruction-timing/BIT_b_hl-detailed.svg)

    ```python
    # M2
    if IR == 0xCB:
      cb_mode = 1
      IR = fetch_cycle(addr=PC); PC = PC + 1
      # M3
      if cb_mode and IR == 0x46: # example: BIT 0, (HL)
        Z = read_memory(addr=HL)
        # M4/M1
        flags.Z = 1 if Z[0] == 0 else 0
        flags.N = 0
        flags.H = 1
        IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## RES b, r: Reset bit (register) { #op-RES_b_r }

Resets the bit `b` of the 8-bit register `r` to 0.

<div class="facts" markdown>

Opcode
:   `0b10xxxxxx`/various

Duration
:   2 machine cycles

Length
:   2 bytes: CB prefix + opcode

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of RES b, r](../../assets/figures/instruction-timing/RES_b_r-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xCB: # CB prefix
      opcode = read_memory(addr=PC); PC = PC + 1
      if opcode == 0x80: # example: RES 0, B
        B = from_bits(7..1=B[7..1], 0=0)
    ```

=== "Detailed"

    ![Detailed timing of RES b, r](../../assets/figures/instruction-timing/RES_b_r-detailed.svg)

    ```python
    # M2
    if IR == 0xCB:
      cb_mode = 1
      IR = fetch_cycle(addr=PC); PC = PC + 1
      # M3/M1
      if cb_mode and IR == 0x80: # example: RES 0, B
        B = from_bits(7..1=B[7..1], 0=0)
        IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## RES b, (HL): Reset bit (indirect HL) { #op-RES_b_hl }

Resets the bit `b` of the 8-bit data at the absolute address specified by the 16-bit register HL, to 0.

<div class="facts" markdown>

Opcode
:   `0b10xxx110`/various

Duration
:   4 machine cycles

Length
:   2 bytes: CB prefix + opcode

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of RES b, (HL)](../../assets/figures/instruction-timing/RES_b_hl-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xCB: # CB prefix
      opcode = read_memory(addr=PC); PC = PC + 1
      if opcode == 0x86: # example: RES 0, (HL)
        data = read_memory(addr=HL)
        result = from_bits(7..1=data[7..1], 0=0)
        write_memory(addr=HL, data=result)
    ```

=== "Detailed"

    ![Detailed timing of RES b, (HL)](../../assets/figures/instruction-timing/RES_b_hl-detailed.svg)

    ```python
    # M2
    if IR == 0xCB:
      cb_mode = 1
      IR = fetch_cycle(addr=PC); PC = PC + 1
      # M3
      if cb_mode and IR == 0x86: # example: RES 0, (HL)
        Z = read_memory(addr=HL)
        # M4
        result = from_bits(7..1=Z[7..1], 0=0)
        write_memory(addr=HL, data=result)
        # M5/M1
        IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## SET b, r: Set bit (register) { #op-SET_b_r }

Sets the bit `b` of the 8-bit register `r` to 1.

<div class="facts" markdown>

Opcode
:   `0b11xxxxxx`/various

Duration
:   2 machine cycles

Length
:   2 bytes: CB prefix + opcode

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of SET b, r](../../assets/figures/instruction-timing/SET_b_r-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xCB: # CB prefix
      opcode = read_memory(addr=PC); PC = PC + 1
      if opcode == 0xC0: # example: SET 0, B
        B = from_bits(7..1=B[7..1], 0=1)
    ```

=== "Detailed"

    ![Detailed timing of SET b, r](../../assets/figures/instruction-timing/SET_b_r-detailed.svg)

    ```python
    # M2
    if IR == 0xCB:
      cb_mode = 1
      IR = fetch_cycle(addr=PC); PC = PC + 1
      # M3/M1
      if cb_mode and IR == 0xC0: # example: SET 0, B
        B = from_bits(7..1=B[7..1], 0=1)
        IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## SET b, (HL): Set bit (indirect HL) { #op-SET_b_hl }

Sets the bit `b` of the 8-bit data at the absolute address specified by the 16-bit register HL, to 1.

<div class="facts" markdown>

Opcode
:   `0b11xxx110`/various

Duration
:   4 machine cycles

Length
:   2 bytes: CB prefix + opcode

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of SET b, (HL)](../../assets/figures/instruction-timing/SET_b_hl-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xCB: # CB prefix
      opcode = read_memory(addr=PC); PC = PC + 1
      if opcode == 0xC6: # example: SET 0, (HL)
        data = read_memory(addr=HL)
        result = from_bits(7..1=data[7..1], 0=1)
        write_memory(addr=HL, data=result)
    ```

=== "Detailed"

    ![Detailed timing of SET b, (HL)](../../assets/figures/instruction-timing/SET_b_hl-detailed.svg)

    ```python
    # M2
    if IR == 0xCB:
      cb_mode = 1
      IR = fetch_cycle(addr=PC); PC = PC + 1
      # M3
      if cb_mode and IR == 0xC6: # example: SET 0, (HL)
        Z = read_memory(addr=HL)
        # M4
        result = from_bits(7..1=Z[7..1], 0=1)
        write_memory(addr=HL, data=result)
        # M5/M1
        IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```
