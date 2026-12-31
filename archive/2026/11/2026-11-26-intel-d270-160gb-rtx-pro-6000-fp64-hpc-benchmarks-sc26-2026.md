---
title: "Intel Claims Up to 5.9× Blackwell Throughput With Its 160 GB D270 GPU"
date: 2026-11-26
published: "2026-11-26T06:39:03"
modified: "2026-11-26T09:24:46"
wordpress_post_id: 35582
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/26/intel-d270-160gb-rtx-pro-6000-fp64-hpc-benchmarks-sc26-2026/"
featured_media_id: 35581
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Intel&#8217;s 160 GB D270 server accelerator is entering the high-performance computing conversation with a set of workload-specific performance claims. On November 16, during SC26 in Chicago, <a href="https://www.intel.com/content/www/us/en/newsroom/news/data-center/why-intel-gpu-d270-belongs-in-the-hpc-conversation.html">Intel published financial-modeling and AI inference comparisons</a> against NVIDIA&#8217;s RTX PRO 6000 Blackwell Server Edition. The new results extend our October coverage of <a href="https://bitcoinversus.tech/2026/10/12/intels-new-ai-gpu-supports-up-to-480gb-of-memory/">Crescent Island&#8217;s memory architecture</a> with application-level tests rather than another product announcement.</p>



<p class="wp-block-paragraph">Cover image: Intel D270 product rendering, via <a href="https://www.storagereview.com/news/intel-diamond-rapids-1-6tb-s-memory-bandwidth-1-28gb-cache-gpu-d270-sc26">StorageReview</a>. It is not a photograph of the benchmark system.</p>



<h2 class="wp-block-heading">Where Intel claims a performance advantage</h2>



<figure class="wp-block-table"><table><thead><tr><th>FP64 financial workload</th><th>Intel D270</th><th>NVIDIA baseline</th></tr></thead><tbody><tr><td>European Monte Carlo</td><td>5.9×</td><td>1.0×</td></tr><tr><td>European Black-Scholes</td><td>5.6×</td><td>1.0×</td></tr><tr><td>Binomial pricing</td><td>4.6×</td><td>1.0×</td></tr><tr><td>American Monte Carlo</td><td>1.92×</td><td>1.0×</td></tr></tbody></table><figcaption class="wp-element-caption">Relative application throughput, Intel tests November 6, 2026; corrected November 17. NVIDIA RTX PRO 6000 Blackwell Server Edition = 1.0. Vendor-reported, pre-production D270.</figcaption></figure>


<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1200" height="760" data-attachment-id="35741" data-permalink="https://bitcoinversus.tech/2026/11/26/intel-d270-160gb-rtx-pro-6000-fp64-hpc-benchmarks-sc26-2026/smartchart-09-intel-d270-fp64-financial-workloads/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/smartchart-09-intel-d270-fp64-financial-workloads.png?fit=1200%2C760&amp;ssl=1" data-orig-size="1200,760" data-comments-opened="1" data-image-title="SmartChart #9 — Intel D270 FP64 financial benchmark relative throughput" data-image-description="" data-image-caption="&lt;p&gt;Intel vendor-reported FP64 financial application throughput, tests November 6, 2026, corrected November 17. NVIDIA RTX PRO 6000 Blackwell Server Edition = 1.0×. Pre-production D270, different host configurations.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/smartchart-09-intel-d270-fp64-financial-workloads.png?fit=1024%2C649&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/smartchart-09-intel-d270-fp64-financial-workloads.png?resize=1200%2C760&#038;ssl=1" alt="Four Intel D270 throughput bars: European Monte Carlo 5.9×, European Black-Scholes 5.6×, binomial pricing 4.6×, American Monte Carlo 1.92×. NVIDIA RTX PRO 6000 Blackwell Server Edition baseline 1.0×." class="wp-image-35741" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/smartchart-09-intel-d270-fp64-financial-workloads.png?w=1200&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/smartchart-09-intel-d270-fp64-financial-workloads.png?resize=125%2C79&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/smartchart-09-intel-d270-fp64-financial-workloads.png?resize=300%2C190&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/smartchart-09-intel-d270-fp64-financial-workloads.png?resize=768%2C486&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/smartchart-09-intel-d270-fp64-financial-workloads.png?resize=1024%2C649&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption">SmartChart #9 — zero-based vertical columns with a 1.0× NVIDIA reference line. Source: <a href="https://www.intel.com/content/www/us/en/newsroom/news/data-center/why-intel-gpu-d270-belongs-in-the-hpc-conversation.html">Intel&#8217;s FP64 benchmark results</a>, tested November 6, 2026, corrected November 17. Vendor-reported pre-production D270; different host configurations. Relative throughput, not measured energy efficiency.</figcaption></figure>
<p class="wp-block-paragraph">The largest reported advantage comes from European Monte Carlo option pricing, which repeatedly evaluates randomized scenarios. The remaining results demonstrate that gains vary by algorithm. Intel&#8217;s November 17 correction identifies the fourth workload as American Monte Carlo, rather than American Black-Scholes. The corrected appendix specifies one active accelerator per comparison, although the host processors, memory configurations and software stacks differ.</p>



