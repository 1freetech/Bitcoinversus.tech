---
title: "OSEEC.032: Why VFD Motors Develop Bearing Currents"
date: 2026-11-22
published: "2026-11-22T17:27:49"
modified: "2026-12-10T03:15:36"
wordpress_post_id: 34814
wordpress_status: publish
live_url: "https://bitcoinversus.tech/2026/11/22/oseec-032-vfd-motor-shaft-voltage-bearing-currents-edm-fluting/"
featured_media_id: 34810
archive_source: signed-out WordPress REST rendered content
---

<p class="wp-block-paragraph"><strong>OSEEC.032</strong> explains why a variable-frequency drive (VFD), a controller that varies the frequency of the power supplied to an AC motor to change its speed, can gradually damage an electric motor&#8217;s bearings (parts that support the shaft while allowing it to rotate) even when speed control works normally. The previous <a href="https://bitcoinversus.tech/2026/11/21/oseec-031-vfd-long-motor-cables-reflected-waves-dvdt-filters/">OSEEC.031</a> covered motor-terminal voltage spikes. Bearing currents involve another effect: high-frequency electrical paths through or around the rotating shaft.</p>



<h2 class="wp-block-heading">Key Learning Objectives</h2>



<ul class="wp-block-list">
<li>Define PWM, common-mode voltage, shaft voltage, electrical discharge machining (EDM), and fluting.</li>


<li>Explain how a bearing&#8217;s lubricant film can become part of an electrical discharge path.</li>


<li>Distinguish electrical bearing damage from mechanical or lubrication problems.</li>


<li>Describe protective methods, diagnostic evidence, and safe work boundaries.</li>
</ul>



<p class="wp-block-paragraph"><strong>Prerequisites:</strong> <a href="https://bitcoinversus.tech/2026/10/11/oseec-018-variable-frequency-drive-engineering-rectifier-dc-bus-pwm-vector-harmonics/">OSEEC.018 on VFD operation</a> and basic motor construction.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/wPAIEiazg30?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>ABB Motors and Drives U.S., “What are shaft currents and how to protect my AC motor” (2022), an official motor-manufacturer explanation.</em> <a href="https://www.youtube.com/watch?v=wPAIEiazg30">View the original video</a> if playback inside the article is blocked.</figcaption></figure>



<h2 class="wp-block-heading">Definitions: from switching to bearing discharge</h2>



<p class="wp-block-paragraph"><strong>Pulse-width modulation (PWM)</strong> controls the effective voltage and frequency delivered to a motor using rapid inverter switching. <strong>Common-mode voltage</strong> is the average of the three instantaneous output phase voltages relative to a chosen reference; it is not necessarily zero during switching. Rapid voltage changes couple through unintended capacitances between windings, rotor, frame, and nearby metal.</p>



<p class="wp-block-paragraph"><strong>Shaft voltage</strong> is a potential difference between the rotating shaft and a reference such as the motor frame. The insulating oil or grease film inside a bearing can initially impede conduction. When an electrical path breaks down, a short current pulse may cross the rolling contact. Repeated microscopic arcs cause <strong>electrical discharge machining (EDM)</strong>, where sparks erode metal. Many discharge pits can create a frosted surface; periodic washboard-like grooves are called <strong>fluting</strong>. ABB describes these mechanisms in its <a href="https://new.abb.com/news/detail/80396/how-to-extend-the-life-of-your-motor-bearings">motor-bearing engineering guidance</a>.</p>



<h2 class="wp-block-heading">Why a bearing can carry current</h2>



<p class="wp-block-paragraph">A motor includes unavoidable <strong>parasitic capacitance</strong> between conductive parts separated by insulation. During fast PWM transitions, a portion of high-frequency current can pass through these capacitances. Depending on motor size, grounding, coupling to the driven machine, and installation, shaft-to-bearing discharge or circulating bearing current can result. The bearing is not intentionally wired into the power circuit; it can become an unintended return route.</p>



<p class="wp-block-paragraph"><strong>Illustrative calculation:</strong> for a simplified isolated capacitor, <strong>V = Q/C</strong>. An accumulated charge of 2 nanocoulombs on 200 picofarads would produce 10 volts. Actual motor shaft voltage cannot be predicted from a lone capacitance: it depends on the full high-frequency network, switching waveform, and discharge conditions. No universal safe shaft-voltage threshold follows from the example.</p>



<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio"><div class="wp-block-embed__wrapper">
<span class="embed-youtube" style="text-align:center; display: block;"><iframe loading="lazy" class="youtube-player" title="YouTube video player" width="640" height="360" src="https://www.youtube.com/embed/q7ptHs1-SrU?version=3&#038;rel=1&#038;showsearch=0&#038;showinfo=1&#038;iv_load_policy=1&#038;fs=1&#038;hl=en-US&#038;autohide=2&#038;wmode=transparent" allowfullscreen="true" style="border:0;" sandbox="allow-scripts allow-same-origin allow-popups allow-presentation allow-popups-to-escape-sandbox"></iframe></span>
</div><figcaption class="wp-element-caption"><em>Aaki Corp, “Induction Motor Tutorial, Part 2: Prevent Bearing Damage from Eddy Currents &amp; Shaft Voltages” (2024), explaining coupling and shaft grounding.</em> <a href="https://www.youtube.com/watch?v=q7ptHs1-SrU">View the original video</a> if playback inside the article is blocked.</figcaption></figure>



