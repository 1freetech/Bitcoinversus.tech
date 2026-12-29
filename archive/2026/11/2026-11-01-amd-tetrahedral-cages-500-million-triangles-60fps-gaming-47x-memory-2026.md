---
title: "AMD Ray-Traces 500 Million Moving Triangles at 60 FPS Using 47× Less BVH Memory"
date: 2026-11-01
published: "2026-11-01T18:56:10"
modified: "2026-11-01T18:56:10"
wordpress_post_id: 28382
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/01/amd-tetrahedral-cages-500-million-triangles-60fps-gaming-47x-memory-2026/"
featured_media_id: 28377
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph"><a href="https://gpuopen.com/learn/how-tetrahedral-cages-significantly-reduce-bvh-memory-usage/">AMD graphics researcher Holger Gruen</a> demonstrated a technique for ray-tracing roughly <strong>500 million independently animated foliage triangles at more than 60 frames per second</strong> on a Radeon RX 9070 XT. Highlighted again in an <a href="https://blog.siggraph.org/2026/10/amd-nvidia-and-ai-rework-rendering.html">October 29, 2026 graphics analysis</a>, the research could make dense forests and reactive vegetation more practical for future PC games.</p>



<p class="wp-block-paragraph">In AMD’s September 17 demonstration, about 25,000 plants respond to different wind conditions. The full-detail scene contains roughly 2.8 billion triangles, but level-of-detail selection reduces the ray-traced workload to around 500 million per frame at 1080p. These are <strong>research-demo results</strong>, not benchmarks from a shipping game.</p>



<h2 class="wp-block-heading">A 47-Fold Reduction in Ray-Tracing Memory</h2>



<p class="wp-block-paragraph">Conventional animation requires updating many bounding-volume hierarchies (BVHs), structures used to accelerate ray intersection tests. AMD estimates that a traditional representation of this foliage scene could need up to <strong>80 GB of BVH memory</strong>. Its tetrahedral-cage method used approximately <strong>1.7 GB</strong>, a roughly 47-fold difference under the stated comparison.</p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="2400" height="1260" data-attachment-id="28373" data-permalink="https://bitcoinversus.tech/amd-raytracing-cages-bvh-memory-before-after-dumbbell-chart/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/amd-raytracing-cages-bvh-memory-before-after-dumbbell-chart.png?fit=2400%2C1260&amp;ssl=1" data-orig-size="2400,1260" data-comments-opened="1" data-image-title="AMD BVH Memory — Before/After Dumbbell Comparison" data-image-description="" data-image-caption="&lt;p&gt;BitcoinVersus.Tech dumbbell chart from AMD GPUOpen&amp;#8217;s September 17, 2026 foliage demonstration. Up to 80 GB is a counterfactual conventional representation estimate; about 1.7 GB is cage BVH memory, not total VRAM use.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/amd-raytracing-cages-bvh-memory-before-after-dumbbell-chart.png?fit=1024%2C538&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/amd-raytracing-cages-bvh-memory-before-after-dumbbell-chart.png?resize=2400%2C1260&#038;ssl=1" alt="Dumbbell chart comparing conventional estimated BVH memory up to 80 GB and AMD tetrahedral cage BVH memory near 1.7 GB for animated vegetation" class="wp-image-28373" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/amd-raytracing-cages-bvh-memory-before-after-dumbbell-chart.png?w=2400&amp;ssl=1 2400w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/amd-raytracing-cages-bvh-memory-before-after-dumbbell-chart.png?resize=125%2C66&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/amd-raytracing-cages-bvh-memory-before-after-dumbbell-chart.png?resize=300%2C158&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/amd-raytracing-cages-bvh-memory-before-after-dumbbell-chart.png?resize=768%2C403&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/amd-raytracing-cages-bvh-memory-before-after-dumbbell-chart.png?resize=1024%2C538&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/amd-raytracing-cages-bvh-memory-before-after-dumbbell-chart.png?resize=1536%2C806&amp;ssl=1 1536w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/amd-raytracing-cages-bvh-memory-before-after-dumbbell-chart.png?resize=2048%2C1075&amp;ssl=1 2048w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/amd-raytracing-cages-bvh-memory-before-after-dumbbell-chart.png?resize=1200%2C630&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/amd-raytracing-cages-bvh-memory-before-after-dumbbell-chart.png?resize=1320%2C693&amp;ssl=1 1320w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>BitcoinVersus.Tech original paired-comparison graphic using <a href="https://gpuopen.com/learn/how-tetrahedral-cages-significantly-reduce-bvh-memory-usage/">AMD GPUOpen’s September 17 data</a> and the <a href="https://bitcoinversus.tech/2026/10/31/40-types-of-charts-explained-visual-guide-examples/">Chart Atlas</a>. The 80 GB conventional figure is an estimated equivalent structure size, not actual allocation on the test GPU.</em></figcaption></figure>



<p class="wp-block-paragraph">Rather than move every vertex, the engine deforms a lightweight tetrahedral cage around complex geometry. Rays are mathematically transformed into a reusable reference mesh, reducing acceleration-structure updates. The trade-off is less precise deformation control than full per-vertex animation.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/r6NtvrLNA8Q?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>


<p class="wp-block-paragraph"><em>Original High-Performance Graphics 2026 presentation, “Ray Tracing Massive Amounts of Animated Geometry,” published July 30. Researchers explain the technique; the video is not gameplay from a released title.</em></p>



