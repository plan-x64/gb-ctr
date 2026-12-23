# 8-bit arithmetic and logical instructions

## ADD r: Add (register) { #op-ADD_r }

Adds to the 8-bit A register, the 8-bit register `r`, and stores the result back into the A register.

<div class="facts" markdown>

Opcode
:   `0b10000xxx`/various

Duration
:   1 machine cycle

Length
:   1 byte: opcode

Flags
:   Z = ★, N = 0, H = ★, C = ★

</div>

=== "Simple"

    ![Simple timing of ADD r](../../assets/figures/instruction-timing/ADD_r-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x80: # example: ADD B
      result, carry_per_bit = A + B
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
    ```

=== "Detailed"

    ![Detailed timing of ADD r](../../assets/figures/instruction-timing/ADD_r-detailed.svg)

    ```python
    # M2/M1
    if IR == 0x80: # example: ADD B
      result, carry_per_bit = A + B
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## ADD (HL): Add (indirect HL) { #op-ADD_hl }

Adds to the 8-bit A register, data from the absolute address specified by the 16-bit register HL, and stores the result back into the A register.

<div class="facts" markdown>

Opcode
:   `0b10000110`/`0x86`

Duration
:   2 machine cycles

Length
:   1 byte: opcode

Flags
:   Z = ★, N = 0, H = ★, C = ★

</div>

=== "Simple"

    ![Simple timing of ADD (HL)](../../assets/figures/instruction-timing/ADD_hl-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x86:
      data = read_memory(addr=HL)
      result, carry_per_bit = A + data
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
    ```

=== "Detailed"

    ![Detailed timing of ADD (HL)](../../assets/figures/instruction-timing/ADD_hl-detailed.svg)

    ```python
    # M2
    if IR == 0x86:
      Z = read_memory(addr=HL)
      # M3/M1
      result, carry_per_bit = A + Z
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## ADD n: Add (immediate) { #op-ADD_n }

Adds to the 8-bit A register, the immediate data `n`, and stores the result back into the A register.

<div class="facts" markdown>

Opcode
:   `0b11000110`/`0xC6`

Duration
:   2 machine cycles

Length
:   2 bytes: opcode + `n`

Flags
:   Z = ★, N = 0, H = ★, C = ★

</div>

=== "Simple"

    ![Simple timing of ADD n](../../assets/figures/instruction-timing/ADD_n-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xC6:
      n = read_memory(addr=PC); PC = PC + 1
      result, carry_per_bit = A + n
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
    ```

=== "Detailed"

    ![Detailed timing of ADD n](../../assets/figures/instruction-timing/ADD_n-detailed.svg)

    ```python
    # M2
    if IR == 0xC6:
      Z = read_memory(addr=PC); PC = PC + 1
      # M3/M1
      result, carry_per_bit = A + Z
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## ADC r: Add with carry (register) { #op-ADC_r }

Adds to the 8-bit A register, the carry flag and the 8-bit register `r`, and stores the result back into the A register.

<div class="facts" markdown>

Opcode
:   `0b10001xxx`/various

Duration
:   1 machine cycle

Length
:   1 byte: opcode

Flags
:   Z = ★, N = 0, H = ★, C = ★

</div>

=== "Simple"

    ![Simple timing of ADC r](../../assets/figures/instruction-timing/ADC_r-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x88: # example: ADC B
      result, carry_per_bit = A + B + flags.C
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
    ```

=== "Detailed"

    ![Detailed timing of ADC r](../../assets/figures/instruction-timing/ADC_r-detailed.svg)

    ```python
    # M2/M1
    if IR == 0x88: # example: ADC B
      result, carry_per_bit = A + B + flags.C
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## ADC (HL): Add with carry (indirect HL) { #op-ADC_hl }

Adds to the 8-bit A register, the carry flag and data from the absolute address specified by the 16-bit register HL, and stores the result back into the A register.

<div class="facts" markdown>

Opcode
:   `0b10001110`/`0x8E`

Duration
:   2 machine cycles

Length
:   1 byte: opcode

Flags
:   Z = ★, N = 0, H = ★, C = ★

</div>

=== "Simple"

    ![Simple timing of ADC (HL)](../../assets/figures/instruction-timing/ADC_hl-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x8E:
      data = read_memory(addr=HL)
      result, carry_per_bit = A + data + flags.C
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
    ```

=== "Detailed"

    ![Detailed timing of ADC (HL)](../../assets/figures/instruction-timing/ADC_hl-detailed.svg)

    ```python
    # M2
    if IR == 0x8E:
      Z = read_memory(addr=HL)
      # M3/M1
      result, carry_per_bit = A + Z + flags.C
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## ADC n: Add with carry (immediate) { #op-ADC_n }

Adds to the 8-bit A register, the carry flag and the immediate data `n`, and stores the result back into the A register.

<div class="facts" markdown>

Opcode
:   `0b11001110`/`0xCE`

Duration
:   2 machine cycles

Length
:   2 bytes: opcode + `n`

Flags
:   Z = ★, N = 0, H = ★, C = ★

</div>

=== "Simple"

    ![Simple timing of ADC n](../../assets/figures/instruction-timing/ADC_n-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xCE:
      n = read_memory(addr=PC); PC = PC + 1
      result, carry_per_bit = A + n + flags.C
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
    ```

=== "Detailed"

    ![Detailed timing of ADC n](../../assets/figures/instruction-timing/ADC_n-detailed.svg)

    ```python
    # M2
    if IR == 0xCE:
      Z = read_memory(addr=PC); PC = PC + 1
      # M3/M1
      result, carry_per_bit = A + Z + flags.C
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## SUB r: Subtract (register) { #op-SUB_r }

Subtracts from the 8-bit A register, the 8-bit register `r`, and stores the result back into the A register.

<div class="facts" markdown>

Opcode
:   `0b10010xxx`/various

Duration
:   1 machine cycle

Length
:   1 byte: opcode

Flags
:   Z = ★, N = 1, H = ★, C = ★

</div>

=== "Simple"

    ![Simple timing of SUB r](../../assets/figures/instruction-timing/SUB_r-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x90: # example: SUB B
      result, carry_per_bit = A - B
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 1
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
    ```

=== "Detailed"

    ![Detailed timing of SUB r](../../assets/figures/instruction-timing/SUB_r-detailed.svg)

    ```python
    # M2/M1
    if IR == 0x90: # example: SUB B
      result, carry_per_bit = A - B
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 1
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## SUB (HL): Subtract (indirect HL) { #op-SUB_hl }

Subtracts from the 8-bit A register, data from the absolute address specified by the 16-bit register HL, and stores the result back into the A register.

<div class="facts" markdown>

Opcode
:   `0b10010110`/`0x96`

Duration
:   2 machine cycles

Length
:   1 byte: opcode

Flags
:   Z = ★, N = 1, H = ★, C = ★

</div>

=== "Simple"

    ![Simple timing of SUB (HL)](../../assets/figures/instruction-timing/SUB_hl-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x96:
      data = read_memory(addr=HL)
      result, carry_per_bit = A - data
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 1
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
    ```

=== "Detailed"

    ![Detailed timing of SUB (HL)](../../assets/figures/instruction-timing/SUB_hl-detailed.svg)

    ```python
    # M2
    if IR == 0x96:
      Z = read_memory(addr=HL)
      # M3/M1
      result, carry_per_bit = A - Z
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 1
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## SUB n: Subtract (immediate) { #op-SUB_n }

Subtracts from the 8-bit A register, the immediate data `n`, and stores the result back into the A register.

<div class="facts" markdown>

Opcode
:   `0b11010110`/`0xD6`

Duration
:   2 machine cycles

Length
:   2 bytes: opcode + `n`

Flags
:   Z = ★, N = 1, H = ★, C = ★

</div>

=== "Simple"

    ![Simple timing of SUB n](../../assets/figures/instruction-timing/SUB_n-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xD6:
      n = read_memory(addr=PC); PC = PC + 1
      result, carry_per_bit = A - n
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 1
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
    ```

=== "Detailed"

    ![Detailed timing of SUB n](../../assets/figures/instruction-timing/SUB_n-detailed.svg)

    ```python
    # M2
    if IR == 0xD6:
      Z = read_memory(addr=PC); PC = PC + 1
      # M3/M1
      result, carry_per_bit = A - Z
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 1
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## SBC r: Subtract with carry (register) { #op-SBC_r }

Subtracts from the 8-bit A register, the carry flag and the 8-bit register `r`, and stores the result back into the A register.

<div class="facts" markdown>

Opcode
:   `0b10011xxx`/various

Duration
:   1 machine cycle

Length
:   1 byte: opcode

Flags
:   Z = ★, N = 1, H = ★, C = ★

</div>

=== "Simple"

    ![Simple timing of SBC r](../../assets/figures/instruction-timing/SBC_r-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x98: # example: SBC B
      result, carry_per_bit = A - B - flags.C
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 1
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
    ```

=== "Detailed"

    ![Detailed timing of SBC r](../../assets/figures/instruction-timing/SBC_r-detailed.svg)

    ```python
    # M2/M1
    if IR == 0x98: # example: SBC B
      result, carry_per_bit = A - B - flags.C
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 1
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## SBC (HL): Subtract with carry (indirect HL) { #op-SBC_hl }

Subtracts from the 8-bit A register, the carry flag and data from the absolute address specified by the 16-bit register HL, and stores the result back into the A register.

<div class="facts" markdown>

Opcode
:   `0b10011110`/`0x9E`

Duration
:   2 machine cycles

Length
:   1 byte: opcode

Flags
:   Z = ★, N = 1, H = ★, C = ★

</div>

=== "Simple"

    ![Simple timing of SBC (HL)](../../assets/figures/instruction-timing/SBC_hl-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x9E:
      data = read_memory(addr=HL)
      result, carry_per_bit = A - data - flags.C
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 1
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
    ```

=== "Detailed"

    ![Detailed timing of SBC (HL)](../../assets/figures/instruction-timing/SBC_hl-detailed.svg)

    ```python
    # M2
    if IR == 0x9E:
      Z = read_memory(addr=HL)
      # M3/M1
      result, carry_per_bit = A - Z - flags.C
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 1
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## SBC n: Subtract with carry (immediate) { #op-SBC_n }

Subtracts from the 8-bit A register, the carry flag and the immediate data `n`, and stores the result back into the A register.

<div class="facts" markdown>

Opcode
:   `0b11011110`/`0xDE`

Duration
:   2 machine cycles

Length
:   2 bytes: opcode + `n`

Flags
:   Z = ★, N = 1, H = ★, C = ★

</div>

=== "Simple"

    ![Simple timing of SBC n](../../assets/figures/instruction-timing/SBC_n-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xDE:
      n = read_memory(addr=PC); PC = PC + 1
      result, carry_per_bit = A - n - flags.C
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 1
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
    ```

=== "Detailed"

    ![Detailed timing of SBC n](../../assets/figures/instruction-timing/SBC_n-detailed.svg)

    ```python
    # M2
    if IR == 0xDE:
      Z = read_memory(addr=PC); PC = PC + 1
      # M3/M1
      result, carry_per_bit = A - Z - flags.C
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 1
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## CP r: Compare (register) { #op-CP_r }

Subtracts from the 8-bit A register, the 8-bit register `r`, and updates flags based on the result. This instruction is basically identical to [SUB r](#op-SUB_r), but does not update the A register.

<div class="facts" markdown>

Opcode
:   `0b10111xxx`/various

Duration
:   1 machine cycle

Length
:   1 byte: opcode

Flags
:   Z = ★, N = 1, H = ★, C = ★

</div>

=== "Simple"

    ![Simple timing of CP r](../../assets/figures/instruction-timing/CP_r-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xB8: # example: CP B
      result, carry_per_bit = A - B
      flags.Z = 1 if result == 0 else 0
      flags.N = 1
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
    ```

=== "Detailed"

    ![Detailed timing of CP r](../../assets/figures/instruction-timing/CP_r-detailed.svg)

    ```python
    # M2/M1
    if IR == 0xB8: # example: CP B
      result, carry_per_bit = A - B
      flags.Z = 1 if result == 0 else 0
      flags.N = 1
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## CP (HL): Compare (indirect HL) { #op-CP_hl }

Subtracts from the 8-bit A register, data from the absolute address specified by the 16-bit register HL, and updates flags based on the result. This instruction is basically identical to [SUB (HL)](#op-SUB_hl), but does not update the A register.

<div class="facts" markdown>

Opcode
:   `0b10111110`/`0xBE`

Duration
:   2 machine cycles

Length
:   1 byte: opcode

Flags
:   Z = ★, N = 1, H = ★, C = ★

</div>

=== "Simple"

    ![Simple timing of CP (HL)](../../assets/figures/instruction-timing/CP_hl-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xBE:
      data = read_memory(addr=HL)
      result, carry_per_bit = A - data
      flags.Z = 1 if result == 0 else 0
      flags.N = 1
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
    ```

=== "Detailed"

    ![Detailed timing of CP (HL)](../../assets/figures/instruction-timing/CP_hl-detailed.svg)

    ```python
    # M2
    if IR == 0xBE:
      Z = read_memory(addr=HL)
      # M3/M1
      result, carry_per_bit = A - Z
      flags.Z = 1 if result == 0 else 0
      flags.N = 1
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## CP n: Compare (immediate) { #op-CP_n }

Subtracts from the 8-bit A register, the immediate data `n`, and updates flags based on the result. This instruction is basically identical to [SUB n](#op-SUB_n), but does not update the A register.

<div class="facts" markdown>

Opcode
:   `0b11111110`/`0xFE`

Duration
:   2 machine cycles

Length
:   2 bytes: opcode + `n`

Flags
:   Z = ★, N = 1, H = ★, C = ★

</div>

!!! suspect "Suspected bug 4 in the original document"

    **Wrong:** the "Detailed" listing ends without fetching the next instruction.
    { #bug-4 }

    **Probably correct:** a last line `IR, intr = fetch_cycle(addr=PC); PC = PC + 1` in M3/M1, as in [SUB n](#op-SUB_n) and in the timing diagram.

    The original content is left unchanged. See [all suspected bugs](../../appendix/suspected-bugs.md).

=== "Simple"

    ![Simple timing of CP n](../../assets/figures/instruction-timing/CP_n-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xFE:
      n = read_memory(addr=PC); PC = PC + 1
      result, carry_per_bit = A - n
      flags.Z = 1 if result == 0 else 0
      flags.N = 1
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
    ```

=== "Detailed"

    ![Detailed timing of CP n](../../assets/figures/instruction-timing/CP_n-detailed.svg)

    ```python
    # M2
    if IR == 0xFE:
      Z = read_memory(addr=PC); PC = PC + 1
      # M3/M1
      result, carry_per_bit = A - Z
      flags.Z = 1 if result == 0 else 0
      flags.N = 1
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
    ```

## INC r: Increment (register) { #op-INC_r }

Increments data in the 8-bit register `r`.

<div class="facts" markdown>

Opcode
:   `0b00xxx100`/various

Duration
:   1 machine cycle

Length
:   1 byte: opcode

Flags
:   Z = ★, N = 0, H = ★

</div>

=== "Simple"

    ![Simple timing of INC r](../../assets/figures/instruction-timing/INC_r-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x04: # example: INC B
      result, carry_per_bit = B + 1
      B = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 1 if carry_per_bit[3] else 0
    ```

=== "Detailed"

    ![Detailed timing of INC r](../../assets/figures/instruction-timing/INC_r-detailed.svg)

    ```python
    # M2/M1
    if IR == 0x04: # example: INC B
      result, carry_per_bit = B + 1
      B = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 1 if carry_per_bit[3] else 0
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## INC (HL): Increment (indirect HL) { #op-INC_hl }

Increments data at the absolute address specified by the 16-bit register HL.

<div class="facts" markdown>

Opcode
:   `0b00110100`/`0x34`

Duration
:   3 machine cycles

Length
:   1 byte: opcode

Flags
:   Z = ★, N = 0, H = ★

</div>

=== "Simple"

    ![Simple timing of INC (HL)](../../assets/figures/instruction-timing/INC_hl-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x34:
      data = read_memory(addr=HL)
      result, carry_per_bit = data + 1
      write_memory(addr=HL, data=result)
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 1 if carry_per_bit[3] else 0
    ```

=== "Detailed"

    ![Detailed timing of INC (HL)](../../assets/figures/instruction-timing/INC_hl-detailed.svg)

    ```python
    # M2
    if IR == 0x34:
      Z = read_memory(addr=HL)
      # M3
      result, carry_per_bit = Z + 1
      write_memory(addr=HL, data=result)
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 1 if carry_per_bit[3] else 0
      # M4/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## DEC r: Decrement (register) { #op-DEC_r }

Decrements data in the 8-bit register `r`.

<div class="facts" markdown>

Opcode
:   `0b00xxx101`/various

Duration
:   1 machine cycle

Length
:   1 byte: opcode

Flags
:   Z = ★, N = 1, H = ★

</div>

=== "Simple"

    ![Simple timing of DEC r](../../assets/figures/instruction-timing/DEC_r-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    # example: DEC B
    if opcode == 0x05:
      result, carry_per_bit = B - 1
      B = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 1
      flags.H = 1 if carry_per_bit[3] else 0
    ```

=== "Detailed"

    ![Detailed timing of DEC r](../../assets/figures/instruction-timing/DEC_r-detailed.svg)

    ```python
    # M2/M1
    if IR == 0x05: # example: DEC B
      result, carry_per_bit = B - 1
      B = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 1
      flags.H = 1 if carry_per_bit[3] else 0
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## DEC (HL): Decrement (indirect HL) { #op-DEC_hl }

Decrements data at the absolute address specified by the 16-bit register HL.

<div class="facts" markdown>

Opcode
:   `0b00110101`/`0x35`

Duration
:   3 machine cycles

Length
:   1 byte: opcode

Flags
:   Z = ★, N = 1, H = ★

</div>

=== "Simple"

    ![Simple timing of DEC (HL)](../../assets/figures/instruction-timing/DEC_hl-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x35:
      data = read_memory(addr=HL)
      result, carry_per_bit = data - 1
      write_memory(addr=HL, data=result)
      flags.Z = 1 if result == 0 else 0
      flags.N = 1
      flags.H = 1 if carry_per_bit[3] else 0
    ```

=== "Detailed"

    ![Detailed timing of DEC (HL)](../../assets/figures/instruction-timing/DEC_hl-detailed.svg)

    ```python
    # M2
    if IR == 0x35:
      Z = read_memory(addr=HL)
      # M3
      result, carry_per_bit = Z - 1
      write_memory(addr=HL, data=result)
      flags.Z = 1 if result == 0 else 0
      flags.N = 1
      flags.H = 1 if carry_per_bit[3] else 0
      # M4/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## AND r: Bitwise AND (register) { #op-AND_r }

Performs a bitwise AND operation between the 8-bit A register and the 8-bit register `r`, and stores the result back into the A register.

<div class="facts" markdown>

Opcode
:   `0b10100xxx`/various

Duration
:   1 machine cycle

Length
:   1 byte: opcode

Flags
:   Z = ★, N = 0, H = 1, C = 0

</div>

=== "Simple"

    ![Simple timing of AND r](../../assets/figures/instruction-timing/AND_r-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xA0: # example: AND B
      result = A & B
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 1
      flags.C = 0
    ```

=== "Detailed"

    ![Detailed timing of AND r](../../assets/figures/instruction-timing/AND_r-detailed.svg)

    ```python
    # M2/M1
    if IR == 0xA0: # example: AND B
      result = A & B
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 1
      flags.C = 0
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## AND (HL): Bitwise AND (indirect HL) { #op-AND_hl }

Performs a bitwise AND operation between the 8-bit A register and data from the absolute address specified by the 16-bit register HL, and stores the result back into the A register.

<div class="facts" markdown>

Opcode
:   `0b10100110`/`0xA6`

Duration
:   2 machine cycles

Length
:   1 byte: opcode

Flags
:   Z = ★, N = 0, H = 1, C = 0

</div>

=== "Simple"

    ![Simple timing of AND (HL)](../../assets/figures/instruction-timing/AND_hl-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xA6:
      data = read_memory(addr=HL)
      result = A & data
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 1
      flags.C = 0
    ```

=== "Detailed"

    ![Detailed timing of AND (HL)](../../assets/figures/instruction-timing/AND_hl-detailed.svg)

    ```python
    # M2
    if IR == 0xA6:
      Z = read_memory(addr=HL)
      # M3/M1
      result = A & Z
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 1
      flags.C = 0
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## AND n: Bitwise AND (immediate) { #op-AND_n }

Performs a bitwise AND operation between the 8-bit A register and immediate data `n`, and stores the result back into the A register.

<div class="facts" markdown>

Opcode
:   `0b11100110`/`0xE6`

Duration
:   2 machine cycles

Length
:   2 bytes: opcode + `n`

Flags
:   Z = ★, N = 0, H = 1, C = 0

</div>

=== "Simple"

    ![Simple timing of AND n](../../assets/figures/instruction-timing/AND_n-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xE6:
      n = read_memory(addr=PC); PC = PC + 1
      result = A & n
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 1
      flags.C = 0
    ```

=== "Detailed"

    ![Detailed timing of AND n](../../assets/figures/instruction-timing/AND_n-detailed.svg)

    ```python
    # M2
    if IR == 0xE6:
      Z = read_memory(addr=PC); PC = PC + 1
      # M3/M1
      result = A & Z
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 1
      flags.C = 0
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## OR r: Bitwise OR (register) { #op-OR_r }

Performs a bitwise OR operation between the 8-bit A register and the 8-bit register `r`, and stores the result back into the A register.

<div class="facts" markdown>

Opcode
:   `0b10110xxx`/various

Duration
:   1 machine cycle

Length
:   1 byte: opcode

Flags
:   Z = ★, N = 0, H = 0, C = 0

</div>

=== "Simple"

    ![Simple timing of OR r](../../assets/figures/instruction-timing/OR_r-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xB0: # example: OR B
      result = A | B
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 0
      flags.C = 0
    ```

=== "Detailed"

    ![Detailed timing of OR r](../../assets/figures/instruction-timing/OR_r-detailed.svg)

    ```python
    # M2/M1
    if IR == 0xB0: # example: OR B
      result = A | B
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 0
      flags.C = 0
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## OR (HL): Bitwise OR (indirect HL) { #op-OR_hl }

Performs a bitwise OR operation between the 8-bit A register and data from the absolute address specified by the 16-bit register HL, and stores the result back into the A register.

<div class="facts" markdown>

Opcode
:   `0b10110110`/`0xB6`

Duration
:   2 machine cycles

Length
:   1 byte: opcode

Flags
:   Z = ★, N = 0, H = 0, C = 0

</div>

=== "Simple"

    ![Simple timing of OR (HL)](../../assets/figures/instruction-timing/OR_hl-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xB6:
      data = read_memory(addr=HL)
      result = A | data
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 0
      flags.C = 0
    ```

=== "Detailed"

    ![Detailed timing of OR (HL)](../../assets/figures/instruction-timing/OR_hl-detailed.svg)

    ```python
    # M2
    if IR == 0xB6:
      Z = read_memory(addr=HL)
      # M3/M1
      result = A | Z
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 0
      flags.C = 0
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## OR n: Bitwise OR (immediate) { #op-OR_n }

Performs a bitwise OR operation between the 8-bit A register and immediate data `n`, and stores the result back into the A register.

<div class="facts" markdown>

Opcode
:   `0b11110110`/`0xF6`

Duration
:   2 machine cycles

Length
:   2 bytes: opcode + `n`

Flags
:   Z = ★, N = 0, H = 0, C = 0

</div>

=== "Simple"

    ![Simple timing of OR n](../../assets/figures/instruction-timing/OR_n-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xF6:
      n = read_memory(addr=PC); PC = PC + 1
      result = A | n
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 0
      flags.C = 0
    ```

=== "Detailed"

    ![Detailed timing of OR n](../../assets/figures/instruction-timing/OR_n-detailed.svg)

    ```python
    # M2
    if IR == 0xF6:
      Z = read_memory(addr=PC); PC = PC + 1
      # M3/M1
      result = A | Z
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 0
      flags.C = 0
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## XOR r: Bitwise XOR (register) { #op-XOR_r }

Performs a bitwise XOR operation between the 8-bit A register and the 8-bit register `r`, and stores the result back into the A register.

<div class="facts" markdown>

Opcode
:   `0b10101xxx`/various

Duration
:   1 machine cycle

Length
:   1 byte: opcode

Flags
:   Z = ★, N = 0, H = 0, C = 0

</div>

=== "Simple"

    ![Simple timing of XOR r](../../assets/figures/instruction-timing/XOR_r-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xA8: # example: XOR B
      result = A ^ B
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 0
      flags.C = 0
    ```

=== "Detailed"

    ![Detailed timing of XOR r](../../assets/figures/instruction-timing/XOR_r-detailed.svg)

    ```python
    # M2/M1
    if IR == 0xA8: # example: XOR B
      result = A ^ B
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 0
      flags.C = 0
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## XOR (HL): Bitwise XOR (indirect HL) { #op-XOR_hl }

Performs a bitwise XOR operation between the 8-bit A register and data from the absolute address specified by the 16-bit register HL, and stores the result back into the A register.

<div class="facts" markdown>

Opcode
:   `0b10101110`/`0xAE`

Duration
:   2 machine cycles

Length
:   1 byte: opcode

Flags
:   Z = ★, N = 0, H = 0, C = 0

</div>

=== "Simple"

    ![Simple timing of XOR (HL)](../../assets/figures/instruction-timing/XOR_hl-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xAE:
      data = read_memory(addr=HL)
      result = A ^ data
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 0
      flags.C = 0
    ```

=== "Detailed"

    ![Detailed timing of XOR (HL)](../../assets/figures/instruction-timing/XOR_hl-detailed.svg)

    ```python
    # M2
    if IR == 0xAE:
      Z = read_memory(addr=HL)
      # M3/M1
      result = A ^ Z
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 0
      flags.C = 0
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## XOR n: Bitwise XOR (immediate) { #op-XOR_n }

Performs a bitwise XOR operation between the 8-bit A register and immediate data `n`, and stores the result back into the A register.

<div class="facts" markdown>

Opcode
:   `0b11101110`/`0xEE`

Duration
:   2 machine cycles

Length
:   2 bytes: opcode + `n`

Flags
:   Z = ★, N = 0, H = 0, C = 0

</div>

=== "Simple"

    ![Simple timing of XOR n](../../assets/figures/instruction-timing/XOR_n-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xEE:
      n = read_memory(addr=PC); PC = PC + 1
      result = A ^ n
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 0
      flags.C = 0
    ```

=== "Detailed"

    ![Detailed timing of XOR n](../../assets/figures/instruction-timing/XOR_n-detailed.svg)

    ```python
    # M2
    if IR == 0xEE:
      Z = read_memory(addr=PC); PC = PC + 1
      # M3/M1
      result = A ^ Z
      A = result
      flags.Z = 1 if result == 0 else 0
      flags.N = 0
      flags.H = 0
      flags.C = 0
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## CCF: Complement carry flag { #op-CCF }

Flips the carry flag, and clears the N and H flags.

<div class="facts" markdown>

Opcode
:   `0b00111111`/`0x3F`

Duration
:   1 machine cycle

Length
:   1 byte: opcode

Flags
:   N = 0, H = 0, C = ★

</div>

=== "Simple"

    ![Simple timing of CCF](../../assets/figures/instruction-timing/CCF-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x3F:
      flags.N = 0
      flags.H = 0
      flags.C = ~flags.C
    ```

=== "Detailed"

    ![Detailed timing of CCF](../../assets/figures/instruction-timing/CCF-detailed.svg)

    ```python
    # M2/M1
    if IR == 0x3F:
      flags.N = 0
      flags.H = 0
      flags.C = ~flags.C
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## SCF: Set carry flag { #op-SCF }

Sets the carry flag, and clears the N and H flags.

<div class="facts" markdown>

Opcode
:   `0b00110111`/`0x37`

Duration
:   1 machine cycle

Length
:   1 byte: opcode

Flags
:   N = 0, H = 0, C = 1

</div>

=== "Simple"

    ![Simple timing of SCF](../../assets/figures/instruction-timing/SCF-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x37:
      flags.N = 0
      flags.H = 0
      flags.C = 1
    ```

=== "Detailed"

    ![Detailed timing of SCF](../../assets/figures/instruction-timing/SCF-detailed.svg)

    ```python
    # M2/M1
    if IR == 0x37:
      flags.N = 0
      flags.H = 0
      flags.C = 1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## DAA: Decimal adjust accumulator { #op-DAA }

TODO

<div class="facts" markdown>

Opcode
:   `0b00100111`/`0x27`

Duration
:   1 machine cycle

Length
:   1 byte: opcode

Flags
:   Z = ★, H = 0, C = ★

</div>

=== "Simple"

    ![Simple timing of DAA](../../assets/figures/instruction-timing/DAA-simple.svg)

=== "Detailed"

    ![Detailed timing of DAA](../../assets/figures/instruction-timing/DAA-detailed.svg)

    ```python
    TODO
    ```

## CPL: Complement accumulator { #op-CPL }

Flips all the bits in the 8-bit A register, and sets the N and H flags.

<div class="facts" markdown>

Opcode
:   `0b00101111`/`0x2F`

Duration
:   1 machine cycle

Length
:   1 byte: opcode

Flags
:   N = 1, H = 1

</div>

=== "Simple"

    ![Simple timing of CPL](../../assets/figures/instruction-timing/CPL-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x2F:
      A = ~A
      flags.N = 1
      flags.H = 1
    ```

=== "Detailed"

    ![Detailed timing of CPL](../../assets/figures/instruction-timing/CPL-detailed.svg)

    ```python
    # M2/M1
    if IR == 0x2F:
      A = ~A
      flags.N = 1
      flags.H = 1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```
