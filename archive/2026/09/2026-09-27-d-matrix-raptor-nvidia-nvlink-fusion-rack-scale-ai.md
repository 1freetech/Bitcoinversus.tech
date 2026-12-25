---
post_id: 19005
title: "d-Matrix Raptor Joins NVIDIA NVLink Fusion for Rack-Scale AI"
published: "2026-09-27T02:53:09"
modified: "2026-09-27T12:08:03"
canonical_url: "https://bitcoinversus.tech/2026/09/27/d-matrix-raptor-nvidia-nvlink-fusion-rack-scale-ai/"
status: publish
categories: [12374,5177360,5812,284207,6,27318186]
featured_media: 19006
---

<p><strong>d-Matrix is bringing its next-generation Raptor inference XPUs into NVIDIA&#8217;s MGX rack-scale ecosystem through NVLink Fusion, giving the startup a path to deploy specialized AI inference silicon alongside NVIDIA Vera Rubin infrastructure.</strong></p>
<p>In <a href="https://www.d-matrix.ai/announcements/d-matrix-rackscale-nvidia/">a new infrastructure collaboration</a>, the company said Raptor will connect to NVIDIA NVLink scale-up networking while using the broader MGX platform, including Vera CPUs, BlueField-4 DPUs, ConnectX-9 SuperNICs and Spectrum-X Ethernet.</p>
<h2>Raptor targets the memory bottleneck in AI inference</h2>
<p>Training large AI models is compute intensive, but generating tokens for chatbots, coding assistants and voice agents can become heavily constrained by memory bandwidth. d-Matrix is designing Raptor around stacked 3D DRAM, placing DRAM memory and SRAM compute in a two-layer package.</p>
<p>The approach follows the same broader shift toward specialized inference hardware covered in BitcoinVersus.tech&#8217;s <a href="https://bitcoinversus.tech/2026/09/27/astera-labs-leo-x-series-ai-memory-cxl-3-2/">Astera Labs Leo memory-controller expansion</a> and <a href="https://bitcoinversus.tech/2026/09/27/axelera-europa-629-tops-45w-enterprise-ai/">Axelera Europa accelerator launch</a>.</p>
<h2>144 Raptor accelerators and 2.3 TB of memory per rack</h2>
<p>A <a href="https://www.d-matrix.ai/frontier-class-ultra-low-latency-rack-scale-inference-with-raptor-xpus-and-nvlink-fusion/">technical follow-up</a> published September 17 provides considerably more detail. A rack is designed around 18 accelerator trays and nine scale-up switch trays. Each accelerator tray contains two boards with four Raptor R4 accelerators per board, producing <strong>144 Raptor accelerators per rack</strong>.</p>
<p>d-Matrix says each tray provides 128 GB of 3D DRAM, producing roughly <strong>2.3 TB of memory across a rack</strong>. The company also specifies aggregate memory bandwidth of <strong>7.2 PB/s</strong>. These are vendor specifications for the planned architecture, rather than independent production benchmarks.</p>
<p>The rack-scale design complements the dense GPU infrastructure discussed in BitcoinVersus.tech reporting on <a href="https://bitcoinversus.tech/2026/09/27/giga-computing-700kw-gaifa-ai-factory-gb300-nvl72/">Giga Computing&#8217;s 700 kW AI factory</a>, <a href="https://bitcoinversus.tech/2026/09/27/qualcomm-aws-custom-ai-silicon-1-6t-optics/">Qualcomm and AWS custom AI silicon</a> and <a href="https://bitcoinversus.tech/2026/09/27/onsemi-embeds-power-devices-into-silicon-for-denser-ai-racks/">onsemi&#8217;s denser AI-rack power technology</a>.</p>
<h2>NVIDIA supplies the rack-scale foundation</h2>
<p><a href="https://blogs.nvidia.com/blog/d-matrix-nvlink-fusion/">NVIDIA independently describes</a> the partnership as a way for d-Matrix to connect custom inference silicon to a mature rack architecture, networking stack, power and cooling ecosystem and supply chain rather than building every surrounding system itself.</p>
<p>The architecture can also split inference work between processor types. NVIDIA GPUs can perform compute-heavy prefill work while Raptor handles latency-sensitive decode operations. That heterogeneous approach is intended to improve utilization by matching each phase of an inference workload with specialized hardware.</p>
<p>In <a href="https://twitter.com/dMatrix_AI">its public social coverage</a>, the brand has been highlighting the NVIDIA NVLink Fusion collaboration and Raptor&#8217;s role in heterogeneous AI inference during AI Infra Summit 2026.</p>
<h2>Up to 57.6 Tb/s of scale-out bandwidth per rack</h2>
<p>The planned accelerator trays include four NVIDIA ConnectX-9 NICs per tray. d-Matrix specifies 3.2 Tb/s of scale-out bandwidth per tray, or as much as <strong>57.6 Tb/s per rack</strong>. The roadmap also calls for scaling NVLink across four Raptor racks, totaling 576 accelerators.</p>
<p>Those numbers illustrate why networking has become inseparable from accelerator design. Large AI systems increasingly depend on Ethernet, scale-up fabrics, memory topology, cooling and electrical infrastructure as much as raw processor performance.</p>
<p>BitcoinVersus.tech has tracked that system-level transition through developments including <a href="https://bitcoinversus.tech/2026/09/27/clearfield-2304-fibers-2ru-ai-data-centers/">2,304-fiber AI connectivity</a> and <a href="https://bitcoinversus.tech/2026/09/27/vertiv-2-3mw-ai-cooling-nvidia-dsx-ready/">2.3 MW liquid-cooling infrastructure</a>.</p>
<h2>Raptor deployment is planned for 2027</h2>
<p>Raptor is expected to tape out before the end of 2026, while initial Raptor XPUs integrated into NVIDIA MGX racks are targeted for the fourth quarter of 2027. That distinction matters: the collaboration and architecture are announced now, but the Raptor rack is not yet a broadly deployed production system.</p>
<p>For AI infrastructure operators, the significance is the growing modularity of the AI factory. Custom inference silicon can increasingly plug into established rack, networking and cooling ecosystems rather than requiring a completely separate data-center architecture.</p>
<hr>
<p><strong>Advertisement:</strong></p>

