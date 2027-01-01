---
post_id: 38205
title: "MiTAC and Skymizer Pair AMD GPUs With 2 TB of Decode Accelerator Memory for Large AI Models"
date: "2026-11-30T20:16:23"
modified: "2026-11-30T20:16:23"
permalink: "https://bitcoinversus.tech/2026/11/30/mitac-skymizer-htx301-2tb-decode-amd-gpu-prefill-sc26-2026/"
categories: [5177360,284207]
featured_media: 38202
status: publish
public_body_sha256: "678f12b0a5df264ba4640b4f5dc4d001f77860fa951f9665ab88383af21b4531"
---


<p class="wp-block-paragraph">MiTAC Computing and Skymizer have proposed a heterogeneous inference platform that assigns different stages of language-model execution to different accelerators. At SC26 in Chicago, held November 17–19, the companies showcased an air-cooled server containing eight HTX301 PCIe cards and presented a video of a higher-memory configuration running Moonshot AI&#8217;s Kimi K3 model. The architecture combines AMD Instinct graphics processors with specialized decoding hardware rather than requiring general-purpose GPUs to execute every stage. The development complements our <a href="https://bitcoinversus.tech/2026/11/29/supermicro-sambanova-10000-sn50-rdu-gpu-disaggregated-inference-november-2026/">coverage of Supermicro and SambaNova&#8217;s separate approach to disaggregated inference</a>.</p>



<figure class="wp-block-embed is-type-rich is-provider-linkedin wp-block-embed-linkedin"><div class="wp-block-embed__wrapper">
<a href="https://cn.linkedin.com/posts/bochin-shen_%E7%A5%9E%E9%9B%B2%E7%A7%91%E6%8A%80-sc26-%E5%B1%95%E5%87%BA-ai-%E4%BC%BA%E6%9C%8D%E5%99%A896-%E9%A1%86-amd-gpu-%E6%B6%B2%E5%86%B7%E6%A9%9F%E6%AB%83%E4%BA%AE%E7%9B%B8-%E6%8E%A8%E8%AB%96%E6%9E%B6%E6%A7%8B%E5%B0%8E%E5%85%A5-activity-7528590795273261056-9UZQ" rel="nofollow">https://cn.linkedin.com/posts/bochin-shen_%E7%A5%9E%E9%9B%B2%E7%A7%91%E6%8A%80-sc26-%E5%B1%95%E5%87%BA-ai-%E4%BC%BA%E6%9C%8D%E5%99%A896-%E9%A1%86-amd-gpu-%E6%B6%B2%E5%86%B7%E6%A9%9F%E6%AB%83%E4%BA%AE%E7%9B%B8-%E6%8E%A8%E8%AB%96%E6%9E%B6%E6%A7%8B%E5%B0%8E%E5%85%A5-activity-7528590795273261056-9UZQ</a>
</div></figure>



<p class="wp-block-paragraph">Technology coverage shared on LinkedIn by Bochin Shen discusses MiTAC&#8217;s SC26 hardware portfolio and the Skymizer collaboration. MiTAC also described the architecture in an announcement on its <a href="https://uk.linkedin.com/company/mitaccomputing">official LinkedIn feed</a>.</p>



<h2 class="wp-block-heading">Why prefill and decode use different hardware</h2>



<p class="wp-block-paragraph">During prefill, an inference engine processes the input sequence and constructs internal representations that later tokens can reuse. Parallel computation across input positions makes substantial arithmetic throughput useful. During autoregressive decoding, the engine generates successive tokens while repeatedly accessing model weights and previously computed attention information. Memory capacity, bandwidth and data movement can therefore limit performance alongside computation.</p>



<p class="wp-block-paragraph">MiTAC&#8217;s <a href="https://www.mitac.com/en-global/news_room/detail/SC26">November 16 announcement</a> describes an 8U G8825Z5 server using AMD EPYC processors and Instinct MI350X GPUs for prefill. A high-speed network transfers key-value cache information to a separate 4U G4520G6 decoding server equipped with Intel Xeon 6 processors and eight HTX301 cards. The handoff adds network traffic and coordination overhead. Our <a href="https://bitcoinversus.tech/2026/11/29/nvidia-vera-rubin-gb300-mlperf-endpoints-interactivity-dumbbell-smartchart-14-november-2026/">analysis of agentic AI interactivity</a> explains why latency must be evaluated alongside aggregate throughput.</p>



