---
title: "16-Channel Photonic Chip Targets 3.2 Tbps on One Wafer"
date: 2026-11-21
published: "2026-11-21T20:03:29"
modified: "2026-11-21T20:03:29"
wordpress_post_id: 34489
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/21/pzt-photonic-chip-16-channel-3-2tbps-wafer-nature-2026/"
featured_media_id: 34487
archive_source: signed-out WordPress REST rendered content
---
<p class="wp-block-paragraph"><a href="https://www.nature.com/articles/s41467-026-79721-0">Researchers reported on November 20, 2026</a>, a photonic chip platform capable of sending information across 16 parallel wavelengths at rates associated with 3.2-terabit-per-second optical links. Published in <em>Nature Communications</em>, the laboratory study demonstrates how engineered ferroelectric films can convert electrical data into rapidly varying optical signals. The achievement is a materials-and-integration milestone, not the announcement of a shipping data-center transceiver.</p>

<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/MTXfBKE3RuI?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Background: Professor Tetsuya Kawanishi explains electro-optic modulation and Mach–Zehnder devices in an IEICE webinar from 2023. The video predates the new study.</figcaption></figure>

<h2 class="wp-block-heading">How an electrical signal becomes light</h2>

<p class="wp-block-paragraph">The researchers built photonic integrated circuits using lead zirconate titanate, abbreviated <strong>PZT</strong>, deposited on silicon-dioxide-coated silicon wafers measuring eight inches across. PZT is ferroelectric: its microscopic electric polarization can be aligned. An applied electric field changes how light propagates through the material via the <strong>Pockels effect</strong>, allowing electrical signals to control optical phase.</p>

<p class="wp-block-paragraph">A Mach–Zehnder modulator divides light between two paths, changes their relative phase, then recombines them. The resulting interference creates a data-bearing optical signal. Before modulation, the team electrically aligned PZT&#8217;s ferroelectric domains. Their paper specifies a poling field of <strong>26 volts per micrometer for 45 minutes</strong>. Domain engineering produced useful modulation behavior without forcing every component to follow one crystallographic direction.</p>

<p class="wp-block-paragraph">Manufacturing mattered as much as device speed. The group combined chemical-solution deposition and magnetron sputtering with deep-ultraviolet stepper lithography. Measured propagation loss reached <strong>1.1 dB per centimeter at 1,550 nm</strong> and <strong>1.6 dB per centimeter at 1,310 nm</strong>. Lower propagation loss helps preserve light across the paths and routing structures needed for a complex transmitter.</p>

<h2 class="wp-block-heading">What 224 Gb/s actually measures</h2>

<p class="wp-block-paragraph">The modulator tests reached <strong>224 gigabits per second</strong> using four-level pulse-amplitude modulation, known as PAM4. The arithmetic is straightforward: <strong>112 billion symbols per second × two bits per symbol = 224 Gb/s</strong> before accounting for coding overhead. Reported bit-error rates were below the study&#8217;s stated forward-error-correction thresholds; the threshold depended on the wavelength band.</p>

<p class="wp-block-paragraph">The researchers also measured electro-optic frequency response through <strong>70 GHz</strong>, the test limit, and reported a voltage–length product as low as <strong>1.19 V·cm</strong> at 1,310 nm. That product summarizes modulator drive efficiency and device length; it does <em>not</em> independently establish total electrical power consumption or joules per transmitted bit.</p>

<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/iqP3I0kt7u8?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Engineering background: a 2026 tutorial walks through photonic-modulator design and simulation, including Mach–Zehnder models. Not footage of the PZT experiment.</figcaption></figure>

<h2 class="wp-block-heading">Why sixteen wavelengths matter</h2>

<p class="wp-block-paragraph">A wavelength-division multiplexing transmitter combines many optical carriers into one transmission system. The PZT circuit paired sixteen Mach–Zehnder modulators with an integrated arrayed-waveguide grating at <strong>200-GHz wavelength spacing</strong>. The researchers reported PAM4 eye diagrams across all sixteen channels at 224 Gb/s per channel.</p>

<p class="wp-block-paragraph">Multiplying sixteen by 224 yields <strong>3,584 Gb/s, or 3.584 Tb/s of aggregate raw line rate</strong>. The authors describe the device as <strong>3.2-Tb/s-class</strong>; neither number should be mistaken for guaranteed user-data throughput after coding, packaging, and complete-link overhead. The <a href="https://www.nature.com/articles/s41467-026-79721-0">published paper and its original Figure 5</a> show the integrated layout and channel measurements.</p>

<h2 class="wp-block-heading">The challenge between laboratory and rack</h2>

<p class="wp-block-paragraph">The finding joins a larger race to move data with less electrical overhead. BitcoinVersus.Tech previously examined a <a href="https://bitcoinversus.tech/2026/11/16/waseda-180gbps-isolator-free-silicon-photonics-lithium-niobate-transmitter-2026/">180-Gb/s integrated optical transmitter</a>, a <a href="https://bitcoinversus.tech/2026/11/08/silicon-photonics-81-92-tbps-256-wavelengths-4400km-research-2026/">256-wavelength optical transmission experiment</a>, the engineering tradeoffs between <a href="https://bitcoinversus.tech/2026/11/08/800g-vs-1-6t-ai-optics-eight-lane-comparison-2026/">800G and 1.6T optics</a>, and <a href="https://bitcoinversus.tech/2026/10/02/jedec-sets-first-reliability-standard-for-silicon-photonics-in-ai-networks/">photonics reliability standards</a>. Those related developments illustrate why capacity, error rates, device losses, and manufacturing reproducibility must be evaluated together.</p>

<p class="wp-block-paragraph">Important questions remain: power per bit at complete-system level, laser and driver consumption, coupling loss, thermal endurance, packaging yield, fabrication cost, and long-term field reliability. The reported tests offer strong laboratory evidence for PZT as an integrated photonics platform. Commercial deployment will require measurements beyond a research wafer.</p>

<p class="has-small-font-size wp-block-paragraph"><em>Primary source: <a href="https://doi.org/10.1038/s41467-026-79721-0">Guan et al., Nature Communications, published November 20, 2026</a>. Video embeds are background education, not recordings of the study. Editorial cover is an illustration.</em></p>

<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>

<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="300" height="266" data-attachment-id="24593" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5000 sat donation QR" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&#038;ssl=1" alt="BitcoinVersus.Tech donation QR code" class="wp-image-24593" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 300px) 100vw, 300px" /></figure>