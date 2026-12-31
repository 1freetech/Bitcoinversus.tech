---
title: "Open-Source GPU Task Manager Reveals Where Your VRAM Goes"
date: 2026-11-25
published: "2026-11-25T20:23:49"
modified: "2026-12-17T07:36:30"
wordpress_post_id: 35502
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/25/gputaskman-open-source-gpu-task-manager-vram-local-ai-2026/"
featured_media_id: 35498
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">A graphics card can run out of memory while its compute engines remain largely idle. Local AI models, desktop compositors, web browsers and games can all allocate memory on the same device. Scott Hanselman&#8217;s MIT-licensed <a href="https://github.com/shanselman/gputaskman">GPU Task Manager</a>, or gputaskman, gives operators a terminal dashboard for investigating those allocations. Its <a href="https://github.com/shanselman/gputaskman/releases/tag/v0.4.5">November 21, 2026 release, version 0.4.5</a>, improves how the program distinguishes unavailable readings from measured activity.</p>



<figure class="wp-block-embed is-type-rich is-provider-twitter wp-block-embed-twitter"><div class="wp-block-embed__wrapper">
<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-dnt="true"><p lang="en" dir="ltr">There&#39;s a lot going on in my GPU. I&#39;m making a GPU Taskman to get insights to where my GPU memory is going. PRs welcome <a href="https://t.co/6FwKqnFWDW">pic.twitter.com/6FwKqnFWDW</a></p>&mdash; Scott Hanselman 🌮 (@shanselman) <a href="https://x.com/shanselman/status/2117419804189741408?ref_src=twsrc%5Etfw">November 3, 2026</a></blockquote><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div></figure>



<p class="wp-block-paragraph">Developer announcement, November 3, 2026: Hanselman introduces the project and invites contributions. <a href="https://x.com/shanselman/status/2117419804189741408">Original post</a>. Featured image: the author&#8217;s <a href="https://github.com/shanselman/gputaskman">project screenshot</a>, depicting an example workload rather than a performance benchmark.</p>



<h2 class="wp-block-heading">Memory occupancy and compute utilization tell different stories</h2>



<p class="wp-block-paragraph">Dedicated graphics memory, commonly called VRAM, contains data that the GPU needs to access. Allocations can include textures, framebuffers, neural-network parameters and intermediate calculations. A program can reserve memory even when it is waiting for a new request. Compute utilization instead describes how busy a processor or engine is during a sampling interval. A GPU with substantial allocated memory does not necessarily have substantial active computational demand.</p>



<p class="wp-block-paragraph">For example, a hypothetical 16 GiB discrete GPU with 6 GiB committed to model weights, 2 GiB to attention cache and 3 GiB to other allocations has approximately 5 GiB remaining before further reservations. A second workload could encounter an allocation failure despite relatively low compute utilization. Shared system memory and driver-managed paging complicate that arithmetic; dedicated and shared memory should not be added together and described as physical VRAM.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=DHRLd9xDAbI">Liv4IT’s nvidia-smi tutorial</a> explains the monitoring concepts underlying GPU resource reporting.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/DHRLd9xDAbI?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph">Background video: Liv4IT&#8217;s 2024 tutorial on NVIDIA&#8217;s nvidia-smi utility explains the underlying monitoring concepts. It is not a gputaskman demonstration.</p>



<h2 class="wp-block-heading">A useful view into local AI inference</h2>



<p class="wp-block-paragraph">The project&#8217;s model inspector attempts to identify inference software and model characteristics, including quantization, architecture and memory consumed by model parameters. Its documentation also describes estimates for the key-value cache, which retains attention information from previously processed tokens. Longer context windows and concurrent sequences can increase cache requirements even when the same model weights are loaded. The tool distinguishes reported allocations, estimates and historical log entries, since a value captured when a model starts does not necessarily describe current residency.</p>



<p class="wp-block-paragraph">The application provides per-device telemetry, per-process activity and separate system RAM readings. Operators can export JSON snapshots, compare them and record sessions for later analysis. Supported platforms and available counters vary by driver, operating system and accelerator. The repository includes NVIDIA, AMD and Intel backends, alongside support for specific additional hardware configurations.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=GCkdiHk6fUY">NVIDIA’s Nsight Compute memory-analysis tutorial</a> explores memory bandwidth and cache behavior.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/GCkdiHk6fUY?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph">NVIDIA Developer&#8217;s January 2024 memory-analysis tutorial explains memory bandwidth and cache behavior through Nsight Compute. Kernel profiling complements process-level monitoring; the video does not demonstrate gputaskman.</p>



<h2 class="wp-block-heading">Why an unknown reading is not zero</h2>



<p class="wp-block-paragraph">Version 0.4.5 corrects several attribution problems involving Windows Subsystem for Linux, macOS Metal queries and NVIDIA&#8217;s management interface. When a data source fails, presenting the result as zero can imply that a resource is free even though its occupancy is unknown. Preserving uncertainty is especially important in shared infrastructure, where inaccurate process ownership can lead to incorrect capacity decisions.</p>



<p class="wp-block-paragraph">The software remains experimental, and its developers document platform-specific gaps. Operators should compare its output with vendor telemetry, inspect counter provenance and redact sensitive process information before sharing recordings. Related reporting includes our coverage of <a href="https://bitcoinversus.tech/2026/11/22/llama-cpp-1-0-ggml-cpp-local-ai-inference-stable-library-2026/">llama.cpp</a>, <a href="https://bitcoinversus.tech/2026/11/20/atlaskv-1-billion-knowledge-graph-triples-20gb-gpu-rag-2026/">AtlasKV&#8217;s knowledge storage approach</a>, <a href="https://bitcoinversus.tech/2026/11/20/how-many-facts-fit-in-gpu-memory-atlaskv-20gb-vram-comparison-2026/">GPU memory capacity</a> and <a href="https://bitcoinversus.tech/2026/11/20/penguin-marvell-16tb-photonic-shared-memory-gpu-sc26-2026/">photonic shared-memory infrastructure</a>. GPU Task Manager offers a practical diagnostic layer, not a substitute for application profiling or independently validated benchmarks.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="300" height="266" data-attachment-id="24026" data-permalink="https://bitcoinversus.tech/screenshot-2/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-meta="{&quot;caption&quot;:&quot;Screenshot&quot;,&quot;created_timestamp&quot;:&quot;1791788441&quot;,&quot;title&quot;:&quot;Screenshot&quot;,&quot;orientation&quot;:&quot;1&quot;}" data-image-title="BitcoinVersus.Tech Donation QR Footer" data-image-description="&lt;p&gt;Mandatory BitcoinVersus.Tech QR CODE FOOTER LAW image for the footer of every published post.&lt;/p&gt;
" data-image-caption="&lt;p&gt;Screenshot&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=300%2C266&#038;ssl=1" alt="BitcoinVersus.Tech donation QR code" class="wp-image-24026" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/img_06542.jpeg?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 300px) 100vw, 300px" /></figure>
