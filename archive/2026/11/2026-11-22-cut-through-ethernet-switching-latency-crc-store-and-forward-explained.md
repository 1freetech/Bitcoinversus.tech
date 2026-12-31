---
title: "Cut-Through Ethernet Switching: Why Some Switches Forward Packets Before Checking Them"
date: 2026-11-22
published: "2026-11-22T21:22:32"
modified: "2026-11-22T21:22:32"
wordpress_post_id: 34990
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/22/cut-through-ethernet-switching-latency-crc-store-and-forward-explained/"
featured_media_id: 34987
archive_source: signed-out WordPress REST rendered content
---
<p class="wp-block-paragraph"><strong>Cut-through switching</strong> is an Ethernet forwarding technique in which a network switch begins sending a frame through an output port <em>before the entire frame has arrived</em> at its input. Its principal advantage is reduced per-hop latency. The alternative, <strong>store-and-forward</strong>, receives and checks the complete frame first. Both approaches are used in modern switch architectures; neither guarantees fast application response under congestion.</p>

<figure class="wp-block-table"><table class="has-fixed-layout"><tbody><tr><th>Technology</th><td>Cut-through Ethernet switching</td></tr><tr><th>Primary layer</th><td>Ethernet data-link forwarding</td></tr><tr><th>Mechanism</th><td>Start egress transmission before complete ingress reception</td></tr><tr><th>Benefit</th><td>Reduced per-hop forwarding delay in supported conditions</td></tr><tr><th>Tradeoff</th><td>Cannot prevalidate the entire frame check sequence</td></tr><tr><th>Typical uses</th><td>High-performance computing, low-latency trading, data-center fabrics</td></tr></tbody></table><figcaption class="wp-element-caption">Reference definition. Actual forwarding behavior depends on chipset, configuration, port speeds and congestion.</figcaption></figure>

<h2 class="wp-block-heading">How cut-through switching works</h2>

<p class="wp-block-paragraph">An Ethernet frame begins with header fields including destination and source MAC addresses. Once a switch has enough information to select an eligible destination port, a cut-through data plane can start transmitting incoming bytes while later bytes are still arriving. The forwarding pipeline may also inspect VLAN tags and apply other hardware rules before making the decision. <a href="https://www.cisco.com/c/en/us/td/docs/dcn/nx-os/nexus9000/105x/configuration/layer-2-switching/cisco-nexus-9000-series-nx-os-layer-2-switching-configuration-guide-105x/m-configuring-switching-modes.html">Cisco&#8217;s Nexus documentation</a> explains the mode and its configuration constraints.</p>

<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/An0dA9gcu9g?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>

<p class="wp-block-paragraph"><em>Video: Reticux Engineering&#8217;s independent walkthrough compares forwarding modes, frame validation and latency. <a href="https://www.youtube.com/watch?v=An0dA9gcu9g">View on YouTube</a>.</em></p>

<h2 class="wp-block-heading">Store-and-forward compared</h2>

<figure class="wp-block-table"><table class="has-fixed-layout"><thead><tr><th>Method</th><th>Earliest forwarding point</th><th>Ingress FCS checked before egress?</th></tr></thead><tbody><tr><td>Store-and-forward</td><td>After complete frame received</td><td>Yes</td></tr><tr><td>Cut-through</td><td>After required header processing</td><td>No</td></tr><tr><td>Fragment-free (historical variant)</td><td>After first 64 bytes</td><td>No full-frame check</td></tr></tbody></table><figcaption class="wp-element-caption">Source: Cisco Networking Academy and Nexus switching-mode documentation; behavior varies by platform.</figcaption></figure>

<p class="wp-block-paragraph">Store-and-forward equipment waits until the frame-check sequence (FCS) arrives, verifies its cyclic redundancy check (CRC), and normally discards corrupted frames before they leave the port. Cut-through equipment cannot know whether the entire frame is valid when egress transmission begins. On supported Cisco Nexus hardware, a later CRC failure can cause <strong>CRC stomping</strong>, deliberately marking the already-forwarded frame invalid so downstream receivers discard it. Cut-through does not make corrupted frames trustworthy. <a href="https://www.arista.com/en/um-eos/eos-data-transfer">Arista EOS documentation</a> also describes both methods.</p>

<h2 class="wp-block-heading">Calculating the latency difference</h2>

