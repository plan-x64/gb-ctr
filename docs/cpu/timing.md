# CPU core timing

## Fetch/execute overlap

Sharp SM83 uses a microprocessor design technique known as _fetch/execute overlap_ to improve CPU performance by doing opcode fetches in parallel with instruction execution whenever possible. Since the CPU can only perform one memory access per M-cycle, it is worth it to try to do memory operations as soon as possible. Also, when doing a memory read, the CPU cannot use the data during the same M-cycle so the true minimum effective duration of instructions is 2 machine cycles, not 1 machine cycle.

Every instruction needs one machine cycle for the fetch stage, and at least one machine cycle for the decode/execute stage. However, the fetch stage of an instruction always overlaps with the last machine cycle of the execute stage of the previous instruction. The overlapping execute stage cycle may still do some work (e.g. ALU operation and/or register writeback) but memory access is reserved for the fetch stage of the next instruction.

Since all instructions effectively last one machine cycle longer, fetch/execute overlap is usually ignored in documentation intended for programmers. It is much easier to think of a program as a sequence of non-overlapping instructions and consider only the execute stages when calculating instruction durations. However, when emulating a SM83 CPU core, understanding and emulating the overlap can be useful.

!!! warning

    Sharp SM831x is a family of single-chip SoCs from Sharp that use the SM83 CPU core, and their datasheet [[SM831x]](../references.md#sm831x) includes a description of fetch/execute overlap. However, the description is not completely correct and can in fact be misleading.

    For example, the timing diagram includes an instruction that does not involve opcode fetch at all, and memory operations for two instructions are shown to happen at the same time, which is not possible.

### Fetch/execute overlap timing example

Let's assume the CPU is executing a program that starts from the address `0x1000` and contains the following instructions:

<div class="scroll left">
<table class="plain">
<tr><td><code>0x1000</code></td><td class="fx-inc">INC A</td></tr>
<tr><td><code>0x1001</code></td><td class="fx-ldh">LDH (n), A</td></tr>
<tr><td><code>0x1003</code></td><td class="fx-rst">RST 0x08</td></tr>
<tr><td><code>0x0008</code></td><td class="fx-nop">NOP</td></tr>
</table>
</div>

The following timing diagram shows all memory operations done by the CPU, and the fetch and execute stages of each instruction:

<figure class="fig" markdown>
![Memory operations and the fetch and execute stages of INC A, LDH (n), A, RST 0x08 and NOP over ten machine cycles](../assets/figures/cpu/fetch-execute-overlap.svg)
<figcaption>Fetch/execute overlap example</figcaption>
</figure>
