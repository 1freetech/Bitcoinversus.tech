---
title: "TornadoVM 8 Replaces Graal With a Java GPU Compiler"
date: 2026-11-05
published: "2026-11-05T03:48:07"
modified: "2026-11-06T14:03:39"
wordpress_post_id: 29553
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/05/tornadovm-8-tc-java-gpu-compiler-replaces-graal-cuda-opencl-metal/"
featured_media_id: 29540
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">The TornadoVM team released <strong>TornadoVM 8.0.0 on October 26, 2026</strong>, replacing a decade-old Graal-based compiler with TC, a pure-Java compiler for GPU workloads. The team explained the change in its <a href="https://www.tornadovm.org/blogs/tornadovm-8-0-0-tc-tornadovm-compiler">October 27 technical announcement</a>, describing output targeting NVIDIA CUDA C++, OpenCL C and Apple Metal Shading Language. TornadoVM remains a Java accelerator framework rather than an alternative Java language or standalone GPU driver.</p>



<p class="wp-block-paragraph"><strong>What is TornadoVM?</strong> TornadoVM is an open-source Java framework that sends suitable parallel computations to graphics processors and other supported accelerators. Instead of rewriting an entire application in CUDA or OpenCL, developers describe compatible workloads in Java while TornadoVM generates device-specific code and coordinates execution and data movement. The technology targets compute-heavy tasks such as numerical processing, simulations and machine-learning workloads.</p>

<p class="wp-block-paragraph">Application interfaces such as TaskGraph, TornadoExecutionPlan, KernelContext and the @Parallel and @Reduce annotations remain supported. Developers can keep their existing Java kernels while the runtime builds code for supported GPUs. Readers can revisit the <a href="https://bitcoinversus.tech/2026/10/08/osjava-001-what-is-java-source-code-bytecode-jvm-jdk-first-program/">Java source, bytecode and JVM fundamentals</a> to understand where a GPU compiler enters the execution pipeline.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/oRVtTEbtt_Y?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph"><em>Devoxx hosts Christos Kotselidis and Mary Xekalaki explaining how Java applications use TornadoVM for GPU acceleration. Recorded March 2026, before TC shipped.</em></p>



<p class="wp-block-paragraph">The compiler now parses Java class files directly, constructs an intermediate representation using static single assignment, runs optimization passes and emits target-specific source code. Project maintainers say the removal of Graal and JVMCI simplifies JDK support and tooling. The main compiler replacement touched 1,218 files, with 40,166 lines added and 119,699 removed, according to their development record.</p>



<p class="wp-block-paragraph">Regression tests show measurable but carefully bounded changes. On an NVIDIA RTX 4090, CUDA tests passed rose from 1,516 with Graal to 1,539 with TC, an increase of 23. OpenCL tests on the same GPU increased from 1,027 to 1,057, an increase of 30. Intel UHD 770 OpenCL passes moved from 932 to 934. The authors also disclosed 941 Metal passes against a previous 942, without a new Metal run after Graal was removed. Test counts measure compatibility coverage rather than throughput or energy efficiency.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1024" height="555" data-attachment-id="29542" data-permalink="https://bitcoinversus.tech/tornadovm-8-tc-graal-backend-tests-1200x650/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/tornadovm-8-tc-graal-backend-tests-1200x650-1.png?fit=1200%2C650&amp;ssl=1" data-orig-size="1200,650" data-comments-opened="1" data-image-title="TornadoVM 8.0 compiler comparison — test pass counts" data-image-description="&lt;p&gt;Original data visualization from TornadoVM v8.0.0 official compiler release post Oct. 27 2026: Graal vs TC tests passed, CUDA RTX 4090 1516 vs 1539, OpenCL RTX 4090 1027 vs 1057, OpenCL Intel UHD 770 932 vs 934. Source: https://www.tornadovm.org/blogs/tornadovm-8-0-0-tc-tornadovm-compiler&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/tornadovm-8-tc-graal-backend-tests-1200x650-1.png?fit=1024%2C555&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/tornadovm-8-tc-graal-backend-tests-1200x650-1.png?resize=1024%2C555&#038;ssl=1" alt="Chart of Graal and TC compiler regression-test counts on CUDA and OpenCL with zero baseline" class="wp-image-29542" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/tornadovm-8-tc-graal-backend-tests-1200x650-1.png?w=1200&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/tornadovm-8-tc-graal-backend-tests-1200x650-1.png?resize=125%2C68&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/tornadovm-8-tc-graal-backend-tests-1200x650-1.png?resize=300%2C163&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/tornadovm-8-tc-graal-backend-tests-1200x650-1.png?resize=768%2C416&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/tornadovm-8-tc-graal-backend-tests-1200x650-1.png?resize=1024%2C555&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>TornadoVM 8.0 regression-test counts compare the old Graal compiler and new TC on matching GPU backends. Higher test passes do not establish faster application speed. Data: <a href="https://www.tornadovm.org/blogs/tornadovm-8-0-0-tc-tornadovm-compiler">TornadoVM team</a>, October 27, 2026.</em></figcaption></figure>



