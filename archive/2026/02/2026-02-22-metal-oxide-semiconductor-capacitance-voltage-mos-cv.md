---
post_id: 15811
title: "Metal Oxide Semiconductor Capacitance Voltage (MOS-CV)"
published: "2026-02-22T05:32:00"
modified: "2025-11-29T09:52:26"
canonical_url: "https://bitcoinversus.tech/2026/02/22/metal-oxide-semiconductor-capacitance-voltage-mos-cv/"
status: publish
categories: [284207,27318186]
featured_media: 15817
---


<p class="wp-block-paragraph"><a href="https://bitcoinversus.tech/2025/04/14/cmos-vs-bios/">Metal oxide semiconductor</a> capacitance voltage measurement is a way to electrically study what is happening at the surface of a semiconductor under a gate. </p>



<p class="wp-block-paragraph">The structure used is <a href="https://bitcoinversus.tech/2025/11/25/properties-of-electricity/">a simple capacitor</a> made of a metal gate on top, a very thin insulating oxide in the middle, and a semiconductor such as <a href="https://bitcoinversus.tech/tag/polycrystalline-silicon-poly-sci-factors-of-resistance/">silicon</a> on the bottom. </p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/sKmSqjNvGH8?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph">During a measurement, the substrate is usually grounded, a slow changing direct voltage is applied to the gate, and a very small alternating signal is added on top. An instrument measures the resulting alternating current and converts it into an effective capacitance value at each gate voltage. </p>



<p class="wp-block-paragraph">By sweeping the gate voltage from very negative to very positive and recording the capacitance, you get a characteristic curve that tells you how the surface charge and electric field are changing inside the semiconductor.</p>



<p class="wp-block-paragraph">The shape of the curve comes from the fact that the semiconductor surface can be in three main conditions, which depend on the gate voltage. </p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/UNr6cAwYmuY?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;start=274&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph">When the gate voltage pulls majority carriers toward the surface, the semiconductor behaves like a conductor right under the oxide and the measured capacitance is close to the oxide capacitance. This region is called accumulation. </p>



<p class="wp-block-paragraph">As the gate voltage moves toward the opposite polarity, it starts pushing majority carriers away from the surface, leaving behind fixed ionized dopants. </p>



<p class="wp-block-paragraph">A region with very few mobile carriers forms, called the depletion region, and it acts like an additional series capacitor inside the semiconductor. The total measured capacitance drops because part of the voltage now falls across this space charge region.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/v6Mb7J6c6og?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph">If the gate voltage is driven even further, the surface bands bend enough that minority carriers become more concentrated at the surface than majority carriers. </p>



<p class="wp-block-paragraph">A thin layer of minority carriers forms, called the inversion layer. In high frequency measurements, these minority carriers cannot be created and removed quickly enough to follow the alternating signal, so the depletion region stays almost fixed in width and the measured capacitance stays near a minimum value. </p>



<p class="wp-block-paragraph">In low frequency or quasi static measurements, minority carriers have time to respond, the inversion layer behaves like a conducting sheet, and the capacitance can move back toward the oxide value. </p>



<p class="wp-block-paragraph">Comparing high frequency and quasi static curves gives more insight into the dynamics of carriers and traps at the interface.</p>



<p class="wp-block-paragraph">From the capacitance voltage curve, you can extract many important device parameters. The value of the capacitance in accumulation tells you the oxide thickness. The way the capacitance falls in depletion gives you the doping concentration in the semiconductor and the maximum depletion width. </p>



<p class="wp-block-paragraph">The position of key points such as flatband and threshold on the voltage axis reveals fixed charges in the oxide, work function differences between the gate and the semiconductor, and interface charge. Distortions, humps, or stretches in the curve can indicate interface trap states and mobile ions in the oxide.</p>



<p class="wp-block-paragraph">In practice, metal oxide semiconductor capacitance voltage measurements are a core electrical characterization technique in semiconductor technology. They are used during process development to monitor oxide quality, interface cleanliness, and doping control. </p>



<p class="wp-block-paragraph">They are also used to calibrate models of transistors, since the same physics that governs the metal oxide semiconductor capacitor also governs the gate region of a metal oxide semiconductor field effect transistor. </p>



<p class="wp-block-paragraph">By examining how capacitance changes with gate voltage, engineers gain a direct window into the electrostatics of the device surface without needing to cut or damage the sample.</p>



<p class="wp-block-paragraph"><a href="https://bitcoinversus.tech/"><strong><em><sup>BitcoinVersus.Tech</sup></em></strong></a><strong><em><sup> Editor&#8217;s Note:</sup></em></strong></p>



<p class="wp-block-paragraph"><strong><em><sup>We volunteer daily to ensure the credibility of the information on this platform is Verifiably True.&nbsp;</sup></em></strong></p>



<p class="wp-block-paragraph"><strong><em><sup>If you would like to support to help further secure the integrity of our research initiatives, please donate here: bc1qrved9tfquym6u3age7xhmnkjs2lq8j9aulperagkuhtuk5w5c35ssfpge8</sup></em></strong></p>



<p class="wp-block-paragraph">BitcoinVersus.tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</p>
