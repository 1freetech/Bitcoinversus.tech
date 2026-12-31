---
title: "Andes Lets Chip Designers Build Custom RISC-V Processor Instructions"
date: 2026-11-26
published: "2026-11-26T06:12:42"
modified: "2026-11-26T06:12:42"
wordpress_post_id: 35573
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/26/andes-copilot-v7-custom-risc-v-processor-instructions-2026/"
featured_media_id: 35569
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Andes Technology announced an expansion of its RISC-V processor customization framework on November 10, 2026. The updated Automated Custom Extension (ACE) environment, powered by COPILOT V7, lets semiconductor developers integrate application-specific operations into compatible processor cores and generate supporting software tools. Rather than announcing a faster retail CPU, the company is offering chip designers a way to change what their processors can execute.</p>



<p class="wp-block-paragraph">The <a href="https://www.andestech.com/en/2026/11/10/andes-technology-introduces-next-generation-andes-automated-custom-extension-to-simplify-domain-specific-risc-v-processor-innovation/">official announcement</a> identifies AI, storage, networking, automotive and embedded computing as target markets. Featured announcement artwork is credited to Andes Technology.</p>



<p class="wp-block-paragraph">For background, RISC-V International published an Andes engineering presentation in October 2024 explaining the earlier ACE design approach. It predates V7. <a href="https://www.youtube.com/watch?v=RqgWShsV25Y">Watch the source presentation on YouTube.</a></p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/RqgWShsV25Y?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<h2 class="wp-block-heading">When software becomes a processor instruction</h2>



<p class="wp-block-paragraph">An instruction set architecture defines the operations a program can request from a processor. RISC-V reserves encoding space for custom operations, allowing a designer to add functionality beyond standardized instruction groups. A recurring mathematical calculation, for example, could be implemented using dedicated circuitry instead of a lengthy sequence of arithmetic instructions.</p>



<p class="wp-block-paragraph">The engineering challenge extends beyond building an arithmetic unit. A processor must recognize the instruction, route operands, manage dependencies and return the result correctly. The compiler and simulator must also understand the operation. According to <a href="https://www.andestech.com/en/products-solutions/andes-custom-extension/">Andes product documentation</a>, COPILOT generates integration logic and development-tool extensions from the designer’s description and hardware implementation. The specialized calculation itself still needs careful design and verification.</p>



<h2 class="wp-block-heading">Vector hardware and different cores</h2>



<p class="wp-block-paragraph">V7 extends customization to vector execution through ACE_RVV. Vector operations process groups of elements, making them attractive for repeated calculations in signal processing and machine learning. Access to floating-point registers and wider instruction encodings gives engineers additional ways to represent calculations and operands. The update also adds conversions between vector data formats with a fourfold element-width relationship.</p>



<p class="wp-block-paragraph">A heterogeneous cluster can now be configured so that different cores contain different custom instructions. An inference-oriented core might include dedicated exponential-function hardware, while a control-oriented core omits it. Avoiding unused logic could reduce silicon area, although actual savings depend on the design. Software must also account for instruction availability when assigning work to cores.</p>



<p class="wp-block-paragraph">An earlier <a href="https://www.youtube.com/watch?v=4KqrM6qyEuc">May 2025 RISC-V International presentation</a> by Andes CTO Charlie Su describes how custom processor operations fit into AI accelerator systems. It provides architectural context, not a benchmark of V7.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/4KqrM6qyEuc?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<h2 class="wp-block-heading">The practical limits</h2>



<p class="wp-block-paragraph">Dedicated instructions can reduce repeated decoding and intermediate data movement, but they are not automatically faster or more energy efficient. Longer instruction encodings may affect instruction-cache pressure, added hardware consumes die area, and numerical approximations must meet application accuracy requirements. Performance depends on the workload, clock rate, implementation and memory hierarchy.</p>



<p class="wp-block-paragraph">Coverage by <a href="https://www.inelectronics.co.uk/andes-expands-custom-risc-v-instruction-development/">IN Electronics &amp; Design</a> on November 11 notes the absence of a standardized comparison for the new version. No independently measured speedup, silicon-area reduction or energy-per-operation result is established by the announcement.</p>



<p class="wp-block-paragraph">Related BitcoinVersus.Tech reporting includes <a href="https://bitcoinversus.tech/2026/11/25/spacemit-v100-46-core-risc-v-server-cpu-2026/">SpacemiT’s server CPU</a>, <a href="https://bitcoinversus.tech/2026/11/25/arm-cortex-m42-helium-vector-edge-ai-microcontrollers-2026/">Arm’s Cortex-M42 vector processor</a>, <a href="https://bitcoinversus.tech/2026/11/25/ambarella-liquid-ai-lfm3-edge-processor-cvflow-november-2026/">Ambarella’s edge AI processors</a> and <a href="https://bitcoinversus.tech/2026/11/25/microchip-rt-polarfire-fpga-risc-v-soc-spaceflight-qualification-2026/">Microchip’s radiation-tolerant RISC-V SoC</a>.</p>



<p class="wp-block-paragraph">The significance of the Andes announcement lies in shortening the path between an algorithm and a custom CPU operation. A common instruction-set foundation can coexist with specialized hardware, provided developers maintain clear compatibility boundaries and validate their designs.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="BitcoinVersus.Tech donation QR code" class="wp-image-24043" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption">Support independent research.</figcaption></figure>
