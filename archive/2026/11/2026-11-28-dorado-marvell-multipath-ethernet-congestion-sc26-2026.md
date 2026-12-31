---
title: "Dorado and Marvell Target AI Ethernet Congestion With Multipath Traffic Steering"
date: 2026-11-28
published: "2026-11-28T10:43:04"
modified: "2026-12-13T07:42:57"
wordpress_post_id: 36580
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/28/dorado-marvell-multipath-ethernet-congestion-sc26-2026/"
featured_media_id: 36576
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Dorado Software and Marvell outlined a different approach to congestion management at Supercomputing 2026 in Chicago: redirect traffic between independent Ethernet fabric planes when network conditions deteriorate. Dorado&#8217;s <a href="https://www.doradosoftware.com/about/news/sc26?hs_amp=true">November announcement</a> described a live demonstration scheduled for November 17–19 using its Cruz AI Fabric Controller, Marvell Teralynx 10 switching silicon and Keysight test equipment. Marvell independently listed multipath connectivity among its <a href="https://investor.marvell.com/news-events/press-releases/detail/1043/marvell-scales-connectivity-to-address-ai-infrastructures-next-bottleneck-at-supercomputing-2026">November 13 conference plans</a>. Neither announcement supplies measured recovery times or independently verified production performance.</p>

<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/M68T1C8ksLY?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Marvell and Keysight demonstrate Ethernet fabric testing in earlier 2026 footage; not a recording of the November demonstration. <a href="https://www.youtube.com/watch?v=M68T1C8ksLY">Original source</a>.</em></figcaption></figure>

<h2 class="wp-block-heading">Why available bandwidth is not enough</h2>

<p class="wp-block-paragraph">AI training workloads exchange data among large groups of accelerators. A slow transfer can delay a collective operation even when other network links have capacity available. Our coverage of <a href="https://bitcoinversus.tech/2026/11/22/aurcore-aes9000-64-port-800g-51-2tbps-sonic-switch-sc26-2026/">AurCore&#8217;s high-density Ethernet switch</a> illustrates the hardware side of the problem. Adding ports increases potential throughput, but congestion management determines how effectively applications can use the available paths.</p>

<p class="wp-block-paragraph">A fabric plane is a distinct network path or collection of switching resources. Multiple planes can provide alternate routes when traffic accumulates in queues or a link becomes unavailable. The controller must distinguish congestion from physical failures and avoid sending traffic toward another already saturated route. Dorado describes Cruz as observing path timing and dynamically redirecting traffic. Keysight instrumentation was included to observe network performance during the planned demonstration.</p>

<h2 class="wp-block-heading">A control problem as much as a silicon problem</h2>

<p class="wp-block-paragraph">Traffic steering introduces a feedback loop. Measurements inform a routing decision, which changes traffic distribution and consequently produces new measurements. If the controller reacts too aggressively to short bursts, it may oscillate between paths. If it reacts too slowly, application performance can deteriorate before the alternate path is selected. Effective implementations need appropriate observation windows, stable decision rules and safeguards against excessive reconfiguration.</p>

<p class="wp-block-paragraph">Testing should include packet loss, latency distributions, recovery behavior and application completion time rather than peak bandwidth alone. Our earlier coverage of <a href="https://bitcoinversus.tech/2026/10/12/keysight-1-6t-ethernet-link-layer-retry-ocp-2026/">Ethernet link-layer retry testing</a> examines a related layer of network reliability. Link-level recovery and fabric-wide traffic steering address different failure mechanisms and can complement one another.</p>

<p><span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/OqmS6GvT5BE?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span></p>

<p class="wp-block-paragraph"><em>Marvell introduces its Teralynx T100 switch architecture in earlier footage; T100 is distinct from the Teralynx 10 used in the announced congestion demonstration. <a href="https://www.youtube.com/watch?v=OqmS6GvT5BE">Watch directly.</a></em></p>

<h2 class="wp-block-heading">From conference demonstrations to production networks</h2>

<p class="wp-block-paragraph">Marvell&#8217;s broader conference program included its newer <a href="https://bitcoinversus.tech/2026/10/01/marvell-teralynx-t100-live-102-4-tbps-ai-ethernet/">Teralynx T100 switch architecture</a> and optical memory connectivity. Its partnership with Penguin Solutions on <a href="https://bitcoinversus.tech/2026/11/20/penguin-marvell-16tb-photonic-shared-memory-gpu-sc26-2026/">shared GPU memory infrastructure</a> further illustrates why fabric performance is becoming important beyond traditional server networking.</p>

<p class="wp-block-paragraph">Marvell&#8217;s <a href="https://videos.marvell.com/watch/zJpQkNckBNtqq2iJ6up7RR">November 24 SC26 highlights</a> confirms its conference presence, but does not establish the specific congestion test results. A meaningful production evaluation would publish workload characteristics, congestion injection conditions, before-and-after latency distributions, path independence and application throughput. The engineering opportunity is to reduce the time accelerators spend waiting for data, not merely to increase the nominal bandwidth of individual switches.</p>

<p class="wp-block-paragraph">Featured image: earlier Marvell and Keysight video thumbnail, used for editorial context.</p>

<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>

<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="300" height="266" data-attachment-id="24593" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5000 sat donation QR" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&#038;ssl=1" alt="BitcoinVersus.Tech voluntary donation QR code supporting independent technical research" class="wp-image-24593" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 300px) 100vw, 300px" /></figure>
