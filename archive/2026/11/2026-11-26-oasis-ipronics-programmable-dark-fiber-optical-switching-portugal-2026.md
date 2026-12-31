---
title: "Portugal’s Oasis Network Makes Dark Fiber Connections Programmable"
date: 2026-11-26
published: "2026-11-26T16:21:41"
modified: "2026-11-28T10:05:19"
wordpress_post_id: 35827
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/26/oasis-ipronics-programmable-dark-fiber-optical-switching-portugal-2026/"
featured_media_id: 36525
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Portugal&#8217;s Oasis Networks has deployed programmable optical circuit switching on a fiber network connecting Lisbon with Start Campus in Sines. The <a href="https://www.globenewswire.com/news-release/2026/11/23/3408332/0/en/oasis-deploys-ipronics-one-to-deliver-optical-bandwidth-on-demand-across-dark-fiber-networks.html">November 23, 2026 announcement</a> identifies Spanish photonics company iPronics as the equipment supplier. Instead of relying exclusively on technicians to rearrange physical fiber connections, the operator can configure selected optical paths through software. The initial installation serves an internet exchange point; a separate internet service provider deployment is targeted for the second quarter of 2027.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="707" height="494" data-attachment-id="35825" data-permalink="https://bitcoinversus.tech/photonic-spectra/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/photonic-spectra.png?fit=707%2C494&amp;ssl=1" data-orig-size="707,494" data-comments-opened="1" data-image-title="iPronics ONE exploded product rendering" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/photonic-spectra.png?fit=707%2C494&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/photonic-spectra.png?resize=707%2C494&#038;ssl=1" alt="Manufacturer rendering of optical switch chassis and photonic components" class="wp-image-35825" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/photonic-spectra.png?w=707&amp;ssl=1 707w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/photonic-spectra.png?resize=125%2C87&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/photonic-spectra.png?resize=300%2C210&amp;ssl=1 300w" sizes="auto, (max-width: 707px) 100vw, 707px" /><figcaption class="wp-element-caption"><em>Exploded rendering of iPronics ONE optical switching hardware. Source: iPronics product documentation.</em></figcaption></figure>



<h2 class="wp-block-heading">Making fiber connections programmable</h2>



<p class="wp-block-paragraph">Conventional Ethernet switches examine information encoded in packets and forward traffic according to their configured rules. Optical circuit switches operate at a different layer. They establish a physical path between optical ports without examining the individual packets traveling through that connection. Electronic routers and transceivers remain necessary at other points in the network, but the intermediate optical topology becomes configurable.</p>



<p class="wp-block-paragraph">A dark fiber network consists of installed optical fibers that can be equipped and activated as demand develops. Traditional provisioning may require technicians to install patch cords or modify connections at a distribution panel. By inserting a programmable optical fabric into selected network locations, operators can establish new paths without manually reconnecting every affected endpoint.</p>



<p class="wp-block-paragraph">The iPronics ONE platform occupies one rack unit. Its silicon-photonic switching fabric is designed to provide nonblocking connectivity, with optical amplification and monitoring integrated into the equipment. The manufacturer&#8217;s <a href="https://ipronics.com/product/">product documentation</a> describes software control using gNMI/YANG and Python interfaces. Such interfaces permit network orchestration software to request circuits and retrieve equipment telemetry. Related approaches include <a href="https://bitcoinversus.tech/2026/11/25/stratoweave-open-source-yang-network-orchestration-2026/">model-driven network orchestration</a> and <a href="https://bitcoinversus.tech/2026/11/26/ekinops-ptm300-32-tbps-3ru-optical-data-center-interconnect-2026/">compact optical transport platforms</a>.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/6I0-q0uhrFk?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>iPronics introduces its optical circuit switching product in an earlier manufacturer presentation.</em></figcaption></figure>



<h2 class="wp-block-heading">Optical power and signal integrity</h2>



<p class="wp-block-paragraph">Optical switching does not eliminate the physical limitations of transmission. Connectors, fiber segments and switching elements introduce attenuation. Engineers must account for receiver sensitivity, available optical power, noise, dispersion and the characteristics of each wavelength. Switching a circuit also requires coordination with network endpoints to avoid disrupting active services. The <a href="https://www.electronicsbrief.com/articles/on-the-fibre-to-sines-oasis-can-change-the-route-without-reading-the-packets">Electronics Brief</a> notes that the partners have not disclosed measured switching time or loss for the deployed Portuguese link.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1625" height="1111" data-attachment-id="35826" data-permalink="https://bitcoinversus.tech/ocs-ipronics-lumentum/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ocs-ipronics-lumentum.png?fit=1625%2C1111&amp;ssl=1" data-orig-size="1625,1111" data-comments-opened="1" data-image-title="iPronics and Lumentum optical link experimental setup" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ocs-ipronics-lumentum.png?fit=1024%2C700&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ocs-ipronics-lumentum.png?resize=1625%2C1111&#038;ssl=1" alt="Laboratory setup with optical switch and variable attenuators" class="wp-image-35826" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ocs-ipronics-lumentum.png?w=1625&amp;ssl=1 1625w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ocs-ipronics-lumentum.png?resize=125%2C85&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ocs-ipronics-lumentum.png?resize=300%2C205&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ocs-ipronics-lumentum.png?resize=768%2C525&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ocs-ipronics-lumentum.png?resize=1024%2C700&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ocs-ipronics-lumentum.png?resize=1536%2C1050&amp;ssl=1 1536w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ocs-ipronics-lumentum.png?resize=1200%2C820&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ocs-ipronics-lumentum.png?resize=1320%2C902&amp;ssl=1 1320w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Separate laboratory experiment with variable optical attenuation and 1.6 Tb/s transceivers. Source: iPronics and Lumentum, September 22, 2026.</em></figcaption></figure>



<p class="wp-block-paragraph">A separate <a href="https://ipronics.com/can-silicon-photonics-optical-circuit-switching-keep-up-with-1-6t-datacenter-optics/">September 22 laboratory report</a> from iPronics describes an interoperability experiment with Lumentum using 1.6 Tb/s transceivers and variable optical attenuation. The reported bit error rate increased by approximately an order of magnitude relative to the direct connection. Those laboratory observations cannot be treated as measured performance for Oasis&#8217;s production network. Longer optical links raise additional challenges, as demonstrated by <a href="https://bitcoinversus.tech/2026/11/25/1finity-n100-800g-optical-nic-100km-ai-data-centers-2026/">1Finity&#8217;s optical network card</a> and <a href="https://bitcoinversus.tech/2026/11/18/ciena-internet2-800g-coherent-pluggable-2104km-sc26-2026/">Ciena&#8217;s long-distance coherent transmission trial</a>.</p>



<p class="wp-block-paragraph">The significance of the Portuguese deployment is operational flexibility rather than a demonstrated increase in the underlying fiber&#8217;s maximum capacity. Programmable circuits could allow operators to redirect existing capacity toward changing workloads, disaster recovery or temporary demand peaks. Further engineering disclosures should establish service restoration times, availability, optical margins and provisioning performance under real customer traffic. The planned 2027 expansion will provide another opportunity to assess whether the approach translates into dependable commercial services.</p>



<p class="wp-block-paragraph"><em>We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</em></p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24593" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5000 sat donation QR" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1170%2C1038&#038;ssl=1" alt="Bitcoin donation QR code" class="wp-image-24593" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Support independent research with 5,000 satoshis.</em></figcaption></figure>



<p class="wp-block-paragraph">BitcoinVersus.tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</p>
