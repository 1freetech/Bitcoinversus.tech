---
title: "Anthropic FlashProve Verifies Which AI Model Answered"
date: 2026-11-07
published: "2026-11-07T13:56:05"
modified: "2026-11-07T13:56:05"
wordpress_post_id: 30948
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/07/anthropic-flashprove-zero-knowledge-proof-ai-model-inference-2026/"
featured_media_id: 30945
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Anthropic published <strong>FlashProve</strong> on <strong>November 2, 2026</strong>, releasing a research prototype intended to prove that a particular AI model generated a particular response without exposing the model&#8217;s underlying numerical weights. Its <a href="https://www.anthropic.com/research/provable-inference">technical announcement</a> describes a cryptographic verification system based on zero-knowledge proofs. Unlike an ordinary claim that a server used a specific model, FlashProve creates a certificate an outside party can check.</p>



<p class="wp-block-paragraph">AI requests increasingly move through cloud gateways, application providers and third-party routers. A user may be told a premium model answered, yet have little independent evidence of which model actually ran. FlashProve targets that provenance problem—not whether an answer is factual, safe or helpful.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/HUs1bH85X9I?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>“Zero Knowledge Proofs,” Computerphile, November 8, 2017, featuring Alberto Sonnino. The verified educational video explains the cryptographic concept; it predates Anthropic&#8217;s FlashProve announcement and does not demonstrate the new software. Credit: Computerphile / University of Nottingham.</em></figcaption></figure>



<h2 class="wp-block-heading">How the proof works</h2>



<p class="wp-block-paragraph">The model provider first commits to a fixed set of weights using a cryptographic commitment. When generating output, the provider also constructs a zero-knowledge succinct argument, commonly called a <strong>zkSNARK</strong>, tying the response to the committed model. A verifier can check the commitment, prompt, output and proof on conventional CPU hardware without downloading or running the full AI model.</p>



<p class="wp-block-paragraph">The distinction resembles hardware-backed protection of secrets, explored in BitcoinVersus.Tech&#8217;s <a href="https://bitcoinversus.tech/2026/11/05/how-hardware-security-modules-protect-cryptographic-keys/">hardware security module guide</a>, but FlashProve is a software cryptographic protocol. Its design conceals numerical model weights while leaving the model architecture visible. It does not certify the correctness of the response&#8217;s underlying claims.</p>



<h2 class="wp-block-heading">A 400-billion-parameter test</h2>



<p class="wp-block-paragraph">Anthropic evaluated the prototype with <strong>Llama 4 Maverick</strong>, a 400-billion-parameter mixture-of-experts model using publicly available four-bit quantized weights. Only about 17 billion parameters are active for a given token. The researchers measured approximately <strong>110 tokens per second</strong> across 24 simultaneous requests on an NVIDIA H100 prover, rather than a guaranteed single-user response speed.</p>