<p class="wp-block-paragraph">TornadoVM reported selected jitLLM workloads delivering 1.06 to 1.14 times Graal&#8217;s throughput on CUDA. Separately, a small CUDA program on an RTX 4090 started and completed in approximately 0.3 seconds using a Project Leyden ahead-of-time cache or GraalVM Native Image, compared with about 0.6 seconds under the conventional JVM. The findings are <a href="https://www.tornadovm.org/blogs/fast-start-up-for-gpu-java-tornadovm-leyden-graalvm-native-image">project-run demonstrations</a>, not independent performance measurements across all Java programs.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/6SPnBmQrYEk?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<p class="wp-block-paragraph"><em>Devoxx conference presentation covering Java access to NVIDIA libraries through TornadoVM&#8217;s Hybrid API, October 2026. Background context rather than a TornadoVM 8 benchmark.</em></p>



<p class="wp-block-paragraph">With the new architecture, TornadoVM supports JDK 21 through 27 and exposes tc emit for inspecting compiled kernels without a GPU attached. Its tornado-selftest utility runs small workloads against available devices and compares results with JVM execution, optionally exporting a JSON report. Developers still need compatible GPU drivers and must test numerical correctness, memory transfers and actual workload performance before deployment. Native Image support does not yet cover certain JNI-based accelerator libraries or Windows.</p>



<p class="wp-block-paragraph">The underlying challenge is choosing the right processing hardware. BitcoinVersus.Tech&#8217;s <a href="https://bitcoinversus.tech/2026/10/14/cpu-vs-gpu-vs-npu-vs-tpu/">CPU, GPU, NPU and TPU comparison</a> explains why parallel workloads can behave differently from ordinary sequential programs. Another compiler project, <a href="https://bitcoinversus.tech/2026/11/02/perry-native-typescript-compiler-per-unit-analysis-richards-proofs-october-2026/">Perry&#8217;s native TypeScript compiler</a>, illustrates an independent approach to language-toolchain modernization; its benchmarks cannot be compared directly with GPU kernel tests.</p>



<p class="wp-block-paragraph">The key developer benefit is continued Java API compatibility with a smaller, more inspectable compiler stack. However, broad adoption will depend on reliable backend support, straightforward diagnostics, and reproducible performance on diverse hardware. The importance of independent code review is also familiar from BitcoinVersus.Tech&#8217;s <a href="https://bitcoinversus.tech/2026/10/10/ai-coding-agents-more-code-human-review-bottleneck-software-output/">analysis of AI coding-agent review demands</a>. New workloads and third-party tests will reveal how consistently TC delivers its intended improvements.</p>



<p class="wp-block-paragraph"><em><strong>BitcoinVersus.Tech Editor&#8217;s Note:</strong> We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiatives, please donate using the QR code provided</em></p>



<p class="wp-block-paragraph">To donate 5,000 sats, open this page on another screen and scan the QR code below with your mobile Bitcoin wallet. If your wallet supports scanning a saved image, you can save the QR image and scan it from your phone instead.</p>



<figure class="wp-block-image size-full"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="BitcoinVersus.Tech original 5,000-satoshi donation QR code" class="wp-image-24043" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /></figure>



<p class="wp-block-paragraph"><em>For best QR-code scanning results, please scan this donation code from a desktop or larger screen. Mobile screens may prevent camera recognition. Verify the receiving address <strong>3C9o19EH5HSiwEPyCTmEKzxhNCbo2X6TTb</strong> before sending.</em></p>



<p class="wp-block-paragraph"><em>Disclaimer: BitcoinVersus.Tech is not a financial advisor. This media platform reports on financial subjects purely for informational purposes.</em></p>
