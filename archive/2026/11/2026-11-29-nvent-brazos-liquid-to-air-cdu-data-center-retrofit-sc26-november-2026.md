---
post_id: 37909
title: "nVent’s Brazos CDU Brings Liquid-Cooled AI Servers to Air-Cooled Data Halls"
date: "2026-11-29T21:14:50"
modified: "2026-12-11T07:10:31"
permalink: "https://bitcoinversus.tech/2026/11/29/nvent-brazos-liquid-to-air-cdu-data-center-retrofit-sc26-november-2026/"
categories: [5177360]
featured_media: 37907
status: publish
public_body_sha256: "c76469955838b4c92f03398280d966f78f7530f7ea0419e2d73816bad1a999ef"
---


<p class="wp-block-paragraph">At Supercomputing 2026 in Chicago, nVent presented a rack-mounted cooling architecture designed to bring liquid-cooled computing into existing air-cooled data halls. The company&#8217;s <a href="https://www.globenewswire.com/news-release/2026/11/16/3404164/0/en/nvent-features-expanded-liquid-cooling-and-power-portfolio-at-sc26.html">November 16 announcement</a> identified its Open Compute Project Brazos coolant distribution unit (CDU) among the products displayed. Unlike the <a href="https://bitcoinversus.tech/2026/10/13/nvent-adds-cooling-amd-helios/">rear-door cooling integration previously announced for AMD Helios</a>, Brazos establishes a separate liquid-to-air heat rejection path for cold-plate-equipped servers.</p>



<h2 class="wp-block-heading">Liquid cooling without a facility water connection</h2>



<p class="wp-block-paragraph">In a conventional liquid-to-liquid installation, cold plates collect heat from processors and transfer it into a circulating coolant. A heat exchanger in the CDU passes that thermal energy into a separate facility liquid loop. Pumps maintain circulation while the two fluid circuits remain physically separate. Brazos instead uses a liquid-to-air heat exchanger and fans to transfer heat into the data hall&#8217;s air stream. The <a href="https://www.opencompute.org/marketplace/listing/nvent-brazos-lta-cdu/">Open Compute Project listing</a> describes individual modules that can be stacked, with up to three units connected within a system.</p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1024" height="970" data-attachment-id="37908" data-permalink="https://bitcoinversus.tech/nvent-brazos-ocp-side-view/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/nvent-brazos-ocp-side-view.png?fit=1024%2C970&amp;ssl=1" data-orig-size="1024,970" data-comments-opened="1" data-image-title="Brazos CDU alternate product view" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/nvent-brazos-ocp-side-view.png?fit=1024%2C970&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/nvent-brazos-ocp-side-view.png?resize=1024%2C970&#038;ssl=1" alt="Side view of modular Brazos cooling equipment" class="wp-image-37908" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/nvent-brazos-ocp-side-view.png?w=1024&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/nvent-brazos-ocp-side-view.png?resize=125%2C118&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/nvent-brazos-ocp-side-view.png?resize=300%2C284&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/nvent-brazos-ocp-side-view.png?resize=768%2C728&amp;ssl=1 768w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Brazos modular CDU product illustration. Credit: nVent via Open Compute Project.</em></figcaption></figure>



<p class="wp-block-paragraph">The architecture does not eliminate the building&#8217;s cooling demand. It relocates heat from the chip surface to a larger heat exchanger, allowing existing room air handlers to carry away the energy. Operators must determine whether those air handlers, their electrical supply and the ultimate heat rejection equipment can handle the additional thermal load. Our <a href="https://bitcoinversus.tech/2026/11/28/osdcec-019-heat-exchanger-approach-lmtd-thermal-capacity/">heat exchanger engineering lesson</a> explains why temperature differences and flow determine usable capacity.</p>



<p class="wp-block-paragraph">The following earlier manufacturer video explains liquid-to-air heat rejection alongside other liquid cooling architectures:</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/ZbkjgH0SBfQ?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<h2 class="wp-block-heading">Cooling capacity and electrical consumption are different</h2>



<p class="wp-block-paragraph">For a steady-state liquid circuit, the heat removed is approximately the product of coolant mass flow, specific heat capacity and the temperature increase across the cooled equipment. An operator measuring those quantities can estimate the actual thermal load, provided the coolant properties and measurement boundary are known. A pump&#8217;s electrical power rating is not equivalent to the amount of heat it helps transport. The <a href="https://bitcoinversus.tech/2026/11/21/osdctc-020-measuring-liquid-cooling-rack-heat-flow-delta-t/">rack heat removal lesson</a> provides the underlying measurement procedure.</p>



<p class="wp-block-paragraph">At the facility boundary, fan and pump consumption adds to the electrical demand associated with IT equipment. A comparison between liquid-to-air and liquid-to-liquid designs must include the energy consumed by the downstream building systems rather than measuring the CDU alone. Supply-air conditions and airflow restrictions can also reduce heat exchanger performance.</p>



<h2 class="wp-block-heading">Separate equipment for larger liquid-cooled installations</h2>



<p class="wp-block-paragraph">nVent also exhibited its CX121 modular CDU, with a manufacturer-stated maximum thermal performance of 2.3 MW and production planned for late 2026. Pre-orders are not evidence of completed installation. The CX121 rating does not apply to the Brazos modules. The following February 2026 interview with an nVent representative describes earlier CDU designs and related cooling options:</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/l9l5m4y8zYg?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph">Trade publication <a href="https://www.thermalcontrolmagazine.com/liquid-cooling/nvent-showcases-liquid-cooling-and-power-solutions-at-sc26/">Thermal Control Magazine</a> corroborated the SC26 portfolio announcement. Neither the announcement nor its trade coverage establishes a universal energy saving for retrofit projects.</p>



<h2 class="wp-block-heading">What operators should validate</h2>



<p class="wp-block-paragraph">Before accepting a retrofit, facility engineers should measure air-handler headroom, confirm coolant compatibility, document pressure and temperature operating limits, test alarm behavior and evaluate recovery after pump or fan failure. As our <a href="https://bitcoinversus.tech/2026/11/22/osdctc-022-cdu-pump-redundancy-failover-cooling-verification/">CDU redundancy lesson</a> emphasizes, spare components alone do not establish continued thermal service. Brazos offers another option for facilities without an existing chilled-water distribution network, but usable rack density depends on the complete heat rejection chain.</p>