<p class="wp-block-paragraph">Each proof was roughly <strong>18.78 MB</strong>, and the commitment material was about <strong>6.5 MB</strong>. Checking a proof took 17 seconds with 24 CPU threads or 21 seconds with a single thread under the researchers&#8217; test conditions. The verifier did not require a GPU, although downloading and processing the proof still imposed a real cost.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" decoding="async" width="1200" height="700" data-attachment-id="30944" data-permalink="https://bitcoinversus.tech/flashprove-verification-17-vs-21-seconds-cpu-2026/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flashprove-verification-17-vs-21-seconds-cpu-2026.png?fit=1200%2C700&amp;ssl=1" data-orig-size="1200,700" data-comments-opened="1" data-image-title="FlashProve CPU verification speed — original bar chart" data-image-description="" data-image-caption="&lt;p&gt;Anthropic measured 17 seconds using 24 CPU threads and 21 seconds using one CPU thread to check its prototype proof, including offline checks. These are research-system results, not independently reproduced production guarantees. Source: Anthropic, November 2, 2026. Chart: BitcoinVersus.Tech.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flashprove-verification-17-vs-21-seconds-cpu-2026.png?fit=1024%2C597&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flashprove-verification-17-vs-21-seconds-cpu-2026.png?resize=1200%2C700&#038;ssl=1" alt="Original zero-baseline bar chart comparing 17-second FlashProve verification on 24 CPU threads and 21 seconds on one thread." class="wp-image-30944" loading="lazy" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flashprove-verification-17-vs-21-seconds-cpu-2026.png?w=1200&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flashprove-verification-17-vs-21-seconds-cpu-2026.png?resize=125%2C73&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flashprove-verification-17-vs-21-seconds-cpu-2026.png?resize=300%2C175&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flashprove-verification-17-vs-21-seconds-cpu-2026.png?resize=768%2C448&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flashprove-verification-17-vs-21-seconds-cpu-2026.png?resize=1024%2C597&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Anthropic-reported CPU verification times, including offline checks: 17 seconds using 24 threads versus 21 seconds using one thread. Research-system results, not independent performance guarantees. Source: Anthropic, November 2, 2026; chart: BitcoinVersus.Tech.</em></figcaption></figure>



<p class="wp-block-paragraph">Zero-knowledge proofs also have established uses in cryptocurrency privacy protocols, as examined in BitcoinVersus.Tech&#8217;s <a href="https://bitcoinversus.tech/2026/10/03/shielded-bitcoin-zcash-style-privacy-no-consensus-change/">shielded Bitcoin proposal report</a>. A proof of computational provenance is different from a proof that a transaction is valid or that a chatbot&#8217;s description of events is accurate.</p>



<h2 class="wp-block-heading">High compute costs limit immediate adoption</h2>



<p class="wp-block-paragraph">FlashProve remains expensive compared with running a model normally. Anthropic reported about <strong>72 times more GPU time per tested batch</strong> than its vLLM reference, with runs ranging from 66 to 77 times; a separate high-load comparison reached about 94 times. The benchmark used different model precisions, so the ratios are study-specific rather than universal hardware multipliers.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" decoding="async" width="1200" height="700" data-attachment-id="30943" data-permalink="https://bitcoinversus.tech/flashprove-gpu-compute-overhead-vllm-1x-vs-72x-2026/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flashprove-gpu-compute-overhead-vllm-1x-vs-72x-2026.png?fit=1200%2C700&amp;ssl=1" data-orig-size="1200,700" data-comments-opened="1" data-image-title="FlashProve GPU cost compared with vLLM — original bar chart" data-image-description="" data-image-caption="&lt;p&gt;Anthropic reports about 72× per-GPU compute time for FlashProve proof generation compared with its vLLM baseline at the tested batch size (range 66–77×). The configurations use different model precisions; compare as a reported benchmark, not a universal hardware ratio. Source: Anthropic, November 2, 2026. Chart: BitcoinVersus.Tech.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flashprove-gpu-compute-overhead-vllm-1x-vs-72x-2026.png?fit=1024%2C597&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flashprove-gpu-compute-overhead-vllm-1x-vs-72x-2026.png?resize=1200%2C700&#038;ssl=1" alt="Original zero-baseline comparison chart showing vLLM reference inference at 1x versus FlashProve proof generation at approximately 72x per-GPU computation time." class="wp-image-30943" loading="lazy" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flashprove-gpu-compute-overhead-vllm-1x-vs-72x-2026.png?w=1200&amp;ssl=1 1200w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flashprove-gpu-compute-overhead-vllm-1x-vs-72x-2026.png?resize=125%2C73&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flashprove-gpu-compute-overhead-vllm-1x-vs-72x-2026.png?resize=300%2C175&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flashprove-gpu-compute-overhead-vllm-1x-vs-72x-2026.png?resize=768%2C448&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/flashprove-gpu-compute-overhead-vllm-1x-vs-72x-2026.png?resize=1024%2C597&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Anthropic&#8217;s reported per-GPU time comparison for the tested batch: reference vLLM inference at 1× and FlashProve proving at approximately 72× (range 66–77×). Precision and configuration differ. Source: Anthropic; chart: BitcoinVersus.Tech.</em></figcaption></figure>



