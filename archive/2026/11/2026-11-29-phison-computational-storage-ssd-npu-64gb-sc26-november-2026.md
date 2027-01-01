---
post_id: 37872
title: "Phison Previews an SSD With Onboard AI Processing and 64 GB of Memory"
date: "2026-11-29T20:56:30"
modified: "2026-12-29T12:24:57"
permalink: "https://bitcoinversus.tech/2026/11/29/phison-computational-storage-ssd-npu-64gb-sc26-november-2026/"
categories: [12374,792826578]
featured_media: 63936
status: publish
public_body_sha256: "8629fd71bceabb56f91a0cf79b42f0a287ffc4fcf06baeb748ad6cfb4594f6b4"
---


<p class="wp-block-paragraph">Phison Electronics introduced a computational-storage architecture at Supercomputing 2026 on November 17. The <a href="https://www.phison.com/ja/sc26-phison-unveils-three-next-generation-storage-innovations-for-the-new-compute-era/">manufacturer&#8217;s announcement</a> describes an SSD design with onboard neural processing and 64 GB of memory, intended to process selected workloads close to stored data. Unlike a conventional <a href="https://bitcoinversus.tech/2026/10/15/top-7-fastest-consumer-ssds-right-now/">high-speed consumer SSD</a>, the architecture aims to return processed results rather than simply supply stored bytes to a host. The development remains a preview, not a confirmed commercial shipment.</p>



<figure class="wp-block-image"><img data-recalc-dims="1" decoding="async" src="https://i0.wp.com/www.phison.com/wp-content/uploads/2026/11/New-Tech-PR-Image-1.png?ssl=1" alt="Phison SC26 storage innovations announcement artwork" /><figcaption class="wp-element-caption"><em>Source: Phison, November 17, 2026. Official announcement artwork, not a photograph of the computational SSD.</em></figcaption></figure>



<h2 class="wp-block-heading">Why moving less data matters</h2>



<p class="wp-block-paragraph">A typical host reads data from NAND flash through an SSD controller and the PCI Express interface before processing it in host memory or an accelerator. Each transfer consumes bandwidth, incurs latency and uses energy. Computational storage changes the placement of selected operations by allowing an embedded processor to examine or transform the data before sending results across the host interface.</p>



<p class="wp-block-paragraph">For example, a database scan that returns only matching records might move fewer bytes if filtering occurs on the drive. The improvement depends on the fraction of records retained, the complexity of the filter and whether the host would otherwise need the same data for subsequent operations. Workloads with limited data reduction may benefit much less. Related research into <a href="https://bitcoinversus.tech/2026/11/29/ibm-micron-3d-nand-compute-in-memory-4-8-million-weights-november-2026/">compute-in-memory using NAND flash</a> explores a distinct method of moving computation closer to stored information.</p>



<p class="wp-block-paragraph">Phison estimates that applicable workloads could reduce transfers by factors of ten to one hundred. A reduction in host-interface traffic is not automatically a proportional improvement in application latency, power consumption or neural-network throughput. The company has not disclosed a standardized workload suite establishing those outcomes.</p>



<h2 class="wp-block-heading">Onboard memory is not flash capacity</h2>



<p class="wp-block-paragraph">The architecture specifies 130 GB/s of bandwidth for its 64 GB of local memory. That bandwidth is distinct from NAND read throughput and the bandwidth of the host-facing PCI Express connection. Neural-network execution can be limited by any of those paths, depending on where weights, activations and input data reside. Similarly, large memory pools for GPUs, such as the <a href="https://bitcoinversus.tech/2026/11/20/penguin-marvell-16tb-photonic-shared-memory-gpu-sc26-2026/">Penguin photonic memory appliance</a>, address different data-placement problems.</p>



<p class="wp-block-paragraph">Phison also lists a Dhrystone performance rating of 36,800 DMIPS. DMIPS is a CPU-oriented synthetic integer benchmark metric, not a direct measure of tensor throughput in operations per second. The announcement does not establish a comparable inference-performance rating, and no specific processor model should be inferred from it.</p>



<p class="wp-block-paragraph">The following earlier manufacturer keynote supplies background on Phison&#8217;s storage strategy; it predates the SC26 preview:</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/TfKOItMySlI?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<h2 class="wp-block-heading">Framework support and deployment requirements</h2>



<p class="wp-block-paragraph">The company lists planned compatibility with PyTorch, vLLM, OpenVINO and llama.cpp. Framework names alone do not establish which operators, numerical formats or models can execute natively. An implementation could still require host-side processing, conversion of unsupported operations or fallback execution. Developers should evaluate the available software stack, security isolation and fault recovery alongside performance.</p>



<p class="wp-block-paragraph">The following manufacturer video provides historical context for AI-oriented SSD controller development rather than demonstrating the new design:</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/tEi4BLk7jZY?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph">Independent reporting by <a href="https://www.tomshardware.com/pc-components/ssds/phison-details-ssd-with-a-built-in-npu-and-64gb-of-memory-that-supports-pytorch-and-llama-cpp-running-on-the-drive-second-design-merges-fast-pslc-cache-and-qlc-capacity-behind-one-controller">Tom&#8217;s Hardware</a> confirms that a product name and sampling date had not been supplied. Meaningful validation requires identical host-only and drive-assisted workloads, verified output equivalence, measured PCIe traffic, end-to-end latency and total system energy. As with <a href="https://bitcoinversus.tech/2026/11/25/ezurio-gw16168-nxp-ara240-40-etops-m2-edge-ai-accelerator-2026/">compact edge AI accelerators</a>, deployment value depends on the workload and software support. Phison&#8217;s preview identifies a promising storage design direction, but independent measurements and commercial availability remain future milestones.</p>
