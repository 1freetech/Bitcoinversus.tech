---
post_id: 37821
title: "Bandwidth-Delay Product Explained: Why a 100 Gbps Network Can Transfer Data Slowly"
date: "2026-11-29T19:36:21"
modified: "2026-11-29T19:36:21"
permalink: "https://bitcoinversus.tech/2026/11/29/bandwidth-delay-product-tcp-window-100gbps-rtt-network-throughput-explained/"
categories: [793675377]
featured_media: 37817
status: publish
public_body_sha256: "4c440bfcbcc3b41f1bce1a9beed018b5a58b9c5a95091aee091d6dcba614b0de"
---


<p class="wp-block-paragraph">A high-capacity network does not guarantee a high-speed application transfer. A sender must keep enough data in flight while acknowledgments return from the receiver. The bandwidth-delay product (BDP) quantifies the amount of outstanding data needed to utilize a path under idealized conditions. The concept becomes especially important when high-capacity connections span long distances, as illustrated by our <a href="https://bitcoinversus.tech/2026/11/18/ciena-internet2-800g-coherent-pluggable-2104km-sc26-2026/">coverage of an 800G optical transport demonstration across 2,104 km</a>. Optical line capacity and the throughput of an individual TCP connection remain separate measurements.</p>



<h2 class="wp-block-heading">Calculating the amount of data in flight</h2>



<p class="wp-block-paragraph">The IETF&#8217;s <a href="https://datatracker.ietf.org/doc/html/rfc6349">RFC 6349 TCP throughput testing framework</a> derives the BDP from the bottleneck bandwidth and round-trip time (RTT). With bandwidth expressed in bits per second and RTT expressed in seconds, the calculation returns bits. Dividing by eight converts the result to bytes. A 100 Gbps path with a 10 ms RTT therefore has a BDP of one billion bits, or 125 million bytes (125 decimal MB).</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="2400" height="1260" data-attachment-id="37819" data-permalink="https://bitcoinversus.tech/bdp-100gbps-rtt-smartchart/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/bdp-100gbps-rtt-smartchart.png?fit=2400%2C1260&amp;ssl=1" data-orig-size="2400,1260" data-comments-opened="1" data-image-title="Calculated bandwidth-delay product at 100 Gbps" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/bdp-100gbps-rtt-smartchart.png?fit=1024%2C538&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/bdp-100gbps-rtt-smartchart.png?resize=2400%2C1260&#038;ssl=1" alt="Calculated in-flight data for a 100 Gbps connection at five round-trip times" class="wp-image-37819" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/bdp-100gbps-rtt-smartchart.png?w=2400&amp;ssl=1 2400w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/bdp-100gbps-rtt-smartchart.png?resize=125%2C66&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/bdp-100gbps-rtt-smartchart.png?resize=300%2C158&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/bdp-100gbps-rtt-smartchart.png?resize=768%2C403&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/bdp-100gbps-rtt-smartchart.png?resize=1024%2C538&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/bdp-100gbps-rtt-smartchart.png?resize=1536%2C806&amp;ssl=1 1536w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/bdp-100gbps-rtt-smartchart.png?resize=2048%2C1075&amp;ssl=1 2048w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/bdp-100gbps-rtt-smartchart.png?resize=1200%2C630&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/bdp-100gbps-rtt-smartchart.png?resize=1320%2C693&amp;ssl=1 1320w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption">SmartChart: BDP = 100 × 10⁹ bits/s × RTT in seconds ÷ 8. Calculated examples, not measured network benchmarks. MB denotes 1,000,000 bytes.</figcaption></figure>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/vPCKWhXSAEo?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph"><em>Neso Academy explains the bandwidth-delay product. <a href="https://www.youtube.com/watch?v=vPCKWhXSAEo">Watch at source</a>.</em></p>



<h2 class="wp-block-heading">Why TCP window size matters</h2>



<p class="wp-block-paragraph">TCP flow control limits outstanding data according to the receiver&#8217;s advertised window. Congestion control imposes a separate sender-side limit based on network conditions. If the effective outstanding-data allowance is only one decimal megabyte on a path with a 10 ms RTT, the corresponding idealized window-limited rate is 800 Mbps. That calculation assumes the entire allowance can be transmitted and acknowledged once per RTT and ignores overhead, losses and other constraints. A larger nominal window does not guarantee that the congestion window grows to the same size.</p>



<p class="wp-block-paragraph">Modern TCP implementations can negotiate window scaling to overcome the original 16-bit receive-window field&#8217;s unscaled limit of 65,535 bytes. The <a href="https://www.rfc-editor.org/rfc/rfc7323">RFC 7323 TCP extensions</a> define window scaling and timestamps. Application behavior, operating-system socket buffers, CPU processing and congestion can nevertheless impose lower limits. Optical infrastructure such as the <a href="https://bitcoinversus.tech/2026/11/13/uniti-nokia-800g-ethernet-single-fiber-pair-trial-2026/">Uniti and Nokia 800G trial</a> supplies transport capacity, not a guarantee that a single application uses it all.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/kClw1Sm905w?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph"><em>IIT Madras educational lecture on network performance metrics, delay components and Little&#8217;s law. <a href="https://www.youtube.com/watch?v=kClw1Sm905w">Watch at source</a>.</em></p>



<h2 class="wp-block-heading">Diagnosing a slow high-capacity connection</h2>



<p class="wp-block-paragraph">Measure the baseline RTT and establish the bottleneck rate before interpreting TCP throughput. Compare the measured results with the expected window-limited rate, examine retransmissions and congestion indicators, and check whether the sender or receiver is CPU-limited. Verify the physical connection separately using the optical monitoring and error counters described in our <a href="https://bitcoinversus.tech/2026/11/19/osntc-044-800g-optical-dom-rx-power-fec-troubleshooting/">800G optics troubleshooting lesson</a>. A healthy optical signal does not eliminate a transport-layer bottleneck.</p>



<p class="wp-block-paragraph">Parallel connections may achieve greater aggregate throughput than one constrained connection, but they still share available network capacity. A multi-lane or channelized connection also requires correct port configuration, as discussed in our <a href="https://bitcoinversus.tech/2026/11/15/osntc-043-800g-breakout-port-channelization-2x400g-8x100g-verification/">800G breakout verification guide</a>. Excessive buffering can increase latency during congestion, so indiscriminately increasing every buffer is not a universal remedy. The engineering objective is to identify the limiting layer, measure performance against an explicit model and validate changes under representative traffic conditions.</p>



<p class="wp-block-paragraph"><em>Featured cover: original conceptual illustration of network endpoints and packets in flight.</em></p>



<p class="wp-block-paragraph"><em>BitcoinVersus.Tech Editor&#8217;s Note: We volunteer daily to ensure the credibility of the information on our platform is Verifiably True. If you would like to support our independent research, please scan the QR code below.</em></p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="BitcoinVersus.Tech original donation QR code" class="wp-image-24043" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption">Optional 5,000-satoshi contribution. Verify recipient and amount independently before sending.</figcaption></figure>



<p class="wp-block-paragraph"><em>BitcoinVersus.tech is not a financial advisor. The platform reports on financial subjects purely for informational purposes.</em></p>
