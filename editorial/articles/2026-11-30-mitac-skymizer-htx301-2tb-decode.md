# MiTAC and Skymizer Pair AMD GPUs With 2 TB of Decode Accelerator Memory for Large AI Models

Published: 2026-11-30
WordPress: https://bitcoinversus.tech/2026/11/30/mitac-skymizer-htx301-2tb-decode-amd-gpu-prefill-sc26-2026/
Post ID: 38205
Primary rotation: #7 — AI Hardware & GPUs (QA pending)
Featured media: 38202
Accelerator photograph: 38203

<!-- wp:paragraph -->
<p>MiTAC Computing and Skymizer have proposed a heterogeneous inference platform that assigns different stages of language-model execution to different accelerators. At SC26 in Chicago, held November 17–19, the companies showcased an air-cooled server containing eight HTX301 PCIe cards and presented a video of a higher-memory configuration running Moonshot AI's Kimi K3 model. The architecture combines AMD Instinct graphics processors with specialized decoding hardware rather than requiring general-purpose GPUs to execute every stage. The development complements our <a href="https://bitcoinversus.tech/2026/11/29/supermicro-sambanova-10000-sn50-rdu-gpu-disaggregated-inference-november-2026/">coverage of Supermicro and SambaNova's separate approach to disaggregated inference</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://cn.linkedin.com/posts/bochin-shen_%E7%A5%9E%E9%9B%B2%E7%A7%91%E6%8A%80-sc26-%E5%B1%95%E5%87%BA-ai-%E4%BC%BA%E6%9C%8D%E5%99%A896-%E9%A1%86-amd-gpu-%E6%B6%B2%E5%86%B7%E6%A9%9F%E6%AB%83%E4%BA%AE%E7%9B%B8-%E6%8E%A8%E8%AB%96%E6%9E%B6%E6%A7%8B%E5%B0%8E%E5%85%A5-activity-7528590795273261056-9UZQ","type":"rich","providerNameSlug":"linkedin","responsive":true} -->
<figure class="wp-block-embed is-type-rich is-provider-linkedin wp-block-embed-linkedin"><div class="wp-block-embed__wrapper">
https://cn.linkedin.com/posts/bochin-shen_%E7%A5%9E%E9%9B%B2%E7%A7%91%E6%8A%80-sc26-%E5%B1%95%E5%87%BA-ai-%E4%BC%BA%E6%9C%8D%E5%99%A896-%E9%A1%86-amd-gpu-%E6%B6%B2%E5%86%B7%E6%A9%9F%E6%AB%83%E4%BA%AE%E7%9B%B8-%E6%8E%A8%E8%AB%96%E6%9E%B6%E6%A7%8B%E5%B0%8E%E5%85%A5-activity-7528590795273261056-9UZQ
</div></figure>
<!-- /wp:embed -->

<!-- wp:paragraph -->
<p>Technology coverage shared on LinkedIn by Bochin Shen discusses MiTAC's SC26 hardware portfolio and the Skymizer collaboration. MiTAC also described the architecture in an announcement on its <a href="https://uk.linkedin.com/company/mitaccomputing">official LinkedIn feed</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Why prefill and decode use different hardware</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>During prefill, an inference engine processes the input sequence and constructs internal representations that later tokens can reuse. Parallel computation across input positions makes substantial arithmetic throughput useful. During autoregressive decoding, the engine generates successive tokens while repeatedly accessing model weights and previously computed attention information. Memory capacity, bandwidth and data movement can therefore limit performance alongside computation.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>MiTAC's <a href="https://www.mitac.com/en-global/news_room/detail/SC26">November 16 announcement</a> describes an 8U G8825Z5 server using AMD EPYC processors and Instinct MI350X GPUs for prefill. A high-speed network transfers key-value cache information to a separate 4U G4520G6 decoding server equipped with Intel Xeon 6 processors and eight HTX301 cards. The handoff adds network traffic and coordination overhead. Our <a href="https://bitcoinversus.tech/2026/11/29/nvidia-vera-rubin-gb300-mlperf-endpoints-interactivity-dumbbell-smartchart-14-november-2026/">analysis of agentic AI interactivity</a> explains why latency must be evaluated alongside aggregate throughput.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">The physical exhibit and video used different memory configurations</h2>
<!-- /wp:heading -->

<!-- wp:image {"id":38203,"sizeSlug":"large","linkDestination":"none"} -->
<figure class="wp-block-image size-large"><img src="https://bitcoinversus.wordpress.com/wp-content/uploads/2026/11/skymizer-htx301-four-chip-card.webp" alt="Skymizer HTX301 PCIe accelerator card with four chips and surrounding DRAM" class="wp-image-38203" /><figcaption class="wp-element-caption">The HTX301 PCIe card carries four accelerator chips alongside onboard DRAM. Source: Skymizer's SC26 showcase documentation.</figcaption></figure>
<!-- /wp:image -->

<!-- wp:paragraph -->
<p>Skymizer's <a href="https://skymizer.com/events/sc26/">post-conference documentation</a> distinguishes the two configurations. The static exhibit contained eight cards with 128 GB of DRAM each, totaling 1,024 GB. The recorded Kimi K3 demonstration used eight 256 GB cards, totaling 2,048 GB, marketed as 2 TB. The larger memory configuration accommodates more model data, but doubling capacity does not establish doubled inference speed.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Kimi K3's reported 2.8 trillion parameters describe model scale, not the number of weights necessarily activated for each token. Quantization, expert selection, runtime buffers and context length influence the required memory. The practical constraints resemble those examined in our <a href="https://bitcoinversus.tech/2026/11/29/ibm-micron-3d-nand-compute-in-memory-4-8-million-weights-november-2026/">IBM and Micron compute-in-memory report</a>, where data placement and movement are central engineering considerations.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">What remains to be measured</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>The recorded demonstration supports the manufacturer's account of a large-model execution configuration. It does not establish commercial availability, sustained performance or total system energy efficiency. <a href="https://www.storagereview.com/news/sc26-roundup-top500-aic-msi-marvell-compal">StorageReview's conference report</a> notes that the announcement did not provide throughput or latency results. Evaluators need end-to-end measurements of time to first token, inter-token latency, concurrent requests, memory utilization, network transfer costs and wall-power consumption across both server stages.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The proposed architecture gives enterprises a way to provision compute and memory independently while retaining on-premises deployment. Whether specialization improves economics depends on actual workloads and utilization. As our <a href="https://bitcoinversus.tech/2026/11/29/dnotitia-vdpu-asic-sc26-2-6-million-video-frames-november-2026/">coverage of specialized vector-search hardware</a> illustrates, hardware comparisons are most meaningful when the workload, measurement boundary and software configuration are explicit.</p>
<!-- /wp:paragraph -->