<p class="wp-block-paragraph">The research prototype handles a context window of only <strong>1,024 tokens</strong> and proves generated tokens individually. Long conversations, streaming responses, production uptime and operational integration remain unresolved engineering challenges. The <a href="https://github.com/anthropics/FlashProve">public GitHub repository</a> identifies the release as a research artifact rather than a maintained production library.</p>



<p class="wp-block-paragraph">Model identity could eventually help auditors and users distinguish genuine output from substituted responses, but answer quality still requires independent evaluation. BitcoinVersus.Tech&#8217;s <a href="https://bitcoinversus.tech/2026/10/29/what-is-rag-retrieval-augmented-generation-how-ai-searches-documents/">retrieval-augmented generation explainer</a> describes a separate technique for grounding answers in documents. Likewise, <a href="https://bitcoinversus.tech/2026/10/13/what-is-post-quantum-cryptography/">post-quantum cryptography</a> protects other kinds of information and communication; the terms should not be conflated.</p>



<p class="wp-block-paragraph">Anthropic released executable code, a technical report, a protocol specification, and formal verification work written in Lean under an Apache 2.0 license. The central advance is an independently checkable demonstration at large-model scale. The central limitation remains practical: proving model identity consumes substantially more resources than answering a request, and it cannot establish truth.</p>



<p class="wp-block-paragraph"><strong>Primary sources:</strong> <a href="https://www.anthropic.com/research/provable-inference">Anthropic&#8217;s November 2 research announcement</a>; <a href="https://assets.claude.com/a492b1fea80e6dcfe4e908ed77bd44961f8c02c2.pdf">FlashProve technical report</a>; <a href="https://github.com/anthropics/FlashProve">open-source implementation and documented limitations</a>; and <a href="https://www.youtube.com/watch?v=HUs1bH85X9I">Computerphile&#8217;s educational zero-knowledge-proofs video</a>.</p>



<p class="wp-block-paragraph"><em><strong>Editor’s Note:</strong> FlashProve is an open-source research prototype, not a commercially deployed guarantee of AI-answer accuracy. All benchmark numbers, including 110 tokens per second, proof sizes, CPU timings, and GPU overhead, are attributed to Anthropic&#8217;s November 2, 2026 research; independent hardware testing was not performed. The Computerphile video dates to 2017 and is educational background. The featured illustration is conceptual artwork.</em></p>



<h2 class="wp-block-heading">Support BitcoinVersus.Tech</h2>



<p class="wp-block-paragraph">Support independent research using the original approved QR image below for an optional <strong>5,000-satoshi</strong> contribution. On a mobile device, open the article on a separate screen and scan the QR with a compatible Bitcoin wallet, or use a wallet&#8217;s supported image-scanning feature. Verify the destination address and amount before confirming.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" decoding="async" width="1170" height="1038" data-attachment-id="24043" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr-5000-sats-original/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5,000-sat donation QR original" data-image-description="&lt;p&gt;Exact user-provided BitcoinVersus.Tech donation QR footer asset. Do not crop, alter, stylize, recompress, redesign, replace, or substitute.&lt;/p&gt;
" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1170%2C1038&#038;ssl=1" alt="The original BitcoinVersus.Tech donation QR code for 5,000 satoshis." class="wp-image-24043" loading="lazy" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr-5000-sats-original.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption"><em>Original approved 5,000-satoshi BitcoinVersus.Tech donation QR. Credit: BitcoinVersus.Tech.</em></figcaption></figure>



<p class="wp-block-paragraph"><em>We volunteer daily to ensure the information on this platform is Verifiably True. If you would like to support the research, please scan QR code.</em></p>
