---
post_id: 37871
title: "Inkling 2 Mini Reuses Transformer Layers to Run a 26.4 Billion-Parameter AI Model Locally"
date: "2026-11-29T20:56:23"
modified: "2026-12-29T12:24:59"
permalink: "https://bitcoinversus.tech/2026/11/29/inkling-2-mini-looped-transformer-local-ai-november-2026/"
categories: [12374]
featured_media: 63937
status: publish
public_body_sha256: "e94ed4d946f986220ce7e86d9b4b0371cb72f1cd964a1a55a10f77120480bbb6"
---


<p class="wp-block-paragraph">Thinking Machines Lab released <a href="https://thinkingmachines.ai/news/inkling-2-mini/">Inkling 2 Mini</a> on November 20, 2026, making a multimodal language model available as downloadable weights and through its Tinker platform. Rather than relying exclusively on a larger set of learned parameters, the model repeatedly processes part of its neural network during inference. The release follows the laboratory&#8217;s <a href="https://bitcoinversus.tech/2026/11/07/thinking-machines-inkling-2-small-594b-17b-active-tinker-nov-2026/">much larger Inkling 2 Small</a>, but targets local and resource-constrained computing.</p>



<h2 class="wp-block-heading">Repeated computation without repeated storage</h2>



<p class="wp-block-paragraph">A transformer processes representations of input tokens through successive computational layers. Inkling 2 Mini repeats a middle portion of its network three times during each token&#8217;s forward pass. Reusing trained weights can increase computation without requiring a new, separately stored set of weights for every repeated layer. The design nevertheless requires additional operations and memory accesses. A smaller checkpoint is not necessarily equivalent to a faster token-generation process.</p>



<p class="wp-block-paragraph">The model also employs mixture-of-experts routing, which selects a subset of specialized neural-network components according to the input. The developer reports 26.4 billion parameters in total and 3.4 billion active parameters, with the repeated passes bringing weight activations to 5.4 billion per token. Those quantities describe different aspects of inference, and should not be interpreted as three interchangeable measurements of checkpoint size.</p>



<p class="wp-block-paragraph">The following developer demonstration shows an offline coding task on a laptop. The recording includes accelerated footage:</p>



<figure class="wp-block-video"><video controls preload="metadata" src="https://thinkingmachines.ai/_astro/planebench-demo3.FdsHOEHH.mp4"></video><figcaption class="wp-element-caption"><em>Thinking Machines Lab, November 20: offline flight simulator demonstration.</em></figcaption></figure>



<h2 class="wp-block-heading">Memory capacity and actual runtime demands</h2>



<p class="wp-block-paragraph">The model uses low-precision weights, including NVFP4 and MXFP8 formats. Lower precision reduces the amount of memory required to store numerical representations, but support for each format depends on the inference engine and underlying processor. Thinking Machines reports a memory footprint of approximately 20 GB, and documents local use on supported Mac systems with at least 32 GB of RAM. Its demonstration used a 48 GB MacBook Pro. A checkpoint footprint is not a guarantee that every context length or simultaneous workload fits within the same memory budget.</p>



<p class="wp-block-paragraph">During generation, attention implementations commonly retain key and value representations of earlier tokens. The resulting cache grows with the sequence length and concurrent requests. Additional buffers, operating-system memory and runtime allocations must also be accommodated. Related challenges arise when <a href="https://bitcoinversus.tech/2026/11/20/penguin-marvell-16tb-photonic-shared-memory-gpu-sc26-2026/">accelerators share memory across systems</a> or when <a href="https://bitcoinversus.tech/2026/11/25/ambarella-liquid-ai-lfm3-edge-processor-cvflow-november-2026/">edge processors execute compact models</a>.</p>



<p class="wp-block-paragraph">The following independent commentary examines the architecture and local inference tradeoffs:</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/W8MYFyGxSas?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div></figure>



<h2 class="wp-block-heading">Performance must be measured at the task boundary</h2>



<p class="wp-block-paragraph">Thinking Machines publishes favorable coding benchmark results, while acknowledging weaknesses in constrained instruction following and multi-turn dialogue. Its tests also investigate whether extra internal computation improves reasoning without necessarily expanding factual knowledge. A benchmark score depends on the evaluation harness, tools, sampling configuration and task selection. It does not establish that the model outperforms every alternative on production workloads.</p>



<figure class="wp-block-video"><video controls preload="metadata" src="https://thinkingmachines.ai/_astro/thinkyville.CSVNowDo.mp4"></video><figcaption class="wp-element-caption"><em>Thinking Machines Lab: local multi-agent town simulation demonstration.</em></figcaption></figure>



<p class="wp-block-paragraph">The <a href="https://huggingface.co/blog/inkling2mini">Hugging Face integration guide</a> describes ways to run the weights locally. A practical evaluation should hold prompts and context lengths constant, record successful task completion, time to first token, generation throughput, peak memory and energy consumed. The relevant denominator for an agent is often energy or time per successfully completed task rather than raw tokens per second. As discussed in our <a href="https://bitcoinversus.tech/2026/11/29/supermicro-sambanova-10000-sn50-rdu-gpu-disaggregated-inference-november-2026/">coverage of disaggregated inference systems</a>, architectural choices need workload-specific evaluation. Inkling 2 Mini makes recurrent internal computation available to local developers; its operational advantage still requires measurement on their own hardware.</p>



<p class="wp-block-paragraph">Primary documentation: <a href="https://huggingface.co/thinkingmachines/Inkling-2-Mini">official model card and weights</a>. Independent reporting: <a href="https://www.testingcatalog.com/thinking-machines-releases-inkling-2-mini-looped-open-model/">TestingCatalog</a>.</p>