<h2 class="wp-block-heading">The physical exhibit and video used different memory configurations</h2>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1600" height="900" data-attachment-id="38203" data-permalink="https://bitcoinversus.tech/skymizer-htx301-four-chip-card/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/skymizer-htx301-four-chip-card.webp?fit=1600%2C900&amp;ssl=1" data-orig-size="1600,900" data-comments-opened="1" data-image-title="Skymizer Htx301 Four Chip Card" data-image-description="" data-image-caption="&lt;p&gt;Source: Skymizer, HTX301 product photograph.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/skymizer-htx301-four-chip-card.webp?fit=1024%2C576&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/skymizer-htx301-four-chip-card.webp?resize=1600%2C900&#038;ssl=1" alt="Skymizer HTX301 PCIe accelerator card with four chips and surrounding DRAM" class="wp-image-38203" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/skymizer-htx301-four-chip-card.webp?w=1600&amp;ssl=1 1600w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/skymizer-htx301-four-chip-card.webp?resize=125%2C70&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/skymizer-htx301-four-chip-card.webp?resize=300%2C169&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/skymizer-htx301-four-chip-card.webp?resize=768%2C432&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/skymizer-htx301-four-chip-card.webp?resize=1024%2C576&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/skymizer-htx301-four-chip-card.webp?resize=1536%2C864&amp;ssl=1 1536w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/skymizer-htx301-four-chip-card.webp?resize=1200%2C675&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/skymizer-htx301-four-chip-card.webp?resize=1320%2C743&amp;ssl=1 1320w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption">The HTX301 PCIe card carries four accelerator chips alongside onboard DRAM. Source: Skymizer&#8217;s SC26 showcase documentation.</figcaption></figure>



<p class="wp-block-paragraph">Skymizer&#8217;s <a href="https://skymizer.com/events/sc26/">post-conference documentation</a> distinguishes the two configurations. The static exhibit contained eight cards with 128 GB of DRAM each, totaling 1,024 GB. The recorded Kimi K3 demonstration used eight 256 GB cards, totaling 2,048 GB, marketed as 2 TB. The larger memory configuration accommodates more model data, but doubling capacity does not establish doubled inference speed.</p>



<p class="wp-block-paragraph">Kimi K3&#8217;s reported 2.8 trillion parameters describe model scale, not the number of weights necessarily activated for each token. Quantization, expert selection, runtime buffers and context length influence the required memory. The practical constraints resemble those examined in our <a href="https://bitcoinversus.tech/2026/11/29/ibm-micron-3d-nand-compute-in-memory-4-8-million-weights-november-2026/">IBM and Micron compute-in-memory report</a>, where data placement and movement are central engineering considerations.</p>



<h2 class="wp-block-heading">What remains to be measured</h2>



<p class="wp-block-paragraph">The recorded demonstration supports the manufacturer&#8217;s account of a large-model execution configuration. It does not establish commercial availability, sustained performance or total system energy efficiency. <a href="https://www.storagereview.com/news/sc26-roundup-top500-aic-msi-marvell-compal">StorageReview&#8217;s conference report</a> notes that the announcement did not provide throughput or latency results. Evaluators need end-to-end measurements of time to first token, inter-token latency, concurrent requests, memory utilization, network transfer costs and wall-power consumption across both server stages.</p>



<p class="wp-block-paragraph">The proposed architecture gives enterprises a way to provision compute and memory independently while retaining on-premises deployment. Whether specialization improves economics depends on actual workloads and utilization. As our <a href="https://bitcoinversus.tech/2026/11/29/dnotitia-vdpu-asic-sc26-2-6-million-video-frames-november-2026/">coverage of specialized vector-search hardware</a> illustrates, hardware comparisons are most meaningful when the workload, measurement boundary and software configuration are explicit.</p>
