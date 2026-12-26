---
post_id: 22167
title: "Microchip’s New Touch Controllers Let Appliances Replace Screens With Smarter Buttons"
date: "2026-10-08T19:41:46"
modified: "2026-10-08T19:41:46"
permalink: "https://bitcoinversus.tech/2026/10/08/microchip-parallel-touch-controllers-buttons-sliders-wheels/"
categories: [2509703]
featured_media: 22166
author: 233334105
status: publish
---

<p class="wp-block-paragraph">Microchip Technology has introduced two capacitive-touch controllers designed to make buttons, sliders and rotary touch wheels more responsive without requiring a display. Announced October 8, 2026, the MTCH3380P and MTCH3240P use <strong>12 parallel analog-to-digital converters</strong> to acquire multiple touch signals at once, targeting appliances, outdoor kiosks and industrial control panels.</p>
<h2 class="wp-block-heading">What Microchip Announced</h2>
<p class="wp-block-paragraph">The MTCH3380P supports up to 38 self-capacitance sensors or 64 mutual-capacitance sensors; the smaller MTCH3240P supports 24 or 32 respectively. Microchip says simultaneous sensing helps preserve response time and signal-to-noise ratio as interfaces grow more complex. The devices support operation up to 105°C and are designed to support customers pursuing IEC/UL 60730 Class B functional-safety certification; that does not mean every finished product is automatically certified. See <a href='https://www.microchip.com/en-us/about/news-releases/products/microchip-introduces-its-first-turnkey-touch-controllers-for-buttons-sliders-wheels-with-parallel-sensing'>Microchip’s announcement</a>.</p>
<h2 class="wp-block-heading">How Parallel Touch Sensing Works</h2>
<p class="wp-block-paragraph">A capacitive-touch surface detects a small change in electrical capacitance when a finger approaches a conductive electrode. In self-capacitance mode, the controller measures an electrode relative to ground. In mutual-capacitance mode, it measures coupling between electrodes. Parallel ADC channels can sample multiple sensing paths concurrently instead of sequentially, helping reduce acquisition delay. Noise from motors, chargers and nearby wiring can complicate detection, so the controller must distinguish a genuine touch from interference. This matters in <a href='https://bitcoinversus.tech/2026/10/08/osetc-031-hart-communication-digital-data-4-20ma-fsk-field-communicators/'>industrial control</a> environments as well as household products.</p>
<h2 class="wp-block-heading">Why Display-Free Interfaces Matter</h2>
<p class="wp-block-paragraph">A refrigerator, oven or EV charging station does not always need a full touchscreen. A decorated glass or plastic panel with illuminated capacitive controls may be easier to seal against dirt and moisture, and can reduce display-related cost and mechanical wear. Microchip specifically highlights sensing through thicker cover materials and use with gloves, though final performance depends on electrode design, materials and environmental testing. Its supporting tools include mTouch Studio, evaluation hardware and host drivers for Linux and Zephyr.</p>
<h2 class="wp-block-heading">Pricing and What Comes Next</h2>
<p class="wp-block-paragraph">Microchip lists starting prices of <strong>$1.06 for the MTCH3380P</strong> and <strong>$0.80 for the MTCH3240P</strong> at 10,000-unit quantities. These are component prices, not completed product costs. Engineers evaluating the chips will still need to test false-touch resistance, electromagnetic interference, glove behavior, moisture, temperature and safety requirements in the intended enclosure. The broader opportunity is making sophisticated human-machine interfaces practical without a screen.</p>
<h2 class="wp-block-heading">Sources and Related Reading</h2>
<p class="wp-block-paragraph">Primary source: <a href='https://www.microchip.com/en-us/about/news-releases/products/microchip-introduces-its-first-turnkey-touch-controllers-for-buttons-sliders-wheels-with-parallel-sensing'>Microchip Technology product announcement, October 8, 2026</a>. Related: <a href='https://bitcoinversus.tech/2026/10/08/networking-what-is-lldp-link-layer-discovery-protocol-neighbor-discovery/'>LLDP and device discovery</a>; <a href='https://bitcoinversus.tech/2026/10/08/osdotnet-001-what-is-dotnet-platform-runtime-sdk-libraries/'>software development platforms</a>; <a href='https://bitcoinversus.tech/2026/10/08/osetc-031-hart-communication-digital-data-4-20ma-fsk-field-communicators/'>HART industrial communications</a>.</p>
