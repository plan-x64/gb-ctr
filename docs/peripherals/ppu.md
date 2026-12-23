# PPU (Picture Processing Unit)

<figure class="reg" markdown>
<figcaption markdown="span">`0xFF40` - LCDC - PPU control register</figcaption>
<div class="scroll">
<table class="reg">
<tr><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td></tr>
<tr><td>LCD_EN</td><td>WIN_MAP</td><td>WIN_EN</td><td>TILE_SEL</td><td>BG_MAP</td><td>OBJ_SIZE</td><td>OBJ_EN</td><td>BG_EN</td></tr>
<tr><td>bit 7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>bit 0</td></tr>
</table>
</div>
</figure>

<figure class="reg" markdown>
<figcaption markdown="span">`0xFF41` - STAT - PPU status register</figcaption>
<div class="scroll">
<table class="reg">
<tr><td>U-1</td><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td><td>R-0</td><td>R-0</td><td>R-0</td></tr>
<tr><td class="unimpl"></td><td>INTR_LYC</td><td>INTR_M2</td><td>INTR_M1</td><td>INTR_M0</td><td>LYC_STAT</td><td colspan="2">LCD_MODE&lt;1:0&gt;</td></tr>
<tr><td>bit 7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>bit 0</td></tr>
</table>
</div>
</figure>

bit 7
:   **Unimplemented**: Ignored during writes, reads return `1` ([Undriven bus values](../console/memory-buses.md#undriven-bus))

bit 6
:   **INTR_LYC**

bit 5
:   **INTR_M2**

bit 4
:   **INTR_M1**

bit 3
:   **INTR_M0**

bit 2
:   **LYC_STAT**

bit 1-0
:   **LCD_MODE**

<figure class="reg" markdown>
<figcaption markdown="span">`0xFF42` - SCY - Vertical scroll register</figcaption>
<div class="scroll">
<table class="reg">
<tr><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td></tr>
<tr><td colspan="8">SCY&lt;7:0&gt;</td></tr>
<tr><td>bit 7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>bit 0</td></tr>
</table>
</div>
</figure>

<figure class="reg" markdown>
<figcaption markdown="span">`0xFF43` - SCX - Horizontal scroll register</figcaption>
<div class="scroll">
<table class="reg">
<tr><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td></tr>
<tr><td colspan="8">SCX&lt;7:0&gt;</td></tr>
<tr><td>bit 7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>bit 0</td></tr>
</table>
</div>
</figure>

<figure class="reg" markdown>
<figcaption markdown="span">`0xFF44` - LY - Scanline register</figcaption>
<div class="scroll">
<table class="reg">
<tr><td>R-0</td><td>R-0</td><td>R-0</td><td>R-0</td><td>R-0</td><td>R-0</td><td>R-0</td><td>R-0</td></tr>
<tr><td colspan="8">LY&lt;7:0&gt;</td></tr>
<tr><td>bit 7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>bit 0</td></tr>
</table>
</div>
</figure>

<figure class="reg" markdown>
<figcaption markdown="span">`0xFF45` - LYC - Scanline compare register</figcaption>
<div class="scroll">
<table class="reg">
<tr><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td></tr>
<tr><td colspan="8">LYC&lt;7:0&gt;</td></tr>
<tr><td>bit 7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>bit 0</td></tr>
</table>
</div>
</figure>
