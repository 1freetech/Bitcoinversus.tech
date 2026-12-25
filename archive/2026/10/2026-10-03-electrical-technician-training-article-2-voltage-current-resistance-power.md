---
post_id: 18106
title: "OSEEC.002: Voltage, Current, Resistance, and Power"
date: 2026-10-03T04:20:00
modified: 2026-09-30T23:19:28
permalink: https://bitcoinversus.tech/2026/10/03/electrical-technician-training-article-2-voltage-current-resistance-power/
categories: [233999,2509703,6,27318186]
featured_media: 18108
status: publish
---


<p class="wp-block-paragraph">Today’s foundation is the relationship between <strong>voltage, c<a href="https://bitcoinversus.tech/2025/11/28/electrical-engineering-ac-vs-dc-current/">urrent</a>, <a href="https://bitcoinversus.tech/2026/01/20/resistance-vs-resistivity/">resistance</a>, and power</strong>. These four quantities show up constantly when troubleshooting power supplies, motors, control circuits, <a href="https://bitcoinversus.tech/2026/08/17/semiconductor-training-product-burn-in-testing-and-electronic-device-reliability/">semiconductor equipment</a>, and data-center hardware.</p>



<p class="wp-block-paragraph"><a href="https://bitcoinversus.tech/2026/01/23/electrical-technician-training-current-vs-voltage/"><strong>Voltage (V)</strong></a> is electrical potential difference. Think of voltage as the electrical force available to move charge between two points. </p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/wmaobOy8r6I?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph">A standard U.S. receptacle should measure approximately <strong>120 V AC from hot to neutral</strong> and approximately <strong>120 V AC from hot to ground</strong>.</p>



<p class="wp-block-paragraph"><strong>Current (I)</strong> is the rate of electric charge flow, measured in <strong>amperes (A)</strong>. Equipment determines how much current flows based largely on its impedance and the applied voltage. A 120 V circuit does not automatically push the circuit breaker’s full rated current through every connected device.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/XGyrjxPaIm4?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph"><strong>Resistance (R)</strong> is opposition to current flow, measured in <strong>ohms (Ω)</strong>. For a simple resistive DC circuit, Ohm’s law is:<math display="block"><semantics><mrow><mi>V</mi><mo>=</mo><mi>I</mi><mi>R</mi></mrow><annotation encoding="application/x-tex">V = I R</annotation></semantics></math></p>



<p class="wp-block-paragraph">Rearranging gives:<math display="block"><semantics><mrow><mi>I</mi><mo>=</mo><mfrac><mi>V</mi><mi>R</mi></mfrac><mspace width="2em"></mspace><mi>R</mi><mo>=</mo><mfrac><mi>V</mi><mi>I</mi></mfrac></mrow><annotation encoding="application/x-tex">I=\frac{V}{R} \qquad R=\frac{V}{I}</annotation></semantics></math></p>



<p class="wp-block-paragraph"><strong>Power (P)</strong> is the rate at which electrical energy is transferred or consumed, measured in <strong>watts (W)</strong>. For a basic DC or purely resistive circuit:<math display="block"><semantics><mrow><mi>P</mi><mo>=</mo><mi>V</mi><mi>I</mi></mrow><annotation encoding="application/x-tex">P=VI</annotation></semantics></math></p>



<p class="wp-block-paragraph">So a 120 V resistive load drawing 5 A consumes approximately:<math display="block"><semantics><mrow><mn>120</mn><mo>×</mo><mn>5</mn><mo>=</mo><menclose notation="box"><mstyle scriptlevel="0" displaystyle="false"><mstyle scriptlevel="0" displaystyle="false"><mstyle scriptlevel="0" displaystyle="true"><mrow><mn>600</mn><mtext>&nbsp;W</mtext></mrow></mstyle></mstyle></mstyle></menclose></mrow><annotation encoding="application/x-tex">120\times5=\boxed{600\text{ W}}</annotation></semantics></math></p>



<h3 class="wp-block-heading">Field scenario</h3>



<p class="wp-block-paragraph">You are troubleshooting a piece of equipment connected to a 120 V receptacle. Your multimeter shows:</p>



<p class="wp-block-paragraph"><strong>Hot → Neutral: 120 V</strong><br><strong>Hot → Ground: 120 V</strong><br><strong>Neutral → Ground: 0.4 V</strong></p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/P-W42tk-fWc?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph">Those readings are generally consistent with a properly energized receptacle. Neutral and ground should normally have very little voltage between them at the receptacle, although a small voltage can appear because current flowing through the neutral conductor creates some voltage drop.</p>



<p class="wp-block-paragraph">Now suppose you measure:</p>



<p class="wp-block-paragraph"><strong>Hot → Neutral: 72 V</strong><br><strong>Hot → Ground: 120 V</strong></p>



