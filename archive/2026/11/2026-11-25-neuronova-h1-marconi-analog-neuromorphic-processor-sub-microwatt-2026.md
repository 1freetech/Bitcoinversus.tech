---
title: "An Italian AI Processor Detects Speech Using Less Than One Microwatt"
date: 2026-11-25
published: "2026-11-25T06:17:27"
modified: "2026-12-17T13:38:59"
wordpress_post_id: 35298
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/25/neuronova-h1-marconi-analog-neuromorphic-processor-sub-microwatt-2026/"
featured_media_id: 35293
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">Italian semiconductor developer Neuronova has announced evaluation kits for its H1 Marconi, an analog neuromorphic processor designed to recognize patterns in sensor signals while consuming exceptionally little electrical power. In an <a href="https://www.neuronovatech.com/press-releases/h1-marconi-evaluation-kits-available">October 26, 2026 announcement</a>, the company reported receiving 13,000 functional chips from a full-mask manufacturing run using a 180-nanometer process in France.</p>



<p class="wp-block-paragraph">Neuronova reports that the processor performs voice activity detection at below one microwatt, including its analog input stage, neural computing circuitry and digital output. Evaluation kits were offered for ordering, with shipments expected in the following weeks. The announcement also disclosed an unnamed customer&#8217;s paid order exceeding 100 chips. Those figures describe the manufacturer&#8217;s reported milestone, not independently audited sales or a third-party performance benchmark.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=CE30FuCG-qo">Cadence’s Neuronova company profile</a> discusses analog processor design and development tools.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/CE30FuCG-qo?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Cadence discusses Neuronova&#8217;s analog processor design and development tools in an earlier company profile. The video predates the Marconi production announcement.</figcaption></figure>



<h2 class="wp-block-heading">A processor built around the sensor</h2>



<p class="wp-block-paragraph">A conventional digital signal-processing pipeline frequently samples an incoming electrical signal, converts samples into binary numbers and executes mathematical operations on them. A neural network then processes those numerical representations to identify a pattern. Each conversion, memory access and computation contributes to energy demand.</p>



<p class="wp-block-paragraph">Neuronova instead implements a neural network using analog circuitry. Physical electrical behavior participates directly in computation, and the processor can produce a compact digital signal when relevant information is detected. <a href="https://community.cadence.com/cadence_blogs_8/b/corporate-news/posts/from-cloud-to-sensor-neuronova-on-building-truly-efficient-ai-sensors">Cadence&#8217;s February 2026 engineering profile</a> describes the company&#8217;s analog approach to processing sensor inputs. The intended applications include microphones, motion sensors and biological signals.</p>



<p class="wp-block-paragraph">Voice activity detection is fundamentally narrower than speech recognition. Detecting whether somebody is speaking does not require transcribing sentences, identifying speakers or running a conversational language model. A low-power detector could wake a more capable processor only when necessary, reducing the time other components spend active.</p>



<h2 class="wp-block-heading">What one microwatt means for energy consumption</h2>



<p class="wp-block-paragraph">One microwatt equals one millionth of a watt. At exactly that power, uninterrupted operation for 24 hours consumes 24 microwatt-hours, equivalent to 0.024 milliwatt-hours. Over 365 days, the same load consumes 8.76 milliwatt-hours, or 0.00876 watt-hours. Neuronova&#8217;s reported detection power falls below that reference level.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=9akkgEB3c6A">The EE Times On Air interview on Neuronova</a> explores its low-power sensing approach.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/9akkgEB3c6A?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">EE Times On Air explores Neuronova&#8217;s low-power sensing approach in a January 2026 podcast. It is background context, not an independent Marconi test.</figcaption></figure>



<p class="wp-block-paragraph">For perspective, a hypothetical 3-volt, 100-milliamp-hour battery stores approximately 0.3 watt-hours under nominal conditions. Dividing by 0.00876 watt-hours per year produces a theoretical 34-year energy budget for a constant one-microwatt load alone. Real batteries self-discharge, age and have operating constraints. Microphones, voltage regulators, wireless radios, host processors and other circuits can consume substantially more power. The calculation is not a battery-life forecast.</p>



<h2 class="wp-block-heading">Why a mature manufacturing process matters</h2>



<p class="wp-block-paragraph">A 180-nanometer process is far removed from the leading-edge manufacturing nodes used by contemporary high-performance CPUs and GPUs. Analog chips, however, face different design priorities. Device matching, noise, leakage and stable electrical behavior can matter more than transistor density alone. A mature process may offer a practical manufacturing environment without requiring the smallest available transistors.</p>



<p class="wp-block-paragraph">The engineering challenge now extends beyond obtaining functional silicon. Developers need measurements of detection accuracy, false wake-ups, response latency, environmental tolerance and total board consumption. Analog circuits also face variations across manufactured devices and changes in temperature. A fair comparison against digital alternatives would hold the workload, input conditions and detection quality constant.</p>



<p class="wp-block-paragraph">The <a href="https://www.edgeaifoundation.org/posts/neuronova-announcement">EDGE AI Foundation</a> identifies the H1 and accompanying evaluation platform as a route for developers to investigate always-on inference. The commercial significance of Marconi will depend on how successfully customers integrate the processor into complete devices. The initial batch provides an opportunity to move from laboratory design claims toward reproducible application-level measurements.</p>



<p class="wp-block-paragraph">Related reporting: <a href="https://bitcoinversus.tech/2026/11/08/20-types-of-processors-cpus-gpus-quantum-neurons-2026/">20 types of processors</a>, <a href="https://bitcoinversus.tech/2026/11/01/brainchip-akd1500-raspberry-pi-5-neuromorphic-ai-dev-kit-2026/">BrainChip&#8217;s neuromorphic development kit</a>, <a href="https://bitcoinversus.tech/2026/11/14/deepx-dx-m2-samsung-2nm-ai-chip-tape-out-5w-robotics-2026/">DEEPX&#8217;s edge AI processor</a> and <a href="https://bitcoinversus.tech/2026/11/01/ceva-neupro-nano-prime-max-ultra-ai-npu-2026/">Ceva&#8217;s neural processing architecture</a>.</p>



<p class="wp-block-paragraph"><em>Featured image: Neuronova manufacturer press image, October 26, 2026.</em></p>



<p class="wp-block-paragraph"><strong>Editor’s Note:</strong> We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image aligncenter size-medium"><img data-recalc-dims="1" decoding="async" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?ssl=1" alt="Optional BitcoinVersus.Tech donation QR code" /></figure>
