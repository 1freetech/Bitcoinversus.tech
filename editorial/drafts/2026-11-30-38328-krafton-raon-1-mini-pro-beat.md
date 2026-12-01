# KRAFTON Releases Raon-1 Mini, Targeting 256K-Token Inference on a Single 24 GB GPU

WordPress draft: 38328
Pro beat #3 candidate — not advanced. Prior post #38250 published; its cover and reader-visible multimedia QA remain unresolved. Public article and image retrieval failed via web; direct container image download failed DNS. No cover replacement claimed. Original X announcement identified via indexed mirror; direct X retrieval returned HTTP 403; playback untested. 100 SmartChart formats reviewed; no numeric table, no chart forced. WordPress duplicate search returned no relevant Raon story or draft. Other rotations unchanged.

<!-- wp:paragraph -->
<p>South Korean game developer KRAFTON announced the general release of Raon-1 mini on November 24, extending its internally developed language model beyond an earlier preview. The <a href="https://huggingface.co/KRAFTON/Raon-1-mini">published model documentation</a> describes an Apache 2.0 release and a memory configuration intended to accommodate long prompts on a single GPU. The announcement illustrates how architecture and numerical precision can influence deployment economics, complementing our <a href="https://bitcoinversus.tech/2026/11/30/mitac-skymizer-htx301-2tb-decode-amd-gpu-prefill-sc26-2026/">report on specialized AI inference hardware</a>.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>KRAFTON AI announced the transition out of preview in the following individual social publication:</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://x.com/Krafton_AI/status/2125292128884654433","type":"rich","providerNameSlug":"twitter","responsive":true} -->
<figure class="wp-block-embed is-type-rich is-provider-twitter wp-block-embed-twitter"><div class="wp-block-embed__wrapper">
https://x.com/Krafton_AI/status/2125292128884654433
</div><figcaption class="wp-element-caption">KRAFTON AI announced the final release on November 24. The announcement is attributable to the developer. <a href="https://x.com/Krafton_AI/status/2125292128884654433">View original.</a></figcaption></figure>
<!-- /wp:embed -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Sparse computation does not eliminate weight storage</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Raon-1 mini contains 28.8 billion parameters, but the routing mechanism uses approximately 4.3 billion for each token. A mixture-of-experts architecture selects a subset of its neural-network components rather than executing all components for every token. The remaining weights still need to be accessible when later tokens select different experts. Consequently, the active parameter count is relevant to computation, while total model size and precision remain important for memory planning.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>A theoretical four-bit representation of 28.8 billion weights would require roughly 14.4 billion bytes before metadata, scaling factors, higher-precision tensors and runtime allocations. Actual checkpoint files and engine memory differ from that simplified estimate. Operators should examine the exact model artifacts and serving configuration instead of assuming that a sparse model occupies only the memory implied by its active parameters.</p>
<!-- /wp:paragraph -->

<!-- wp:heading -->
<h2 class="wp-block-heading">Why long conversations consume accelerator memory</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>Standard attention implementations retain representations of earlier tokens in a key-value cache. As a sequence grows, retained state can become a substantial part of device memory usage. Raon-1 mini combines fixed-size recurrent state in most of its layers with conventional cached attention in the remainder. Its developer reports that a 256K-token request fits on a 24 GB GPU using NVFP4 weights and a BF16 cache. The company's estimate is configuration-specific rather than an independent performance measurement.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Fitting a request in memory does not determine how quickly it completes. Prefill processing, generation speed, concurrent requests, runtime overhead and speculative decoding all affect practical capacity. Our <a href="https://bitcoinversus.tech/2026/11/30/aws-trainium-neuron-234-moe-utilization-mxfp8-training-november-2026/">Trainium software coverage</a> provides related context on accelerator utilization and low-precision computation.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>The following earlier independent video discusses the related Raon-1 nano model and its parent architecture:</p>
<!-- /wp:paragraph -->

<!-- wp:embed {"url":"https://www.youtube.com/watch?v=IRZqAdKcNTE","type":"video","providerNameSlug":"youtube","responsive":true} -->
<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube"><div class="wp-block-embed__wrapper">
https://www.youtube.com/watch?v=IRZqAdKcNTE
</div><figcaption class="wp-element-caption">Sam Witteveen discusses the Raon model family on November 17, before the mini model's final release. <a href="https://www.youtube.com/watch?v=IRZqAdKcNTE">View original.</a></figcaption></figure>
<!-- /wp:embed -->

<!-- wp:heading -->
<h2 class="wp-block-heading">A deployment claim requires a workload-specific test</h2>
<!-- /wp:heading -->

<!-- wp:paragraph -->
<p>KRAFTON also provides a draft model for speculative decoding and selectable reasoning effort. More reasoning can increase token generation and elapsed time, so comparisons should hold evaluation settings constant. As our <a href="https://bitcoinversus.tech/2026/11/30/mistral-clipstral-multimodal-embedding-image-video-retrieval-november-2026/">Mistral model coverage</a> illustrates, different model tasks demand different performance measurements.</p>
<!-- /wp:paragraph -->

<!-- wp:paragraph -->
<p>Infrastructure engineers evaluating local inference should record peak device memory, time to first token, output throughput, concurrency and power consumption alongside response quality. The availability of downloadable weights permits independent examination but does not guarantee equivalent results across inference engines. Our <a href="https://bitcoinversus.tech/2026/11/29/smartchart-100-data-driven-charts-six-advanced-methods/">SmartChart engineering visualization guide</a> describes methods for comparing measured operating results. The next meaningful evidence would be reproducible long-context tests on identified hardware with specified software versions and precision settings.</p>
<!-- /wp:paragraph -->
