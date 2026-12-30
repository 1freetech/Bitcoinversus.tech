---
title: "Waseda Demonstrates 180 Gb/s Optical Transmitter Without an Isolator"
date: 2026-11-16
published: "2026-11-16T07:30:15"
modified: "2026-11-16T08:29:45"
wordpress_post_id: 32993
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/16/waseda-180gbps-isolator-free-silicon-photonics-lithium-niobate-transmitter-2026/"
featured_media_id: 33042
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Waseda University researchers have demonstrated an optical transmitter capable of sending data at <strong>180 Gbit/s</strong> without a conventional optical isolator. The team combined a tunable silicon-photonics laser with a thin-film lithium-niobate modulator and reported a tuning span of approximately <strong>67 nanometers</strong>. Waseda publicized the findings in English on November 4, 2026, following an October 7 paper in the <em>Journal of Lightwave Technology</em>. The result is a laboratory demonstration, not a qualified commercial data-center module.</p>


<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/kS8r7UcexJU?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>


<p class="wp-block-paragraph"><em>NVIDIA’s official March 18, 2025 overview of co-packaged optical switches. Authentic industry background on photonic networking; NVIDIA hardware is unrelated to Waseda’s experimental transmitter. Credit: NVIDIA / YouTube.</em></p>



<h2 class="wp-block-heading">Why a tiny reflection can disrupt a laser</h2>



<p class="wp-block-paragraph">An optical transmitter converts electrical information into modulated light for transmission through fiber. A laser supplies the carrier, while a modulator changes a property of the beam to encode information. Optical isolators normally prevent reflected light from travelling backward into the laser cavity. Without protection, reflections from downstream components can introduce phase noise, unwanted modes or unstable output.</p>



<p class="wp-block-paragraph">Removing an isolator could simplify assembly and reduce component count, especially as engineers integrate photonic functions onto compact packages. Readers unfamiliar with pluggable data-center optics can consult BitcoinVersus.Tech’s <a href="https://bitcoinversus.tech/2026/11/01/optical-transceivers-complete-guide-sfp-qsfp-fiber-links-800g/">guide to SFP, QSFP and 800G transceivers</a>. Waseda has not reported a packaged transceiver with an Ethernet interface or established fleet reliability.</p>



<h2 class="wp-block-heading">Two optical platforms, one coordinated response</h2>



<p class="wp-block-paragraph">The design joins a semiconductor gain chip to a silicon-photonics external cavity with two silicon-nitride ring resonators. Together, the rings form a <strong>Vernier wavelength filter</strong>. The thin-film lithium-niobate section contains an asymmetric Mach–Zehnder interferometer and an electro-optic modulator. Researchers coordinated the spectral response of the filter and interferometer so returning light becomes less disruptive to laser oscillation.</p>



<p class="wp-block-paragraph">Laboratory measurements showed stable single-mode operation across the wavelength span without an optical isolator or active laser-temperature control. Waseda’s Japanese-language research announcement additionally reports an approximately <strong>0.6 V modulator drive</strong> at 180 Gbit/s, with an open eye pattern and without digital signal-processing waveform compensation. A drive-voltage measurement is not the transmitter’s total power consumption, and an open eye pattern does not alone establish production-grade bit-error performance.</p>


<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/jRQQHQZijNM?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>


<p class="wp-block-paragraph"><em>NVIDIA’s official August 26, 2025 demonstration of a Quantum-X Photonics co-packaged switch with GB300 racks and OSFP optical modules. Separate production-oriented networking technology, not the Waseda device. Credit: NVIDIA / YouTube.</em></p>



<h2 class="wp-block-heading">What 180 Gbit/s means for data centers</h2>



<p class="wp-block-paragraph">At the stated modulation rate, 180 billion bits per second correspond to an ideal <strong>22.5 GB/s</strong> before any framing, coding or system overhead. The laboratory result does not establish 180 Gbit/s of application throughput. A tunable laser could eventually support wavelength-division multiplexing, where multiple optical carriers share a fiber, but researchers have not demonstrated an integrated multi-wavelength production link here.</p>



