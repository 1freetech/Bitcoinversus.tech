---
title: "Runway and Meta Cut Robot AI Inference Latency by 40.6% on NVIDIA A100"
date: 2026-11-28
published: "2026-11-28T01:08:53"
modified: "2026-12-17T11:08:15"
wordpress_post_id: 36180
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/28/runway-meta-praxis-1-executorch-tensorrt-robot-inference-latency-2026/"
featured_media_id: 36172
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Runway and Meta&#8217;s PyTorch team have reduced the inference latency of a 27-billion-parameter robot-control model without requiring the full PyTorch framework on the deployment machine. Their <a href="https://runway.com/news/company-news/runway-meta-praxis-1-executorch">November 25, 2026 announcement</a> describes an implementation of Praxis-1 using ExecuTorch and NVIDIA TensorRT. The companies report similar accuracy and approximately 20% lower GPU memory consumption than Runway&#8217;s reference implementation.</p>



<p class="wp-block-paragraph">Praxis-1 became available on November 11 under an Apache 2.0 license, including model weights and code for inference and adaptation. The November 25 development focuses on executing the model more efficiently, rather than increasing its parameter count or establishing a new robot task-success record.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=sXiLq_3TaAI">Runway’s September 30 Praxis-1 introduction</a> describes its robot-control approach.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/sXiLq_3TaAI?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Runway&#8217;s September 30 introduction to Praxis-1 and its robot-control approach.</figcaption></figure>



<h2 class="wp-block-heading">Predicting what a robot will do next</h2>



<p class="wp-block-paragraph">Traditional robot policies can map camera observations and instructions directly to movements. Praxis-1 additionally predicts visual consequences of its actions. Its <a href="https://runway.com/research/praxis-1-video-pretraining-to-robot-control">technical report</a> describes a video model paired with a separate action-prediction transformer. Each inference produces a sequence of 24 action rows representing 1.6 seconds of movement at 15 Hz. Subsequent observations provide feedback for the next prediction.</p>



<p class="wp-block-paragraph">The mixture-of-experts architecture activates approximately 2.8 billion of the 26.9 billion backbone parameters for each token. That reduces the arithmetic required relative to activating all weights, but the system still needs memory for model parameters and intermediate data. Specialized inference runtimes can improve how those resources are used.</p>



<h2 class="wp-block-heading">Measuring the latency improvement</h2>



<p class="wp-block-paragraph">Runway reports that median action-chunk inference latency on an NVIDIA A100 fell from 784 milliseconds to 466 milliseconds. On an H100, latency declined from 296 to 214 milliseconds. The respective reductions are 40.6% and 27.7%, equivalent to speedups of 1.68× and 1.38×. The A100 result does not establish a 68% reduction in latency; speedup and elapsed-time reduction are different measurements.</p>



<figure class="wp-block-image size-large"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1077" data-attachment-id="36200" data-permalink="https://bitcoinversus.tech/2026/11/28/runway-meta-praxis-1-executorch-tensorrt-robot-inference-latency-2026/screenshot-13/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/praxis-1-inference-latency-a100-h100.jpg?fit=1170%2C1077&amp;ssl=1" data-orig-size="1170,1077" data-comments-opened="1" data-image-meta="{&quot;caption&quot;:&quot;Screenshot&quot;,&quot;created_timestamp&quot;:&quot;1795817429&quot;,&quot;title&quot;:&quot;Screenshot&quot;,&quot;orientation&quot;:&quot;1&quot;}" data-image-title="Praxis-1 inference latency comparison" data-image-description="" data-image-caption="&lt;p&gt;Source: Runway and Meta, November 25, 2026.&lt;/p&gt;
" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/praxis-1-inference-latency-a100-h100.jpg?fit=1024%2C943&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/praxis-1-inference-latency-a100-h100.jpg?resize=1170%2C1077&#038;ssl=1" alt="Median action-chunk latency: NVIDIA A100, 784 to 466 ms; NVIDIA H100, 296 to 214 ms, reference versus ExecuTorch and TensorRT." class="wp-image-36200" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/praxis-1-inference-latency-a100-h100.jpg?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/praxis-1-inference-latency-a100-h100.jpg?resize=125%2C115&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/praxis-1-inference-latency-a100-h100.jpg?resize=300%2C276&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/praxis-1-inference-latency-a100-h100.jpg?resize=768%2C707&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/11/praxis-1-inference-latency-a100-h100.jpg?resize=1024%2C943&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /><figcaption class="wp-element-caption">Praxis-1 median inference latency per action chunk. Lower is better. Chart: BitcoinVersus.tech; data: <a href="https://runway.com/news/company-news/runway-meta-praxis-1-executorch">Runway and Meta, November 25, 2026</a>.</figcaption></figure>

