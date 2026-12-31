---
title: "SpacemiT Brings 46 RISC-V Cores to the Server Market"
date: 2026-11-25
published: "2026-11-25T14:33:06"
modified: "2026-12-13T07:42:11"
wordpress_post_id: 35399
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/25/spacemit-v100-46-core-risc-v-server-cpu-2026/"
featured_media_id: 35397
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph"><strong>PROCESSORS | NOVEMBER 25, 2026</strong></p>



<p class="wp-block-paragraph">A new processor from SpacemiT expands the range of architectures available to server designers. Introduced at the RISC-V Summit China in October, the V100 combines 46 CPU cores with eight DDR5 memory channels and high-speed peripheral connectivity. The <a href="https://www.globenewswire.com/news-release/2026/10/20/3384813/0/en/spacemit-launches-46-core-v100-risc-v-server-cpu.html">October 20 manufacturer announcement</a> describes server platforms aimed at conventional computing, accelerator-hosting and storage workloads.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/Mx7RWaIsRyw?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>RISC-V International&#8217;s 2025 North American summit report featuring SpacemiT. Historical context, predating the V100 launch. <a href="https://www.youtube.com/watch?v=Mx7RWaIsRyw">Original source</a>.</em></figcaption></figure>


<p class="wp-block-paragraph">RISC-V is an openly specified instruction set architecture. A processor designer may implement compatible hardware without adopting a particular vendor&#8217;s microarchitecture. The distinction matters because multiple companies can develop independent CPU designs while sharing compilers, operating systems and applications.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1935" height="1228" data-attachment-id="35396" data-permalink="https://bitcoinversus.tech/spacemit-v100-riscv-summit-china-2026/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/spacemit-v100-riscv-summit-china-2026.png?fit=1935%2C1228&amp;ssl=1" data-orig-size="1935,1228" data-comments-opened="1" data-image-title="SpacemiT V100 summit announcement" data-image-description="" data-image-caption="&lt;p&gt;SpacemiT presenting its processor lineup at RISC-V Summit China 2026. Source: SpacemiT via GlobeNewswire.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/spacemit-v100-riscv-summit-china-2026.png?fit=1024%2C650&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/spacemit-v100-riscv-summit-china-2026.png?resize=1935%2C1228&#038;ssl=1" alt="SpacemiT presenting V100 at the 2026 RISC-V Summit China" class="wp-image-35396" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/spacemit-v100-riscv-summit-china-2026.png?w=1935&amp;ssl=1 1935w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/spacemit-v100-riscv-summit-china-2026.png?resize=125%2C79&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/spacemit-v100-riscv-summit-china-2026.png?resize=300%2C190&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/spacemit-v100-riscv-summit-china-2026.png?resize=768%2C487&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/spacemit-v100-riscv-summit-china-2026.png?resize=1024%2C650&amp;ssl=1 1024w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/spacemit-v100-riscv-summit-china-2026.png?resize=1536%2C975&amp;ssl=1 1536w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/spacemit-v100-riscv-summit-china-2026.png?resize=1200%2C762&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/spacemit-v100-riscv-summit-china-2026.png?resize=1320%2C838&amp;ssl=1 1320w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption">SpacemiT presents its processor lineup at RISC-V Summit China in October 2026. Source: SpacemiT via GlobeNewswire.</figcaption></figure>



<h2 class="wp-block-heading">Two different core designs in one processor</h2>



<p class="wp-block-paragraph">The <a href="https://spacemit.com/products/keystone/v100">V100 product specifications</a> identify two core types: six XiangShan Kunminghu V2R2 cores running at up to 2.1 GHz and 40 SpacemiT X100 cores running at up to 2.4 GHz. The heterogeneous layout also incorporates 64 MB of system-level cache.</p>



<p class="wp-block-paragraph">Higher clock frequency alone does not establish which core completes more work. Instruction scheduling, execution resources, cache behavior and workload dependencies affect throughput. A scheduler must account for differences between core types when assigning latency-sensitive or parallel tasks.</p>



<p class="wp-block-paragraph">The processor can be deployed in a dual-socket configuration, giving a system 92 cores. Cache coherence allows participating processors to maintain a consistent view of shared memory, but cross-socket traffic can introduce additional latency. Applications that distribute memory allocations intelligently may benefit from keeping data near the cores that use it.</p>



<h2 class="wp-block-heading">A server designed to move data</h2>



<p class="wp-block-paragraph">Each socket provides eight DDR5 channels and 52 PCIe 5.0 lanes. Independent reporting by <a href="https://www.phoronix.com/news/SpacemiT-V100">Phoronix</a> identifies DDR5-4800 memory and a 12 nm manufacturing process. Eight channels running at 4,800 million transfers per second with a 64-bit data width yield a theoretical combined bandwidth of 307.2 GB/s, excluding protocol and workload effects. Measured application bandwidth will generally be lower.</p>



<p class="wp-block-paragraph">SpacemiT&#8217;s G5201 accelerator server accommodates eight double-width accelerator cards, according to the launch announcement. A server can distribute accelerator connections using PCIe switches; physical card capacity does not imply that every device receives an independent full-width connection directly to one CPU.</p>





<h2 class="wp-block-heading">Linux compatibility is as important as silicon</h2>



<p class="wp-block-paragraph">SpacemiT claims compatibility with the RVA23 profile and server boot specifications, along with upstream Linux KVM virtualization support. Standardized boot interfaces and upstream drivers can reduce the engineering work needed to deploy a different processor family. Compatibility still requires application binaries, firmware, device drivers and management software to be tested together.</p>



<p class="wp-block-paragraph">Earlier BitcoinVersus.Tech coverage examined <a href="https://bitcoinversus.tech/2026/10/01/amd-rocm-sifive-risc-v-datacenter-server/">AMD ROCm on a SiFive RISC-V server</a>, <a href="https://bitcoinversus.tech/2026/10/01/nuvacore-warpcore-core-first-cpu-isa/">NUVACORE&#8217;s instruction-set-independent design strategy</a>, <a href="https://bitcoinversus.tech/2026/11/05/infineon-unveils-risc-v-automotive-chip-platform/">Infineon&#8217;s automotive RISC-V platform</a> and <a href="https://bitcoinversus.tech/2026/11/18/rocky-linux-10-3-post-quantum-security-server-tools-2026/">enterprise Linux security and management</a>. Together, those developments illustrate the relationship between processor diversity and software portability.</p>



<h2 class="wp-block-heading">The competitive test</h2>



<p class="wp-block-paragraph">The V100 introduces another option for server procurement, but the launch does not establish parity with contemporary Xeon, EPYC or Arm server processors. Buyers need independent measurements of workload throughput, power consumption at the wall, latency, memory bandwidth and total ownership cost. The meaningful milestone is a server-oriented RISC-V implementation with standard interfaces, rather than proof of industry-leading performance.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>


<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="BitcoinVersus.Tech donation QR code" class="wp-image-24043" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption">Support independent research.</figcaption></figure>