<p class="wp-block-paragraph">The distinction matters when comparing different achievements. BitcoinVersus.Tech recently covered a <a href="https://bitcoinversus.tech/2026/11/08/silicon-photonics-81-92-tbps-256-wavelengths-4400km-research-2026/">256-wavelength, 81.92 Tb/s transmission experiment</a>; its aggregated multi-channel rate cannot be equated with Waseda’s single-transmitter modulation test. Similarly, <a href="https://bitcoinversus.tech/2026/11/15/scalefibre-1-6t-osfp224-19w-optics-npo-2026/">ScaleFibre’s 1.6T OSFP announcement</a> describes a different product class and readiness stage.</p>



<h2 class="wp-block-heading">What must happen before deployment</h2>



<p class="wp-block-paragraph">Packaging, thermal cycling, coupling losses, manufacturability and optical-feedback tolerance under real network conditions still require validation. Operators would also need measured energy per transmitted bit, error-rate performance with practical receivers, compatibility with standardized signaling and service-life data. Published research does not demonstrate all of those requirements or a customer deployment.</p>



<p class="wp-block-paragraph">The effort nevertheless addresses an important packaging bottleneck: reducing the number of discrete parts while preserving laser stability. Other photonics advances, including <a href="https://bitcoinversus.tech/2026/11/11/xanadu-hyperlight-7mdb-optical-switch-loss-2026/">lower-loss integrated optical switches</a>, target different limitations of future optical systems. Waseda’s result advances one transmitter architecture; commercial cost, scaling and field reliability remain open questions.</p>



<h2 class="wp-block-heading">Primary sources and verification</h2>



<p class="wp-block-paragraph"><em><strong>Primary documentation:</strong> <a href="https://www.waseda.jp/top/en/news/90021">Waseda University’s November 4, 2026 English release</a>; <a href="https://www.waseda.jp/inst/research/news/86287">Waseda’s Japanese technical announcement</a>; <a href="https://doi.org/10.1109/JLT.2026.3741545">Kita and colleagues, Journal of Lightwave Technology, October 7, 2026</a>. Experimental figures originate with the researchers. Independent replication and production qualification were not performed by BitcoinVersus.Tech.</em></p>



<p class="wp-block-paragraph"><em><strong>Editor’s Note:</strong> The 180 Gbit/s figure is a lab demonstration, not an Ethernet product benchmark. The approximately 0.6 V value describes the modulator drive rather than whole-device power. The original 1200 × 630 photorealistic cover portrays a fictional engineer and laboratory, not Waseda personnel or equipment. Both video recordings are genuine NVIDIA footage illustrating related photonic networking hardware, not Waseda’s experiment. The source image from Waseda has not been republished because its stated restrictions prohibit reuse without permission. Live playback across mobile browsers has not been independently verified.</em></p>



<h2 class="wp-block-heading">Support BitcoinVersus.Tech</h2>



<p class="wp-block-paragraph"><em>BitcoinVersus.Tech is volunteer-run. An optional 5,000-satoshi donation supports independent technology research. Scan the original QR from another screen using a compatible Bitcoin wallet. On a phone, save the QR image and import it into a wallet that supports scanning saved pictures. Verify recipient and amount before sending.</em></p>



<figure class="wp-block-image size-full" style="max-width:260px;margin:1.25rem auto"><img data-recalc-dims="1" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="Original BitcoinVersus.Tech donation QR for an optional 5,000-satoshi payment." class="wp-image-24043" loading="lazy" style="width:100%;height:auto" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Original optional 5,000-satoshi QR. Confirm the payment destination and amount.</em></figcaption></figure>



<p class="wp-block-paragraph"><em>Verify recipient <strong>3C9o19EH5HSiwEPyCTmEKzxhNCbo2X6TTb</strong> and <strong>5,000 satoshis</strong> before approval. Bitcoin payments are generally irreversible. Contributions are entirely voluntary; editorial conclusions are independent. Reporting is educational and informational, not financial advice or certification of engineering performance.</em></p>
