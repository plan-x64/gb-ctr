---
hide:
  - navigation
  - toc
---

# Memory map tables

<figure class="tbl" markdown>
<div class="scroll">
<table class="memmap">
<thead><tr><th></th><th>bit 7</th><th>6</th><th>5</th><th>4</th><th>3</th><th>2</th><th>1</th><th>bit 0</th></tr></thead>
<tbody>
<tr><td><code>0xFF00</code> P1</td><td class="unmapped"></td><td class="unmapped"></td><td>P15 <small>buttons</small></td><td>P14 <small>d-pad</small></td><td>P13 <small>↓ start</small></td><td>P12 <small>↑ select</small></td><td>P11 <small>← B</small></td><td>P10 <small>→ A</small></td></tr>
<tr><td><code>0xFF01</code> SB</td><td colspan="8">SB&lt;7:0&gt;</td></tr>
<tr><td><code>0xFF02</code> SC</td><td>SIO_EN</td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td class="gbc">SIO_FAST</td><td>SIO_CLK</td></tr>
<tr><td><code>0xFF03</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF04</code> DIV</td><td colspan="8">DIVH&lt;7:0&gt;</td></tr>
<tr><td><code>0xFF05</code> TIMA</td><td colspan="8">TIMA&lt;7:0&gt;</td></tr>
<tr><td><code>0xFF06</code> TMA</td><td colspan="8">TMA&lt;7:0&gt;</td></tr>
<tr><td><code>0xFF07</code> TAC</td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td>TAC_EN</td><td colspan="2">TAC_CLK&lt;1:0&gt;</td></tr>
<tr><td><code>0xFF08</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF09</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF0A</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF0B</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF0C</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF0D</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF0E</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF0F</code> IF</td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td>IF_JOYPAD</td><td>IF_SERIAL</td><td>IF_TIMER</td><td>IF_STAT</td><td>IF_VBLANK</td></tr>
<tr><td><code>0xFF10</code> NR10</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF11</code> NR11</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF12</code> NR12</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF13</code> NR13</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF14</code> NR14</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF15</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF16</code> NR21</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF17</code> NR22</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF18</code> NR23</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF19</code> NR24</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF1A</code> NR30</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF1B</code> NR31</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF1C</code> NR32</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF1D</code> NR33</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF1E</code> NR34</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF1F</code></td><td colspan="8" class="unmapped"></td></tr>
</tbody>
<tfoot><tr><th></th><th>bit 7</th><th>6</th><th>5</th><th>4</th><th>3</th><th>2</th><th>1</th><th>bit 0</th></tr></tfoot>
</table>
</div>
<figcaption markdown="span">`0xFFxx` registers: `0xFF00-0xFF1F`</figcaption>
</figure>

<figure class="tbl" markdown>
<div class="scroll">
<table class="memmap">
<thead><tr><th></th><th>bit 7</th><th>6</th><th>5</th><th>4</th><th>3</th><th>2</th><th>1</th><th>bit 0</th></tr></thead>
<tbody>
<tr><td><code>0xFF20</code> NR41</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF21</code> NR42</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF22</code> NR43</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF23</code> NR44</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF24</code> NR50</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF25</code> NR51</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF26</code> NR52</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF27</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF28</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF29</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF2A</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF2B</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF2C</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF2D</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF2E</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF2F</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF30</code> WAV00</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF31</code> WAV01</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF32</code> WAV02</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF33</code> WAV03</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF34</code> WAV04</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF35</code> WAV05</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF36</code> WAV06</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF37</code> WAV07</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF38</code> WAV08</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF39</code> WAV09</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF3A</code> WAV10</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF3B</code> WAV11</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF3C</code> WAV12</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF3D</code> WAV13</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF3E</code> WAV14</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF3F</code> WAV15</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
</tbody>
<tfoot><tr><th></th><th>bit 7</th><th>6</th><th>5</th><th>4</th><th>3</th><th>2</th><th>1</th><th>bit 0</th></tr></tfoot>
</table>
</div>
<figcaption markdown="span">`0xFFxx` registers: `0xFF20-0xFF3F`</figcaption>
</figure>

