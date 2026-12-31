---
title: "Wisconsin Engineers Replace a Converter’s Magnetic Transformer With Capacitors"
date: 2026-11-27
published: "2026-11-27T18:46:32"
modified: "2026-11-27T18:46:32"
wordpress_post_id: 36047
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/27/uw-madison-capacitive-bridge-transformer-2kw-94-3-percent-efficiency-2026/"
featured_media_id: 36046
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Electrical engineers at the University of Wisconsin–Madison have demonstrated a 2 kW DC-to-DC converter that substitutes an electric-field coupling network for the magnetic transformer normally positioned between two switching bridges. Their <a href="https://arxiv.org/abs/2611.14416">November 10, 2026 manuscript</a> reports 94.3% conversion efficiency at 2 kW, with a separate operating condition achieving 92.6% while doubling the DC voltage. The laboratory prototype establishes the feasibility of capacitive isolation in a high-power conversion architecture; it does not establish a commercial substitute for utility transformers.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="385" height="205" data-attachment-id="36043" data-permalink="https://bitcoinversus.tech/ludois_transformerlessdab/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ludois_transformerlessdab.png?fit=385%2C205&amp;ssl=1" data-orig-size="385,205" data-comments-opened="1" data-image-title="WEMPEC transformerless dual active bridge schematic" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ludois_transformerlessdab.png?fit=385%2C205&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ludois_transformerlessdab.png?resize=385%2C205&#038;ssl=1" alt="Three-phase capacitive bridge converter circuit schematic" class="wp-image-36043" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ludois_transformerlessdab.png?w=385&amp;ssl=1 385w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ludois_transformerlessdab.png?resize=125%2C67&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ludois_transformerlessdab.png?resize=300%2C160&amp;ssl=1 300w" sizes="auto, (max-width: 385px) 100vw, 385px" /><figcaption class="wp-element-caption"><em>Capacitive coupling between two current-source switching bridges. Source: UW–Madison WEMPEC.</em></figcaption></figure>



<h2 class="wp-block-heading">Replacing magnetic coupling with electric-field coupling</h2>



<p class="wp-block-paragraph">Conventional dual active bridge converters use semiconductor switches on either side of a high-frequency magnetic transformer. Switching converts DC into alternating waveforms, allowing energy to cross an isolation barrier before being converted back into DC. The transformer provides electrical separation and a voltage transformation ratio determined partly by its winding arrangement. Such circuits are important building blocks in electric vehicle charging, industrial power supplies and emerging solid-state transformer designs.</p>



<p class="wp-block-paragraph">The Wisconsin design reverses several of those circuit relationships. Instead of two voltage-source bridges linked through magnetic coupling, it employs current-source bridges connected through a network of capacitors. Capacitors contain conducting electrodes separated by an insulating dielectric. A changing voltage produces displacement current across the dielectric without requiring a conductive path between electrodes. The surrounding switching circuits coordinate alternating currents so energy can transfer between the two DC terminals.</p>



<p class="wp-block-paragraph">The <a href="https://www.wempec.wisc.edu/research/research-interests/">Wisconsin Electric Machines and Power Electronics Consortium</a> identifies high-frequency capacitive isolation and bidirectional semiconductor switches as research priorities. Faster switching can reduce the size of certain passive components, although dielectric losses, switching losses, thermal management and electromagnetic interference remain design constraints. The new circuit still uses inductors on its DC sides. Removing magnetic components from the AC coupling stage does not make the entire converter magnetics-free.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1013" height="478" data-attachment-id="36044" data-permalink="https://bitcoinversus.tech/ludois_integratedinductorscapacitors/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ludois_integratedinductorscapacitors.jpg?fit=1013%2C478&amp;ssl=1" data-orig-size="1013,478" data-comments-opened="1" data-image-title="WEMPEC related integrated filter research hardware" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ludois_integratedinductorscapacitors.jpg?fit=1013%2C478&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ludois_integratedinductorscapacitors.jpg?resize=1013%2C478&#038;ssl=1" alt="Related WEMPEC integrated filter hardware and silicon carbide switches" class="wp-image-36044" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ludois_integratedinductorscapacitors.jpg?w=1013&amp;ssl=1 1013w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ludois_integratedinductorscapacitors.jpg?resize=125%2C59&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ludois_integratedinductorscapacitors.jpg?resize=300%2C142&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/ludois_integratedinductorscapacitors.jpg?resize=768%2C362&amp;ssl=1 768w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Separate WEMPEC research on integrated inductors and capacitors, illustrating passive-component integration in power electronics. Source: UW–Madison WEMPEC.</em></figcaption></figure>



<h2 class="wp-block-heading">What 94.3% efficiency means</h2>



<p class="wp-block-paragraph">At the reported 94.3% efficiency, a converter delivering 2,000 W would draw approximately 2,121 W and dissipate 121 W, assuming 2 kW denotes output power. Under the same output-power assumption, 92.6% efficiency would imply approximately 160 W of losses. Those calculations illustrate why efficiency matters at kilowatt scale, rather than establishing independently measured thermal performance. The authors identify semiconductor diode losses as a target for further improvement.</p>



<p class="wp-block-paragraph">The research is relevant to data-center power distribution, where <a href="https://bitcoinversus.tech/2026/11/22/vertiv-powernexus-5mw-800vdc-solid-state-transformer-ai-data-hall-2026/">Vertiv&#8217;s 5 MW power converter</a> and <a href="https://bitcoinversus.tech/2026/10/29/enphase-iq-solid-state-transformer-13-8kv-ac-800vdc-lab-test-2026/">Enphase&#8217;s medium-voltage conversion experiment</a> illustrate the industry&#8217;s interest in direct-current architectures. Our <a href="https://bitcoinversus.tech/2026/11/16/osdcec-018-800-vdc-ai-data-center-power-architecture-conversion-protection-capacity-math/">800 VDC engineering lesson</a> explains the wider conversion and protection requirements. A separate <a href="https://bitcoinversus.tech/2026/11/27/johns-hopkins-us-transformer-grid-equipment-shortfall-2030-2026/">transformer supply-chain study</a> highlights why alternative component architectures warrant investigation.</p>



<p class="wp-block-paragraph">The next engineering milestones are higher-power demonstrations, independently measured efficiency comparisons, insulation qualification and long-duration reliability testing. A successful laboratory converter cannot establish economic superiority over mature magnetic designs without evidence covering manufacturing cost, operating conditions and service life. The manuscript, which states that it has been submitted to IEEE for possible publication, offers a concrete experimental basis for evaluating those questions.</p>



<p class="wp-block-paragraph"><em>We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</em></p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24593" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5000 sat donation QR" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1170%2C1038&#038;ssl=1" alt="Bitcoin donation QR code" class="wp-image-24593" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Support independent research with 5,000 satoshis.</em></figcaption></figure>



<p class="wp-block-paragraph">BitcoinVersus.tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</p>
