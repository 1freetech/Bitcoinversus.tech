---
title: "Developer Replaces Linux With a 24 KB Assembly OS for AI Inference"
date: 2026-11-26
published: "2026-11-26T07:24:50"
modified: "2026-11-26T07:24:50"
wordpress_post_id: 35621
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/26/llm-asm-qwen3-24kb-assembly-ai-os-linux-54-percent-2026/"
featured_media_id: 35618
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Software developer Alexey Fateev presented a specialized operating system on November 25, 2026, that starts directly into a Qwen3-0.6B language-model session without a Linux guest kernel. The project, llm.asm, implements its inference runtime and operating-system code in x86-64 assembly. Fateev reports up to 54% higher CPU decoding throughput than llama.cpp running under Linux on the same AMD EPYC 7642 machine.</p>



<figure class="wp-block-embed is-type-rich is-provider-twitter wp-block-embed-twitter"><div class="wp-block-embed__wrapper">
<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-dnt="true"><p lang="en" dir="ltr">I deleted Linux completely, baked Qwen3-0.6B into a 24 KB pure x86-64 assembly OS, and it runs up to 54% faster than native Linux llama.cpp.<br><br>The entire Multiboot OS binary (asm-llm-os.elf) is 24,252 bytes, written from scratch without Linux, Windows, C, Rust, or libc. It boots… <a href="https://t.co/q0t2E5GNyb">pic.twitter.com/q0t2E5GNyb</a></p>&mdash; Alexey Fateev (@superalesha) <a href="https://x.com/superalesha/status/2125682626056839259?ref_src=twsrc%5Etfw">November 25, 2026</a></blockquote><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div><figcaption class="wp-element-caption">Original November 25 announcement by @superalesha. <a href="https://x.com/superalesha/status/2125682626056839259">Open on X.</a></figcaption></figure>



<h2 class="wp-block-heading">What actually fits inside 24 KB?</h2>



<p class="wp-block-paragraph">According to the <a href="https://github.com/alesha-pro/llm.asm">MIT-licensed project repository</a>, the default stripped executable occupies 24,252 bytes, approximately 23.68 KiB. It contains the specialized kernel and inference code, not the complete model. Qwen3’s quantized weights and associated data occupy another 613.66 MiB in a separate file. The project also allocates memory for cached attention state and temporary computation.</p>



<p class="wp-block-paragraph">The kernel initializes processor execution, creates memory mappings and starts additional cores through the local Advanced Programmable Interrupt Controller. It provides basic VGA console, PS/2 keyboard and serial interfaces for interactive chat. Reported kernel initialization takes 74–94 milliseconds; loading an ISO and starting a virtual machine can take considerably longer.</p>



<h2 class="wp-block-heading">How the performance compares with Linux</h2>



<p class="wp-block-paragraph">The repository describes a CPU-only benchmark with a 34-token prompt and 64 generated tokens, using the Q8_0 model on AMD EPYC 7642. The published comparison uses three-run averages, with different model-file layouts for the two runtimes. The standalone kernel runs inside a QEMU/KVM guest for the EPYC comparison.</p>



<figure class="wp-block-table"><table><thead><tr><th>Threads / vCPUs</th><th>Linux llama.cpp (tok/s)</th><th>Assembly OS (tok/s)</th><th>Increase</th></tr></thead><tbody><tr><td>1</td><td>16.63</td><td>23.67</td><td>42.3%</td></tr><tr><td>4</td><td>51.08</td><td>78.89</td><td>54.4%</td></tr><tr><td>8</td><td>80.79</td><td>118.08</td><td>46.2%</td></tr><tr><td>16</td><td>103.03</td><td>134.94</td><td>31.0%</td></tr></tbody></table><figcaption class="wp-element-caption">Source: llm.asm repository, November 25–26, 2026. Developer-reported decode throughput, not independently reproduced. Increases calculated relative to llama.cpp.</figcaption></figure>