<figure class="wp-block-embed is-type-rich is-provider-twitter wp-block-embed-twitter"><div class="wp-block-embed__wrapper">
<div class="embed-x"><blockquote class="twitter-tweet" data-width="500" data-dnt="true"><p lang="en" dir="ltr">Today, we’re making Praxis-1 available to everyone. Our state-of-the-art world action model turns video pretraining into control for real robots, and it ships with open weights under Apache 2.0, ready to run and fine-tune on your own hardware. <a href="https://t.co/jL5ZmpY6x9">pic.twitter.com/jL5ZmpY6x9</a></p>&mdash; Runway (@runwayml) <a href="https://x.com/runwayml/status/2120533081182577116?ref_src=twsrc%5Etfw">November 11, 2026</a></blockquote><script async src="https://platform.x.com/widgets.js" charset="utf-8"></script></div>
</div><figcaption class="wp-element-caption">Runway&#8217;s November 11 announcement of the open-weight release. <a href="https://twitter.com/runwayml/status/2120533081182577116">View original post.</a></figcaption></figure>



<p class="wp-block-paragraph">The <a href="https://pytorch.org/blog/executorch-tensorrt-pytorch-robot-policies-at-nvidia-tensorrt-speed/">PyTorch engineering report published November 24</a> explains how the compiler partitions operations between TensorRT and an ExecuTorch CUDA backend. Operations remain on the GPU rather than repeatedly transferring intermediate tensors to the host processor. Ahead-of-time compilation also removes the requirement to load the general PyTorch runtime on the robot.</p>



<figure class="wp-block-video"><video height="1280" width="720" controls playsinline preload="metadata" src="https://bitcoinversus.tech/wp-content/uploads/2026/11/pytorch-executorch-tensorrt-groot-orin-nano-demo.mp4" style="aspect-ratio: auto 720 / 1280;max-width:100%;height:auto"></video><figcaption class="wp-element-caption">PyTorch&#8217;s related GR00T 1.7 demonstration on an 8 GB Jetson Orin Nano. Source: PyTorch, November 24. The clip demonstrates the deployment runtime, not Praxis-1 performance. <a href="https://pytorch.org/wp-content/uploads/2026/11/et-trt.mp4">Original video.</a></figcaption></figure>



<h2 class="wp-block-heading">From benchmarks to robot deployments</h2>



<p class="wp-block-paragraph">Lower inference latency gives a robot more opportunity to incorporate fresh observations, but physical responsiveness also depends on sensor acquisition, communication, trajectory generation and motor control. The reported GPU benchmark measures one component of that chain. It does not establish hard real-time guarantees, energy savings or safety certification.</p>



<p class="wp-block-paragraph">Our coverage of <a href="https://bitcoinversus.tech/2026/11/17/genesis-ai-500-million-series-a-eno-robot-dexterous-hands-2026/">Genesis AI&#8217;s dexterous robotics</a>, <a href="https://bitcoinversus.tech/2026/11/25/mips-actus-risc-v-robot-joint-motor-control-2026/">MIPS robot-joint processors</a>, <a href="https://bitcoinversus.tech/2026/11/26/asrock-rbk-100-robotics-in-a-box-local-ai-imitation-learning-2026/">ASRock&#8217;s local robot-training platform</a> and <a href="https://bitcoinversus.tech/2026/11/27/nvidia-kimodo-unreal-engine-5-9-guided-motion-generation-2026/">NVIDIA&#8217;s motion-generation research</a> illustrates the separation between learned movement, computing infrastructure and physical actuation.</p>



<p class="wp-block-paragraph">Developers can access the <a href="https://huggingface.co/runwayml/praxis-1-base">base checkpoint</a> after accepting its access conditions, and reproduce the deployment workflow using the <a href="https://github.com/pytorch/executorch/issues/25019">published engineering instructions</a>. The base checkpoint requires robot-specific adaptation before operating as a policy. Independent hardware measurements and representative deployment trials remain important next steps.</p>



<p class="wp-block-paragraph">Sources: Runway and Meta, November 25; PyTorch, November 24; Runway Research, November 11; Hugging Face model documentation. Featured image: Runway&#8217;s November 11 Praxis-1 release announcement.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="1170" height="1038" data-attachment-id="24593" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5000 sat donation QR" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1170%2C1038&#038;ssl=1" alt="Optional Bitcoin donation QR code for research support" class="wp-image-24593" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 1000px) 100vw, 1000px" /></figure>
