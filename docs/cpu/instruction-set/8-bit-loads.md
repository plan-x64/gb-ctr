# 8-bit load instructions

## LD r, r': Load register (register) { #op-LD_r_r }

Load to the 8-bit register `r`, data from the 8-bit register `r'`.

<div class="facts" markdown>

Opcode
:   `0b01xxxyyy`/various

Duration
:   1 machine cycle

Length
:   1 byte: opcode

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of LD r, r'](../../assets/figures/instruction-timing/LD_r_r-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x41: # example: LD B, C
      B = C
    ```

=== "Detailed"

    ![Detailed timing of LD r, r'](../../assets/figures/instruction-timing/LD_r_r-detailed.svg)

    ```python
    # M2/M1
    if IR == 0x41: # example: LD B, C
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1; B = C
    ```

## LD r, n: Load register (immediate) { #op-LD_r_n }

Load to the 8-bit register `r`, the immediate data `n`.

<div class="facts" markdown>

Opcode
:   `0b00xxx110`/various

Duration
:   2 machine cycles

Length
:   2 bytes: opcode + `n`

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of LD r, n](../../assets/figures/instruction-timing/LD_r_n-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x06: # example: LD B, n
      B = read_memory(addr=PC); PC = PC + 1
    ```

=== "Detailed"

    ![Detailed timing of LD r, n](../../assets/figures/instruction-timing/LD_r_n-detailed.svg)

    ```python
    # M2
    if IR == 0x06: # example: LD B, n
      Z = read_memory(addr=PC); PC = PC + 1
      # M3/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1; B = Z
    ```

## LD r, (HL): Load register (indirect HL) { #op-LD_r_hl }

Load to the 8-bit register `r`, data from the absolute address specified by the 16-bit register HL.

<div class="facts" markdown>

Opcode
:   `0b01xxx110`/various

Duration
:   2 machine cycles

