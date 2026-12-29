---
title: "What Is NUMA? Why Linux Servers Run Slower When Memory Is on the Wrong Node"
date: 2026-11-01
published: "2026-11-01T19:04:33"
modified: "2026-11-03T16:07:19"
wordpress_post_id: 28410
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/01/what-is-numa-linux-server-memory-locality-cpu-node-numactl-explained/"
featured_media_id: 28399
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">A Linux server can have ample RAM and powerful processors yet run slowly because its threads are accessing memory attached to a distant processor group. The reason is <strong>non-uniform memory access (NUMA)</strong>: memory latency and available bandwidth depend partly on which processor and memory node handle a request. Understanding the layout matters for databases, virtualization, AI inference and high-throughput infrastructure.</p>



<p class="wp-block-paragraph">In a typical two-socket server, each processor has nearby memory channels. Access to local RAM can be faster than reaching RAM through the processor interconnect. But <a href="https://ubuntu.com/server/docs/explanation/performance/perf-tune-affinity-numa/">Ubuntu’s server documentation</a> cautions that NUMA nodes do not always correspond one-to-one with CPU sockets; one socket can expose multiple nodes.</p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1280" height="794" data-attachment-id="28398" data-permalink="https://bitcoinversus.tech/public-domain-numa-two-node-memory-architecture-moop2000/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/public-domain-numa-two-node-memory-architecture-moop2000.png?fit=1280%2C794&amp;ssl=1" data-orig-size="1280,794" data-comments-opened="1" data-image-title="NUMA Shared-Memory Two-Node Architecture — Moop2000 Public Domain" data-image-description="" data-image-caption="&lt;p&gt;NUMA architecture diagram by Moop2000, public domain, via Wikimedia Commons. Schematic; topology varies by hardware.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/public-domain-numa-two-node-memory-architecture-moop2000.png?fit=1024%2C635&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/public-domain-numa-two-node-memory-architecture-moop2000.png?resize=1280%2C794&#038;ssl=1" alt="Public-domain schematic with two groups of CPU processors, each connected to local memory and joined by an inter-node network" class="wp-image-28398" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/public-domain-numa-two-node-memory-architecture-moop2000.png?w=1280&amp;ssl=1 1280w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/public-domain-numa-two-node-memory-architecture-moop2000.png?resize=125%2C78&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/public-domain-numa-two-node-memory-architecture-moop2000.png?resize=300%2C186&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/public-domain-numa-two-node-memory-architecture-moop2000.png?resize=768%2C476&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/public-domain-numa-two-node-memory-architecture-moop2000.png?resize=1024%2C635&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/public-domain-numa-two-node-memory-architecture-moop2000.png?resize=1200%2C744&amp;ssl=1 1200w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>One possible NUMA memory architecture. Diagram by <a href="https://commons.wikimedia.org/wiki/File:NUMA.svg">Moop2000, public domain</a>. Real servers may have several nodes per socket.</em></figcaption></figure>



<h2 class="wp-block-heading">Local RAM Versus Remote RAM</h2>



<p class="wp-block-paragraph">Imagine a database worker executing on NUMA node 0 while repeatedly reading pages allocated on node 1. Those memory accesses must travel beyond node 0’s local memory path, potentially raising latency. The operating system can move tasks or memory pages, although migration itself has overhead. This is different from a <a href="https://bitcoinversus.tech/2026/10/07/computing-what-is-cpu-cache-l1-l2-l3-memory/">CPU cache miss</a> or a storage-backed <a href="https://bitcoinversus.tech/2026/10/08/it-what-is-virtual-memory-ram-pagefile-swap-page-faults/">virtual-memory page fault</a>.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/YXYw8I8ZVYw?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>


<p class="wp-block-paragraph"><em>Red Hat Developer’s official introduction to NUMA programming, originally produced for RHEL 6. The hardware examples are historical; the core locality concepts remain useful.</em></p>



<h2 class="wp-block-heading">How to Inspect Linux NUMA Topology</h2>



<p class="wp-block-paragraph">Start with <code>lscpu -e=CPU,NODE,SOCKET,CORE</code> to map logical CPUs, then <code>numactl --hardware</code> to inspect node memory and relative distances. Check <code>numastat -p PID</code> for process placement when supported. The <a href="https://docs.kernel.org/admin-guide/mm/numa_memory_policy.html">Linux kernel</a> documents local, preferred, bound and interleaved allocation policies.</p>



<p class="wp-block-paragraph">For an isolated test, <code>numactl --cpunodebind=0 --membind=0 ./application</code> constrains CPUs and memory to node 0. <strong>Do not blindly apply that command in production:</strong> strict memory binding can fail allocations when the chosen node lacks sufficient capacity. Compare throughput and tail latency before and after; <a href="https://bitcoinversus.tech/2026/10/09/what-is-linux-page-cache-ram-file-access/">page-cache behavior</a> and concurrent jobs can obscure the results.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/I89_3Cq7oiY?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>


<p class="wp-block-paragraph"><em>Red Hat engineers Don Zickus and Joe Mario discuss verifying NUMA placement and application performance in a historical technical presentation. It is instruction, not a current performance benchmark.</em></p>



<p class="wp-block-paragraph">NUMA affinity becomes especially relevant when many-core servers run sensitive workloads alongside <a href="https://bitcoinversus.tech/2026/10/08/it-what-is-dma-direct-memory-access-cpu-ram-pcie/">PCIe DMA devices</a> or multiple virtual machines. The right configuration is not always to pin everything: cross-node load balancing can outperform rigid placement when one node is overloaded. The operational rule is simple—<strong>measure locality, capacity and latency before changing policy</strong>.</p>



<h2 class="wp-block-heading">BitcoinVersus.Tech</h2>



<p class="wp-block-paragraph"><em><strong>BitcoinVersus.Tech Editor&#8217;s Note:</strong> We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support our work and help further secure the integrity of our research initiatives, please scan the QR code below to donate 5,000 sats. For best results, scan the QR code from a laptop or larger screen.</em></p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="Original BitcoinVersus.Tech donation QR code requesting 5,000 satoshis" class="wp-image-24043" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Original BitcoinVersus.Tech 5,000-sat donation QR.</em></figcaption></figure>



<p class="wp-block-paragraph"><em>Bitcoin address: <strong>3C9o19EH5HSiwEPyCTmEKzxhNCbo2X6TTb</strong>. On a phone, open the QR image on another screen or copy and verify the address in your wallet before sending.</em></p>



<p class="wp-block-paragraph"><em>BitcoinVersus.tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</em></p>
