---
title: "Imec Advances 20 µm Silicon Interposer Platform for European Chiplet Design"
date: 2026-11-29
published: "2026-11-29T15:06:58"
modified: "2026-11-29T15:06:58"
wordpress_post_id: 37331
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/29/imec-nanoic-20-micrometer-silicon-interposer-chiplet-design-2026/"
featured_media_id: 37340
categories: [284207]
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Belgian semiconductor research center imec announced a manufacturing-development milestone on November 10, 2026, at SEMICON Europa. The NanoIC pilot line now has a baseline process flow for silicon interposers with microbump pitches as small as 20 micrometers. A dedicated design kit is targeted for early 2027. The announcement concerns the engineering foundation for future chiplet development, not volume production or a measured increase in accelerator performance. It complements the packaging approach explored in our <a href="https://bitcoinversus.tech/2026/11/22/microsoft-intel-emib-silicon-bridge-azure-custom-chips-diamond-rapids-2026/">Intel EMIB and Azure coverage</a>.</p>



<h2 class="wp-block-heading">The chip beneath the chips</h2>



<p class="wp-block-paragraph">A silicon interposer is a patterned silicon layer that provides electrical connections among separately manufactured dies. In a 2.5D package, compute dies and memory stacks can sit beside one another above the interposer instead of communicating over comparatively long circuit-board traces. Metal wiring routes signals laterally, while through-silicon vias can provide vertical electrical paths toward the package substrate. Designers must balance routing capacity, mechanical constraints, electrical losses, power delivery and cooling.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/Qk0fb2R5GQ0?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Intel — Foveros 2.5D advanced packaging (separate commercial technology, October 2026). <a href="https://www.youtube.com/watch?v=Qk0fb2R5GQ0">Watch at source.</a></figcaption></figure>



<p class="wp-block-paragraph">Pitch describes the center-to-center spacing between adjacent connections. At 20 micrometers, a hypothetical uniform square array would have 50 positions per millimeter along either dimension, or 2,500 positions per square millimeter. That geometric calculation is not a measured I/O count. Power and ground connections, routing keep-outs, edge clearances and manufacturing constraints reduce the number of usable signal connections. Our <a href="https://bitcoinversus.tech/2026/10/14/what-is-hbm/">high-bandwidth memory explanation</a> describes why close integration of memory and logic matters.</p>



<h2 class="wp-block-heading">From process development to design access</h2>



<p class="wp-block-paragraph">The <a href="https://www.imec-int.com/en/press/imec-advances-europes-silicon-interposer-technology-capabilities-through-nanoic-pilot-line">November 10 announcement</a> identifies the process flow as a foundation for a forthcoming process design kit, or PDK. A PDK supplies design rules and technology information that electronic design automation tools use to represent manufacturing constraints. With suitable models, a designer can investigate whether an intended arrangement of dies and connections can be routed within the process limits before committing to physical fabrication.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/C_ORplwtfgw?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">MEPTEC / ASE — advanced packaging design platform and assembly design kit for chiplets (technical background). <a href="https://www.youtube.com/watch?v=C_ORplwtfgw">Watch at source.</a></figcaption></figure>



<p class="wp-block-paragraph">NanoIC already offers design kits for fine-pitch redistribution-layer interposers and die-to-wafer hybrid bonding, according to imec. Redistribution layers route electrical connections through patterned metal and dielectric layers; hybrid bonding directly joins prepared surfaces and electrical contacts. Each approach presents different trade-offs in achievable interconnect density, cost, thermal behavior and assembly requirements. The options are not interchangeable merely because they all connect chiplets. Our earlier <a href="https://bitcoinversus.tech/2026/11/08/advanced-ai-chip-packaging-investment-28-billion-panel-wafer-2026/">advanced packaging investment coverage</a> provides commercial context.</p>



<h2 class="wp-block-heading">Why the milestone matters for infrastructure</h2>



<p class="wp-block-paragraph">For AI accelerator designers, more arithmetic units are useful only if operands and results can move through the system fast enough. Shorter electrical paths can help reduce the energy required for data movement, but realized bandwidth and efficiency depend on the interface protocol, signaling rate, number of active lanes and physical implementation. No benchmark for energy per bit, manufacturing yield or production throughput accompanied the announced baseline.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/BEB-RPGjevY?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">NanoIC Pilot Line Extended Webinar — June 2026, with imec experts. <a href="https://www.youtube.com/watch?v=BEB-RPGjevY">Watch at source.</a></figcaption></figure>



<p class="wp-block-paragraph">The next measurable milestone is release of the interposer PDK, followed by physical prototypes and qualification. Europe’s NanoIC initiative receives support through the Chips Joint Undertaking and participating governments. Independent reporting from <a href="https://bits-chips.com/article/imec-lays-groundwork-for-open-access-silicon-interposer-design-kit/">Bits&amp;Chips</a> corroborates the announced development schedule. As our <a href="https://bitcoinversus.tech/2026/10/08/semiconductors-globalfoundries-tsmc-2-billion-silicon-interposer-new-york-ai-packaging/">GlobalFoundries silicon interposer report</a> illustrates, commercial packaging capacity remains a separate challenge. A design-ready platform may lower barriers to experimentation, but neither design access nor a successful prototype establishes high-volume manufacturing readiness.</p>



<p class="wp-block-paragraph">Featured illustration: imec, November 10, 2026. Conceptual representation of the NanoIC silicon interposer, not a photograph of a finished product.</p>
