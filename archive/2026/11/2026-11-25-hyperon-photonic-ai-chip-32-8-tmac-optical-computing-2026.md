---
title: "A Photonic AI Chip Projects 32.8 Trillion Multiply-Accumulates per Second"
date: 2026-11-25
published: "2026-11-25T06:00:50"
modified: "2026-12-17T13:40:49"
wordpress_post_id: 35262
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/25/hyperon-photonic-ai-chip-32-8-tmac-optical-computing-2026/"
featured_media_id: 35255
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph">A new optical computing architecture called HyperON aims to make artificial intelligence hardware more scalable by processing information across multiple colors of light and multiple physical paths simultaneously. In a <a href="https://www.nature.com/articles/s41467-026-78734-z">Nature Communications paper published November 24, 2026</a>, researchers report a fabricated photonic chip with a projected peak throughput of 32.8 trillion multiply-accumulate operations per second (TMAC/s).</p>



<p class="wp-block-paragraph">The team demonstrated image convolution, handwritten digit recognition and parallel processing across 64 modes. The research addresses an important hardware problem: increasing computational parallelism without requiring an equally dramatic increase in the number of active optical modulators.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=VJIsnYNwTNw">Mauricio G. de Queiroz’s UFRGS photonic computing colloquium</a> explains how photonic circuits can perform AI calculations.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/VJIsnYNwTNw?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Background: a 2024 Institute of Physics, UFRGS colloquium by Mauricio G. de Queiroz explains how photonic circuits can perform calculations for AI. It predates HyperON and is not a demonstration of the new chip.</figcaption></figure>



<h2 class="wp-block-heading">How light becomes a computing resource</h2>



<p class="wp-block-paragraph">A multiply-accumulate operation multiplies two numbers and adds the result to a running sum. Neural networks repeatedly perform such operations when combining inputs with learned weights. In optical hardware, data can be represented by properties of light, including amplitude, while integrated components manipulate the signals.</p>



<p class="wp-block-paragraph">HyperON uses thin-film lithium niobate, an electro-optic material that allows an applied electric field to alter how light propagates. The architecture combines wavelength multiplexing with spatial routing. Multiple wavelengths carry parallel signals, while different physical optical paths allow simultaneous processing in additional channels. A passive routing network distributes the wavelengths to spatial outputs.</p>



<p class="wp-block-paragraph">The authors describe an architecture in which the number of available operations can scale quadratically while the modulator count grows linearly under their design assumptions. That relationship concerns architectural parallelism rather than a guaranteed reduction in total manufacturing cost or operating power.</p>



<h2 class="wp-block-heading">What the numbers actually mean</h2>



<p class="wp-block-paragraph">The reported 16-by-16 interweaver operated across wavelengths from 1523.40 to 1568.85 nanometers. Its average loss was 1.30 decibels, and integrated modulators exhibited bandwidths of 53 to 67 GHz. The peak throughput projection is paired with an estimated efficiency of 7.04 TMAC/s per watt and an estimated area efficiency of 0.163 TMAC/s per square millimeter.</p>


<p class="wp-block-paragraph"><a href="https://www.youtube.com/watch?v=_WKsLBCIwF8">Shanhui Fan’s University of Arizona optical sciences colloquium</a> discusses matrix-vector multiplication using photonic structures.</p>


<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/_WKsLBCIwF8?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption">Background: University of Arizona optical sciences colloquium featuring Stanford professor Shanhui Fan on matrix-vector multiplication using photonic structures, recorded in 2020. Separate research context, not a HyperON benchmark.</figcaption></figure>



<p class="wp-block-paragraph">A simple reciprocal calculation gives approximately 142 femtojoules per multiply-accumulate at the paper&#8217;s estimated efficiency. That value inherits the study&#8217;s accounting boundaries. It cannot be interpreted as independently measured wall-plug energy for an entire server or compared directly with a GPU specification without matching precision, utilization and peripheral power.</p>



<h2 class="wp-block-heading">Why photonic AI hardware still needs electronics</h2>



<p class="wp-block-paragraph">Light-based acceleration does not eliminate the surrounding digital system. Lasers, optical detectors, electrical drivers, converters, memory and control hardware all contribute to overall performance and energy consumption. Optical loss, signal noise and numerical precision can also limit how much useful work survives the trip through a photonic circuit.</p>



<p class="wp-block-paragraph">The next engineering questions involve packaging, manufacturing yield, calibration stability and sustained performance under realistic workloads. A handwriting recognition experiment is a useful proof of concept but does not establish how a complete accelerator would perform when training or serving a large language model.</p>



<p class="wp-block-paragraph">Related BitcoinVersus.Tech reporting includes <a href="https://bitcoinversus.tech/2026/11/21/qant-npu-gen2plus-optical-fourier-ai-model-sc26-2026/">Q.ANT&#8217;s optical Fourier processor</a>, <a href="https://bitcoinversus.tech/2026/11/21/pzt-photonic-chip-16-channel-3-2tbps-wafer-nature-2026/">a 16-channel optical transmitter</a>, <a href="https://bitcoinversus.tech/2026/11/24/tokyo-janus-mosse-atomic-layer-flipping-760-thermal-anisotropy-3d-chips-2026/">atomic-layer thermal engineering</a> and <a href="https://bitcoinversus.tech/2026/11/24/northwestern-chicago-35km-quantum-entanglement-live-fiber-sc26-2026/">Chicago&#8217;s quantum fiber network</a>.</p>



<p class="wp-block-paragraph">Reporting note: The featured cover is an AI-generated editorial illustration, not a photograph of HyperON. No independent hardware benchmark was performed for the article.</p>



<p class="wp-block-paragraph"><strong>Editor’s Note:</strong> We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image aligncenter size-medium"><img data-recalc-dims="1" decoding="async" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?ssl=1" alt="Optional BitcoinVersus.Tech donation QR code" /><figcaption class="wp-element-caption">Optional research support. Verify the destination and amount before sending.</figcaption></figure>