<h2 class="wp-block-heading">Why the 60 FPS Budget Matters</h2>



<p class="wp-block-paragraph">AMD reports BVH updates taking approximately <strong>3.3 milliseconds</strong> with cages, compared with more than 300 milliseconds for conventional dense updates. At 60 FPS, each frame lasts about 16.67 milliseconds. The cage’s reported update cost occupies roughly 20% of that nominal budget, leaving time for tracing, shading and other processing—not a guarantee of unused GPU capacity.</p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="2400" height="1260" data-attachment-id="28374" data-permalink="https://bitcoinversus.tech/amd-tetrahedral-cages-3-3ms-of-16-67ms-60fps-frame-budget-donut/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/amd-tetrahedral-cages-3-3ms-of-16-67ms-60fps-frame-budget-donut.png?fit=2400%2C1260&amp;ssl=1" data-orig-size="2400,1260" data-comments-opened="1" data-image-title="AMD Cage BVH Update Time Within 60 FPS Frame Budget" data-image-description="" data-image-caption="&lt;p&gt;BitcoinVersus.Tech illustrative 60 FPS frame-budget calculation: AMD reports ~3.3 ms BVH updates; 16.67 ms is a nominal 60 FPS frame. Remaining segment is a budget, not observed idle GPU time. Conventional updates exceed 300 ms and cannot fit.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/amd-tetrahedral-cages-3-3ms-of-16-67ms-60fps-frame-budget-donut.png?fit=1024%2C538&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/amd-tetrahedral-cages-3-3ms-of-16-67ms-60fps-frame-budget-donut.png?resize=2400%2C1260&#038;ssl=1" alt="Doughnut chart showing AMD's approximately 3.3 millisecond BVH update time within a nominal 16.67 millisecond 60fps frame time, with 13.37 milliseconds for other tasks" class="wp-image-28374" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/amd-tetrahedral-cages-3-3ms-of-16-67ms-60fps-frame-budget-donut.png?w=2400&amp;ssl=1 2400w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/amd-tetrahedral-cages-3-3ms-of-16-67ms-60fps-frame-budget-donut.png?resize=125%2C66&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/amd-tetrahedral-cages-3-3ms-of-16-67ms-60fps-frame-budget-donut.png?resize=300%2C158&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/amd-tetrahedral-cages-3-3ms-of-16-67ms-60fps-frame-budget-donut.png?resize=768%2C403&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/amd-tetrahedral-cages-3-3ms-of-16-67ms-60fps-frame-budget-donut.png?resize=1024%2C538&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/amd-tetrahedral-cages-3-3ms-of-16-67ms-60fps-frame-budget-donut.png?resize=1536%2C806&amp;ssl=1 1536w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/amd-tetrahedral-cages-3-3ms-of-16-67ms-60fps-frame-budget-donut.png?resize=2048%2C1075&amp;ssl=1 2048w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/amd-tetrahedral-cages-3-3ms-of-16-67ms-60fps-frame-budget-donut.png?resize=1200%2C630&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/amd-tetrahedral-cages-3-3ms-of-16-67ms-60fps-frame-budget-donut.png?resize=1320%2C693&amp;ssl=1 1320w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>BitcoinVersus.Tech frame-budget model derived from AMD’s reported ~3.3 ms BVH update time. The remainder is a mathematical budget, <strong>not measured GPU idle time</strong>; conventional updates reportedly exceed 300 ms.</em></figcaption></figure>



<p class="wp-block-paragraph">AMD has not announced native support in major engines or retail games. Its <a href="https://gpuopen.com/learn/ray-tracing-massive-amounts-animated-geometry/">technical paper</a> describes future developer tooling, including DirectX Raytracing samples and a C++ cage-building library. Unlike <a href="https://bitcoinversus.tech/2026/11/01/nvidia-rtx-remix-1-6-minecraft-java-path-tracing-dlss-2026/">NVIDIA’s RTX Remix</a>, this is an experimental geometry-animation method rather than an available game modification package.</p>



<p class="wp-block-paragraph">For a comparison with today’s <a href="https://bitcoinversus.tech/2026/10/14/top-10-games-best-graphics-2026/">highest-fidelity games</a>, the crucial next step is independent testing in real engines, including how much animation quality is lost and whether crowded forests maintain stable frame pacing. It tackles a different bottleneck from <a href="https://bitcoinversus.tech/2026/10/03/gaming-gears-of-war-e-day-advanced-shader-delivery-95-percent/">shader compilation stutter</a>.</p>



<h2 class="wp-block-heading">BitcoinVersus.Tech</h2>



<p class="wp-block-paragraph"><em><strong>BitcoinVersus.Tech Editor&#8217;s Note:</strong> We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support our work and help further secure the integrity of our research initiatives, please scan the QR code below to donate 5,000 sats. For best results, scan the QR code from a laptop or larger screen.</em></p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="Original BitcoinVersus.Tech donation QR code for 5,000 sats" class="wp-image-24043" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Original BitcoinVersus.Tech donation QR.</em></figcaption></figure>



<p class="wp-block-paragraph"><em>Bitcoin address: <strong>3C9o19EH5HSiwEPyCTmEKzxhNCbo2X6TTb</strong>. On a phone, open the QR image on another screen or copy and verify the address in your wallet before sending.</em></p>



<p class="wp-block-paragraph"><em>BitcoinVersus.tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</em></p>
