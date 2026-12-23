# 16-bit arithmetic instructions

## INC rr: Increment 16-bit register { #op-INC_rr }

Increments data in the 16-bit register `rr`.

<div class="facts" markdown>

Opcode
:   `0b00xx0011`/various

Duration
:   2 machine cycles

Length
:   1 byte: opcode

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of INC rr](../../assets/figures/instruction-timing/INC_rr-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x03: # example: INC BC
      BC = BC + 1
    ```

=== "Detailed"

    ![Detailed timing of INC rr](../../assets/figures/instruction-timing/INC_rr-detailed.svg)

    ```python
    # M2
    if IR == 0x03: # example: INC BC
      BC = BC + 1
      # M3/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## DEC rr: Decrement 16-bit register { #op-DEC_rr }

Decrements data in the 16-bit register `rr`.

<div class="facts" markdown>

Opcode
:   `0b00xx1011`/various

Duration
:   2 machine cycles

Length
:   1 byte: opcode

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of DEC rr](../../assets/figures/instruction-timing/DEC_rr-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x0B: # example: DEC BC
      BC = BC - 1
    ```

=== "Detailed"

    ![Detailed timing of DEC rr](../../assets/figures/instruction-timing/DEC_rr-detailed.svg)

    ```python
    # M2
    if IR == 0x0B: # example: DEC BC
      BC = BC - 1
      # M3/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## ADD HL, rr: Add (16-bit register) { #op-ADD_hl_rr }

Adds to the 16-bit HL register pair, the 16-bit register `rr`, and stores the result back into the HL register pair.

<div class="facts" markdown>

Opcode
:   `0b00xx1001`/various

Duration
:   2 machine cycles

Length
:   1 byte: opcode

Flags
:   N = 0, H = ★, C = ★

</div>

=== "Simple"

    ![Simple timing of ADD HL, rr](../../assets/figures/instruction-timing/ADD_hl_rr-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x09: # example: ADD HL, BC
      result, carry_per_bit = HL + BC
      HL = result
      flags.N = 0
      flags.H = 1 if carry_per_bit[11] else 0
      flags.C = 1 if carry_per_bit[15] else 0
    ```

=== "Detailed"

    ![Detailed timing of ADD HL, rr](../../assets/figures/instruction-timing/ADD_hl_rr-detailed.svg)

    ```python
    # M2
    if IR == 0x09: # example: ADD HL, BC
      result, carry_per_bit = L + C
      L = result
      flags.N = 0
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
      # M3/M1
      result, carry_per_bit = H + B + flags.C
      H = result
      flags.N = 0
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## ADD SP, e: Add to stack pointer (relative) { #op-ADD_sp_e }

Loads to the 16-bit SP register, 16-bit data calculated by adding the signed 8-bit operand `e` to the 16-bit value of the SP register.

<div class="facts" markdown>

Opcode
:   `0b11101000`/`0xE8`

Duration
:   4 machine cycles

Length
:   2 bytes: opcode + `e`

Flags
:   Z = 0, N = 0, H = ★, C = ★

</div>

=== "Simple"

    ![Simple timing of ADD SP, e](../../assets/figures/instruction-timing/ADD_sp_e-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xE8:
      e = signed_8(read_memory(addr=PC)); PC = PC + 1
      result, carry_per_bit = SP + e
      SP = result
      flags.Z = 0
      flags.N = 0
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
    ```

=== "Detailed"

    ![Detailed timing of ADD SP, e](../../assets/figures/instruction-timing/ADD_sp_e-detailed.svg)

    ```python
    # M2
    if IR == 0xE8:
      Z = read_memory(addr=PC); PC = PC + 1
      # M3
      Z_sign = bit(7, Z)
      result, carry_per_bit = lsb(SP) + Z
      Z = result
      flags.Z = 0
      flags.N = 0
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
      # M4
      adj = 0xFF if Z_sign else 0x00
      result = msb(SP) + adj + flags.C
      W = result
      # M5/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1; SP = WZ
    ```
