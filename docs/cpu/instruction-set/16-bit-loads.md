# 16-bit load instructions

## LD rr, nn: Load 16-bit register / register pair { #op-LD_rr_nn }

Load to the 16-bit register `rr`, the immediate 16-bit data `nn`.

<div class="facts" markdown>

Opcode
:   `0b00xx0001`/various

Duration
:   3 machine cycles

Length
:   3 bytes: opcode + LSB(`nn`) + MSB(`nn`)

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of LD rr, nn](../../assets/figures/instruction-timing/LD_rr_nn-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x01: # example: LD BC, nn
      nn_lsb = read_memory(addr=PC); PC = PC + 1
      nn_msb = read_memory(addr=PC); PC = PC + 1
      nn = unsigned_16(lsb=nn_lsb, msb=nn_msb)
      BC = nn
    ```

=== "Detailed"

    ![Detailed timing of LD rr, nn](../../assets/figures/instruction-timing/LD_rr_nn-detailed.svg)

    ```python
    # M2
    if IR == 0x01: # example: LD BC, nn
      Z = read_memory(addr=PC); PC = PC + 1
      # M3
      W = read_memory(addr=PC); PC = PC + 1
      # M4/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1; BC = WZ
    ```

## LD (nn), SP: Load from stack pointer (direct) { #op-LD_nn_sp }

Load to the absolute address specified by the 16-bit operand `nn`, data from the 16-bit SP register.

<div class="facts" markdown>

Opcode
:   `0b00001000`/`0x08`

Duration
:   5 machine cycles

Length
:   3 bytes: opcode + LSB(`nn`) + MSB(`nn`)

Flags
:   -

</div>

!!! suspect "Suspected bug 5 in the original document"

    **Wrong:** the "Simple" timing diagram shows the two writes in the wrong order: SPH in M4 and SPL in M5.
    { #bug-5 }

    **Probably correct:** SPL in M4 and SPH in M5, as in the "Detailed" diagram and both listings.

    The original content is left unchanged. See [all suspected bugs](../../appendix/suspected-bugs.md).

=== "Simple"

    ![Simple timing of LD (nn), SP](../../assets/figures/instruction-timing/LD_nn_sp-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x08:
      nn_lsb = read_memory(addr=PC); PC = PC + 1
      nn_msb = read_memory(addr=PC); PC = PC + 1
      nn = unsigned_16(lsb=nn_lsb, msb=nn_msb)
      write_memory(addr=nn, data=lsb(SP)); nn = nn + 1
      write_memory(addr=nn, data=msb(SP))
    ```

=== "Detailed"

    ![Detailed timing of LD (nn), SP](../../assets/figures/instruction-timing/LD_nn_sp-detailed.svg)

    ```python
    # M2
    if IR == 0x08:
      Z = read_memory(addr=PC); PC = PC + 1
      # M3
      W = read_memory(addr=PC); PC = PC + 1
      # M4
      write_memory(addr=WZ, data=lsb(SP)); WZ = WZ + 1
      # M5
      write_memory(addr=WZ, data=msb(SP))
      # M6/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## LD SP, HL: Load stack pointer from HL { #op-LD_sp_hl }

Load to the 16-bit SP register, data from the 16-bit HL register.

<div class="facts" markdown>

Opcode
:   `0b11111001`/`0xF9`

Duration
:   2 machine cycles

Length
:   1 byte: opcode

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of LD SP, HL](../../assets/figures/instruction-timing/LD_sp_hl-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xF9:
      SP = HL
    ```

=== "Detailed"

    ![Detailed timing of LD SP, HL](../../assets/figures/instruction-timing/LD_sp_hl-detailed.svg)

    ```python
    # M2
    if IR == 0xF9:
      SP = HL
      # M3/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## PUSH rr: Push to stack { #op-PUSH_rr }

Push to the stack memory, data from the 16-bit register `rr`.

<div class="facts" markdown>

Opcode
:   `0b11xx0101`/various

Duration
:   4 machine cycles

Length
:   1 byte: opcode

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of PUSH rr](../../assets/figures/instruction-timing/PUSH_rr-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xC5: # example: PUSH BC
      SP = SP - 1
      write_memory(addr=SP, data=msb(BC)); SP = SP - 1
      write_memory(addr=SP, data=lsb(BC))
    ```

=== "Detailed"

    ![Detailed timing of PUSH rr](../../assets/figures/instruction-timing/PUSH_rr-detailed.svg)

    ```python
    # M2
    if IR == 0xC5: # example: PUSH BC
      SP = SP - 1
      # M3
      write_memory(addr=SP, data=msb(BC)); SP = SP - 1
      # M4
      write_memory(addr=SP, data=lsb(BC))
      # M5/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## POP rr: Pop from stack { #op-POP_rr }

Pops to the 16-bit register `rr`, data from the stack memory.

This instruction does not do calculations that affect flags, but POP AF completely replaces the F register value, so all flags are changed based on the 8-bit data that is read from memory.

<div class="facts" markdown>

Opcode
:   `0b11xx0001`/various

Duration
:   3 machine cycles

Length
:   1 byte: opcode

Flags
:   See the instruction description

</div>

=== "Simple"

    ![Simple timing of POP rr](../../assets/figures/instruction-timing/POP_rr-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xC1: # example: POP BC
      lsb = read_memory(addr=SP); SP = SP + 1
      msb = read_memory(addr=SP); SP = SP + 1
      BC = unsigned_16(lsb=lsb, msb=msb)
    ```

=== "Detailed"

    ![Detailed timing of POP rr](../../assets/figures/instruction-timing/POP_rr-detailed.svg)

    ```python
    # M2
    if IR == 0xC1: # example: POP BC
      Z = read_memory(addr=SP); SP = SP + 1
      # M3
      W = read_memory(addr=SP); SP = SP + 1
      # M4/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1; BC = WZ
    ```

## LD HL, SP+e: Load HL from adjusted stack pointer { #op-LD_hl_sp_e }

Load to the HL register, 16-bit data calculated by adding the signed 8-bit operand `e` to the 16-bit value of the SP register.

<div class="facts" markdown>

Opcode
:   `0b11111000`/`0xF8`

Duration
:   3 machine cycles

Length
:   2 bytes: opcode + `e`

Flags
:   Z = 0, N = 0, H = ★, C = ★

</div>

=== "Simple"

    ![Simple timing of LD HL, SP+e](../../assets/figures/instruction-timing/LD_hl_sp_e-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xF8:
      e = signed_8(read_memory(addr=PC)); PC = PC + 1
      result, carry_per_bit = SP + e
      HL = result
      flags.Z = 0
      flags.N = 0
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
    ```

=== "Detailed"

    ![Detailed timing of LD HL, SP+e](../../assets/figures/instruction-timing/LD_hl_sp_e-detailed.svg)

    ```python
    # M2
    if IR == 0xF8:
      Z = read_memory(addr=PC); PC = PC + 1
      # M3
      Z_sign = bit(7, Z)
      result, carry_per_bit = lsb(SP) + Z
      L = result
      flags.Z = 0
      flags.N = 0
      flags.H = 1 if carry_per_bit[3] else 0
      flags.C = 1 if carry_per_bit[7] else 0
      # M4/M1
      adj = 0xFF if Z_sign else 0x00
      result = msb(SP) + adj + flags.C
      H = result
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```