!!! suspect "Suspected bug 11 in the original document"

    **Wrong:** the VBK register at `0xFF4F` is shown with two bits, VBK<1:0>.
    { #bug-11 }

    **Probably correct:** one bit, in bit 0. The Game Boy Color has two video RAM banks, and Pan Docs says that only bit 0 matters [[Pan Docs]](../references.md#pandocs).

    The original content is left unchanged. See [all suspected bugs](suspected-bugs.md).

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
<tr><td class="gbc"><code>0xFF4F</code> VBK</td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td class="gbc suspect" colspan="2">VBK&lt;1:0&gt;</td></tr>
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

!!! suspect "Suspected bug 13 in the original document"

    **Wrong:** the SVBK register at `0xFF70` is shown with two bits, SVBK<1:0>.
    { #bug-13 }

    **Probably correct:** three bits, SVBK<2:0>. The Game Boy Color can select work RAM banks 1-7, which two bits cannot express [[Pan Docs]](../references.md#pandocs).

    The original content is left unchanged. See [all suspected bugs](suspected-bugs.md).

!!! suspect "Suspected bug 12 in the original document"

    **Wrong:** the register at `0xFF69` is called BPCD.
    { #bug-12 }

    **Probably correct:** BCPD, to match its neighbours BCPS, OCPS and OCPD.

    The original content is left unchanged. See [all suspected bugs](suspected-bugs.md).

<figure class="tbl" markdown>
<div class="scroll">
<table class="memmap">
<thead><tr><th></th><th>bit 7</th><th>6</th><th>5</th><th>4</th><th>3</th><th>2</th><th>1</th><th>bit 0</th></tr></thead>
<tbody>
<tr><td><code>0xFF60</code> ????</td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td></td><td></td></tr>
<tr><td><code>0xFF61</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF62</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF63</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF64</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF65</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF66</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF67</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td class="gbc"><code>0xFF68</code> BCPS</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td class="gbc suspect"><code>0xFF69</code> BPCD</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td class="gbc"><code>0xFF6A</code> OCPS</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td class="gbc"><code>0xFF6B</code> OCPD</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td class="gbc"><code>0xFF6C</code> ????</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td><code>0xFF6D</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF6E</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF6F</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td class="gbc"><code>0xFF70</code> SVBK</td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td class="unmapped"></td><td class="gbc suspect" colspan="2">SVBK&lt;1:0&gt;</td></tr>
<tr><td><code>0xFF71</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td class="gbc"><code>0xFF72</code> ????</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td class="gbc"><code>0xFF73</code> ????</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td class="gbc"><code>0xFF74</code> ????</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td class="gbc"><code>0xFF75</code> ????</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td class="gbc"><code>0xFF76</code> PCM12</td><td class="gbc" colspan="4">PCM12_CH2</td><td class="gbc" colspan="4">PCM12_CH1</td></tr>
<tr><td class="gbc"><code>0xFF77</code> PCM34</td><td class="gbc" colspan="4">PCM34_CH4</td><td class="gbc" colspan="4">PCM34_CH3</td></tr>
<tr><td><code>0xFF78</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF79</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF7A</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF7B</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF7C</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF7D</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF7E</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFF7F</code></td><td colspan="8" class="unmapped"></td></tr>
<tr><td><code>0xFFFF</code> IE</td><td colspan="3">IE_UNUSED&lt;2:0&gt;</td><td>IE_JOYPAD</td><td>IE_SERIAL</td><td>IE_TIMER</td><td>IE_STAT</td><td>IE_VBLANK</td></tr>
</tbody>
<tfoot><tr><th></th><th>bit 7</th><th>6</th><th>5</th><th>4</th><th>3</th><th>2</th><th>1</th><th>bit 0</th></tr></tfoot>
</table>
</div>
<figcaption markdown="span">`0xFFxx` registers: `0xFF60-0xFF7F`, `0xFFFF`</figcaption>
</figure>
