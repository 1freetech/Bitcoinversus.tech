---
title: "HyperAccel’s 250-Watt AI Chip Targets More Tokens per Joule"
date: 2026-11-25
published: "2026-11-25T12:34:28"
modified: "2026-12-17T13:38:26"
wordpress_post_id: 35380
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/25/hyperaccel-bertha-250w-lpu-sc26-ai-token-efficiency-2026/"
featured_media_id: 35378
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">The competition for artificial intelligence infrastructure increasingly concerns the energy required to generate an answer, not merely the speed of a processor. South Korean semiconductor developer HyperAccel announced an eight-accelerator inference server for Supercomputing 2026, held November 17–19 in Chicago. Its <a href="https://hyperaccel.ai/hyperaccel-to-showcase-lpu-based-ai-inference-system-at-sc26-highlighting-power-and-cost-efficiency/">November 12 announcement</a> described a planned remote demonstration using computing systems in Korea.</p>



<p class="wp-block-paragraph">The company reports that its LLM Processing Unit (LPU) platform exceeded a comparison system using NVIDIA RTX PRO 6000 Blackwell Server Edition GPUs by more than 3.5 times in token throughput per watt and per dollar during internal evaluations of Qwen3-32B and Llama3-70B. The figures are manufacturer results, not independent laboratory findings.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=cgUB4TfiaeY">HyperAccel CEO Joo-Young Kim’s token-efficiency presentation</a> provides context for the company’s accelerator strategy.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/cgUB4TfiaeY?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Earlier presentation by HyperAccel CEO Joo-Young Kim discussing token efficiency. The presentation is not independent verification of the November benchmark.</figcaption></figure>



<h2 class="wp-block-heading">Why memory matters during inference</h2>



<p class="wp-block-paragraph">Generating text with a large language model often involves repeatedly accessing model parameters and cached intermediate data. During autoregressive decoding, limited memory bandwidth can constrain token generation even when a processor has abundant arithmetic capacity. Grouping multiple requests into batches can improve parameter reuse, but may introduce latency trade-offs.</p>



<p class="wp-block-paragraph">HyperAccel&#8217;s <a href="https://hyperaccel.ai/ha_product/bertha-500/">Bertha 500 specifications</a> list a 4 nm manufacturing process, 128 GB of LPDDR5X memory with a maximum configuration of 256 GB, 546 GB/s of memory bandwidth and 768 TFLOPS of FP8 arithmetic throughput. The dual-slot accelerator carries a 250 W thermal design power rating.</p>



<p class="wp-block-paragraph">The company uses an inference-oriented dataflow design to reduce wasted memory transfers. Its reported bandwidth utilization cannot be assumed for every model, request pattern or software configuration. General-purpose GPUs retain advantages where workloads require broader software support or different numerical and computational capabilities.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1024" height="576" data-attachment-id="35379" data-permalink="https://bitcoinversus.tech/hyperaccel-sc26-official-announcement/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/hyperaccel-sc26-official-announcement.jpg?fit=1024%2C576&amp;ssl=1" data-orig-size="1024,576" data-comments-opened="1" data-image-title="HyperAccel SC26 official announcement graphic" data-image-description="" data-image-caption="&lt;p&gt;Source: HyperAccel official product and event materials.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/hyperaccel-sc26-official-announcement.jpg?fit=1024%2C576&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/hyperaccel-sc26-official-announcement.jpg?resize=1024%2C576&#038;ssl=1" alt="HyperAccel official SC26 inference demonstration announcement" class="wp-image-35379" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/hyperaccel-sc26-official-announcement.jpg?w=1024&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/hyperaccel-sc26-official-announcement.jpg?resize=125%2C70&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/hyperaccel-sc26-official-announcement.jpg?resize=300%2C169&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/hyperaccel-sc26-official-announcement.jpg?resize=768%2C432&amp;ssl=1 768w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption">HyperAccel&#8217;s November 12 conference announcement. Source: HyperAccel.</figcaption></figure>



<h2 class="wp-block-heading">Comparing eight accelerator cards</h2>



<p class="wp-block-paragraph">At the disclosed nominal ratings, eight 250 W LPUs correspond to 2,000 W of accelerator power, compared with 4,800 W for eight 600 W graphics accelerators. The arithmetic difference is 2.8 kW, or 58.3% of the higher rating. If both groups continuously consumed their respective nominal power, the difference would equal 24,528 kWh over a 365-day year. Actual consumption depends on utilization and hardware behavior; host processors, networking and cooling are excluded from the calculation.</p>



<p class="wp-block-paragraph">Token throughput per watt is equivalent to generated tokens per joule when throughput and power are measured over the same interval. Establishing a 3.5-fold improvement requires matched model precision, output quality, context lengths, latency targets and measurement boundaries. A power-rating comparison alone cannot establish that result.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=7Iwon8_245I">The earlier AI EXPO Korea interview</a> introduces HyperAccel’s accelerator and server portfolio.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/7Iwon8_245I?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Earlier AI EXPO Korea interview covering HyperAccel&#8217;s accelerator and server portfolio. It predates SC26.</figcaption></figure>



<h2 class="wp-block-heading">Deployment economics need comparable measurements</h2>



<p class="wp-block-paragraph">The <a href="https://hyperaccel.ai/event/sc2026/">SC26 event page</a> describes another internal comparison involving four LPU cards plus a host system against an NVIDIA H200 SXM node. That evaluation uses a different configuration and should not be merged with the RTX PRO 6000 results. Purchase prices, utilization, support costs and service-level guarantees also determine the economic outcome.</p>



<p class="wp-block-paragraph">Related BitcoinVersus.Tech coverage examines <a href="https://bitcoinversus.tech/2026/11/14/axelera-titania-20-pflops-4u-air-cooled-ai-server-chiplet-2026/">Axelera&#8217;s Titania architecture</a>, <a href="https://bitcoinversus.tech/2026/11/15/memryx-mx3plus-16-chip-one-pops-ai-asic-2026/">MemryX&#8217;s multi-chip accelerator</a>, <a href="https://bitcoinversus.tech/2026/11/25/ezurio-gw16168-nxp-ara240-40-etops-m2-edge-ai-accelerator-2026/">Ezurio&#8217;s edge inference module</a> and <a href="https://bitcoinversus.tech/2026/11/25/sato-quebec-bitcoin-mine-datum-b300-ai-servers-26-days-2026/">SATO&#8217;s GPU deployment</a>. HyperAccel&#8217;s next meaningful milestone would be independently reproducible benchmarks under realistic production workloads.</p>



<p class="wp-block-paragraph">Featured image: HyperAccel&#8217;s official Bertha 500 product image, not a photograph of the eight-card SC26 server.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24593" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5000 sat donation QR" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1170%2C1038&#038;ssl=1" alt="Optional research support QR code" class="wp-image-24593" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /></figure>
