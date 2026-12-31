---
title: "AMD’s Open-Source Linux NPU Driver Reaches 1.0 Ahead of New Ryzen AI Hardware"
date: 2026-11-22
published: "2026-11-22T16:42:00"
modified: "2026-12-17T16:03:20"
wordpress_post_id: 34718
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/22/amdxdna-open-source-linux-npu-driver-1-0-npu10-npu11-2026/"
featured_media_id: 34714
archive_source: signed-out WordPress REST rendered content
---
<p class="wp-block-paragraph">The Linux code that drives AMD&#8217;s built-in AI accelerators is reaching a version milestone. In patches reviewed in November 2026, AMD engineer David Zhang raised the open-source <code>amdxdna</code> kernel driver from <strong>0.10 to 1.0</strong> and added device recognition for <strong>NPU10 and NPU11</strong>. The changes have entered the DRM development pipeline targeting Linux 7.5, a future kernel expected in early 2027, rather than a version already shipping across Linux distributions.</p>

<p class="wp-block-paragraph">A neural processing unit, or <strong>NPU</strong>, is a dedicated circuit for machine-learning tasks. Unlike a graphics card designed for broad parallel workloads, an NPU emphasizes local inference and data movement through purpose-built compute blocks. The <a href="https://repo.or.cz/drm/drm-tip.git/commit/9f648a74016e37f828f7921a7116e0896c8a5993">upstream version-bump commit</a> explicitly connects 1.0 to support for newer AMD AI Engine 4 devices, but a driver version number alone says nothing about measured performance.</p>

<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=qMdMJF89c8g">AMD’s Ryzen AI workload distribution explainer</a> describes how NPUs and integrated GPUs divide language-model computation.</p>

<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/qMdMJF89c8g?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>


<p class="wp-block-paragraph"><em>Official AMD Developer Central explainer on how Ryzen AI PCs split language-model work between NPUs and integrated GPUs; published March 31, 2025. Background technology, not a demonstration of the new kernel patches.</em></p>

<h2 class="wp-block-heading">NPU10 and NPU11: what the code actually adds</h2>

<p class="wp-block-paragraph">The <a href="https://repo.or.cz/drm/drm-tip.git/commit/dfdf7c03047f158d6c85e544b9c39c5ba2e81b23">November device-support patch</a> identifies NPU10 and NPU11 as <strong>NPU3 revisions 0x14 and 0x15</strong>. It adds ordinary device entries plus physical-function and virtual-function variants, matching firmware filenames and names shown to software. The two additions reuse existing NPU3 settings. Their commercial product names have not been confirmed in the reviewed patches.</p>

<p class="wp-block-paragraph">AIE4 is a distinct architectural reference in the version-bump explanation. Identifying NPU10/NPU11 with NPU3 revisions does <strong>not</strong> establish that the two new device IDs are AIE4 products. Phoronix first reported the proposed Linux 7.5 integration on November 20, noting the expected late-December merge window. <strong>Until the patches reach a released kernel and distribution packages, availability remains prospective.</strong></p>

<h2 class="wp-block-heading">How an open driver puts local AI hardware to work</h2>

<p class="wp-block-paragraph">AMD&#8217;s <a href="https://www.kernel.org/doc/html/latest/accel/amdxdna/amdnpu.html">kernel documentation</a> describes a two-dimensional arrangement of compute and memory tiles. In the documented Ryzen AI hardware, each column includes four rows of compute tiles and a row of local memory. DMA engines move data between host RAM and the array. The driver coordinates device contexts and resource allocation, while an onboard microcontroller and firmware schedule work on the array.</p>

<p class="wp-block-paragraph">On Linux, user software communicates with the driver through AMD&#8217;s XRT runtime and XDNA shim. Open-source compiler components such as Peano and IRON help construct workloads. However, AMD&#8217;s NPU firmware is signed and distributed as a binary, so an open driver does not make every layer of the accelerator stack open-source. The <a href="https://github.com/amd/xdna-driver">public XDNA driver repository</a> includes source and build material for developers investigating compatibility.</p>

<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=_PORHv_-atI">AMD’s official GAIA overview</a> provides earlier context for local language-model software.</p>

<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/_PORHv_-atI?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>


<p class="wp-block-paragraph"><em>Official AMD Developer Central overview of GAIA, an open-source local-LLM project; published March 18, 2025. Earlier software context, not footage of AMDXDNA 1.0 running.</em></p>

<h2 class="wp-block-heading">What changes for Linux builders and edge operators?</h2>

<p class="wp-block-paragraph">More reliable upstream support matters for compact systems running local inference, robotic controllers and private AI applications. Developers may eventually deploy models on Ryzen AI NPUs without maintaining as many out-of-tree kernel patches. Yet <strong>recognized hardware is not proof of an operational AI application</strong>: compatible firmware, compiler output, runtime libraries and model support still need validation on the exact processor and distribution.</p>

<p class="wp-block-paragraph">BitcoinVersus.Tech has separately covered <a href="https://bitcoinversus.tech/2026/11/20/canaan-nano-3s-open-source-a3197s-linux-sdk-2026/">open Linux drivers for Bitcoin ASIC hardware</a>, <a href="https://bitcoinversus.tech/2026/11/14/qualcomm-linux-wifi8-qcn9575-ath12k-15-patches-november-2026/">early Wi-Fi 8 kernel-driver work</a>, <a href="https://bitcoinversus.tech/2026/11/15/sglang-consortium-nvidia-amd-intel-google-open-ai-inference-november-2026/">open AI inference infrastructure</a>, <a href="https://bitcoinversus.tech/2026/11/18/rocky-linux-10-3-post-quantum-security-server-tools-2026/">enterprise Linux updates</a>, and <a href="https://bitcoinversus.tech/2026/11/19/eclipse-enclave-1-0-ai-coding-agents-isolated-sandboxes-2026/">isolated AI development environments</a>. A recurring theme is that code availability and production readiness must be evaluated separately.</p>

<p class="wp-block-paragraph">The next tests are straightforward: confirm the patch&#8217;s inclusion in an official Linux 7.5 release, identify actual NPU10/NPU11-equipped processors, validate XRT and firmware compatibility, and measure real applications using comparable models and power conditions. No throughput, latency or joules-per-token gain can be inferred from a driver-version bump.</p>

<p class="wp-block-paragraph"><strong>Sources:</strong> <a href="https://repo.or.cz/drm/drm-tip.git/commit/9f648a74016e37f828f7921a7116e0896c8a5993">AMD version-bump commit, November 2026</a>; <a href="https://repo.or.cz/drm/drm-tip.git/commit/dfdf7c03047f158d6c85e544b9c39c5ba2e81b23">NPU10/NPU11 device-ID commit</a>; <a href="https://www.kernel.org/doc/html/latest/accel/amdxdna/amdnpu.html">official Linux NPU documentation</a>; <a href="https://www.phoronix.com/news/AMDXDNA-1.0-Linux-Driver">Phoronix, November 20</a>.</p>

<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>

<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="300" height="266" data-attachment-id="24593" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5000 sat donation QR" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&#038;ssl=1" alt="BitcoinVersus.Tech 5,000 sat research support QR code" class="wp-image-24593" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 300px) 100vw, 300px" /></figure>