<p class="wp-block-paragraph">That combination immediately makes the <strong>neutral path suspicious</strong>. Hot-to-ground indicates the hot conductor has approximately the expected voltage, while hot-to-neutral is abnormally low. A loose, damaged, or high-resistance neutral connection becomes one possible troubleshooting target.</p>



<h3 class="wp-block-heading">New term: Voltage drop</h3>



<p class="wp-block-paragraph"><strong>Voltage drop</strong> is the reduction in voltage across a conductor or component when current flows through resistance or impedance.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/FUErtfqDxeE?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph">Imagine a cable feeding a machine. The source measures <strong>120 V</strong>, but only <strong>110 V</strong> reaches the machine while it is operating. The missing 10 V is being dropped somewhere along the circuit.</p>



<p class="wp-block-paragraph">A useful troubleshooting principle is:<math display="block"><semantics><mrow><msub><mi>V</mi><mrow><mi>d</mi><mi>r</mi><mi>o</mi><mi>p</mi></mrow></msub><mo>=</mo><mi>I</mi><mo>×</mo><mi>R</mi></mrow><annotation encoding="application/x-tex">V_{drop}=I\times R</annotation></semantics></math></p>



<p class="wp-block-paragraph">Higher current or higher resistance produces greater voltage drop.</p>



<p class="wp-block-paragraph">A loose connector is therefore dangerous because its resistance can increase. Current flowing through that resistance produces heat:<math display="block"><semantics><mrow><mi>P</mi><mo>=</mo><msup><mi>I</mi><mn>2</mn></msup><mi>R</mi></mrow><annotation encoding="application/x-tex">P=I^2R</annotation></semantics></math></p>



<p class="wp-block-paragraph">For example, if a bad connection develops <strong>0.5 Ω</strong> resistance while carrying <strong>10 A</strong>:<math display="block"><semantics><mrow><mi>P</mi><mo>=</mo><mo stretchy="false">(</mo><mn>10</mn><msup><mo stretchy="false">)</mo><mn>2</mn></msup><mo stretchy="false">(</mo><mn>0.5</mn><mo stretchy="false">)</mo><mo>=</mo><menclose notation="box"><mstyle scriptlevel="0" displaystyle="false"><mstyle scriptlevel="0" displaystyle="false"><mstyle scriptlevel="0" displaystyle="true"><mrow><mn>50</mn><mtext>&nbsp;W</mtext></mrow></mstyle></mstyle></mstyle></menclose></mrow><annotation encoding="application/x-tex">P=(10)^2(0.5)=\boxed{50\text{ W}}</annotation></semantics></math></p>



<p class="wp-block-paragraph">That tiny connection could be dissipating <strong>50 watts as heat</strong>, even though the rest of the equipment appears operational.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/r-SCyD7f_zI?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<h2 class="wp-block-heading">Practice</h2>



<p class="wp-block-paragraph"><strong>1. A 24 V DC control circuit has a 12 Ω load. How much current flows?</strong><math display="block"><semantics><mrow><mi>I</mi><mo>=</mo><mfrac><mn>24</mn><mn>12</mn></mfrac><mo>=</mo><menclose notation="box"><mstyle scriptlevel="0" displaystyle="false"><mstyle scriptlevel="0" displaystyle="false"><mstyle scriptlevel="0" displaystyle="true"><mrow><mn>2</mn><mtext>&nbsp;A</mtext></mrow></mstyle></mstyle></mstyle></menclose></mrow><annotation encoding="application/x-tex">I=\frac{24}{12}=\boxed{2\text{ A}}</annotation></semantics></math></p>



<p class="wp-block-paragraph">The circuit draws 2 amperes.</p>



<p class="wp-block-paragraph"><strong>2. A device operates at 120 V and draws 8 A. Approximately how much power does it consume?</strong><math display="block"><semantics><mrow><mi>P</mi><mo>=</mo><mn>120</mn><mo>×</mo><mn>8</mn><mo>=</mo><menclose notation="box"><mstyle scriptlevel="0" displaystyle="false"><mstyle scriptlevel="0" displaystyle="false"><mstyle scriptlevel="0" displaystyle="true"><mrow><mn>960</mn><mtext>&nbsp;W</mtext></mrow></mstyle></mstyle></mstyle></menclose></mrow><annotation encoding="application/x-tex">P=120\times8=\boxed{960\text{ W}}</annotation></semantics></math></p>



<p class="wp-block-paragraph"><strong>3. You measure 120 V hot-to-ground but only 65 V hot-to-neutral. Which conductor deserves investigation first?</strong></p>



<p class="wp-block-paragraph"><strong>Answer: Neutral.</strong> Hot-to-ground provides evidence that the hot conductor is supplying approximately the expected voltage. The abnormal hot-to-neutral measurement makes the neutral connection a logical troubleshooting target.</p>