<p class="wp-block-paragraph">A frame&#8217;s ideal serialization time is <strong>t = 8L/R</strong>, where L is length in bytes and R is line rate in bits per second. For a hypothetical 1,500-byte frame on a <strong>10 Gb/s</strong> Ethernet link, t = 12,000 ÷ 10,000,000,000 = <strong>1.2 microseconds</strong>. At <strong>100 Gb/s</strong>, the same calculation yields <strong>120 nanoseconds</strong>. These figures exclude preamble, interframe gap, physical-layer coding, processing and congestion. They represent frame serialization, <em>not</em> measured switch latency or guaranteed cut-through savings.</p>

<p class="wp-block-paragraph">The improvement is clearest when ingress and egress speeds are compatible and output queues are available. A slower output link may require buffering because bytes cannot depart as quickly as they arrive. Even a nominally cut-through device can incur store-and-forward-like delays under speed conversion, congestion or particular feature settings.</p>

<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/wjWjGnkb3Cw?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>

<p class="wp-block-paragraph"><em>Video: Network Direction&#8217;s educational video reviews Ethernet switching, MAC address learning and forwarding fundamentals. <a href="https://www.youtube.com/watch?v=wjWjGnkb3Cw">View on YouTube</a>.</em></p>

<h2 class="wp-block-heading">Where engineers use it</h2>

<p class="wp-block-paragraph">Low-latency financial systems, high-performance computing and tightly coupled servers can benefit from reduced switching delay. Arista&#8217;s <a href="https://www.arista.com/en/products/7150-series-network-switch-datasheet">7150 series product information</a> historically advertised <strong>350-nanosecond port-to-port latency</strong> for its dedicated low-latency switch family. That is a manufacturer product claim, not a benchmark of all cut-through switches; the 7150S family is now end-of-sale.</p>

<p class="wp-block-paragraph">Cut-through designs still require traffic engineering. Queues, congestion signals and loss recovery remain important, as covered in our <a href="https://bitcoinversus.tech/2026/11/20/osntc-045-rocev2-congestion-pfc-ecn-dcqcn-troubleshooting/">RoCEv2 congestion explainer</a>. For physical-layer diagnosis, see <a href="https://bitcoinversus.tech/2026/11/19/osntc-044-800g-optical-dom-rx-power-fec-troubleshooting/">800G optics and FEC troubleshooting</a>. Port-speed compatibility appears in our <a href="https://bitcoinversus.tech/2026/11/15/osntc-043-800g-breakout-port-channelization-2x400g-8x100g-verification/">800G breakout guide</a>, while <a href="https://bitcoinversus.tech/2026/11/22/aurcore-aes9000-64-port-800g-51-2tbps-sonic-switch-sc26-2026/">51.2 Tb/s AI-switch coverage</a> illustrates newer switching hardware.</p>

<h2 class="wp-block-heading">Limits and verification</h2>

<p class="wp-block-paragraph">A switch&#8217;s feature list alone cannot establish end-to-end performance. Engineers should measure ingress-to-egress delay across multiple frame lengths and offered loads, inspect CRC and discard counters, and verify actual switching mode in vendor CLI telemetry. The decisive outcome is application latency at a documented loss rate, not the smallest isolated port-to-port number.</p>

<h2 class="wp-block-heading">Primary references</h2>

<ul class="wp-block-list"><li><a href="https://www.cisco.com/c/en/us/td/docs/dcn/nx-os/nexus9000/105x/configuration/layer-2-switching/cisco-nexus-9000-series-nx-os-layer-2-switching-configuration-guide-105x/m-configuring-switching-modes.html">Cisco: Nexus 9000 Switching Modes, NX-OS 10.5</a>.</li><li><a href="https://www.arista.com/en/um-eos/eos-data-transfer">Arista: EOS Data Transfer and forwarding modes</a>.</li><li><a href="https://www.ciscopress.com/articles/article.asp?p=3089352&amp;seqNum=7">Cisco Press: Ethernet switching methods</a>.</li><li><a href="https://www.arista.com/en/products/7150-series-network-switch-datasheet">Arista: 7150 Series low-latency switch specifications</a>.</li></ul>

<hr class="wp-block-separator has-alpha-channel-opacity" />

<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>

<figure class="wp-block-image size-medium is-resized"><img data-recalc-dims="1" loading="lazy" decoding="async" width="300" height="266" data-attachment-id="24593" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5000 sat donation QR" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&#038;ssl=1" alt="BitcoinVersus.tech research support QR" class="wp-image-24593" style="width:180px" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 300px) 100vw, 300px" /></figure>