<p class="wp-block-paragraph">Four threads produced the largest relative gain among the four configurations shown. At 16 threads, throughput reached 134.94 tokens per second, about 31% ahead of the corresponding llama.cpp result. The assembly inference program also runs under Linux and already outperforms the selected llama.cpp baseline by approximately 18–36% across the tested thread counts. Removing Linux therefore cannot account for the entire observed difference.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="720" height="400" data-attachment-id="35619" data-permalink="https://bitcoinversus.tech/llm-asm-qwen3-proxmox-console/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/llm-asm-qwen3-proxmox-console.png?fit=720%2C400&amp;ssl=1" data-orig-size="720,400" data-comments-opened="1" data-image-title="llm.asm diskless Proxmox demonstration" data-image-description="" data-image-caption="&lt;p&gt;Developer screenshot: Alexey Fateev, llm.asm repository. Diskless Proxmox guest on Intel Xeon.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/llm-asm-qwen3-proxmox-console.png?fit=720%2C400&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/llm-asm-qwen3-proxmox-console.png?resize=720%2C400&#038;ssl=1" alt="Developer screenshot of a diskless Proxmox guest running Qwen3" class="wp-image-35619" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/llm-asm-qwen3-proxmox-console.png?w=720&amp;ssl=1 720w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/llm-asm-qwen3-proxmox-console.png?resize=125%2C69&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/llm-asm-qwen3-proxmox-console.png?resize=300%2C167&amp;ssl=1 300w" sizes="auto, (max-width: 720px) 100vw, 720px" /><figcaption class="wp-element-caption">Diskless Proxmox demonstration on Intel Xeon hardware. Source: Alexey Fateev, llm.asm repository. Featured cover separately shows the QEMU/KVM console.</figcaption></figure>



<h2 class="wp-block-heading">Why a specialized kernel can be faster</h2>



<p class="wp-block-paragraph">The optimized runtime combines integer vector operations, compact weight scales, predictable memory access and parallel attention. Its memory mappings use 2 MiB pages, reducing potential translation overhead relative to 4 KiB mappings. Fateev attributes an additional performance gain to the standalone configuration. Separating the effects would require matching numerical kernels, page sizes, processor affinity, memory layout and virtualization conditions.</p>



<p class="wp-block-paragraph">The project reports matching 64 greedy output tokens against a PyTorch FP32 reference, with cosine similarity of 0.99965 for the optimized inference implementation. A short correctness test does not establish accuracy across all prompts or models.</p>



<h2 class="wp-block-heading">A dedicated AI appliance, not a general-purpose Linux replacement</h2>



<p class="wp-block-paragraph">As <a href="https://pc.watch.impress.co.jp/docs/news/2159364.html">PC Watch reports</a>, the kernel lacks ordinary disk drivers and runs from memory. Its minimal design is useful for exploring inference appliances, but it does not supply the broad networking, application isolation, device support or service management expected from a general-purpose operating system. A diskless guest also still relies on its hypervisor host.</p>



<p class="wp-block-paragraph">Related coverage includes <a href="https://bitcoinversus.tech/2026/11/26/amd-fastflowlm-1-0-13-ryzen-gpu-npu-local-ai-2026/">AMD local AI acceleration</a>, <a href="https://bitcoinversus.tech/2026/11/26/synaptics-astra-sr200-xmcu-integrated-dram-edge-ai-2026/">memory-integrated microcontrollers</a>, <a href="https://bitcoinversus.tech/2026/11/26/tendrils-compute-30-million-parallel-interaction-nets-processor-vine-2026/">alternative parallel processors</a> and <a href="https://bitcoinversus.tech/2026/11/26/efinix-sapphire-rv64-configurable-64-bit-risc-v-fpga-2026/">configurable RISC-V processors</a>. The open-source experiment demonstrates how far a workload-specific software stack can be reduced, while leaving broader performance and security questions for independent testing.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="BitcoinVersus.Tech donation QR code" class="wp-image-24043" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption">Support independent research.</figcaption></figure>