<h2 class="wp-block-heading">Electrical versus ordinary bearing wear</h2>



<p class="wp-block-paragraph">Increasing vibration, temperature, or noise does not uniquely prove EDM. Contaminated lubricant, misalignment, excess load, and ordinary fatigue may produce similar symptoms. Electrical pitting or fluting found during a qualified teardown strengthens the hypothesis, especially when supported by correctly obtained shaft-voltage waveforms and installation records. Review <a href="https://bitcoinversus.tech/2026/11/15/osetc-043-motor-bearing-condition-vibration-temperature-lubrication/">OSETC.043 on bearing condition checks</a>. Some damage patterns can have other explanations, so inspection must consider context.</p>



<h2 class="wp-block-heading">What protects a VFD-driven motor?</h2>



<p class="wp-block-paragraph">A <strong>shaft-grounding ring or brush</strong> offers a deliberately engineered low-impedance path that may divert shaft current away from rolling contacts. An <strong>insulated bearing</strong> interrupts a selected current path; drive-side common-mode filtering, correctly designed shielded cable, and high-frequency bonding can also help. Selection is installation-specific: an insulated bearing alone may redirect current through attached machinery. See <a href="https://www.rockwellautomation.com/en-ca/company/news/the-journal/why-proper-vfd-cable-termination-is-crucial.html">Rockwell Automation&#8217;s motor-cable guidance</a> and <a href="https://bitcoinversus.tech/2026/10/04/oseec-011-grounding-bonding-fault-return-paths/">OSEEC.011 on grounding and bonding</a>.</p>



<h2 class="wp-block-heading">Safe, evidence-based workflow</h2>



<ol class="wp-block-list">
<li>Record motor, VFD, cable type and length, bearing history, alarms, vibration trends, and applicable manufacturer instructions.</li>


<li>Examine approved maintenance reports for bearing pitting, fluting, lubricant condition, and alignment findings.</li>


<li>Review existing electrical test reports and whether shaft grounding or insulated bearings are specified and installed.</li>


<li>Have qualified personnel evaluate electrical measurements and protective design under an approved procedure. Do not improvise a live shaft probe or defeat guards and interlocks.</li>
</ol>



<p class="wp-block-paragraph"><strong>Safety:</strong> VFD DC buses may retain hazardous voltage after shutdown. <a href="https://bitcoinversus.tech/2026/11/20/oseec-029-safe-torque-off-sto-vfd-motor-safety-isolation/">OSEEC.029</a> explains why Safe Torque Off is not electrical isolation.</p>



<h2 class="wp-block-heading">Practice and answer key</h2>



<p class="wp-block-paragraph"><strong>Question 1:</strong> Does a hot bearing prove current damage? <strong>Answer:</strong> No; temperature alone cannot distinguish electrical erosion from mechanical or lubrication faults. Compare inspection evidence for discharge pits with evidence of overload, misalignment or inadequate lubrication under the approved diagnostic procedure.</p>



<p class="wp-block-paragraph"><strong>Question 2:</strong> Why might grounding the shaft reduce bearing damage? <strong>Answer:</strong> A correctly engineered path diverts some high-frequency current away from the lubricated rolling contact. The alternate path can reduce the shaft-to-frame voltage that would otherwise appear across the lubricant film; its effectiveness depends on the installation.</p>



<p class="wp-block-paragraph"><strong>Question 3:</strong> What is fluting? <strong>Answer:</strong> Repeated, often washboard-like raceway grooves associated with electrical discharge damage, evaluated alongside other evidence. Repeated microscopic discharges can pit the hard bearing surfaces, but appearance alone is not a complete diagnosis.</p>



<p class="wp-block-paragraph">We volunteer daily to ensure the credibility of the information on this platform is Verifiably True. If you would like to support to help further secure the integrity of our research initiative, please scan the QR code below.</p>



<figure class="wp-block-image size-medium"><img data-recalc-dims="1" loading="lazy" decoding="async" width="300" height="266" data-attachment-id="24593" data-permalink="https://bitcoinversus.tech/bitcoinversus-donation-qr/" data-orig-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1170%2C1038&amp;ssl=1" data-orig-size="1170,1038" data-comments-opened="1" data-image-title="BitcoinVersus.Tech 5000 sat donation QR" data-image-description="" data-image-caption="" data-large-file="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?fit=1024%2C908&amp;ssl=1" src="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&#038;ssl=1" alt="BitcoinVersus.Tech voluntary support donation QR code" class="wp-image-24593" srcset="https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?w=1170&amp;ssl=1 1170w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=125%2C111&amp;ssl=1 125w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=300%2C266&amp;ssl=1 300w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=768%2C681&amp;ssl=1 768w, https://i0.wp.com/bitcoinversus.tech/wp-content/uploads/2026/10/bitcoinversus-donation-qr.png?resize=1024%2C908&amp;ssl=1 1024w" sizes="auto, (max-width: 300px) 100vw, 300px" /></figure>