Length
:   1 byte: opcode

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of LD r, (HL)](../../assets/figures/instruction-timing/LD_r_hl-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x46: # example: LD B, (HL)
      B = read_memory(addr=HL)
    ```

=== "Detailed"

    ![Detailed timing of LD r, (HL)](../../assets/figures/instruction-timing/LD_r_hl-detailed.svg)

    ```python
    # M2
    if IR == 0x46: # example: LD B, (HL)
      Z = read_memory(addr=HL)
      # M3/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1; B = Z
    ```

## LD (HL), r: Load from register (indirect HL) { #op-LD_hl_r }

Load to the absolute address specified by the 16-bit register HL, data from the 8-bit register `r`.

<div class="facts" markdown>

Opcode
:   `0b01110xxx`/various

Duration
:   2 machine cycles

Length
:   1 byte: opcode

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of LD (HL), r](../../assets/figures/instruction-timing/LD_hl_r-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x70: # example: LD (HL), B
      write_memory(addr=HL, data=B)
    ```

=== "Detailed"

    ![Detailed timing of LD (HL), r](../../assets/figures/instruction-timing/LD_hl_r-detailed.svg)

    ```python
    # M2
    if IR == 0x70: # example: LD (HL), B
      write_memory(addr=HL, data=B)
      # M3/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## LD (HL), n: Load from immediate data (indirect HL) { #op-LD_hl_n }

Load to the absolute address specified by the 16-bit register HL, the immediate data `n`.

<div class="facts" markdown>

Opcode
:   `0b00110110`/`0x36`

Duration
:   3 machine cycles

Length
:   2 bytes: opcode + `n`

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of LD (HL), n](../../assets/figures/instruction-timing/LD_hl_n-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x36:
      n = read_memory(addr=PC); PC = PC + 1
      write_memory(addr=HL, data=n)
    ```

=== "Detailed"

    ![Detailed timing of LD (HL), n](../../assets/figures/instruction-timing/LD_hl_n-detailed.svg)

    ```python
    # M2
    if IR == 0x36:
      Z = read_memory(addr=PC); PC = PC + 1
      # M3
      write_memory(addr=HL, data=Z)
      # M4/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## LD A, (BC): Load accumulator (indirect BC) { #op-LD_a_bc }

Load to the 8-bit A register, data from the absolute address specified by the 16-bit register BC.

<div class="facts" markdown>

Opcode
:   `0b00001010`/`0x0A`

Duration
:   2 machine cycles

Length
:   1 byte: opcode

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of LD A, (BC)](../../assets/figures/instruction-timing/LD_a_bc-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x0A:
      A = read_memory(addr=BC)
    ```

=== "Detailed"

    ![Detailed timing of LD A, (BC)](../../assets/figures/instruction-timing/LD_a_bc-detailed.svg)

    ```python
    # M2
    if IR == 0x0A:
      Z = read_memory(addr=BC)
      # M3/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1; A = Z
    ```

## LD A, (DE): Load accumulator (indirect DE) { #op-LD_a_de }

Load to the 8-bit A register, data from the absolute address specified by the 16-bit register DE.

<div class="facts" markdown>

Opcode
:   `0b00011010`/`0x1A`

Duration
:   2 machine cycles

Length
:   1 byte: opcode

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of LD A, (DE)](../../assets/figures/instruction-timing/LD_a_de-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x1A:
      A = read_memory(addr=DE)
    ```

=== "Detailed"

    ![Detailed timing of LD A, (DE)](../../assets/figures/instruction-timing/LD_a_de-detailed.svg)

    ```python
    # M2
    if IR == 0x1A:
      Z = read_memory(addr=DE)
      # M3/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1; A = Z
    ```

## LD (BC), A: Load from accumulator (indirect BC) { #op-LD_bc_a }

Load to the absolute address specified by the 16-bit register BC, data from the 8-bit A register.

<div class="facts" markdown>

Opcode
:   `0b00000010`/`0x02`

Duration
:   2 machine cycles

Length
:   1 byte: opcode

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of LD (BC), A](../../assets/figures/instruction-timing/LD_bc_a-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x02:
      write_memory(addr=BC, data=A)
    ```

=== "Detailed"

    ![Detailed timing of LD (BC), A](../../assets/figures/instruction-timing/LD_bc_a-detailed.svg)

    ```python
    # M2
    if IR == 0x02:
      write_memory(addr=BC, data=A)
      # M3/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## LD (DE), A: Load from accumulator (indirect DE) { #op-LD_de_a }

Load to the absolute address specified by the 16-bit register DE, data from the 8-bit A register.

<div class="facts" markdown>

Opcode
:   `0b00010010`/`0x12`

Duration
:   2 machine cycles

Length
:   1 byte: opcode

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of LD (DE), A](../../assets/figures/instruction-timing/LD_de_a-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x12:
      write_memory(addr=DE, data=A)
    ```

=== "Detailed"

    ![Detailed timing of LD (DE), A](../../assets/figures/instruction-timing/LD_de_a-detailed.svg)

    ```python
    # M2
    if IR == 0x12:
      write_memory(addr=DE, data=A)
      # M3/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## LD A, (nn): Load accumulator (direct) { #op-LD_a_nn }

Load to the 8-bit A register, data from the absolute address specified by the 16-bit operand `nn`.

<div class="facts" markdown>

Opcode
:   `0b11111010`/`0xFA`

Duration
:   4 machine cycles

Length
:   3 bytes: opcode + LSB(`nn`) + MSB(`nn`)

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of LD A, (nn)](../../assets/figures/instruction-timing/LD_a_nn-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xFA:
      nn_lsb = read_memory(addr=PC); PC = PC + 1
      nn_msb = read_memory(addr=PC); PC = PC + 1
      nn = unsigned_16(lsb=nn_lsb, msb=nn_msb)
      A = read_memory(addr=nn)
    ```

=== "Detailed"

    ![Detailed timing of LD A, (nn)](../../assets/figures/instruction-timing/LD_a_nn-detailed.svg)

    ```python
    # M2
    if IR == 0xFA:
      Z = read_memory(addr=PC); PC = PC + 1
      # M3
      W = read_memory(addr=PC); PC = PC + 1
      # M4
      Z = read_memory(addr=WZ)
      # M5/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1; A = Z
    ```

## LD (nn), A: Load from accumulator (direct) { #op-LD_nn_a }

Load to the absolute address specified by the 16-bit operand `nn`, data from the 8-bit A register.

<div class="facts" markdown>

Opcode
:   `0b11101010`/`0xEA`

Duration
:   4 machine cycles

Length
:   3 bytes: opcode + LSB(`nn`) + MSB(`nn`)

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of LD (nn), A](../../assets/figures/instruction-timing/LD_nn_a-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xEA:
      nn_lsb = read_memory(addr=PC); PC = PC + 1
      nn_msb = read_memory(addr=PC); PC = PC + 1
      nn = unsigned_16(lsb=nn_lsb, msb=nn_msb)
      write_memory(addr=nn, data=A)
    ```

=== "Detailed"

    ![Detailed timing of LD (nn), A](../../assets/figures/instruction-timing/LD_nn_a-detailed.svg)

    ```python
    # M2
    if IR == 0xEA:
      Z = read_memory(addr=PC); PC = PC + 1
      # M3
      W = read_memory(addr=PC); PC = PC + 1
      # M4
      write_memory(addr=WZ, data=A)
      # M5/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## LDH A, (C): Load accumulator (indirect `0xFF00`+C) { #op-LDH_a_c }

Load to the 8-bit A register, data from the address specified by the 8-bit C register. The full 16-bit absolute address is obtained by setting the most significant byte to `0xFF` and the least significant byte to the value of C, so the possible range is `0xFF00-0xFFFF`.

<div class="facts" markdown>

Opcode
:   `0b11110010`/`0xF2`

Duration
:   2 machine cycles

Length
:   1 byte: opcode

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of LDH A, (C)](../../assets/figures/instruction-timing/LDH_a_c-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xF2:
      A = read_memory(addr=unsigned_16(lsb=C, msb=0xFF))
    ```

=== "Detailed"

    ![Detailed timing of LDH A, (C)](../../assets/figures/instruction-timing/LDH_a_c-detailed.svg)

    ```python
    # M2
    if IR == 0xF2:
      Z = read_memory(addr=unsigned_16(lsb=C, msb=0xFF))
      # M3/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1; A = Z
    ```

## LDH (C), A: Load from accumulator (indirect `0xFF00`+C) { #op-LDH_c_a }

Load to the address specified by the 8-bit C register, data from the 8-bit A register. The full 16-bit absolute address is obtained by setting the most significant byte to `0xFF` and the least significant byte to the value of C, so the possible range is `0xFF00-0xFFFF`.

<div class="facts" markdown>

Opcode
:   `0b11100010`/`0xE2`

Duration
:   2 machine cycles

Length
:   1 byte: opcode

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of LDH (C), A](../../assets/figures/instruction-timing/LDH_c_a-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xE2:
      write_memory(addr=unsigned_16(lsb=C, msb=0xFF), data=A)
    ```

=== "Detailed"

    ![Detailed timing of LDH (C), A](../../assets/figures/instruction-timing/LDH_c_a-detailed.svg)

    ```python
    # M2
    if IR == 0xE2:
      write_memory(addr=unsigned_16(lsb=C, msb=0xFF), data=A)
      # M3/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## LDH A, (n): Load accumulator (direct `0xFF00`+n) { #op-LDH_a_n }

Load to the 8-bit A register, data from the address specified by the 8-bit immediate data `n`. The full 16-bit absolute address is obtained by setting the most significant byte to `0xFF` and the least significant byte to the value of `n`, so the possible range is `0xFF00-0xFFFF`.

<div class="facts" markdown>

Opcode
:   `0b11110000`/`0xF0`

Duration
:   3 machine cycles

Length
:   2 bytes: opcode + `n`

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of LDH A, (n)](../../assets/figures/instruction-timing/LDH_a_n-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xF0:
      n = read_memory(addr=PC); PC = PC + 1
      A = read_memory(addr=unsigned_16(lsb=n, msb=0xFF))
    ```

=== "Detailed"

    ![Detailed timing of LDH A, (n)](../../assets/figures/instruction-timing/LDH_a_n-detailed.svg)

    ```python
    # M2
    if IR == 0xF0:
      Z = read_memory(addr=PC); PC = PC + 1
      # M3
      Z = read_memory(addr=unsigned_16(lsb=Z, msb=0xFF))
      # M4/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1; A = Z
    ```

## LDH (n), A: Load from accumulator (direct `0xFF00`+n) { #op-LDH_n_a }

Load to the address specified by the 8-bit immediate data `n`, data from the 8-bit A register. The full 16-bit absolute address is obtained by setting the most significant byte to `0xFF` and the least significant byte to the value of `n`, so the possible range is `0xFF00-0xFFFF`.

<div class="facts" markdown>

Opcode
:   `0b11100000`/`0xE0`

Duration
:   3 machine cycles

Length
:   2 bytes: opcode + `n`

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of LDH (n), A](../../assets/figures/instruction-timing/LDH_n_a-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xE0:
      n = read_memory(addr=PC); PC = PC + 1
      write_memory(addr=unsigned_16(lsb=n, msb=0xFF), data=A)
    ```

=== "Detailed"

    ![Detailed timing of LDH (n), A](../../assets/figures/instruction-timing/LDH_n_a-detailed.svg)

    ```python
    # M2
    if IR == 0xE0:
      Z = read_memory(addr=PC); PC = PC + 1
      # M3
      write_memory(addr=unsigned_16(lsb=Z, msb=0xFF), data=A)
      # M4/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## LD A, (HL-): Load accumulator (indirect HL, decrement) { #op-LD_a_hld }

Load to the 8-bit A register, data from the absolute address specified by the 16-bit register HL. The value of HL is decremented after the memory read.

<div class="facts" markdown>

Opcode
:   `0b00111010`/`0x3A`

Duration
:   2 machine cycles

Length
:   1 byte: opcode

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of LD A, (HL-)](../../assets/figures/instruction-timing/LD_a_hld-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x3A:
      A = read_memory(addr=HL); HL = HL - 1
    ```

=== "Detailed"

    ![Detailed timing of LD A, (HL-)](../../assets/figures/instruction-timing/LD_a_hld-detailed.svg)

    ```python
    # M2
    if IR == 0x3A:
      Z = read_memory(addr=HL); HL = HL - 1
      # M3/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1; A = Z
    ```

## LD (HL-), A: Load from accumulator (indirect HL, decrement) { #op-LD_hld_a }

Load to the absolute address specified by the 16-bit register HL, data from the 8-bit A register. The value of HL is decremented after the memory write.

<div class="facts" markdown>

Opcode
:   `0b00110010`/`0x32`

Duration
:   2 machine cycles

Length
:   1 byte: opcode

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of LD (HL-), A](../../assets/figures/instruction-timing/LD_hld_a-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x32:
      write_memory(addr=HL, data=A); HL = HL - 1
    ```

=== "Detailed"

    ![Detailed timing of LD (HL-), A](../../assets/figures/instruction-timing/LD_hld_a-detailed.svg)

    ```python
    # M2
    if IR == 0x32:
      write_memory(addr=HL, data=A); HL = HL - 1
      # M3/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```

## LD A, (HL+): Load accumulator (indirect HL, increment) { #op-LD_a_hli }

Load to the 8-bit A register, data from the absolute address specified by the 16-bit register HL. The value of HL is incremented after the memory read.

<div class="facts" markdown>

Opcode
:   `0b00101010`/`0x2A`

Duration
:   2 machine cycles

Length
:   1 byte: opcode

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of LD A, (HL+)](../../assets/figures/instruction-timing/LD_a_hli-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x2A:
      A = read_memory(addr=HL); HL = HL + 1
    ```

=== "Detailed"

    ![Detailed timing of LD A, (HL+)](../../assets/figures/instruction-timing/LD_a_hli-detailed.svg)

    ```python
    # M2
    if IR == 0x2A:
      Z = read_memory(addr=HL); HL = HL + 1
      # M3/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1; A = Z
    ```

## LD (HL+), A: Load from accumulator (indirect HL, increment) { #op-LD_hli_a }

Load to the absolute address specified by the 16-bit register HL, data from the 8-bit A register. The value of HL is incremented after the memory write.

<div class="facts" markdown>

Opcode
:   `0b00100010`/`0x22`

Duration
:   2 machine cycles

Length
:   1 byte: opcode

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of LD (HL+), A](../../assets/figures/instruction-timing/LD_hli_a-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x22:
      write_memory(addr=HL, data=A); HL = HL + 1
    ```

=== "Detailed"

    ![Detailed timing of LD (HL+), A](../../assets/figures/instruction-timing/LD_hli_a-detailed.svg)

    ```python
    # M2
    if IR == 0x22:
      write_memory(addr=HL, data=A); HL = HL + 1
      # M3/M1
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```
