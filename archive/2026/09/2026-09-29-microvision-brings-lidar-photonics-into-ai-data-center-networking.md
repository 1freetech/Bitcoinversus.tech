---
post_id: 19409
title: "MicroVision Brings Lidar Photonics Into AI Data Center Networking"
published: "2026-09-29T14:55:58"
modified: "2026-12-12T15:06:41"
canonical_url: "https://bitcoinversus.tech/2026/09/29/microvision-brings-lidar-photonics-into-ai-data-center-networking/"
status: publish
categories: [12374,5177360,5812,284207]
featured_media: 19408
---

<p>MicroVision is taking technology developed for lidar and aiming it at one of AI infrastructure&#8217;s fastest-growing bottlenecks: moving data between accelerators without burning excessive power. Its Scantinel subsidiary has introduced an external laser small form-factor pluggable module, or ELSFP, designed to provide a centralized and serviceable light source for co-packaged optics.</p>
<h2>A lidar photonics platform moves into the AI rack</h2>
<p><a href="https://ir.microvision.com/news/press-releases/detail/476/microvision-introduces-advanced-photonics-technology-for">The company</a> announced the technology September 22 as the photonics industry gathered for ECOC. The module is built around Scantinel&#8217;s two-dimensional photonic integrated circuit platform, the same core technology MicroVision says underpins its FMCW lidar architecture.</p>
<p>The reuse is notable because the workloads are very different. Lidar sends and receives laser light to measure the physical world. AI networking uses optical links to move enormous quantities of digital information among processors, switches and racks. The common component is a photonics platform capable of manipulating light efficiently at high speed.</p>
<p>BitcoinVersus.tech has been tracking the same transition through <a href="https://bitcoinversus.tech/2026/09/27/ciena-pushes-ai-networks-from-1-6t-coherent-optics-to-6-4t-cpo/">Ciena&#8217;s move from 1.6T optics toward 6.4T CPO</a> and <a href="https://bitcoinversus.tech/2026/09/27/molex-versabeam-mini-3456-fibers-1ru-ai-networks/">Molex&#8217;s 3,456-fiber 1RU system</a>. MicroVision is attacking the light-source side of that optical stack.</p>
<h2>Why move the laser outside the switch package?</h2>
<p>Co-packaged optics places optical engines close to the switch ASIC to reduce the length and power cost of high-speed electrical signaling. An external laser architecture keeps the light source in a separately serviceable module while feeding light into those optical engines.</p>
<p>That matters operationally. Lasers generate heat and can eventually fail. Keeping them accessible at the faceplate can make replacement easier than servicing a laser buried beside expensive switch silicon. It also separates part of the thermal load from the hottest portion of the networking system.</p>
<p>The following English-language Open Compute Project presentation provides technical context for why optical compute interconnects are moving closer to processors and switches.</p>
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/VytqTlHmdxE?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Open Compute Project technical material explains how co-packaged optical links can reduce electrical reach while increasing bandwidth density for AI and compute infrastructure.</em></figcaption></figure>
<h2>AI networking is forcing optics deeper into compute</h2>
<p>MicroVision says the architecture is intended to reduce complexity and power while supporting high-bandwidth AI connectivity. The company is already discussing licensing and development opportunities with potential partners, although it has not announced a production customer for the ELSFP technology.</p>
<p>That commercialization caveat is important. The new module is a technology introduction, not evidence of a hyperscale deployment. But it arrives as the industry is already shifting from conventional pluggable transceivers toward optical engines positioned much closer to compute and switching silicon.</p>
<p>BitcoinVersus.tech recently examined <a href="https://bitcoinversus.tech/2026/09/27/delos-data-raises-100-million-to-attack-ais-interconnect-bottleneck/">the growing AI interconnect bottleneck</a>. ELSFP architectures address another piece of the same problem by making the laser source powerful, centralized and replaceable while the optical engine moves deeper into the switch.</p>
<p><a href="https://www.corning.com/worldwide/en/the-progress-report/crystal-clear/co-packaged-optics-the-future-of-data-centers">Broader industry work</a> on co-packaged optics makes the underlying motivation clear: as AI clusters exchange more data, copper traces consume more power and become harder to scale. Moving more of that traffic into light is increasingly an architectural requirement rather than simply a networking upgrade.</p>
<p><strong>BitcoinVersus.Tech Editor&#8217;s Note:</strong> MicroVision has introduced and is discussing commercialization of the Scantinel ELSFP technology, but no hyperscale production deployment was announced with the September 22 release. Product-performance claims should therefore be distinguished from independently measured deployment results.</p>
<p>Support independent semiconductor, networking and AI infrastructure reporting: 3C9o19EH5HSiwEPyCTmEKzxhNCbo2X6TTb</p>
<p class="wp-block-paragraph"><em><a href="https://x.com/BitcoinVersus/status/1948430228124586438">BitcoinVersus.tech coverage</a></em></p>
<p><em>BitcoinVersus.tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</em></p>