<p class="wp-block-paragraph">Double-precision floating point, or FP64, reduces rounding error compared with lower-precision formats. It matters in calculations where numerical error can accumulate. Intel&#8217;s Xe3P architecture includes native full-rate FP64 execution, while lower-precision operations support neural-network inference. A large memory allocation alone does not explain the financial results; arithmetic throughput, kernel implementation and data reuse also matter.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/TMGyj5BFHv0?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph">Company context: <a href="https://www.youtube.com/watch?v=TMGyj5BFHv0">Intel CEO Lip-Bu Tan on Saving Intel and Catching TSMC</a>. Gavin Baker interviews Tan at the TomorrowX Summit, uploaded November 21, 2026 by iConnections. The English-language conversation covers Intel’s broader strategy; it is not independent validation of the D270 benchmarks.</p>



<h2 class="wp-block-heading">Memory capacity versus bandwidth</h2>



<p class="wp-block-paragraph">The D270&#8217;s standard 160 GB of LPDDR5X exceeds the NVIDIA card&#8217;s 96 GB of GDDR7 by 64 GB, or 66.7%. However, Intel specifies 1.5 TB/s of memory bandwidth compared with <a href="https://docs.nvidia.com/enterprise-reference-architectures/rtx-pro-ai-factory/latest/components.html">NVIDIA&#8217;s 1.6 TB/s</a>. Intel therefore offers greater capacity but 6.25% less peak bandwidth. A model that fits entirely on the larger card may avoid transfers or partitioning; a workload that already fits on both cards can instead be constrained by bandwidth or arithmetic execution.</p>



<p class="wp-block-paragraph">For example, 60 billion parameters at an idealized two bytes each require 120 GB before accounting for runtime allocations, attention caches and other overhead. Such a model exceeds 96 GB of nominal memory but may fit within 160 GB. Actual model placement depends on precision, implementation and available memory.</p>



<h2 class="wp-block-heading">Power ratings are not energy measurements</h2>



<p class="wp-block-paragraph">Intel specifies a 350 W air-cooled PCIe card; <a href="https://www.nvidia.com/en-us/data-center/rtx-pro-6000-blackwell-server-edition/">NVIDIA lists a maximum of 600 W</a> for the comparison GPU. Eight cards at their respective ratings imply 2.8 kW versus 4.8 kW of GPU-only capacity, excluding servers, networking and cooling. That 2 kW difference is a planning calculation, not a measured saving. Establishing joules per completed workload requires time-integrated power readings under matched conditions.</p>



<h2 class="wp-block-heading">AI inference and the limits of comparison</h2>



<p class="wp-block-paragraph">Intel separately reports 29% lower latency on Drex 2.0 and 1.12× output-token throughput on Qwen3-30B-A3B FP8. Its NVIDIA inference environment used an Amazon EC2 virtual machine, while the D270 ran on a different host and software stack. Independent reproduction on production hardware is needed. Other Blackwell products, including the B300, have different memory and compute specifications.</p>



<p class="wp-block-paragraph">Related coverage: <a href="https://bitcoinversus.tech/2026/11/26/argentum-ai-kyndryl-boulder-10mw-nvidia-b300-630-million-2026/">B300 deployments</a>, <a href="https://bitcoinversus.tech/2026/11/25/gputaskman-open-source-gpu-task-manager-vram-local-ai-2026/">GPU memory monitoring</a> and <a href="https://bitcoinversus.tech/2026/11/26/amd-fastflowlm-1-0-13-ryzen-gpu-npu-local-ai-2026/">AMD&#8217;s alternative inference execution paths</a>. The D270&#8217;s potential is strongest where precision and memory residency determine application performance, rather than where a single benchmark is assumed to represent every GPU workload.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="300" height="266" data-attachment-id="24026" data-permalink="https://bitcoinversus.tech/screenshot-2/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-meta="{&quot;caption&quot;:&quot;Screenshot&quot;,&quot;created_timestamp&quot;:&quot;1791788441&quot;,&quot;title&quot;:&quot;Screenshot&quot;,&quot;orientation&quot;:&quot;1&quot;}" data-image-title="BitcoinVersus.Tech Donation QR Footer" data-image-description="&lt;p&gt;Mandatory BitcoinVersus.Tech QR CODE FOOTER LAW image for the footer of every published post.&lt;/p&gt;
" data-image-caption="&lt;p&gt;Screenshot&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=300%2C266&#038;ssl=1" alt="BitcoinVersus.Tech donation QR code" class="wp-image-24026" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 300px) 100vw, 300px" /></figure>
