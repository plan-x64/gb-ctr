# Miscellaneous instructions

## HALT: Halt system clock { #op-HALT }

TODO

## STOP: Stop system and main clocks { #op-STOP }

TODO

## DI: Disable interrupts { #op-DI }

Disables interrupt handling by setting IME=0 and cancelling any scheduled effects of the EI instruction if any.

<div class="facts" markdown>

Opcode
:   `0b11110011`/`0xF3`

Duration
:   1 machine cycle

Length
:   1 byte: opcode

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of DI](../../assets/figures/instruction-timing/DI-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xF3:
      IME = 0
    ```

=== "Detailed"

    ![Detailed timing of DI](../../assets/figures/instruction-timing/DI-detailed.svg)

    ```python
    # M2/M1
    if IR == 0xF3:
      # interrupt checking is suppressed so fetch_cycle(..) is not used
      IR = read_memory(addr=PC); PC = PC + 1; IME = 0
    ```

## EI: Enable interrupts { #op-EI }

Schedules interrupt handling to be enabled after the next machine cycle.

<div class="facts" markdown>

Opcode
:   `0b11111011`/`0xFB`

Duration
:   1 machine cycle

Length
:   1 byte: opcode

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of EI](../../assets/figures/instruction-timing/EI-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0xFB:
      IME_next = 1
    ```

=== "Detailed"

    ![Detailed timing of EI](../../assets/figures/instruction-timing/EI-detailed.svg)

    ```python
    # M2/M1
    if IR == 0xFB:
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1; IME = 1
    ```

## NOP: No operation { #op-NOP }

No operation. This instruction doesn't do anything, but can be used to add a delay of one machine cycle and increment PC by one.

<div class="facts" markdown>

Opcode
:   `0b00000000`/`0x00`

Duration
:   1 machine cycle

Length
:   1 byte: opcode

Flags
:   -

</div>

=== "Simple"

    ![Simple timing of NOP](../../assets/figures/instruction-timing/NOP-simple.svg)

    ```python
    opcode = read_memory(addr=PC); PC = PC + 1
    if opcode == 0x00:
      # nothing
    ```

=== "Detailed"

    ![Detailed timing of NOP](../../assets/figures/instruction-timing/NOP-detailed.svg)

    ```python
    # M2/M1
    if IR == 0x00:
      IR, intr = fetch_cycle(addr=PC); PC = PC + 1
    ```