<figure class="wp-block-embed is-type-rich is-provider-twitter wp-block-embed-twitter"><div class="wp-block-embed__wrapper"><a href="https://twitter.com/1BitcoinVersus/status/1937006164555993338" rel="nofollow">https://twitter.com/1BitcoinVersus/status/1937006164555993338</a></div></figure>

<p><strong><a href="https://bitcoinversus.tech/">BitcoinVersus.Tech</a> Editor&#8217;s Note &amp; Disclaimer:</strong><br>We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. BitcoinVersus.tech provides news, technical analysis and educational information and does not provide financial or investment advice. Verify technical specifications and operational requirements with the manufacturer before making purchasing, deployment or investment decisions. If you would like to support to help further secure the integrity of our research initiatives, please donate here: 3C9o19EH5HSiwEPyCTmEKzxhNCbo2X6TTb</p>
<figure class="wp-block-embed is-type-rich is-provider-x wp-block-embed-x"><div class="wp-block-embed__wrapper">
<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-dnt="true"><p lang="en" dir="ltr">Use the <a href="https://x.com/hashtag/promocode?src=hash&amp;ref_src=twsrc%5Etfw">#promocode</a> bitcoinversus at check out to Get 5% off <a href="https://x.com/hashtag/Bitaxe?src=hash&amp;ref_src=twsrc%5Etfw">#Bitaxe</a> Mining Products<br><br>Limited to one use per customer Happy <a href="https://x.com/hashtag/Bitcoin?src=hash&amp;ref_src=twsrc%5Etfw">#Bitcoin</a> Mining!<a href="https://t.co/0trBgXkbVd">https://t.co/0trBgXkbVd</a></p>&mdash; BitcoinVersus.Tech 📟 (@1BitcoinVersus) <a href="https://x.com/1BitcoinVersus/status/1937006164555993338?ref_src=twsrc%5Etfw">June 23, 2025</a></blockquote><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div></figure>