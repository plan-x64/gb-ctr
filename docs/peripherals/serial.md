# Serial communication

<figure class="reg" markdown>
<figcaption markdown="span">`0xFF01` - SB - Serial data register</figcaption>
<div class="scroll">
<table class="reg">
<tr><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td><td>R/W-0</td></tr>
<tr><td colspan="8">SB&lt;7:0&gt;</td></tr>
<tr><td>bit 7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>bit 0</td></tr>
</table>
</div>
</figure>

bit 7-0
:   **SB<7:0>**: Serial data

<figure class="reg" markdown>
<figcaption markdown="span">`0xFF02` - SC - Serial control register</figcaption>
<div class="scroll">
<table class="reg">
<tr><td>R/W-0</td><td>U-1</td><td>U-1</td><td>U-1</td><td>U-1</td><td>U-1</td><td>U-1</td><td>R/W-0</td></tr>
<tr><td>SIO_EN</td><td class="unimpl"></td><td class="unimpl"></td><td class="unimpl"></td><td class="unimpl"></td><td class="unimpl"></td><td class="unimpl"></td><td>SIO_CLK</td></tr>
<tr><td>bit 7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>bit 0</td></tr>
</table>
</div>
</figure>

bit 7
:   **SIO_EN**

bit 6-1
:   **Unimplemented**: Ignored during writes, reads return `1` ([Undriven bus values](../console/memory-buses.md#undriven-bus))

bit 0
:   **SIO_CLK**
