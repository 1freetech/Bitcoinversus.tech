---
title: "Andes Slows Cuzco RISC-V Server Processor Development to Prioritize AI"
date: 2026-11-29
published: "2026-11-29T09:51:09"
modified: "2026-12-29T21:23:04"
wordpress_post_id: 36965
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/29/andes-cuzco-risc-v-server-processor-development-ai-priorities-november-2026/"
featured_media_id: 64121
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Andes Technology is slowing development of its high-performance Cuzco RISC-V processor design while redirecting engineering capacity toward its artificial intelligence business. Chief Technology Officer Charlie Su disclosed the change in a <a href="https://www.eetimes.com/andes-waits-for-market-momentum-for-cuzco-cpu/">November 2, 2026, EE Times interview</a>. The decision illustrates a commercial constraint on open instruction-set adoption: designing a competitive CPU does not guarantee enough customers will license it. The development contrasts with the physical test hardware recently shown by <a href="https://bitcoinversus.tech/2026/11/29/nextsilicon-arbel-risc-v-sc26-test-chip-64-128-core-server-cpu-2026/">NextSilicon for its Arbel server processor</a>.</p>

<h2 class="wp-block-heading">A high-performance core, not a finished server</h2>

<p class="wp-block-paragraph">Andes originally disclosed Cuzco at Hot Chips in 2025 and subsequently described the architecture in its <a href="https://www.andestech.com/en/2025/10/18/andes-showcases-expanding-risc-v-ecosystem-and-next-generation-cuzco-high-performance-cpu-at-risc-v-summit-north-america-2025/">RISC-V Summit announcement</a>. The design implements out-of-order execution, a technique that allows independent instructions to proceed while others wait for operands or memory. A processor must nevertheless preserve architectural correctness when instructions complete. Effective branch prediction, scheduling, dependency tracking and cache design determine how much parallel work can be extracted from a conventional instruction stream.</p>

<p class="wp-block-paragraph">Cuzco was designed around the RVA23 application-processor profile. Standardized instruction capabilities provide a common software target, but do not guarantee equivalent performance across implementations. The <a href="https://sc25.conference-program.com/presentation/?id=misc193&amp;sess=sess236">SC25 conference presentation</a> described Cuzco as licensable processor intellectual property for integration into customer systems-on-chip. It was not an announcement of general availability for a packaged server CPU.</p>

<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/5lgHrq_5bF8?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">RISC-V Summit 2025 lightning round, including Marc Evans discussing the Cuzco processor architecture. Historical presentation.</figcaption></figure>

<h2 class="wp-block-heading">Why AI accelerators still require conventional processors</h2>

<p class="wp-block-paragraph">Su told EE Times that customer interest following the original Cuzco announcement had converted slowly into commercial licenses. He indicated that Andes would continue the project at a reduced pace, without specifying a new release date. The company is prioritizing nearer-term AI demand, including processor cores used inside accelerator designs.</p>

<p class="wp-block-paragraph">Dedicated matrix engines excel at repeating arithmetic operations across arrays of data. General-purpose processors perform complementary duties: interpreting commands, managing queues, handling exceptions, orchestrating transfers and executing algorithms that do not map efficiently onto fixed-function hardware. A customized core can reduce overhead by combining common operations into specialized instructions, as described in our report on <a href="https://bitcoinversus.tech/2026/11/26/andes-copilot-v7-custom-risc-v-processor-instructions-2026/">Andes&#8217; automated custom instruction framework</a>.</p>

<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/vEriCwB0DWk?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Andes CTO Charlie Su discusses RISC-V general computing and processor designs at the 2025 RISC-V Summit. Historical context, not footage of the 2026 interview.</figcaption></figure>

<h2 class="wp-block-heading">The engineering economics of processor IP</h2>

<p class="wp-block-paragraph">A licensable processor core must support integration, functional verification, synthesis, software tooling and customer-specific validation. A server-class implementation adds substantial requirements for memory management, coherent interconnects, virtualization and reliability. Customers integrating a core into their own silicon must also coordinate the physical design with the manufacturing process and package, an issue illustrated by our coverage of <a href="https://bitcoinversus.tech/2026/11/28/tsmc-a14-pdk-09-boost-cells-2028-2026/">TSMC&#8217;s A14 design kit</a>.</p>

<p class="wp-block-paragraph">The open RISC-V instruction set removes the need to license a proprietary instruction-set architecture, but a commercial implementation can still carry licensing fees and development costs. Neither instruction-set openness nor a promising architectural presentation substitutes for verified silicon measurements, supported software and production qualification.</p>

<p class="wp-block-paragraph">Andes has not announced the cancellation of Cuzco. Its revised priorities instead emphasize an established route into AI infrastructure through embedded control and orchestration, similar in principle to the heterogeneous processing architecture discussed in our <a href="https://bitcoinversus.tech/2026/11/26/nordic-nrf71-nrf7120e-arm-risc-v-axon-wifi-edge-ai-2026/">Nordic edge processor report</a>. Whether Cuzco becomes a commercially competitive server core depends on customer commitments, final implementation and independent validation. No new delivery date or independently measured Cuzco performance was established by the November interview.</p>
