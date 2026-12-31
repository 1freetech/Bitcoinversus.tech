---
title: "OSHRE.010: Thermal Imaging for ASIC Hashboard Diagnostics"
date: 2026-11-21
published: "2026-11-21T09:36:12"
modified: "2026-12-10T17:11:33"
wordpress_post_id: 34259
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/21/oshre-010-hashboard-thermal-imaging-emissivity-hotspot-diagnostics/"
featured_media_id: 34258
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph"><strong>OSHRE.010</strong> explains how thermal imaging can assist technicians diagnosing Bitcoin mining ASIC hashboards without confusing an apparent hotspot with a proven component failure. An infrared camera reveals patterns of surface radiation. It cannot identify a defective chip by itself, see through aluminum heatsinks or replace electrical measurements. The most reliable interpretation combines comparable operating conditions, calibrated settings, maintenance records and corroborating tests.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/ST_rYK1unZw?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Fluke Corporation, “Understanding the Relevance of Emissivity to Temperature Measurement Calculation on Your Fluke Ti400” (2013). Manufacturer instruction explaining the relationship between material emissivity and inferred temperature.</em></figcaption></figure>



<h2 class="wp-block-heading">What the infrared camera measures</h2>



<p class="wp-block-paragraph">An infrared imager senses emitted and reflected radiation, then estimates <strong>surface temperature</strong> using settings for emissivity and environmental conditions. The image palette assigns visible colors to the measurements; bright yellow or red pixels are not inherently above a safe temperature. A changing automatic scale can make two otherwise similar images look dramatically different. <a href="https://www.flir.com/discover/professional-tools/how-does-emissivity-affect-thermal-imaging/">FLIR&#8217;s emissivity guide</a> explains the basic measurement limitation.</p>



<p class="wp-block-paragraph">On an ASIC board, the camera may image heatsinks, encapsulation, solder mask, connectors, exposed metal and surrounding structures. A heat signature on a heatsink reflects a complex path from the silicon junction through interfaces and into moving air. It does <strong>not</strong> directly establish an individual ASIC&#8217;s internal junction temperature. <a href="https://bitcoinversus.tech/2026/11/01/oshre-004-hashboard-temperature-sensors-thermal-protection-lm75a-i2c/">OSHRE.004</a> separately explains embedded temperature sensing and thermal protection.</p>



<h2 class="wp-block-heading">Emissivity, reflections and spatial resolution</h2>



<p class="wp-block-paragraph">Different materials emit infrared energy differently. FLIR recommends an emissivity setting around <strong>0.9 for plastics</strong> in a general PCB context, while describing a much lower value around <strong>0.15 for some metal surfaces</strong>, depending on coating and condition. Neither value is a universal setting for every board. Reflective metals can mirror nearby warm objects; incorrect assumptions produce misleading temperature estimates. The <a href="https://www.flir.com/en-ca/support/instruments2/what-emissivity-settings-should-i-use-when-looking-at-pcbs-and-electronics/">manufacturer&#8217;s PCB-specific note</a> makes the distinction explicit.</p>



<p class="wp-block-paragraph">Camera pixels also average radiation from a finite area. A tiny resistor or solder joint occupying only part of a pixel may appear cooler than its true surface temperature. Distance, focus and lens choice therefore matter. FLIR&#8217;s <a href="https://docs.flir.com/T810664/en-US/latest/d1010329e1132.html">imaging guidance</a> advises checking target size and reflections and avoiding dangerous proximity to live components.</p>



<h2 class="wp-block-heading">Compare equivalent regions, not arbitrary colors</h2>



<p class="wp-block-paragraph">A useful diagnostic comparison requires the same board revision, known load, airflow direction, fan state, ambient temperature, camera position and stable imaging scale. A 60°C spot on one board may be normal while a 45°C spot elsewhere may warrant investigation. Refer to <a href="https://bitcoinversus.tech/2026/11/14/oshre-008-hashboard-continuity-resistance-checks-short-circuit-baselines/">OSHRE.008 for electrical baseline methods</a> and <a href="https://bitcoinversus.tech/2026/11/07/oshre-006-hashboard-solder-joint-inspection-microscopy-rework/">OSHRE.006 for visual solder-joint evidence</a>. <strong>Check:</strong> Does a bright patch on shiny solder prove that the joint is hotter than an adjacent matte part? <strong>Answer:</strong> No. Shiny surfaces often emit less infrared radiation and reflect more from their surroundings. The camera estimates surface temperature from what reaches its sensor; the bright patch could be a reflection. Compare equivalent surfaces in existing, safely collected images before treating the contrast as evidence of a fault.</p>



<p class="wp-block-paragraph">Consider an <em>invented training sample</em>: four equivalent points show apparent temperatures of 50°C, 51°C, 52°C and 68°C. Their median is 51.5°C, and the highest point exceeds it by <strong>16.5°C</strong>. The calculation identifies an outlier, not a manufacturer alarm threshold or proof of a short circuit. Different emissivity, local airflow and legitimate loading could also explain the difference.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/J-pbhck3WfI?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Teledyne FLIR, “How to Set Up Radiometry with Boson and Boson+ Thermal Camera Cores” (2023). Manufacturer explanation of emissivity, reflected radiation and environmental parameters; principles apply beyond the specific OEM camera modules.</em></figcaption></figure>



<h2 class="wp-block-heading">A disciplined, safety-first workflow</h2>



<p class="wp-block-paragraph"><strong>First,</strong> identify the miner, board revision, firmware, operating mode and previously recorded symptoms. <strong>Second,</strong> review permitted controller temperature readings and error logs. <strong>Third,</strong> under approved procedures, acquire comparable thermal images and preserve the scale, emissivity and camera position. <strong>Fourth,</strong> flag regional differences for additional examination. <strong>Fifth,</strong> after proper shutdown, isolation and discharge verification, inspect suspected connectors or joints; use <a href="https://bitcoinversus.tech/2026/11/15/oshre-009-diode-mode-probe-polarity-in-circuit-asic-hashboard-limits/">OSHRE.009 on diode-mode limitations</a> when appropriate.</p>



<p class="wp-block-paragraph">Do not remove protective covers, touch energized circuits, change firmware power limits or inject test voltage merely to create heat. Miner power systems can contain hazardous voltages and stored energy. Follow the site’s lockout and electrical safety process; active-board examination belongs to trained, authorized personnel using suitable equipment.</p>



<h2 class="wp-block-heading">What thermal evidence can and cannot establish</h2>



<p class="wp-block-paragraph">Thermography can help prioritize investigation of abnormal heat patterns, poor thermal contact, cooling obstruction or suspect power stages. It cannot, alone, distinguish an overheated but healthy component from an internally failed one. <a href="https://bitcoinversus.tech/2026/11/01/hashboard-missing-asic-chip-diagnostics-test-fixtures-fault-localization/">OSHRE.003</a> covers complementary chain diagnostics. <strong>Learning conclusion:</strong> treat every thermal image as a measurement conditioned by surface physics, camera settings and operating state—not as an automatic repair verdict.</p>
