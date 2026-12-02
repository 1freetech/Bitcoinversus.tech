# SRAM vs. DRAM vs. HBM — v12.0 editorial QA

- WordPress post 39148; title SRAM vs. DRAM vs. HBM: The Memory Architectures Behind AI Inference; status draft. Standalone follow-up; no rotation change. Canonical v12.0, authoring standards excerpt, LieTracker README and first 100 ledger lines reviewed; not exhaustive. WordPress published/draft/pending/future and GitHub search returned related SRAM vs DRAM reference, no matching dedicated inference follow-up in returned results.
- Sources: https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip ; https://usafa-ece.github.io/ece315-book/block2/L16/L16_Computer_Memory.html ; https://www.cerebras.ai/blog/disaggregated-inference ; https://www.amd.com/en/products/processors/server/epyc/9005-series/amd-epyc-9335.html ; https://investors.micron.com/news/press-release/2026/Micron-in-High-Volume-Production-of-HBM4-Designed-for-NVIDIA-Vera-Rubin-PCIe-Gen6-SSD-and-SOCAMM2-03-16-2026/default.aspx ; https://developer.nvidia.com/blog/mastering-llm-techniques-inference-optimization . Distinguishes volatile SRAM and DRAM; HBM is stacked DRAM, different hardware bandwidth measurement boundaries. KV cache example: 2*32*8*128*2 = 131072 bytes/token; 8192, 32768, 131072 tokens yield 1,4,16 GiB, excluding overhead and weights. Not observed hardware data.
- SmartChart catalogs 01–80 and 81–100 documentation reviewed; selected zero-baseline bar chart. Chart 39143 externally rendered with QuickChart, native engine execution and actual chart pixels unverified. Cover 39142 photorealistic conceptual hardware after preceding oil-painting follow-up, 1200×630 per metadata; global cover rotation unverified. Approved watermark 34354 located; container download failed DNS, not applied. Social search attempted across named platforms; TikTok blocked, no LinkedIn screenshot, completeness unverified. Exact historical SK hynix X post 2033779101287489810 and contextual Micron interview IRhuHt51AXg included. No actual playback or desktop/mobile browser verification. Existing synced footer 33935 retains plural discrepancy; shared pattern unchanged.
- WordPress draft readback: {"status":"draft","viewStatus":"draft","featured":39142,"internalLinks":3,"chart":true,"xBlockquote":true,"xID":true,"youtubeIframe":true,"footerRef":true,"footerRendered":true,"qr":true,"bodyWords":577}. No explicit waiver for current article; release blocked by unresolved QA. Prior exceptions applied only to respective articles. No publication or published archive claimed.

## Exact saved Gutenberg draft

<!-- wp:paragraph --><p>Amazon’s December 1 announcement of <a href="https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip">Trainium3SR</a> illustrates why memory architecture increasingly shapes AI inference performance. The design combines a Trainium3 processor with a dedicated SRAM-based accelerator for token generation. Our <a href="https://bitcoinversus.tech/2026/12/01/amazon-trainium3sr-nvidia-rubin-groq-cerebras-disaggregated-inference-architecture-december-2026/">comparison of disaggregated inference architectures</a> examined competing implementations; the underlying engineering question concerns where weights, activations and attention state reside, and how quickly they can reach arithmetic units.</p><!-- /wp:paragraph -->

<!-- wp:heading --><h2 class="wp-block-heading">SRAM: speed near the compute cores</h2><!-- /wp:heading -->

<!-- wp:paragraph --><p>Static random-access memory typically stores each bit in a six-transistor latch. Unlike dynamic memory, the latch retains its state while powered without periodic refresh. Both technologies are volatile. SRAM generally occupies more silicon area per bit, limiting economical capacity, but integrating memory banks beside compute units reduces data movement. The <a href="https://usafa-ece.github.io/ece315-book/block2/L16/L16_Computer_Memory.html">U.S. Air Force Academy computer memory lesson</a> explains the circuit differences; our <a href="https://bitcoinversus.tech/2026/10/14/sram-vs-dram/">SRAM versus DRAM reference</a> provides additional context.</p><!-- /wp:paragraph -->

<!-- wp:paragraph --><p>Cerebras reports 44 GB of distributed SRAM and 21 PB/s of aggregate memory bandwidth on its <a href="https://www.cerebras.ai/blog/disaggregated-inference">WSE-3 wafer-scale processor</a>. Aggregate bandwidth across local banks is not equivalent to the rate at which one compute core can retrieve arbitrary data. Model placement and interconnect scheduling remain essential.</p><!-- /wp:paragraph -->

<!-- wp:heading --><h2 class="wp-block-heading">Conventional DRAM: capacity and flexibility</h2><!-- /wp:heading -->

