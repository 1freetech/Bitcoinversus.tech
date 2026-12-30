---
title: "Ciena and Internet2 Send 800G Across 2,104 km of Live Fiber"
date: 2026-11-18
published: "2026-11-18T06:05:24"
modified: "2026-11-18T06:07:11"
wordpress_post_id: 33124
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/18/ciena-internet2-800g-coherent-pluggable-2104km-sc26-2026/"
featured_media_id: 33127
archive_source: signed-out WordPress REST rendered content
---
<p class="wp-block-paragraph">Ciena and Internet2 reported an 800-gigabit-per-second coherent optical connection across 2,104 kilometers of live research-network infrastructure on November 17, 2026. The demonstration began at the SC26 supercomputing conference in Chicago, traveled over Internet2’s backbone to a Kansas City, Missouri, point of presence, then returned to Chicago. Ciena and Internet2 call the run a record for terrestrial 800G coherent pluggables on a production network. The result establishes a successful field demonstration, not a newly launched commercial service.</p>

<p class="wp-block-paragraph">An 800 Gb/s optical carrier moves 800 billion bits per second at its nominal transmission rate, before deductions for operational overhead or application constraints. Coherent optical modules encode information in the amplitude and phase of light, with digital signal processing helping the receiver recover signals weakened or distorted by long fiber spans. The challenge is maintaining usable signal quality at both a high data rate and an extended reach.</p>

<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper"><a href="https://www.youtube.com/watch?v=lkBw4GRv64g" rel="nofollow">https://www.youtube.com/watch?v=lkBw4GRv64g</a></div></figure>

<p class="wp-block-paragraph"><em>Video: CienaCorp, “WaveLogic 6 Nano: Scaling 800G pluggable connectivity,” August 19, 2026. Official technical background; the footage does not independently document the November field trial.</em></p>

<h2 class="wp-block-heading">How Ciena reached 2,104 kilometers</h2>

<p class="wp-block-paragraph">The partners used Ciena’s WaveLogic 6 Nano coherent pluggable optics in a higher-performance operating mode called 135 GBaud PKT-MAX. A baud is one signaling interval per second, not necessarily one information bit. Advanced optical modulation can encode multiple bits in an interval, while forward-error correction and signal processing determine how much usable capacity survives across a real route.</p>

<p class="wp-block-paragraph">The test also used a Ciena photonic line system with erbium-doped fiber amplifier, or EDFA, amplification. EDFAs boost optical light without requiring every intermediate site to convert the signal back into an electrical Ethernet stream. “EDFA-only” describes the amplification architecture; it does not mean the optical path required no amplifiers.</p>

<p class="wp-block-paragraph">Ciena’s <a href="https://www.ciena.com/products/wavelogic/wavelogic-6/wavelogic-6-nano">product documentation</a> describes 400G through 800G coherent pluggable variants, including interoperable 800ZR options and specialized higher-performance modes. The announcement specifically identifies PKT-MAX, so the demonstration should not be mistaken for a blanket 2,104-kilometer reach guarantee for every standards-based 800ZR module.</p>

<h2 class="wp-block-heading">Why Chicago to Kansas City and back matters</h2>

<p class="wp-block-paragraph">The reported 2,104 kilometers describe the full optical route, including the return leg to Chicago. They do not represent the straight-line distance between Chicago and Kansas City, nor a newly built point-to-point line spanning 2,104 kilometers in a single direction. Internet2 provides an existing research and education backbone, giving vendors access to operational network conditions rather than a purely isolated laboratory spool.</p>

<p class="wp-block-paragraph"><a href="https://internet2.edu/internet2-industry-members-connecting-innovation-and-collaboration-at-sc26/">Internet2’s SC26 program</a> independently describes demonstrations involving encrypted 400GE and 800GE circuits, optical line systems and other research-network infrastructure. Its broader event program does not, by itself, independently certify the claimed 800G reach record.</p>

<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper"><a href="https://www.youtube.com/watch?v=0JS5gYaasIk" rel="nofollow">https://www.youtube.com/watch?v=0JS5gYaasIk</a></div></figure>

<p class="wp-block-paragraph"><em>Video: CienaCorp, “Chalk Talk: WaveLogic 5 Extreme,” March 11, 2020. Archival explanation of coherent optics and programmable transmission, not video of the WaveLogic 6 Nano trial.</em></p>

<h2 class="wp-block-heading">The operational questions that remain</h2>

<p class="wp-block-paragraph">Neither the November 17 release nor the available demonstration summary supplies a complete public set of pre-FEC bit-error rates, optical signal-to-noise margins, latency measurements, watt-per-bit figures or long-duration availability results. A successful field run is meaningful engineering evidence, but it cannot establish equivalent performance for every fiber route, network condition or vendor platform. Ciena’s power-efficiency benefits are positioning claims until comparable measured data are published.</p>

<h2 class="wp-block-heading">The next stage of optical networking</h2>

<p class="wp-block-paragraph">The trial follows several distinct advances already covered by BitcoinVersus.Tech. <a href="https://bitcoinversus.tech/2026/11/13/uniti-nokia-800g-ethernet-single-fiber-pair-trial-2026/">Uniti and Nokia tested an 800G client handoff over one fiber pair</a>; <a href="https://bitcoinversus.tech/2026/11/09/china-telecom-yofc-zte-hollow-core-fiber-1007km-64tbps-each-way/">China Telecom and partners tested 64 Tb/s per direction over hollow-core fiber</a>. Neither trial measures the same quantity as the distance reached by one coherent pluggable channel.</p>

<p class="wp-block-paragraph">For additional context, the site’s <a href="https://bitcoinversus.tech/2026/10/09/osfoec-007-coherent-optical-transmission-engineering-i-q-modulation-qpsk-qam-coherent-receivers-dsp-osnr-fec-and-reach/">coherent optical transmission engineering guide</a> covers modulation, digital signal processing and error correction, while an earlier <a href="https://bitcoinversus.tech/2026/11/05/bluebird-fiber-tera-core-400g-backbone-800g-roadmap/">400G backbone report</a> explains the route from established deployments toward 800G services. The Ciena–Internet2 test suggests compact coherent optics could reach farther into long-haul networking, with commercial viability still dependent on optical margins, interoperability and total operating cost.</p>

<p class="wp-block-paragraph"><strong>Sources:</strong> <a href="https://www.ciena.com/about/newsroom/press-releases/ciena-and-internet2-reach-industry-record-for-longest-terrestrial-800-gbs-coherent-pluggable-link">Ciena announcement, November 17, 2026</a>; <a href="https://internet2.edu/internet2-industry-members-connecting-innovation-and-collaboration-at-sc26/">Internet2 SC26 program</a>; <a href="https://sc26.supercomputing.org/scinet/network-research-exhibition/accepted-nre-demos/">SC26 research demonstrations</a>.</p>