---
hide:
  - navigation
  - toc
---

# Instruction set tables

These tables include all the opcodes in the Sharp SM83 instruction set. The style and layout of these tables was inspired by the opcode tables available at pastraiser.com [[Pastraiser]](../references.md#pastraiser).

<figure class="tbl" markdown>
--8<-- "docs/_generated/opcode-table.html"
<figcaption>Sharp SM83 instruction set</figcaption>
</figure>

**Legend:**

<div class="legend">
<span class="op-load_8b">8-bit loads</span>
<span class="op-load_16b">16-bit loads</span>
<span class="op-alu_8b">8-bit arithmetic/logical</span>
<span class="op-alu_16b">16-bit arithmetic</span>
<span class="op-rotate_shift_bit">Rotates, shifts, and bit operations</span>
<span class="op-control">Control flow</span>
<span class="op-misc">Miscellaneous</span>
<span class="op-undefined">Undefined</span>
</div>

n
:   unsigned 8-bit immediate data

nn
:   unsigned 16-bit immediate data

e
:   signed 8-bit immediate data

<figure class="tbl" markdown>
--8<-- "docs/_generated/cb-opcode-table.html"
<figcaption>Sharp SM83 CB-prefixed instructions</figcaption>
</figure>