<!-- wp:paragraph --><p>A conventional DRAM cell stores charge in a capacitor accessed through a transistor. Leakage requires refresh, and accessing rows involves sensing and restoring data. DDR5 packages these cells into memory devices and modules connected through processor memory controllers. AMD lists twelve DDR5 channels and 614 GB/s of memory bandwidth for its <a href="https://www.amd.com/en/products/processors/server/epyc/9005-series/amd-epyc-9335.html">EPYC 9335</a>. Server DRAM can accommodate large model weights, inactive attention caches and orchestration workloads. Moving data from host memory to an accelerator, however, introduces an additional interconnect bottleneck.</p><!-- /wp:paragraph -->

<!-- wp:heading --><h2 class="wp-block-heading">HBM: stacked DRAM close to accelerators</h2><!-- /wp:heading -->

<!-- wp:paragraph --><p>High-bandwidth memory is not a third fundamental memory cell technology: it is a stacked DRAM architecture. Vertically connected dies and wide interfaces deliver parallel data transfers within advanced packages. <a href="https://investors.micron.com/news/press-release/2026/Micron-in-High-Volume-Production-of-HBM4-Designed-for-NVIDIA-Vera-Rubin-PCIe-Gen6-SSD-and-SOCAMM2-03-16-2026/default.aspx">Micron announced volume production</a> of 36 GB, 12-high HBM4 in March 2026, specifying more than 2.8 TB/s per stack. That figure is not directly equivalent to CPU socket bandwidth or distributed wafer SRAM bandwidth. Our <a href="https://bitcoinversus.tech/2026/11/07/google-cloud-a5x-vera-rubin-1152gb-hbm4-bare-metal-ga-november-2026/">Vera Rubin cloud infrastructure coverage</a> illustrates deployment at system scale.</p><!-- /wp:paragraph -->

<!-- wp:paragraph --><p>SK hynix highlighted stacked memory and other memory tiers at GTC in March 2026:</p><!-- /wp:paragraph -->

<!-- wp:shortcode -->[embed]https://twitter.com/SKhynix/status/2033779101287489810[/embed]<!-- /wp:shortcode -->

<!-- wp:heading --><h2 class="wp-block-heading">Why context length changes the memory equation</h2><!-- /wp:heading -->

<!-- wp:paragraph --><p>During prompt prefill, transformer models construct key-value (KV) caches. During autoregressive decoding, attention repeatedly accesses cached state. As <a href="https://developer.nvidia.com/blog/mastering-llm-techniques-inference-optimization">NVIDIA’s inference optimization documentation</a> explains, weights and KV caches are major contributors to memory demand.</p><!-- /wp:paragraph -->

<!-- wp:paragraph --><p>For an illustrative transformer with 32 layers, eight KV heads, head dimension 128 and BF16 elements of two bytes, an uncompressed cache requires 2 × 32 × 8 × 128 × 2 = 131,072 bytes per token per sequence. At 8,192, 32,768 and 131,072 tokens, the cache occupies 1, 4 and 16 GiB respectively. Model weights, allocator overhead and intermediate activations are excluded. Real implementations may use quantization, sliding windows or different attention structures:</p><!-- /wp:paragraph -->

<!-- wp:image {"id":39143,"sizeSlug":"full","linkDestination":"none"} --><figure class="wp-block-image size-full"><img src="https://bitcoinversus.wordpress.com/wp-content/uploads/2026/12/ai-inference-kv-cache-context-capacity.png" alt="Modeled KV cache capacity: 1 GiB at 8192 tokens, 4 GiB at 32768 and 16 GiB at 131072." class="wp-image-39143" /><figcaption class="wp-element-caption">BitcoinVersus.Tech analytical example. One sequence, BF16, 32 layers, eight KV heads, head dimension 128; not a hardware measurement.</figcaption></figure><!-- /wp:image -->

<!-- wp:paragraph --><p>Micron’s Jeremy Werner discusses the broader inference memory hierarchy in the following interview with The Circuit:</p><!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=IRhuHt51AXg","type":"video","providerNameSlug":"youtube","responsive":true,"className":"wp-embed-aspect-16-9 wp-has-aspect-ratio"} --><figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=IRhuHt51AXg
</div></figure><!-- /wp:embed -->

<!-- wp:heading --><h2 class="wp-block-heading">Engineering implications</h2><!-- /wp:heading -->

<!-- wp:paragraph --><p>A well-designed inference system assigns memory according to access frequency, working-set size and latency targets. SRAM favors local, frequently reused data; HBM balances accelerator bandwidth with capacity; conventional DRAM expands available memory. Benchmark matched models and context lengths, recording tail latency, sustained throughput and whole-system joules per output token. Peak memory bandwidth alone establishes neither energy efficiency nor delivered inference speed. Featured artwork is conceptual.</p><!-- /wp:paragraph -->

<!-- wp:block {"ref":33935} /-->
