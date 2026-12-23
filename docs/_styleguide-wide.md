---
title: "Style guide: wide pages"
hide:
  - navigation
  - toc
search:
  exclude: true
---

# Style guide: wide pages

Pages with full-width tables hide both sidebars, which leaves 1172 px at a window width of 1280 px. Text on such pages keeps the normal line length. Pages with an address space bar hide only the table of contents.

## Opcode tables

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

## Memory map tables

<figure class="tbl" markdown>
<div class="scroll">
<table class="memmap">
<thead><tr><th></th><th>bit 7</th><th>6</th><th>5</th><th>4</th><th>3</th><th>2</th><th>1</th><th>bit 0</th></tr></thead>
<tbody>
<tr><td><code>0xFF40</code> LCDC</td><td>LCD_EN</td><td>WIN_MAP</td><td>WIN_EN</td><td>TILE_SEL</td><td>BG_MAP</td><td>OBJ_SIZE</td><td>OBJ_EN</td><td>BG_EN</td></tr>
<tr><td><code>0xFF41</code> STAT</td><td class="unmapped"></td><td>INTR_LYC</td><td>INTR_M2</td><td>INTR_M1</td><td>INTR_M0</td><td>LYC_STAT</td><td colspan="2">LCD_MODE&lt;1:0&gt;</td></tr>
<tr><td><code>0xFF42</code> SCY</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF43</code> SCX</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF44</code> LY</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF45</code> LYC</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF46</code> DMA</td><td colspan="8">DMA&lt;7:0&gt;</td></tr>
<tr><td><code>0xFF47</code> BGP</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF48</code> OBP0</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF49</code> OBP1</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF4A</code> WY</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF4B</code> WX</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td class="gbc"><code>0xFF4C</code> ????</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td class="gbc"><code>0xFF4D</code> KEY1</td><td class="gbc">KEY1_FAST</td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td class="gbc">KEY1_EN</td></tr>
<tr><td><code>0xFF4E</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td class="gbc"><code>0xFF4F</code> VBK</td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td class="gbc" colspan="2">VBK&lt;1:0&gt;</td></tr>
<tr><td><code>0xFF50</code> BANK</td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td>BOOT_OFF</td></tr>
<tr><td class="gbc"><code>0xFF51</code> HDMA1</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td class="gbc"><code>0xFF52</code> HDMA2</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td class="gbc"><code>0xFF53</code> HDMA3</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td class="gbc"><code>0xFF54</code> HDMA4</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td class="gbc"><code>0xFF55</code> HDMA5</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td class="gbc"><code>0xFF56</code> RP</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF57</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF58</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF59</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF5A</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF5B</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF5C</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF5D</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF5E</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF5F</code></td><td colspan="8" class="unmapped"></td></tr>
</tbody>
<tfoot><tr><th></th><th>bit 7</th><th>6</th><th>5</th><th>4</th><th>3</th><th>2</th><th>1</th><th>bit 0</th></tr></tfoot>
</table>
</div>
<figcaption markdown="span">`0xFFxx` registers: `0xFF40-0xFF5F`</figcaption>
</figure>

Cells with small print:

<figure class="tbl" markdown>
<div class="scroll">
<table class="memmap">
<thead><tr><th></th><th>bit 7</th><th>6</th><th>5</th><th>4</th><th>3</th><th>2</th><th>1</th><th>bit 0</th></tr></thead>
<tbody>
<tr><td><code>0xFF00</code> P1</td><td class="unmapped"></td><td class="unmapped"></td><td>P15 <small>buttons</small></td><td>P14 <small>d-pad</small></td><td>P13 <small>↓ start</small></td><td>P12 <small>↑ select</small></td><td>P11 <small>← B</small></td><td>P10 <small>→ A</small></td></tr>
</tbody>
<tfoot><tr><th></th><th>bit 7</th><th>6</th><th>5</th><th>4</th><th>3</th><th>2</th><th>1</th><th>bit 0</th></tr></tfoot>
</table>
</div>
<figcaption markdown="span">`0xFFxx` registers: `0xFF00` (excerpt)</figcaption>
</figure>

## Address space bar

<figure class="fig" markdown>
![Address space from 0x0000 to 0xFFFF with the cartridge areas 0x0000-0x7FFF and 0xA000-0xBFFF highlighted](assets/figures/cartridges/cartridge-areas.svg)
<figcaption>Cartridge address space areas</figcaption>
</figure>