<p class="wp-block-paragraph"><strong>4. Why should resistance or continuity normally be measured on a de-energized circuit?</strong></p>



<p class="wp-block-paragraph"><strong>Answer:</strong> A multimeter supplies its own small test signal when measuring resistance or continuity. External circuit voltage can invalidate the measurement and potentially damage the meter or create a safety hazard.</p>



<p class="wp-block-paragraph"><strong>5. Challenge: A connector has 0.2 Ω of unwanted resistance and carries 15 A. How much heat is generated at the connection?</strong><math display="block"><semantics><mrow><mi>P</mi><mo>=</mo><msup><mi>I</mi><mn>2</mn></msup><mi>R</mi></mrow><annotation encoding="application/x-tex">P=I^2R</annotation></semantics></math><math display="block"><semantics><mrow><mi>P</mi><mo>=</mo><mo stretchy="false">(</mo><mn>15</mn><msup><mo stretchy="false">)</mo><mn>2</mn></msup><mo stretchy="false">(</mo><mn>0.2</mn><mo stretchy="false">)</mo></mrow><annotation encoding="application/x-tex">P=(15)^2(0.2)</annotation></semantics></math><math display="block"><semantics><mrow><mi>P</mi><mo>=</mo><mn>225</mn><mo stretchy="false">(</mo><mn>0.2</mn><mo stretchy="false">)</mo><mo>=</mo><menclose notation="box"><mstyle scriptlevel="0" displaystyle="false"><mstyle scriptlevel="0" displaystyle="false"><mstyle scriptlevel="0" displaystyle="true"><mrow><mn>45</mn><mtext>&nbsp;W</mtext></mrow></mstyle></mstyle></mstyle></menclose></mrow><annotation encoding="application/x-tex">P=225(0.2)=\boxed{45\text{ W}}</annotation></semantics></math></p>



<p class="wp-block-paragraph">That result explains why seemingly small amounts of unwanted resistance can create serious heating at high-current terminals.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1024" height="768" data-attachment-id="18108" data-permalink="https://bitcoinversus.tech/2026/10/03/electrical-technician-training-article-2-voltage-current-resistance-power/electrical-technician-traiing-article-2/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/09/electrical-technician-traiing-article-2.png?fit=1448%2C1086&amp;ssl=1" data-orig-size="1448,1086" data-comments-opened="1" data-image-title="Electrical Technician Training Article #2 — Voltage, Current, Resistance &amp;amp; Power" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/09/electrical-technician-traiing-article-2.png?fit=1024%2C768&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/09/electrical-technician-traiing-article-2.png?resize=1024%2C768&#038;ssl=1" alt="" class="wp-image-18108" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/09/electrical-technician-traiing-article-2.png?w=1448&amp;ssl=1 1448w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/09/electrical-technician-traiing-article-2.png?resize=125%2C94&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/09/electrical-technician-traiing-article-2.png?resize=300%2C225&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/09/electrical-technician-traiing-article-2.png?resize=768%2C576&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/09/electrical-technician-traiing-article-2.png?resize=1024%2C768&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/09/electrical-technician-traiing-article-2.png?resize=1200%2C900&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/09/electrical-technician-traiing-article-2.png?resize=800%2C600&amp;ssl=1 800w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/09/electrical-technician-traiing-article-2.png?resize=600%2C450&amp;ssl=1 600w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/09/electrical-technician-traiing-article-2.png?resize=400%2C300&amp;ssl=1 400w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/09/electrical-technician-traiing-article-2.png?resize=200%2C150&amp;ssl=1 200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/09/electrical-technician-traiing-article-2.png?resize=1320%2C990&amp;ssl=1 1320w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /></figure>



<h3 class="wp-block-heading">Term stack</h3>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/bb_BiksCiMw?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="has-medium-font-size wp-block-paragraph"><strong>Voltage → electrical potential difference</strong><br><strong>Current → flow of electric charge</strong><br><strong>Resistance → opposition to current</strong><br><strong>Power → rate of energy transfer</strong><br><strong>Voltage drop → voltage lost across resistance/impedance</strong><br><strong>Open circuit → broken current path</strong><br><strong>Short circuit → unintended low-impedance path</strong><br><strong>Load → component consuming electrical power</strong></p>



<p class="wp-block-paragraph"><strong>Field rule to remember:</strong> <strong>Voltage tells you what electrical potential is present. Current tells you what is flowing. Resistance helps explain why that amount flows. Power tells you how quickly electrical energy is being transferred.</strong></p>



<p class="wp-block-paragraph">Next sessions can progressively move into <strong>series vs. parallel circuits, Kirchhoff’s laws, AC fundamentals, capacitance and inductance, transformers, relays/contactors, motors, schematics, grounding, three-phase power, and equipment-level troubleshooting.</strong></p>
