---
title: "GaN Motor Drives Reach 100 kHz by Deliberately Slowing Switching Edges"
date: 2026-11-26
published: "2026-11-26T07:53:42"
modified: "2026-12-17T07:18:19"
wordpress_post_id: 35671
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/26/epc91124-epc91125-gan-motor-drive-100khz-controlled-switching-2026/"
featured_media_id: 35670
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Efficient Power Conversion (EPC) announced two gallium nitride (GaN) motor-drive development boards on October 27, 2026. The EPC91124 and EPC91125 allow engineers to evaluate compact three-phase inverters for robots, drones and industrial motion systems. Their most interesting design choice is not simply faster semiconductor switching. The boards deliberately restrain voltage transition speed while permitting high pulse-width modulation (PWM) frequencies.</p>



<p class="wp-block-paragraph">The <a href="https://epc-co.com/epc/about-epc/events-and-news/news/artmid/1627/articleid/3383/_hsmi/41174787">manufacturer announcement</a> specifies an 18–80 V operating bus, 100 V transistor ratings and a common 79 by 80 mm board footprint. The EPC91124 supports a rated continuous phase current of 35 A RMS, with a 45 A RMS peak rating. The EPC91125 supports 30 A RMS continuously and 40 A RMS peak. Featured artwork: EPC via The Electronics Brief.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=WtVdXH1SPZU">EPC’s practical GaN motor-drive design tutorial</a> explains the engineering principles behind these inverters.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/WtVdXH1SPZU?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">EPC Corporation explains practical GaN motor-drive design. Earlier instructional material, not a test of the newly announced boards.</figcaption></figure>



<h2 class="wp-block-heading">Five times the switching frequency does not mean five times the efficiency</h2>



<p class="wp-block-paragraph">EPC compares typical silicon motor-drive operation around 20 kHz with the new platforms’ operation at up to 100 kHz, while listing 150 kHz as a maximum. A 20 kHz PWM cycle lasts 50 microseconds; a 100 kHz cycle lasts 10 microseconds. Shortening the cycle can reduce winding-current ripple because the applied voltage acts across the motor inductance for a shorter interval.</p>



<p class="wp-block-paragraph">Lower ripple can improve smooth torque delivery and reduce certain acoustic effects. However, switching events dissipate energy. Raising the switching frequency fivefold increases the number of transitions per second, so designers must evaluate switching losses, conduction losses, magnetic losses and temperature together. The frequency comparison is not a measured fivefold improvement in system efficiency.</p>



<h2 class="wp-block-heading">Why deliberately slow a fast transistor?</h2>



<p class="wp-block-paragraph">The <a href="https://www.electronicsbrief.com/articles/why-epc-is-slowing-the-edges-on-its-new-gan-motor-boards">Electronics Brief’s October 29 analysis</a> highlights EPC’s approximately 10 V/ns controlled voltage transitions. Rapid voltage changes can drive transient currents through stray capacitance in wiring, motor windings and the chassis. For an illustrative 100 pF capacitive path, a 10 V/ns transition produces a momentary displacement current of 1 A, according to the relation current equals capacitance multiplied by the voltage slew rate.</p>



<p class="wp-block-paragraph">Restraining voltage slew rate can reduce electromagnetic interference and insulation stress, although slower transitions may increase switching losses. PWM repetition frequency and voltage transition speed are separate design variables. A motor inverter can switch frequently without using the fastest possible edges.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=LEIgHh9mwGI">EPC’s compact three-phase inverter technology overview</a> provides context for the earlier 80 V and 100 V designs.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/LEIgHh9mwGI?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Earlier manufacturer video discussing compact 80 V and 100 V GaN three-phase inverter technology. Not a benchmark of EPC91124 or EPC91125.</figcaption></figure>



<h2 class="wp-block-heading">The control loop matters as much as the power stage</h2>



<p class="wp-block-paragraph">The boards integrate phase-current sensing, voltage measurement, temperature monitoring and motor-position interfaces. EPC specifies Hall-effect current sensors with 250 kHz bandwidth. Compatible controller families include Microchip dsPIC, TI C2000, STM32 and Renesas RAxT2. As <a href="https://www.semiconductor-today.com/news_items/2026/oct/epc-271026.shtml">Semiconductor Today reports</a>, the platforms target demanding motion-control applications. Sensor bandwidth alone does not determine closed-loop control bandwidth; sampling, computational delay and motor characteristics also matter.</p>



<p class="wp-block-paragraph">Related coverage explores <a href="https://bitcoinversus.tech/2026/11/25/mips-actus-risc-v-robot-joint-motor-control-2026/">RISC-V motor control inside robot joints</a>, <a href="https://bitcoinversus.tech/2026/11/06/stm32h7p-520mhz-85-gops-neural-art-industrial-mcu-november-2026/">industrial microcontrollers</a>, <a href="https://bitcoinversus.tech/2026/11/26/asrock-rbk-100-robotics-in-a-box-local-ai-imitation-learning-2026/">desktop robot training</a> and <a href="https://bitcoinversus.tech/2026/11/26/nordic-nrf71-nrf7120e-arm-risc-v-axon-wifi-edge-ai-2026/">low-power heterogeneous processors</a>.</p>



<p class="wp-block-paragraph">The boards are evaluation platforms, not certified finished motor drives. Their value lies in enabling controlled comparisons of frequency, current ripple, thermal performance and electromagnetic compatibility. Independent measurements on representative motors are still needed to quantify the benefits in production equipment.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="BitcoinVersus.Tech donation QR code" class="wp-image-24043" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption">Support independent research.</figcaption></figure>
